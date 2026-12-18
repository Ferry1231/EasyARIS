#!/usr/bin/env python3
"""Zero-friction single-sentence intent, mode, and custom-domain router for EasyARIS.

Infers:
  1. Research Starting Point / Entry Mode (`domain-driven` | `direction-driven` | `topic-driven` | `idea-driven`)
     matching the 4 research starting points: Domain -> Direction -> Topic -> Idea
  2. Oversight Mode (`guided` | `review-on-demand` | `autonomous`)
  3. Idea Progression Strategy (`focused` | `multi-candidate` | `adaptive` | `portfolio`)
  4. Target Domain (from 24 built-in domains + registered custom domains, OR automatic
     out-of-catalog detection & tailored custom domain/guide generation)
  5. Target Venue (from 97 built-in + custom venues, OR automatic out-of-catalog
     conference/journal detection & tailored venue guide generation)
  6. Exact progressive-disclosure style guide paths to load on demand.

Python 3.10+ standard library only.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import zlib
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from _common import VALID_ENTRY_MODES, VALID_MODES, VALID_PROGRESSION_MODES  # noqa: E402
from catalog_manager import (  # noqa: E402
    add_custom_domain,
    add_custom_venue,
    load_catalog,
    slugify,
)

SHORT_ASCII_RE = re.compile(r"^[a-z0-9/&-]+$")

# Common academic domains outside the 24 built-in domains for clean bilingual slugs & titles
OUT_OF_CATALOG_GLOSSARY: dict[str, tuple[str, str]] = {
    "天体生物学": ("astrobiology", "Astrobiology"),
    "农业科学": ("agricultural-science", "Agricultural Science"),
    "精准农业": ("precision-agriculture", "Precision Agriculture"),
    "智慧农业": ("smart-agriculture", "Smart Agriculture"),
    "农业机器人": ("agricultural-robotics", "Agricultural Robotics"),
    "食品科学": ("food-science", "Food Science"),
    "食品科学与营养工程": ("food-science-nutrition", "Food Science & Nutrition Engineering"),
    "海洋科学": ("marine-science", "Marine Science"),
    "海洋生态学": ("marine-ecology", "Marine Ecology"),
    "生态学": ("ecology", "Ecology"),
    "古生物学": ("paleobiology", "Paleobiology"),
    "考古学": ("archaeology", "Archaeology"),
    "计算考古学": ("computational-archaeology", "Computational Archaeology"),
    "法学": ("legal-studies", "Legal Studies"),
    "计算法学": ("computational-law", "Computational Law"),
    "计算法律": ("computational-law", "Computational Law"),
    "航空航天": ("aerospace-engineering", "Aerospace Engineering"),
    "航空航天推进": ("aerospace-propulsion", "Aerospace Propulsion"),
    "能源工程": ("energy-engineering", "Energy Engineering"),
    "储能工程": ("energy-storage-engineering", "Energy Storage Engineering"),
    "环境工程": ("environmental-engineering", "Environmental Engineering"),
    "环境科学": ("environmental-science", "Environmental Science"),
    "建筑声学": ("architectural-acoustics", "Architectural Acoustics"),
    "声学工程": ("acoustic-engineering", "Acoustic Engineering"),
    "计算音乐学": ("computational-musicology", "Computational Musicology"),
    "音乐信息检索": ("music-information-retrieval", "Music Information Retrieval"),
    "土木工程": ("civil-engineering", "Civil Engineering"),
    "交通工程": ("transportation-engineering", "Transportation Engineering"),
    "城市规划": ("urban-planning", "Urban Planning"),
    "教育技术": ("educational-technology", "Educational Technology"),
    "教育学": ("education-science", "Education Science"),
    "运动科学": ("sports-science", "Sports Science"),
    "体育分析": ("sports-analytics", "Sports Analytics"),
    "林学": ("forestry-science", "Forestry Science"),
    "水文科学": ("hydrology", "Hydrology"),
    "兽医学": ("veterinary-science", "Veterinary Science"),
    "语言学": ("linguistics", "Linguistics"),
    "历史学": ("history", "History"),
}

# Level 4: Concrete Idea / Method / Proof proposal
IDEA_SIGNALS = (
    r"\bidea-driven\b",
    r"\bmy idea\b",
    r"\bi have an? idea\b",
    r"\bconcrete idea\b",
    r"\bpropose\s+(?:a|an|to|using)\b",
    r"\bmethod based on\b",
    r"\busing\s+.{2,30}\s+to\s+(?:improve|accelerate|suppress|bound|schedule|verify)\b",
    r"\bconjecture\s*:",
    r"\bhypothesis\s*:",
    r"我有一个\s*idea",
    r"我有(?:一个|个)?想法",
    r"已有\s*idea",
    r"已有想法",
    r"核心思路是",
    r"我的思路是",
    r"基于.{2,24}的.{1,20}(?:方法|框架|算法|机制|调度|选择|认证界|上界|下界|策略|模型)",
    r"利用.{2,24}(?:改进|加速|构造|证明|抑制|优化|提升)",
    r"构造.{2,24}(?:上下界|上界|下界|算法|证明|证书)",
    r"用.{1,20}(?:改进|加速|替代|证明|抑制|解决)",
    r"基于.{1,20}提出",
)

# Level 3: Focused Topic / Specific Problem inside a Direction
TOPIC_SIGNALS = (
    r"\btopic-driven\b",
    r"\bspecific topic\b",
    r"\btopic\s*:",
    r"研究.{2,24}(?:问题|理论|管理|度量|幻觉|持续学习|压缩|调度|定价|验证|攻击|防御|求解|启发式|机制|性质|收敛|监测|降解|一致性|重建)",
    r"针对.{2,24}(?:问题|课题|挑战)",
    r"关于.{2,24}(?:的问题|课题)",
    r"(?:视觉幻觉|持续学习|极值超图|量子纠缠度量|kv\s*cache|多边际鞅最优传输|并行启发式)",
    r"\b(?:visual hallucination|continual learning|extremal hypergraph|entanglement measure|kv cache|martingale optimal transport|rough volatility pricing|speculative decoding)\b",
    r"\bon\s+the\s+problem\s+of\b",
    r"\b(?:research|study)\s+in\s+.{3,45}?\s+on\s+[a-z][a-z0-9-]+\s+[a-z][a-z0-9-]+\b",
    r"\bstudy\s+(?:how|the\s+problem|specific)\b",
    r"\binvestigate\s+[a-z0-9-]+\s+[a-z0-9-]+\b",
)

# Level 2: Sub-field / Research Direction inside a Domain
DIRECTION_EXPLICIT_SIGNALS = (
    r"\bdirection-driven\b",
    r"\bdirection\s*:",
    r"\bin\s+the\s+(?:direction|sub-?field)\s+of\b",
    r"\bsub-?field\b",
    r"方向",
    r"子领域",
    r"子方向",
)

# Level 1: Broad First-Level Domain
DOMAIN_SIGNALS = (
    r"\bdomain-driven\b",
    r"\bin the field of\b",
    r"\bin the domain of\b",
    r"\bbroad domain\b",
    r"领域",
    r"学科",
)

OVERSIGHT_AUTONOMOUS_SIGNALS = (
    r"\bautonomous\b",
    r"\bunattended\b",
    r"\bovernight\b",
    r"\bfull[ -]?auto\b",
    r"全自动",
    r"自主完成",
    r"无人值守",
    r"过夜",
    r"不需要问我",
)

OVERSIGHT_GUIDED_SIGNALS = (
    r"\bguided\b",
    r"\binteractive approval\b",
    r"\bstep-by-step approval\b",
    r"引导模式",
    r"逐步确认",
    r"每步(?:确认|审批|问我)",
    r"需要我审批",
)

PROGRESSION_PORTFOLIO_SIGNALS = (
    r"\bportfolio\b",
    r"\bmultiple independent\b",
    r"同时维护多个独立",
    r"并行(?:维护|推进)多个独立",
    r"多个独立(?:课题|项目|研究)",
    r"项目组合",
    r"研究组合",
)

PROGRESSION_MULTI_CANDIDATE_SIGNALS = (
    r"\bmulti-candidate\b",
    r"\bparallel candidates\b",
    r"\bprune weak\b",
    r"多候选",
    r"同时探索多个(?:方向|思路|idea)",
    r"优胜劣汰",
    r"淘汰较弱",
)

PROGRESSION_ADAPTIVE_SIGNALS = (
    r"\badaptive\b",
    r"\bexplore then focus\b",
    r"自适应",
    r"先探索.{0,12}再集中",
    r"先发散再收敛",
)

PROGRESSION_FOCUSED_SIGNALS = (
    r"\bfocused\b",
    r"\bsingle idea\b",
    r"聚焦(?:一个|单一)",
    r"专注(?:一个|单一)",
    r"持续深入",
)

EXPLICIT_DOMAIN_PATTERNS = (
    re.compile(r"在\s*([^，。,.;；\n]{2,32}?)\s*(?:这一|这个)?(?:领域|学科)"),
    re.compile(r"(?:领域|学科)\s*[:：]\s*([^，。,.;；\n]{2,36})"),
    re.compile(
        r"\bin\s+the\s+(?:field|domain|discipline|area)\s+of\s+"
        r"([A-Za-z0-9][A-Za-z0-9 &/-]{2,52}?)"
        r"(?=\s+(?:on|about|targeting|for|to|with|using|aiming|submitted)\b|[.,;:\n]|$)",
        re.IGNORECASE,
    ),
    re.compile(
        r"\b(?:conduct|do|run|perform|complete)\s+(?:a\s+|an\s+)?(?:research|study|project|work)\s+in\s+"
        r"(?!the\s+(?:direction|sub-?field|topic)\s+of\b)(?:the\s+)?([A-Za-z0-9][A-Za-z0-9 &/-]{2,52}?)"
        r"(?=\s+(?:on|about|targeting|for|to|with|using|aiming|submitted)\b|[.,;:\n]|$)",
        re.IGNORECASE,
    ),
    re.compile(
        r"\b(?:research|study)\s+in\s+(?!the\s+(?:direction|sub-?field|topic)\s+of\b)(?:the\s+)?([A-Za-z0-9][A-Za-z0-9 &/-]{2,52}?)"
        r"(?=\s+(?:on|about|targeting|for|to|with|using|aiming|submitted)\b|[.,;:\n]|$)",
        re.IGNORECASE,
    ),
    re.compile(
        r"\bdomain\s*:\s*([A-Za-z0-9][A-Za-z0-9 &/-]{2,52}?)(?=[.,;:\n]|$)",
        re.IGNORECASE,
    ),
)

EXPLICIT_DIRECTION_PATTERNS = (
    re.compile(r"在\s*([^，。,.;；\n]{2,32}?)\s*(?:方向|子领域|子方向)"),
    re.compile(r"(?:方向|子领域)\s*[:：]\s*([^，。,.;；\n]{2,36})"),
    re.compile(
        r"\bin\s+the\s+(?:direction|sub-?field)\s+of\s+([A-Za-z0-9][A-Za-z0-9 &/-]{2,52}?)"
        r"(?=\s+(?:on|about|targeting|for|to|with|using|aiming|submitted)\b|[.,;:\n]|$)",
        re.IGNORECASE,
    ),
    re.compile(
        r"\bdirection\s*:\s*([A-Za-z0-9][A-Za-z0-9 &/-]{2,52}?)(?=[.,;:\n]|$)",
        re.IGNORECASE,
    ),
)

EXPLICIT_VENUE_PATTERNS = (
    re.compile(
        r"面向\s*([^，。,.;；\n]{2,72}?)"
        r"(?:\s*(?:的(?:研究|论文|工作|投稿|文章|课题)|验证|写稿|完成|开展|进行)|[，。,.;；\n]|$)"
    ),
    re.compile(r"投稿(?:到|至|向)?\s*([^，。,.;；\n]{2,72}?)(?:[，。,.;；\n]|$)"),
    re.compile(
        r"\b(?:targeting|for\s+submission\s+to|submitted\s+to|aiming\s+for|targeted\s+at)\s+"
        r"([A-Za-z0-9][A-Za-z0-9 &.:/'_-]{1,72}?)"
        r"(?=\s+(?:with\s+|using\s+|via\s+|and\s+(?:complete|write|verify|run|conduct)\b)|[.,;:\n]|$)",
        re.IGNORECASE,
    ),
    re.compile(
        r"\bvenue\s*:\s*([A-Za-z0-9][A-Za-z0-9 &.:/'_-]{1,72}?)(?=[.,;:\n]|$)",
        re.IGNORECASE,
    ),
)

GENERIC_NON_DOMAIN_PHRASES = {
    "this",
    "that",
    "a",
    "an",
    "the",
    "my",
    "our",
    "research",
    "study",
    "science",
    "scientific research",
    "general",
    "该",
    "这个",
    "此",
    "相关",
    "科研",
    "学术",
    "研究",
    "某一",
}

GENERIC_NON_VENUE_PHRASES = {
    "a top conference",
    "top conference",
    "a top journal",
    "top journal",
    "a conference",
    "a journal",
    "preprint",
    "arxiv",
    "顶会",
    "顶刊",
    "顶级期刊",
    "顶级会议",
    "高水平期刊",
    "期刊",
    "会议",
    "预印本",
}


def _clean_extracted_phrase(raw: str) -> str:
    s = raw.strip().strip("\"'`()[]（）《》【】")
    s = re.sub(r"\s+", " ", s)
    s = re.sub(r"^(?:关于|有关|针对|the|a|an)\s+", "", s, flags=re.IGNORECASE)
    s = re.sub(r"(?:方面|相关|研究|课题|的)$", "", s).strip()
    return s


def extract_explicit_domain_phrase(prompt: str) -> str | None:
    for pat in EXPLICIT_DOMAIN_PATTERNS:
        m = pat.search(prompt)
        if not m:
            continue
        cand = _clean_extracted_phrase(m.group(1))
        if len(cand) >= 2 and cand.lower() not in GENERIC_NON_DOMAIN_PHRASES:
            return cand
    return None


def extract_explicit_direction_phrase(prompt: str) -> str | None:
    for pat in EXPLICIT_DIRECTION_PATTERNS:
        m = pat.search(prompt)
        if not m:
            continue
        cand = _clean_extracted_phrase(m.group(1))
        if len(cand) >= 2 and cand.lower() not in GENERIC_NON_DOMAIN_PHRASES:
            return cand
    return None


def extract_explicit_venue_phrase(prompt: str) -> str | None:
    for pat in EXPLICIT_VENUE_PATTERNS:
        m = pat.search(prompt)
        if not m:
            continue
        cand = m.group(1).strip().strip("\"'`()[]（）《》【】")
        cand = re.sub(r"\s+", " ", cand)
        cand = re.sub(r"\s*(?:模式|风格|论文|研究|投稿|submission|paper|track)$", "", cand, flags=re.IGNORECASE).strip()
        if len(cand) >= 2 and cand.lower() not in GENERIC_NON_VENUE_PHRASES:
            return cand
    return None


TEMPLATE_URL_RE = re.compile(
    r"(?:(?:使用|用|按|套用|采用)\s*|template\s*[:=]\s*|using\s+(?:the\s+)?(?:latex\s+)?template\s+)"
    r"(https?://[^\s，。；;\"'<>()（）]+)",
    re.IGNORECASE,
)
TEMPLATE_LOCAL_PATH_RE = re.compile(
    r"(?:(?:使用|用|按|套用|采用)\s*(?:我(?:本地|桌面)?的\s*)?|template\s*[:=]\s*|using\s+(?:the\s+)?(?:local\s+)?(?:latex\s+)?template\s+)"
    r"([~./A-Za-z0-9_\\:-]+?\.(?:zip|tex|cls|sty)|(?:\.{1,2}/|~/|/)[^\s，。；;\"'<>()（）]+)",
    re.IGNORECASE,
)
TEMPLATE_NAMED_PATTERNS = (
    re.compile(
        r"(?:使用|用|按|套用|采用)\s*([A-Za-z0-9][A-Za-z0-9 ._-]{1,36}?)\s*(?:官方)?(?:LaTeX\s*)?(?:会议|期刊|论文)?(?:模板|模版)",
        re.IGNORECASE,
    ),
    re.compile(
        r"\b(?:using|use|with|format(?:ted)?\s+with)\s+(?:the\s+)?([A-Za-z0-9][A-Za-z0-9 ._-]{1,36}?)\s+(?:official\s+)?(?:latex\s+)?template\b",
        re.IGNORECASE,
    ),
    re.compile(
        r"\btemplate\s*[:=]\s*([A-Za-z0-9][A-Za-z0-9 ._-]{1,36}?)(?=[.,;:\n]|$)",
        re.IGNORECASE,
    ),
)
GENERIC_TEMPLATE_WORDS = {"a", "an", "the", "official", "conference", "journal", "latex", "paper", "会议", "期刊", "论文", "官方", "默认"}


def extract_template_request(prompt: str) -> dict[str, Any] | None:
    """Detect optional conference/journal LaTeX template specifications in a single-sentence prompt."""
    m_url = TEMPLATE_URL_RE.search(prompt)
    if m_url:
        url = m_url.group(1).rstrip(".,;:)")
        return {
            "kind": "url",
            "source": url,
            "requires_network_confirmation": True,
            "raw_phrase": m_url.group(0).strip(),
        }

    m_path = TEMPLATE_LOCAL_PATH_RE.search(prompt)
    if m_path:
        raw_path = m_path.group(1).strip().strip("\"'`()[]（）")
        if raw_path and not raw_path.startswith(("http://", "https://")):
            return {
                "kind": "local_path",
                "source": raw_path,
                "requires_network_confirmation": False,
                "raw_phrase": m_path.group(0).strip(),
            }

    for pat in TEMPLATE_NAMED_PATTERNS:
        m_name = pat.search(prompt)
        if not m_name:
            continue
        cand = m_name.group(1).strip().strip("\"'`()[]（）")
        cand = re.sub(r"\s+", " ", cand)
        if len(cand) >= 2 and cand.lower() not in GENERIC_TEMPLATE_WORDS:
            return {
                "kind": "named",
                "source": cand,
                "requires_network_confirmation": False,
                "raw_phrase": m_name.group(0).strip(),
            }

    # Catch standalone local .zip/.cls/.sty path when "模板/模版/template" is mentioned anywhere
    if re.search(r"(?:模板|模版|\btemplate\b)", prompt, re.IGNORECASE):
        m_any_zip = re.search(r"([~./A-Za-z0-9_\\:-]+\.(?:zip|cls|sty))", prompt, re.IGNORECASE)
        if m_any_zip:
            return {
                "kind": "local_path",
                "source": m_any_zip.group(1).strip(),
                "requires_network_confirmation": False,
                "raw_phrase": m_any_zip.group(1).strip(),
            }
        m_any_url = re.search(r"(https?://[^\s，。；;\"'<>()（）]+)", prompt, re.IGNORECASE)
        if m_any_url:
            return {
                "kind": "url",
                "source": m_any_url.group(1).rstrip(".,;:)"),
                "requires_network_confirmation": True,
                "raw_phrase": m_any_url.group(1).rstrip(".,;:)"),
            }

    return None


def _match_alias(prompt: str, prompt_lower: str, alias: str) -> int:
    a = alias.strip().lower()
    if not a:
        return 0
    if a in ("or", "ec", "eg", "sp", "ml", "ai", "db", "dm", "pl", "se", "md", "rl", "cv", "jf"):
        pattern_upper = re.compile(rf"(?<![A-Za-z0-9]){re.escape(alias.upper())}(?![A-Za-z0-9])")
        if pattern_upper.search(prompt):
            return 25 if len(a) >= 2 else 15
        if a in ("ai", "ml", "rl", "cv", "db", "pl", "md"):
            pattern_ci = re.compile(rf"(?<![A-Za-z0-9]){re.escape(a)}(?![A-Za-z0-9])")
            if pattern_ci.search(prompt_lower):
                return 18
        return 0

    if SHORT_ASCII_RE.match(a):
        pat = re.compile(rf"(?<![a-z0-9]){re.escape(a)}(?![a-z0-9])")
        if pat.search(prompt_lower):
            return 20 + len(a) * 3
        return 0

    if a in prompt_lower:
        has_non_ascii = any(ord(ch) > 127 for ch in a)
        per_char = 7 if has_non_ascii else 4
        return 24 + len(a) * per_char
    return 0


def _any_match(patterns: tuple[str, ...], text: str) -> bool:
    return any(re.search(pat, text, flags=re.IGNORECASE) for pat in patterns)


def _phrase_catalog_coverage(phrase: str, domain: dict[str, Any]) -> float:
    """Measure how much of an explicit domain phrase is explained by a catalog domain."""
    clean = re.sub(r"[\s与和及、/&,-]+", "", phrase.lower())
    if not clean:
        return 0.0
    phrase_lower = phrase.lower()
    covered = [False] * len(phrase_lower)
    candidates = (
        [domain["id"], domain["name_en"], domain["name_zh"]]
        + list(domain.get("aliases", []))
        + list(domain.get("example_directions", []))
    )
    for alias in candidates:
        if _match_alias(phrase, phrase_lower, alias) <= 0:
            continue
        a_low = alias.strip().lower()
        start = 0
        while True:
            idx = phrase_lower.find(a_low, start)
            if idx < 0:
                break
            for pos in range(idx, idx + len(a_low)):
                covered[pos] = True
            start = idx + len(a_low)

    meaningful_total = 0
    meaningful_hit = 0
    for ch, is_hit in zip(phrase_lower, covered):
        if re.match(r"[\s与和及、/&,-]", ch):
            continue
        meaningful_total += 1
        if is_hit:
            meaningful_hit += 1
    return (meaningful_hit / meaningful_total) if meaningful_total else 0.0


def _best_venue_match(
    prompt: str,
    prompt_lower: str,
    venues: dict[str, dict[str, Any]],
) -> tuple[dict[str, Any] | None, int, str | None]:
    best: dict[str, Any] | None = None
    best_score = 0
    best_alias: str | None = None
    for v in venues.values():
        candidates = [v["id"], v["short_name"], v["name"]] + list(v.get("aliases", []))
        v_score = 0
        v_alias: str | None = None
        for alias in candidates:
            s = _match_alias(prompt, prompt_lower, alias)
            if s > v_score:
                v_score = s
                v_alias = alias
        if v_score > best_score:
            best_score = v_score
            best = v
            best_alias = v_alias
    return best, best_score, best_alias


def _best_domain_and_direction_match(
    prompt: str,
    prompt_lower: str,
    domains: dict[str, dict[str, Any]],
    venue_domain_id: str | None = None,
) -> tuple[dict[str, Any] | None, int, str | None]:
    """Match the best Domain and detect if a specific Sub-Direction inside any domain was named."""
    best: dict[str, Any] | None = None
    best_score = 0
    best_direction: str | None = None

    for d in domains.values():
        domain_candidates = [d["id"], d["name_en"], d["name_zh"]] + list(d.get("aliases", []))
        direction_candidates = list(d.get("example_directions", []))
        dom_hit = 0
        dir_hit = 0
        matched_dir: str | None = None

        for alias in domain_candidates:
            s = _match_alias(prompt, prompt_lower, alias)
            if s > dom_hit:
                dom_hit = s

        for d_dir in direction_candidates:
            s = _match_alias(prompt, prompt_lower, d_dir)
            if s > dir_hit:
                dir_hit = s
                matched_dir = d_dir

        if dom_hit == 0 and dir_hit == 0:
            continue

        d_score = max(dom_hit, dir_hit)
        if dom_hit > 0 and dir_hit > 0:
            d_score += 20
        if venue_domain_id and d["id"] == venue_domain_id:
            d_score += 15
        if d.get("source") == "custom":
            d_score += 5

        if d_score > best_score:
            best_score = d_score
            best = d
            best_direction = matched_dir

    return best, best_score, best_direction


def _derive_slug_and_names(raw_label: str, *, prefix: str = "custom-domain") -> tuple[str, str, str]:
    """Derive a valid ASCII slug plus clean (name_en, name_zh) for any CN or EN phrase."""
    clean = raw_label.strip()
    has_non_ascii = any(ord(ch) > 127 for ch in clean)

    # Check exact or longest glossary match for Chinese domain names
    if clean in OUT_OF_CATALOG_GLOSSARY:
        slug, name_en = OUT_OF_CATALOG_GLOSSARY[clean]
        return slug, name_en, clean

    for zh_key, (g_slug, g_en) in sorted(OUT_OF_CATALOG_GLOSSARY.items(), key=lambda kv: -len(kv[0])):
        if zh_key in clean:
            if len(clean) <= len(zh_key) + 2:
                return g_slug, g_en, clean
            # Compound phrase containing a known glossary root -> append short deterministic suffix
            h = f"{zlib.crc32(clean.encode('utf-8')) & 0xFFFFFFFF:08x}"[:6]
            return f"{g_slug[:48]}-{h}", f"{g_en} ({clean})", clean

    ascii_part = re.sub(r"[^a-zA-Z0-9]+", "-", clean.lower()).strip("-")
    ascii_part = re.sub(r"-{2,}", "-", ascii_part)
    if len(ascii_part) >= 2 and not has_non_ascii:
        slug = slugify(ascii_part[:60])
        title_en = " ".join(w if (w.isupper() and len(w) <= 6) else w.capitalize() for w in clean.split())
        return slug, title_en, title_en

    if len(ascii_part) >= 3:
        h = f"{zlib.crc32(clean.encode('utf-8')) & 0xFFFFFFFF:08x}"[:6]
        slug = slugify(f"{ascii_part[:48]}-{h}")
        return slug, clean, clean

    digest = f"{zlib.crc32(clean.encode('utf-8')) & 0xFFFFFFFF:08x}"
    slug = slugify(f"{prefix}-{digest}")
    return slug, f"Custom Field: {clean}", clean


def _infer_paradigm_bundle(prompt: str, name_en: str) -> dict[str, Any]:
    """Select domain-appropriate starter rigor gates & norms for an auto-customized domain."""
    text = f"{name_en} {prompt}".lower()

    if any(k in text for k in ("proof", "theorem", "bound", "axiomatic", "symbolic", "证明", "定理", "上界", "下界")):
        kind = "analytical-formal"
        return {
            "paradigm_kind": kind,
            "research_paradigm": (
                f"Formal, proof-first theoretical and computational investigation in {name_en}, "
                "combining exact definitions, adversarial counterexample checks, and deterministic symbolic/numerical verification."
            ),
            "primary_artifacts": [
                "Exact formal definitions, hypotheses, and quantifier tables (plans/PLAN-*.json)",
                "Line-by-line audited proofs (proofs/*) and deterministic verification scripts",
                "Reproducible verification runs (runs/*/run_manifest.json) and claim-evidence table",
            ],
            "mandatory_gates": [
                "Lock exact hypotheses, quantifiers, boundary cases, and notation before proving or coding.",
                "Audit every deductive step line-by-line; never promote finite empirical checks to theorems.",
                "Test degenerate/boundary cases and trivial analytical baselines in SCOUT and RED_TEAM.",
                "Record every computational verification run with reproducible commands, seeds, and raw metrics.",
            ],
            "baseline_and_falsification_rules": [
                "Construct small-instance counterexample probes before investing in long proofs.",
                "Compare any claimed bound or algorithm against the tightest known classical baseline.",
            ],
            "writing_and_figure_norms": [
                "Present crisp theorem-proof dependency structure with synchronized appendix proofs.",
                "Use native TikZ diagrams for conceptual relationships and decoupled Matplotlib plots for recorded empirical scaling.",
            ],
            "scope_boundaries": (
                f"Analytical, algorithmic, and reproducible computational research in {name_en} "
                "within verified local software and formal-checking capabilities."
            ),
        }

    if any(
        k in text
        for k in (
            "law",
            "legal",
            "archaeology",
            "music",
            "linguist",
            "education",
            "history",
            "policy",
            "ethics",
            "法学",
            "法律",
            "考古",
            "音乐",
            "语言学",
            "教育",
            "历史",
            "政策",
            "人文",
        )
    ):
        kind = "empirical-humanities-social"
        return {
            "paradigm_kind": kind,
            "research_paradigm": (
                f"Reproducible computational and evidence-grounded investigation in {name_en}, "
                "balancing corpus/source provenance, methodological transparency, and careful epistemic boundaries."
            ),
            "primary_artifacts": [
                "Explicit research design, source/corpus provenance, and operational definitions (plans/PLAN-*.json)",
                "Reproducible analysis scripts, robustness/sensitivity checks, and recorded runs/*/run_manifest.json",
                "Claim-evidence audit table and transparent scope/bias disclosure",
            ],
            "mandatory_gates": [
                "Document dataset/corpus provenance, sampling biases, and operational definitions before analysis.",
                "Run robustness, subgroup, and null/simple baselines under matched evaluation splits.",
                "Separate statistical correlation or corpus patterns strictly from causal or normative claims.",
                "Record all data-processing and statistical run outputs with reproducible run manifests.",
            ],
            "baseline_and_falsification_rules": [
                "Test simple frequency, linear, or domain-standard heuristic baselines before complex models.",
                "Explicitly report null results, subgroup failures, and boundary conditions.",
            ],
            "writing_and_figure_norms": [
                "Use clear visual taxonomy/workflow diagrams (TikZ) and uncertainty-annotated quantitative figures (Matplotlib).",
                "Include an explicit provenance, construct-validity, and limitations discussion.",
            ],
            "scope_boundaries": (
                f"Computational, statistical, and archival-data research in {name_en} grounded in verifiable sources; "
                "no fabricated citations, synthetic field interviews, or unverified primary records."
            ),
        }

    if any(
        k in text
        for k in (
            "system",
            "robot",
            "sensor",
            "propulsion",
            "aerospace",
            "energy",
            "acoustic",
            "civil",
            "transport",
            "hardware",
            "control",
            "scheduling",
            "机器人",
            "推进",
            "航空",
            "航天",
            "能源",
            "储能",
            "声学",
            "土木",
            "交通",
            "传感",
            "工程",
            "系统",
        )
    ):
        kind = "engineering-systems-simulation"
        return {
            "paradigm_kind": kind,
            "research_paradigm": (
                f"Principled engineering modeling, algorithmic design, and reproducible simulation/benchmarking in {name_en}, "
                "enforcing dimensional consistency, matched resource budgets, and failure-mode analysis."
            ),
            "primary_artifacts": [
                "Formal system/physical model with exact units, constraints, and operating envelopes (plans/PLAN-*.json)",
                "Deterministic simulation/benchmark code and recorded runs/*/run_manifest.json",
                "Ablation, sensitivity, and failure-mode analysis backed by claim_evidence.md",
            ],
            "mandatory_gates": [
                "Verify physical units, conservation/constraint satisfaction, and numerical stability.",
                "Compare against strong, fairly tuned engineering baselines under identical compute/energy budgets.",
                "Report worst-case / tail performance and operating-envelope failure modes alongside averages.",
                "Distinguish in-silico simulation evidence strictly from physical hardware or field deployment.",
            ],
            "baseline_and_falsification_rules": [
                "Benchmark classical analytical/static controllers or standard domain heuristics before complex methods.",
                "Stress-test perturbations, noise, and out-of-envelope operating regimes in RED_TEAM.",
            ],
            "writing_and_figure_norms": [
                "Pair native TikZ system/architecture diagrams with Matplotlib plots showing uncertainty bands and exact units.",
                "State exact hardware/simulator versions and boundary conditions in the reproducibility appendix.",
            ],
            "scope_boundaries": (
                f"Theoretical modeling, algorithmic design, and reproducible computational simulation in {name_en} "
                "within locally verified compute resources (clearly demarcating simulation from physical wet-lab/field tests)."
            ),
        }

    kind = "natural-empirical-computational"
    return {
        "paradigm_kind": kind,
        "research_paradigm": (
            f"Hypothesis-driven computational and quantitative investigation in {name_en}, "
            "combining domain-calibrated modeling, uncertainty quantification, and reproducible validation."
        ),
        "primary_artifacts": [
            "Explicit scientific hypotheses, physical/domain variables, units, and falsification plan (plans/PLAN-*.json)",
            "Reproducible modeling/analysis code with deterministic seeds and recorded runs/*/run_manifest.json",
            "Claim-evidence audit table and transparent negative-result documentation",
        ],
        "mandatory_gates": [
            "State exact domain assumptions, measurement units, data splits, and falsification thresholds upfront.",
            "Compare against standard analytical, statistical, or domain-established baselines with zero data leakage.",
            "Report uncertainty intervals, sensitivity checks, and out-of-distribution generalization.",
            "Keep computational/in-silico findings strictly distinct from wet-lab or field-verified conclusions.",
        ],
        "baseline_and_falsification_rules": [
            "Evaluate simple mechanistic or statistical baselines in SCOUT/RED_TEAM before complex modeling.",
            "Preserve null findings, negative controls, and non-significant outcomes transparently.",
        ],
        "writing_and_figure_norms": [
            "Use clean TikZ schematic diagrams for mechanisms/pipelines and Matplotlib plots with exact physical units and error bars.",
            "Follow two-tier modular drafting with audited tables generated programmatically from recorded run outputs.",
        ],
        "scope_boundaries": (
            f"Theoretical, statistical, and reproducible computational research in {name_en} within verified local tools "
            "(explicitly distinguishing computational modeling from physical/clinical/field experiments)."
        ),
    }


def _infer_venue_metadata(raw_venue: str) -> dict[str, Any]:
    """Derive clean custom venue spec metadata from a user-stated conference or journal name."""
    clean = raw_venue.strip()
    slug, name_en, _ = _derive_slug_and_names(clean, prefix="custom-venue")
    low = clean.lower()

    journal_hints = (
        "journal",
        "transactions",
        "letters",
        "review",
        "science",
        "nature",
        "biology",
        "astrobiology",
        "paleobiology",
        "chemistry",
        "agriculture",
        "law",
        "ecology",
        "medicine",
        "annals",
        "magazine",
        "communications",
        "reports",
        "physics",
        "materials",
        "energy",
        "期刊",
        "学报",
    )
    workshop_hints = ("workshop", "研讨会")
    is_short_acronym = bool(re.fullmatch(r"[A-Z][A-Z0-9-]{1,11}", clean))

    if any(h in low for h in workshop_hints):
        vtype = "workshop"
        page_limit: int | None = 4
    elif any(h in low for h in journal_hints) and not is_short_acronym:
        vtype = "journal"
        page_limit = None
    else:
        vtype = "conference"
        page_limit = 8

    # Derive concise short_name
    if is_short_acronym or len(clean) <= 18:
        short_name = clean
    else:
        words = [w for w in re.split(r"[\s&-]+", clean) if w and w.lower() not in ("of", "and", "the", "in", "on", "for")]
        short_name = "".join(w[0].upper() for w in words[:6]) if len(words) >= 3 else clean[:18]

    return {
        "id": slug,
        "name": clean if any(ch.isupper() for ch in clean) or any(ord(ch) > 127 for ch in clean) else name_en,
        "short_name": short_name,
        "venue_type": vtype,
        "typical_page_limit": page_limit,
        "review_style": "double-blind" if vtype in ("conference", "workshop") else "single-blind",
        "aliases": list(dict.fromkeys([slug, clean.lower(), short_name.lower()])),
    }


def _extract_fallback_topic_label(prompt: str) -> str | None:
    """Extract a concise topic/field phrase when no explicit 'in X field' pattern matched."""
    cleaned = prompt.strip()
    cleaned = re.sub(
        r"^(?:请|帮我|我想|我要|help me|please|i want to)\s*(?:开展|完成|做|研究|conduct|do|run|study|investigate)?\s*",
        "",
        cleaned,
        flags=re.IGNORECASE,
    )
    cleaned = re.sub(r"(?:面向|targeting|for submission to|aiming for).*$", "", cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r"[，。,.;；!?！？]+.*$", "", cleaned).strip()
    cleaned = _clean_extracted_phrase(cleaned)
    if len(cleaned) >= 3 and cleaned.lower() not in GENERIC_NON_DOMAIN_PHRASES:
        return cleaned[:48]
    return None


def infer_research_config(
    prompt: str,
    *,
    entry_mode: str | None = None,
    oversight_mode: str | None = None,
    progression_mode: str | None = None,
    domain_id: str | None = None,
    venue_id: str | None = None,
    custom_dir: Path | None = None,
    auto_create_custom: bool = False,
) -> dict[str, Any]:
    """Infer 4-level entry mode, oversight mode, progression strategy, domain, and venue from one sentence.

    Detects when the prompt refers to a domain or venue outside the 24 built-in domains / 97 venues
    and optionally auto-creates a tailored custom domain/venue registry entry and Markdown style guide.
    """
    cat = load_catalog(custom_dir=custom_dir)
    domains = cat["domains"]
    venues = cat["venues"]
    text = prompt.strip()
    text_lower = text.lower()
    reasons: list[str] = []

    extracted_dom_phrase = extract_explicit_domain_phrase(text)
    extracted_dir_phrase = extract_explicit_direction_phrase(text)
    extracted_venue_phrase = extract_explicit_venue_phrase(text)

    # 1. Resolve Venue (catalog vs. explicit unlisted venue)
    matched_venue: dict[str, Any] | None = None
    matched_venue_alias: str | None = None
    venue_in_catalog = True
    detected_unlisted_venue: dict[str, Any] | None = None

    if venue_id:
        if venue_id not in venues:
            raise ValueError(f"Unknown venue {venue_id!r}. Run `ar_cli.py catalog list-venues` to view options.")
        matched_venue = venues[venue_id]
        reasons.append(f"Venue explicitly specified: {matched_venue['short_name']}")
    else:
        matched_venue, v_score, matched_venue_alias = _best_venue_match(text, text_lower, venues)
        if extracted_venue_phrase:
            ev_match, ev_score, ev_alias = _best_venue_match(
                extracted_venue_phrase, extracted_venue_phrase.lower(), venues
            )
            if ev_match is not None and ev_score >= 24:
                matched_venue = ev_match
                matched_venue_alias = ev_alias
                reasons.append(f"Matched target venue '{matched_venue['short_name']}' (score={ev_score})")
            else:
                # User explicitly named a conference/journal not in the catalog
                matched_venue = None
                matched_venue_alias = None
                venue_in_catalog = False
                detected_unlisted_venue = _infer_venue_metadata(extracted_venue_phrase)
                reasons.append(
                    f"Detected unlisted target venue '{extracted_venue_phrase}' -> custom venue candidate '{detected_unlisted_venue['id']}'"
                )
        elif matched_venue:
            reasons.append(f"Matched target venue '{matched_venue['short_name']}' (score={v_score})")

    disc_text = text
    if matched_venue_alias:
        disc_text = re.sub(re.escape(matched_venue_alias), " ", disc_text, flags=re.IGNORECASE)
    elif extracted_venue_phrase:
        disc_text = re.sub(re.escape(extracted_venue_phrase), " ", disc_text, flags=re.IGNORECASE)

    venue_parent_dom = matched_venue["domain_id"] if matched_venue else None

    # 2. Resolve Domain (catalog vs. out-of-catalog detection)
    matched_dom: dict[str, Any] | None = None
    matched_direction: str | None = None
    domain_in_catalog = True
    detected_unlisted_domain: dict[str, Any] | None = None

    if domain_id:
        if domain_id not in domains:
            raise ValueError(f"Unknown domain {domain_id!r}. Run `ar_cli.py catalog list-domains`.")
        matched_dom = domains[domain_id]
        _, _, matched_direction = _best_domain_and_direction_match(
            disc_text, disc_text.lower(), {domain_id: matched_dom}, venue_domain_id=venue_parent_dom
        )
        reasons.append(f"Domain explicitly specified: {matched_dom['id']}")
    else:
        # First verify if an explicitly stated domain phrase is genuinely in our catalog
        explicit_phrase_unlisted = False
        if extracted_dom_phrase:
            ep_dom, ep_score, ep_dir = _best_domain_and_direction_match(
                extracted_dom_phrase, extracted_dom_phrase.lower(), domains, venue_domain_id=venue_parent_dom
            )
            ep_cov = _phrase_catalog_coverage(extracted_dom_phrase, ep_dom) if ep_dom else 0.0
            if ep_dom is not None and ep_cov >= 0.55:
                matched_dom = ep_dom
                matched_direction = ep_dir
                reasons.append(
                    f"Matched explicit domain '{extracted_dom_phrase}' -> '{matched_dom['id']}' (coverage={ep_cov:.2f})"
                )
            else:
                explicit_phrase_unlisted = True
                domain_in_catalog = False
                slug, name_en, name_zh = _derive_slug_and_names(extracted_dom_phrase)
                paradigm_bundle = _infer_paradigm_bundle(text, name_en)
                detected_unlisted_domain = {
                    "id": slug,
                    "name_en": name_en,
                    "name_zh": name_zh,
                    "raw_phrase": extracted_dom_phrase,
                    "aliases": list(dict.fromkeys([slug, name_en.lower(), name_zh.lower(), extracted_dom_phrase.lower()])),
                    "example_directions": [extracted_dir_phrase] if extracted_dir_phrase else [],
                    **paradigm_bundle,
                }
                reasons.append(
                    f"Detected out-of-catalog domain '{extracted_dom_phrase}' -> custom domain '{slug}'"
                )

        if not explicit_phrase_unlisted and matched_dom is None:
            cand_dom, d_score, cand_dir = _best_domain_and_direction_match(
                disc_text, disc_text.lower(), domains, venue_domain_id=venue_parent_dom
            )
            if matched_venue and (cand_dom is None or d_score < 32):
                matched_dom = domains[matched_venue["domain_id"]]
                reasons.append(
                    f"Anchored domain '{matched_dom['id']}' from target venue '{matched_venue['short_name']}'"
                )
            elif cand_dom is not None:
                matched_dom = cand_dom
                matched_direction = cand_dir
                reasons.append(f"Matched domain '{matched_dom['id']}' (score={d_score})")
            elif matched_venue is not None:
                matched_dom = domains[matched_venue["domain_id"]]
            else:
                # Nothing in the 24 built-in domains or 97 built-in venues matched!
                novel_label = extracted_dir_phrase or _extract_fallback_topic_label(disc_text)
                if novel_label:
                    domain_in_catalog = False
                    slug, name_en, name_zh = _derive_slug_and_names(novel_label)
                    paradigm_bundle = _infer_paradigm_bundle(text, name_en)
                    detected_unlisted_domain = {
                        "id": slug,
                        "name_en": name_en,
                        "name_zh": name_zh,
                        "raw_phrase": novel_label,
                        "aliases": list(dict.fromkeys([slug, name_en.lower(), name_zh.lower(), novel_label.lower()])),
                        "example_directions": [extracted_dir_phrase] if extracted_dir_phrase else [],
                        **paradigm_bundle,
                    }
                    reasons.append(
                        f"No built-in domain matched; detected out-of-catalog field '{novel_label}' -> custom domain '{slug}'"
                    )
                else:
                    matched_dom = domains["artificial-intelligence"]
                    reasons.append("No explicit domain keyword detected; defaulted to 'artificial-intelligence'")

    # 3. Optionally auto-create custom domain and/or custom venue templates & style guides
    custom_domain_auto_created = False
    custom_venue_auto_created = False
    custom_guides_created: list[str] = []

    if not domain_in_catalog and detected_unlisted_domain is not None:
        if auto_create_custom:
            res_dom = add_custom_domain(
                domain_id=detected_unlisted_domain["id"],
                name_en=detected_unlisted_domain["name_en"],
                name_zh=detected_unlisted_domain["name_zh"],
                aliases=detected_unlisted_domain["aliases"],
                example_directions=detected_unlisted_domain["example_directions"],
                research_paradigm=detected_unlisted_domain["research_paradigm"],
                primary_artifacts=detected_unlisted_domain["primary_artifacts"],
                mandatory_gates=detected_unlisted_domain["mandatory_gates"],
                baseline_and_falsification_rules=detected_unlisted_domain["baseline_and_falsification_rules"],
                writing_and_figure_norms=detected_unlisted_domain["writing_and_figure_norms"],
                scope_boundaries=detected_unlisted_domain["scope_boundaries"],
                custom_dir=custom_dir,
                overwrite=True,
                auto_generated=True,
            )
            cat = load_catalog(custom_dir=custom_dir)
            domains = cat["domains"]
            venues = cat["venues"]
            matched_dom = domains[detected_unlisted_domain["id"]]
            custom_domain_auto_created = True
            custom_guides_created.append(res_dom["guide_file"])
            reasons.append(
                f"Auto-created custom domain '{matched_dom['id']}' and style guide at {res_dom['guide_file']}"
            )
        else:
            # Read-only preview object (no disk mutation during dry `infer`)
            matched_dom = {
                "id": detected_unlisted_domain["id"],
                "name_en": detected_unlisted_domain["name_en"],
                "name_zh": detected_unlisted_domain["name_zh"],
                "default_venue": None,
                "venue_ids": [],
                "guide_path": f"references/domains/{detected_unlisted_domain['id']}.md",
                "source": "custom_pending",
            }

    assert matched_dom is not None

    if not venue_in_catalog and detected_unlisted_venue is not None:
        if auto_create_custom and matched_dom["id"] in domains:
            res_ven = add_custom_venue(
                venue_id=detected_unlisted_venue["id"],
                domain_id=matched_dom["id"],
                name=detected_unlisted_venue["name"],
                short_name=detected_unlisted_venue["short_name"],
                venue_type=detected_unlisted_venue["venue_type"],
                typical_page_limit=detected_unlisted_venue["typical_page_limit"],
                review_style=detected_unlisted_venue["review_style"],
                aliases=detected_unlisted_venue["aliases"],
                custom_dir=custom_dir,
                overwrite=True,
                auto_generated=True,
            )
            cat = load_catalog(custom_dir=custom_dir)
            domains = cat["domains"]
            venues = cat["venues"]
            matched_dom = domains[matched_dom["id"]]
            matched_venue = venues[detected_unlisted_venue["id"]]
            custom_venue_auto_created = True
            custom_guides_created.append(res_ven["guide_file"])
            reasons.append(
                f"Auto-created custom venue '{matched_venue['id']}' and style guide at {res_ven['guide_file']}"
            )
        else:
            matched_venue = {
                "id": detected_unlisted_venue["id"],
                "domain_id": matched_dom["id"],
                "name": detected_unlisted_venue["name"],
                "short_name": detected_unlisted_venue["short_name"],
                "venue_type": detected_unlisted_venue["venue_type"],
                "typical_page_limit": detected_unlisted_venue["typical_page_limit"],
                "review_style": detected_unlisted_venue["review_style"],
                "guide_path": f"references/venues/{matched_dom['id']}/{detected_unlisted_venue['id']}.md",
                "source": "custom_pending",
            }
    elif matched_venue is None and matched_dom.get("default_venue") in venues:
        recommended_venue = venues[matched_dom["default_venue"]]
        reasons.append(
            f"No explicit venue named; defaulting to domain flagship '{recommended_venue['short_name']}' "
            f"(other options: {', '.join(matched_dom.get('venue_ids', []))})"
        )
        matched_venue = recommended_venue

    # 4. Resolve 4-Level Entry Mode (idea-driven > topic-driven > direction-driven > domain-driven)
    if entry_mode:
        if entry_mode not in VALID_ENTRY_MODES:
            raise ValueError(f"Invalid entry_mode {entry_mode!r}; choose from {VALID_ENTRY_MODES}")
        resolved_entry = entry_mode
        reasons.append(f"Entry mode explicitly set to '{resolved_entry}'")
    elif _any_match(IDEA_SIGNALS, text):
        resolved_entry = "idea-driven"
        reasons.append("Detected concrete proposed method/hypothesis -> 'idea-driven' (L4)")
    elif _any_match(TOPIC_SIGNALS, text):
        resolved_entry = "topic-driven"
        reasons.append("Detected specific research problem/topic -> 'topic-driven' (L3)")
    elif _any_match(DIRECTION_EXPLICIT_SIGNALS, text) or matched_direction is not None:
        resolved_entry = "direction-driven"
        if matched_direction is None and extracted_dir_phrase:
            matched_direction = extracted_dir_phrase
        dir_detail = f" (direction: '{matched_direction}')" if matched_direction else ""
        reasons.append(f"Detected research sub-direction{dir_detail} -> 'direction-driven' (L2)")
    elif _any_match(DOMAIN_SIGNALS, text) or extracted_dom_phrase is not None:
        resolved_entry = "domain-driven"
        reasons.append("Detected broad first-level domain -> 'domain-driven' (L1)")
    else:
        word_count = len(text.split())
        if word_count >= 12 or len(text) >= 42:
            resolved_entry = "topic-driven"
            reasons.append("Detailed multi-clause prompt -> 'topic-driven' (L3)")
        else:
            resolved_entry = "domain-driven"
            reasons.append("Coarse single-sentence domain prompt -> 'domain-driven' (L1)")

    # 5. Resolve Human Oversight Mode (guided | review-on-demand | autonomous)
    if oversight_mode:
        if oversight_mode not in VALID_MODES:
            raise ValueError(f"Invalid oversight_mode {oversight_mode!r}; choose from {VALID_MODES}")
        resolved_oversight = oversight_mode
        reasons.append(f"Oversight mode explicitly set to '{resolved_oversight}'")
    elif _any_match(OVERSIGHT_AUTONOMOUS_SIGNALS, text):
        resolved_oversight = "autonomous"
        reasons.append("Detected autonomous/unattended intent -> 'autonomous'")
    elif _any_match(OVERSIGHT_GUIDED_SIGNALS, text):
        resolved_oversight = "guided"
        reasons.append("Detected step-by-step approval intent -> 'guided'")
    else:
        resolved_oversight = "review-on-demand"
        reasons.append("Default oversight mode -> 'review-on-demand'")

    # 6. Resolve Idea Progression Strategy (focused | multi-candidate | adaptive | portfolio)
    if progression_mode:
        if progression_mode not in VALID_PROGRESSION_MODES:
            raise ValueError(
                f"Invalid progression_mode {progression_mode!r}; choose from {VALID_PROGRESSION_MODES}"
            )
        resolved_progression = progression_mode
        reasons.append(f"Progression mode explicitly set to '{resolved_progression}'")
    elif _any_match(PROGRESSION_PORTFOLIO_SIGNALS, text):
        resolved_progression = "portfolio"
        reasons.append("Detected multiple independent projects -> 'portfolio'")
    elif _any_match(PROGRESSION_MULTI_CANDIDATE_SIGNALS, text):
        resolved_progression = "multi-candidate"
        reasons.append("Detected parallel multi-candidate pruning intent -> 'multi-candidate'")
    elif _any_match(PROGRESSION_ADAPTIVE_SIGNALS, text):
        resolved_progression = "adaptive"
        reasons.append("Detected explore-then-focus intent -> 'adaptive'")
    elif _any_match(PROGRESSION_FOCUSED_SIGNALS, text):
        resolved_progression = "focused"
        reasons.append("Detected single-idea deep-dive intent -> 'focused'")
    else:
        if resolved_entry == "idea-driven":
            resolved_progression = "focused"
            reasons.append("Auto-paired 'idea-driven' with 'focused' progression")
        elif resolved_entry == "topic-driven":
            resolved_progression = "multi-candidate"
            reasons.append("Auto-paired 'topic-driven' with 'multi-candidate' progression")
        else:
            resolved_progression = "adaptive"
            reasons.append(f"Auto-paired '{resolved_entry}' with 'adaptive' progression")

    page_limit = matched_venue.get("typical_page_limit") if matched_venue else 12
    if page_limit is None:
        page_limit = 20

    mode_guides = [
        "references/usage-modes.md",
        matched_dom["guide_path"],
    ]
    if matched_venue:
        mode_guides.append(matched_venue["guide_path"])

    template_req = extract_template_request(text)
    if template_req is not None:
        reasons.append(
            f"Detected LaTeX template request ({template_req['kind']}: '{template_req['source']}')"
        )

    venue_label = f"{matched_venue['short_name']} ({matched_venue['id']})" if matched_venue else "generic-preprint"
    dir_suffix = f" | direction={matched_direction}" if matched_direction else ""
    tmpl_suffix = f" | template={template_req['source']}" if template_req else ""
    custom_tags: list[str] = []
    if not domain_in_catalog:
        custom_tags.append("auto-customized-domain" if custom_domain_auto_created else "unlisted-domain")
    if not venue_in_catalog:
        custom_tags.append("auto-customized-venue" if custom_venue_auto_created else "unlisted-venue")
    custom_suffix = f" | custom={','.join(custom_tags)}" if custom_tags else ""

    dom_name_display = (
        f"{matched_dom['name_en']} ({matched_dom['name_zh']}, `{matched_dom['id']}`)"
        if matched_dom.get("name_zh") and matched_dom["name_zh"] != matched_dom["name_en"]
        else f"{matched_dom['name_en']} (`{matched_dom['id']}`)"
    )
    human_summary = (
        f"Inferred Mode: entry={resolved_entry} | oversight={resolved_oversight} | "
        f"progression={resolved_progression} | domain={dom_name_display}{dir_suffix} | "
        f"venue={venue_label}{tmpl_suffix}{custom_suffix}"
    )

    return {
        "schema_version": "1.0",
        "prompt": text,
        "entry_mode": resolved_entry,
        "oversight_mode": resolved_oversight,
        "progression_mode": resolved_progression,
        "domain_id": matched_dom["id"],
        "domain_name_en": matched_dom["name_en"],
        "domain_name_zh": matched_dom["name_zh"],
        "domain_in_catalog": domain_in_catalog,
        "needs_custom_domain": not domain_in_catalog,
        "detected_unlisted_domain": detected_unlisted_domain,
        "custom_domain_auto_created": custom_domain_auto_created,
        "direction_hint": matched_direction,
        "venue_id": matched_venue["id"] if matched_venue else None,
        "venue_short_name": matched_venue["short_name"] if matched_venue else None,
        "venue_name": matched_venue["name"] if matched_venue else None,
        "venue_type": matched_venue["venue_type"] if matched_venue else "preprint",
        "venue_in_catalog": venue_in_catalog,
        "needs_custom_venue": not venue_in_catalog,
        "detected_unlisted_venue": detected_unlisted_venue,
        "custom_venue_auto_created": custom_venue_auto_created,
        "auto_customization_recommended": (not domain_in_catalog) or (not venue_in_catalog),
        "custom_guides_created": custom_guides_created,
        "template_request": template_req,
        "page_limit": page_limit,
        "available_venues_in_domain": matched_dom.get("venue_ids", []),
        "literature_search_scope": "all_venues_and_preprints",
        "mode_guides": mode_guides,
        "inference_reasons": reasons,
        "human_summary": human_summary,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Infer 4-level entry mode, oversight mode, progression strategy, domain, venue, and template from one sentence."
    )
    parser.add_argument("prompt_pos", nargs="?", default=None, help="Single-sentence user research request (CN or EN)")
    parser.add_argument("-p", "--prompt", dest="prompt_opt", default=None, help="Single-sentence user research request (CN or EN)")
    parser.add_argument("--entry-mode", default=None, choices=VALID_ENTRY_MODES)
    parser.add_argument("--mode", dest="oversight_mode", default=None, choices=VALID_MODES)
    parser.add_argument("--progression", dest="progression_mode", default=None, choices=VALID_PROGRESSION_MODES)
    parser.add_argument("--domain", "--discipline", dest="domain", default=None)
    parser.add_argument("--venue", default=None)
    parser.add_argument("--custom-dir", type=Path, default=None)
    parser.add_argument(
        "--auto-create-custom",
        action="store_true",
        help="Automatically create custom domain/venue templates & style guides when unlisted fields are detected",
    )
    parser.add_argument("--brief", action="store_true", help="Print only the concise one-line summary")
    args = parser.parse_args(argv)

    prompt_text = args.prompt_opt or args.prompt_pos
    if not prompt_text:
        parser.error("Provide a prompt as a positional argument or via --prompt / -p")

    result = infer_research_config(
        prompt_text,
        entry_mode=args.entry_mode,
        oversight_mode=args.oversight_mode,
        progression_mode=args.progression_mode,
        domain_id=args.domain,
        venue_id=args.venue,
        custom_dir=args.custom_dir,
        auto_create_custom=args.auto_create_custom,
    )
    if args.brief:
        print(result["human_summary"])
    else:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

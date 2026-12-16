#!/usr/bin/env python3
"""Zero-friction single-sentence intent & mode router for autoresearch-skill.

Infers:
  1. Entry Mode (`domain-driven` | `direction-driven` | `topic-driven` | `idea-driven`)
     matching the 4-level granularity hierarchy: Domain -> Direction -> Topic -> Idea
  2. Oversight Mode (`guided` | `review-on-demand` | `autonomous`)
  3. Idea Progression Strategy (`focused` | `multi-candidate` | `adaptive` | `portfolio`)
  4. Target Domain (from 24 built-in first-level domains + custom domains)
  5. Target Venue (from 97 built-in + custom conferences/journals)
  6. Exact progressive-disclosure style guide paths to load on demand.

Python 3.10+ standard library only.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from _common import VALID_ENTRY_MODES, VALID_MODES, VALID_PROGRESSION_MODES  # noqa: E402
from catalog_manager import load_catalog  # noqa: E402

SHORT_ASCII_RE = re.compile(r"^[a-z0-9/&-]+$")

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
    r"研究.{2,24}(?:问题|理论|管理|度量|幻觉|持续学习|压缩|调度|定价|验证|攻击|防御|求解|启发式|机制|性质|收敛)",
    r"针对.{2,24}(?:问题|课题|挑战)",
    r"关于.{2,24}(?:的问题|课题)",
    r"(?:视觉幻觉|持续学习|极值超图|量子纠缠度量|kv\s*cache|多边际鞅最优传输|并行启发式)",
    r"\b(?:visual hallucination|continual learning|extremal hypergraph|entanglement measure|kv cache|martingale optimal transport|rough volatility pricing|speculative decoding)\b",
    r"\bon\s+the\s+problem\s+of\b",
    r"\binvestigate\s+[a-z0-9-]+\s+[a-z0-9-]+\b",
)

# Level 2: Sub-field / Research Direction inside a Domain
DIRECTION_EXPLICIT_SIGNALS = (
    r"\bdirection-driven\b",
    r"\bdirection\s*:",
    r"\bsub-?field\b",
    r"方向",
    r"子领域",
    r"子方向",
)

# Level 1: Broad First-Level Domain
DOMAIN_SIGNALS = (
    r"\bdomain-driven\b",
    r"\bin the field of\b",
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

        # Reward prompts that specify BOTH the domain and a matching sub-direction cleanly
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


def infer_research_config(
    prompt: str,
    *,
    entry_mode: str | None = None,
    oversight_mode: str | None = None,
    progression_mode: str | None = None,
    domain_id: str | None = None,
    venue_id: str | None = None,
    custom_dir: Path | None = None,
) -> dict[str, Any]:
    """Infer 4-level entry mode, oversight mode, progression strategy, domain, and venue from one sentence."""
    cat = load_catalog(custom_dir=custom_dir)
    domains = cat["domains"]
    venues = cat["venues"]
    text = prompt.strip()
    text_lower = text.lower()
    reasons: list[str] = []

    # 1. Resolve Venue & Domain (+ optional matched Direction)
    matched_venue: dict[str, Any] | None = None
    matched_venue_alias: str | None = None
    if venue_id:
        if venue_id not in venues:
            raise ValueError(f"Unknown venue {venue_id!r}. Run `ar_cli.py catalog list-venues` to view options.")
        matched_venue = venues[venue_id]
        reasons.append(f"Venue explicitly specified: {matched_venue['short_name']}")
    else:
        matched_venue, v_score, matched_venue_alias = _best_venue_match(text, text_lower, venues)
        if matched_venue:
            reasons.append(f"Matched target venue '{matched_venue['short_name']}' (score={v_score})")

    disc_text = text
    if matched_venue_alias:
        disc_text = re.sub(re.escape(matched_venue_alias), " ", disc_text, flags=re.IGNORECASE)

    venue_parent_dom = matched_venue["domain_id"] if matched_venue else None
    matched_dom: dict[str, Any] | None = None
    matched_direction: str | None = None
    if domain_id:
        if domain_id not in domains:
            raise ValueError(f"Unknown domain {domain_id!r}. Run `ar_cli.py catalog list-domains`.")
        matched_dom = domains[domain_id]
        _, _, matched_direction = _best_domain_and_direction_match(
            disc_text, disc_text.lower(), {domain_id: matched_dom}, venue_domain_id=venue_parent_dom
        )
        reasons.append(f"Domain explicitly specified: {matched_dom['id']}")
    else:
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
            matched_dom = domains["artificial-intelligence"]
            reasons.append("No explicit domain keyword detected; defaulted to 'artificial-intelligence'")

    if matched_venue is None and matched_dom.get("default_venue") in venues:
        recommended_venue = venues[matched_dom["default_venue"]]
        reasons.append(
            f"No explicit venue named; defaulting to domain flagship '{recommended_venue['short_name']}' "
            f"(other options: {', '.join(matched_dom.get('venue_ids', []))})"
        )
        matched_venue = recommended_venue

    # 2. Resolve 4-Level Entry Mode (idea-driven > topic-driven > direction-driven > domain-driven)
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
        dir_detail = f" (direction: '{matched_direction}')" if matched_direction else ""
        reasons.append(f"Detected research sub-direction{dir_detail} -> 'direction-driven' (L2)")
    elif _any_match(DOMAIN_SIGNALS, text):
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

    # 3. Resolve Human Oversight Mode (guided | review-on-demand | autonomous)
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

    # 4. Resolve Idea Progression Strategy (focused | multi-candidate | adaptive | portfolio)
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

    page_limit = matched_venue.get("typical_page_limit") if matched_venue else 9
    if page_limit is None:
        page_limit = 20

    mode_guides = [
        "references/usage-modes.md",
        matched_dom["guide_path"],
    ]
    if matched_venue:
        mode_guides.append(matched_venue["guide_path"])

    venue_label = f"{matched_venue['short_name']} ({matched_venue['id']})" if matched_venue else "generic-preprint"
    dir_suffix = f" | direction={matched_direction}" if matched_direction else ""
    human_summary = (
        f"Inferred Mode: entry={resolved_entry} | oversight={resolved_oversight} | "
        f"progression={resolved_progression} | "
        f"domain={matched_dom['name_en']} ({matched_dom['name_zh']}, `{matched_dom['id']}`){dir_suffix} | "
        f"venue={venue_label}"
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
        "direction_hint": matched_direction,
        "venue_id": matched_venue["id"] if matched_venue else None,
        "venue_short_name": matched_venue["short_name"] if matched_venue else None,
        "venue_name": matched_venue["name"] if matched_venue else None,
        "venue_type": matched_venue["venue_type"] if matched_venue else "preprint",
        "page_limit": page_limit,
        "available_venues_in_domain": matched_dom.get("venue_ids", []),
        "mode_guides": mode_guides,
        "inference_reasons": reasons,
        "human_summary": human_summary,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Infer 4-level entry mode, oversight mode, progression strategy, domain, and venue from one sentence."
    )
    parser.add_argument("--prompt", required=True, help="Single-sentence user research request (CN or EN)")
    parser.add_argument("--entry-mode", default=None, choices=VALID_ENTRY_MODES)
    parser.add_argument("--mode", dest="oversight_mode", default=None, choices=VALID_MODES)
    parser.add_argument("--progression", dest="progression_mode", default=None, choices=VALID_PROGRESSION_MODES)
    parser.add_argument("--domain", "--discipline", dest="domain", default=None)
    parser.add_argument("--venue", default=None)
    parser.add_argument("--custom-dir", type=Path, default=None)
    args = parser.parse_args(argv)

    result = infer_research_config(
        args.prompt,
        entry_mode=args.entry_mode,
        oversight_mode=args.oversight_mode,
        progression_mode=args.progression_mode,
        domain_id=args.domain,
        venue_id=args.venue,
        custom_dir=args.custom_dir,
    )
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

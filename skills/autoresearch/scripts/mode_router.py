#!/usr/bin/env python3
"""Zero-friction single-sentence intent & mode router for autoresearch-skill.

Infers:
  1. Entry Mode (`idea-driven` | `topic-driven` | `domain-driven`)
  2. Oversight Mode (`guided` | `review-on-demand` | `autonomous`)
  3. Idea Progression Mode (`focused` | `multi-candidate` | `adaptive` | `portfolio`)
  4. Target Discipline (from 24 built-in + any user-defined custom disciplines)
  5. Target Venue (from 97 built-in + any user-defined custom conferences/journals)
  6. Exact progressive-disclosure Markdown guide paths to read on demand.

Never forces the user to fill out a multi-field configuration form.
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

# Short ASCII aliases that require strict word boundaries and careful disambiguation
SHORT_ASCII_RE = re.compile(r"^[a-z0-9/&-]+$")

IDEA_SIGNALS = (
    r"\bidea-driven\b",
    r"\bmy idea\b",
    r"\bi have an? idea\b",
    r"\bconcrete idea\b",
    r"\bpropose\s+(?:a|an|to|using)\b",
    r"\bconjecture\s*:",
    r"\bhypothesis\s*:",
    r"我有一个\s*idea",
    r"我有(?:一个|个)?想法",
    r"已有\s*idea",
    r"已有想法",
    r"假设是",
    r"核心思路是",
    r"我的思路是",
    r"用.{1,20}(?:改进|加速|替代|证明|解决)",
    r"基于.{1,20}提出",
)

TOPIC_SIGNALS = (
    r"\btopic-driven\b",
    r"\bspecific topic\b",
    r"研究.{2,24}(?:问题|方法|算法|机制|性质|收敛|压缩|调度|定价|验证|攻击|防御|求解)",
    r"针对.{2,24}(?:展开|做|完成|进行)",
    r"关于.{2,24}(?:的研究|方向)",
    r"\bon\s+[a-z0-9-]+\s+[a-z0-9-]+\b",
    r"\babout\s+[a-z0-9-]+\s+[a-z0-9-]+\b",
)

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
    """Return match weight (> 0) if alias appears cleanly in prompt, else 0."""
    a = alias.strip().lower()
    if not a:
        return 0
    # Avoid ultra-ambiguous 2-letter English prepositions/tokens unless uppercase/explicit
    if a in ("or", "ec", "eg", "sp", "ml", "ai", "db", "dm", "pl", "se", "md", "rl", "cv", "jf"):
        # Require uppercase acronym match OR standalone word in technical context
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

    # Non-ASCII (e.g., Chinese) or multi-word English phrases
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


def _best_discipline_match(
    prompt: str,
    prompt_lower: str,
    disciplines: dict[str, dict[str, Any]],
) -> tuple[dict[str, Any] | None, int]:
    best: dict[str, Any] | None = None
    best_score = 0
    for d in disciplines.values():
        candidates = [d["id"], d["name_en"], d["name_zh"]] + list(d.get("aliases", []))
        d_score = 0
        for alias in candidates:
            s = _match_alias(prompt, prompt_lower, alias)
            if s > d_score:
                d_score = s
        if d_score > 0 and d.get("source") == "custom":
            d_score += 5
        if d_score > best_score:
            best_score = d_score
            best = d
    return best, best_score


def infer_research_config(
    prompt: str,
    *,
    entry_mode: str | None = None,
    oversight_mode: str | None = None,
    progression_mode: str | None = None,
    discipline_id: str | None = None,
    venue_id: str | None = None,
    custom_dir: Path | None = None,
) -> dict[str, Any]:
    """Infer all modes, discipline, venue, page limit, and guide paths from one sentence."""
    cat = load_catalog(custom_dir=custom_dir)
    disciplines = cat["disciplines"]
    venues = cat["venues"]
    text = prompt.strip()
    text_lower = text.lower()
    reasons: list[str] = []

    # 1. Resolve Venue & Discipline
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

    matched_disc: dict[str, Any] | None = None
    if discipline_id:
        if discipline_id not in disciplines:
            raise ValueError(f"Unknown discipline {discipline_id!r}. Run `ar_cli.py catalog list-disciplines`.")
        matched_disc = disciplines[discipline_id]
        reasons.append(f"Discipline explicitly specified: {matched_disc['id']}")
    else:
        # Mask out the matched venue string so words inside a venue name (e.g., 'Quantum' in 'PRX Quantum')
        # do not hijack discipline detection away from explicit domain keywords or the venue's own discipline.
        disc_text = text
        if matched_venue_alias:
            disc_text = re.sub(re.escape(matched_venue_alias), " ", disc_text, flags=re.IGNORECASE)
        cand_disc, d_score = _best_discipline_match(disc_text, disc_text.lower(), disciplines)
        if matched_venue and (cand_disc is None or d_score < 32):
            matched_disc = disciplines[matched_venue["discipline_id"]]
            reasons.append(
                f"Anchored discipline '{matched_disc['id']}' from target venue '{matched_venue['short_name']}'"
            )
        elif cand_disc is not None:
            matched_disc = cand_disc
            reasons.append(f"Matched discipline '{matched_disc['id']}' (score={d_score})")
        elif matched_venue is not None:
            matched_disc = disciplines[matched_venue["discipline_id"]]
        else:
            # Sensible default fallback when prompt is completely abstract
            matched_disc = disciplines["artificial-intelligence"]
            reasons.append("No explicit discipline keyword detected; defaulted to 'artificial-intelligence'")

    # If user picked a discipline explicitly (or matched one) without a venue, offer default venue hint
    if matched_venue is None and matched_disc.get("default_venue") in venues:
        # Leave venue as recommended default so user isn't forced to choose
        recommended_venue = venues[matched_disc["default_venue"]]
        reasons.append(
            f"No explicit venue named; defaulting to discipline flagship '{recommended_venue['short_name']}' "
            f"(other options: {', '.join(matched_disc.get('venue_ids', []))})"
        )
        matched_venue = recommended_venue

    # 2. Resolve Entry Mode (idea-driven | topic-driven | domain-driven)
    if entry_mode:
        if entry_mode not in VALID_ENTRY_MODES:
            raise ValueError(f"Invalid entry_mode {entry_mode!r}; choose from {VALID_ENTRY_MODES}")
        resolved_entry = entry_mode
        reasons.append(f"Entry mode explicitly set to '{resolved_entry}'")
    elif _any_match(IDEA_SIGNALS, text):
        resolved_entry = "idea-driven"
        reasons.append("Detected concrete user idea/hypothesis -> 'idea-driven'")
    elif _any_match(TOPIC_SIGNALS, text):
        resolved_entry = "topic-driven"
        reasons.append("Detected concrete research topic/sub-problem -> 'topic-driven'")
    elif _any_match(DOMAIN_SIGNALS, text):
        resolved_entry = "domain-driven"
        reasons.append("Detected broad/fuzzy research domain -> 'domain-driven'")
    else:
        # Heuristic: long descriptive technical prompt (> 12 words or > 38 CJK chars) -> topic-driven; else domain-driven
        word_count = len(text.split())
        if word_count >= 12 or len(text) >= 42:
            resolved_entry = "topic-driven"
            reasons.append("Detailed multi-clause prompt without explicit idea -> 'topic-driven'")
        else:
            resolved_entry = "domain-driven"
            reasons.append("Coarse single-sentence domain prompt -> 'domain-driven'")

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
        reasons.append("Detected step-by-step human approval intent -> 'guided'")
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
        else:
            resolved_progression = "adaptive"
            reasons.append(f"Auto-paired '{resolved_entry}' with 'adaptive' progression")

    page_limit = matched_venue.get("typical_page_limit") if matched_venue else 9
    if page_limit is None:
        page_limit = 20  # Archival journal generous working budget

    mode_guides = [
        "references/usage-modes.md",
        matched_disc["guide_path"],
    ]
    if matched_venue:
        mode_guides.append(matched_venue["guide_path"])

    venue_label = f"{matched_venue['short_name']} ({matched_venue['id']})" if matched_venue else "generic-preprint"
    human_summary = (
        f"Inferred Mode: entry={resolved_entry} | oversight={resolved_oversight} | "
        f"progression={resolved_progression} | "
        f"discipline={matched_disc['name_en']} ({matched_disc['name_zh']}, `{matched_disc['id']}`) | "
        f"venue={venue_label}"
    )

    return {
        "schema_version": "1.0",
        "prompt": text,
        "entry_mode": resolved_entry,
        "oversight_mode": resolved_oversight,
        "progression_mode": resolved_progression,
        "discipline_id": matched_disc["id"],
        "discipline_name_en": matched_disc["name_en"],
        "discipline_name_zh": matched_disc["name_zh"],
        "legacy_profile": matched_disc.get("legacy_profile", "cs-ai-systems"),
        "venue_id": matched_venue["id"] if matched_venue else None,
        "venue_short_name": matched_venue["short_name"] if matched_venue else None,
        "venue_name": matched_venue["name"] if matched_venue else None,
        "venue_type": matched_venue["venue_type"] if matched_venue else "preprint",
        "page_limit": page_limit,
        "available_venues_in_discipline": matched_disc.get("venue_ids", []),
        "mode_guides": mode_guides,
        "inference_reasons": reasons,
        "human_summary": human_summary,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Infer entry mode, oversight mode, progression strategy, discipline, and venue from a single sentence."
    )
    parser.add_argument("--prompt", required=True, help="Single-sentence user research request (CN or EN)")
    parser.add_argument("--entry-mode", default=None, choices=VALID_ENTRY_MODES)
    parser.add_argument("--mode", dest="oversight_mode", default=None, choices=VALID_MODES)
    parser.add_argument("--progression", dest="progression_mode", default=None, choices=VALID_PROGRESSION_MODES)
    parser.add_argument("--discipline", default=None)
    parser.add_argument("--venue", default=None)
    parser.add_argument("--custom-dir", type=Path, default=None)
    args = parser.parse_args(argv)

    result = infer_research_config(
        args.prompt,
        entry_mode=args.entry_mode,
        oversight_mode=args.oversight_mode,
        progression_mode=args.progression_mode,
        discipline_id=args.discipline,
        venue_id=args.venue,
        custom_dir=args.custom_dir,
    )
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

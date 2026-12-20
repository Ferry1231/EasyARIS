#!/usr/bin/env python3
"""Venue-decoupled literature retrieval, context isolation, deduplication, coverage/bias audit, and incremental novelty tracking.

Core architectural guarantee:
  Separates `Research Context` ("What has been done globally?") from `Venue Context`
  ("Where should we publish?"). General literature planning, scouting, cross-domain
  discovery, paper reading, novelty review, and citation verification NEVER receive
  the target conference/journal in their initial context unless the user explicitly
  opts into a venue-scoped survey (which is stamped `global_novelty_sufficient: false`).

Python 3.10+ standard library only.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from _common import (  # noqa: E402
    append_event,
    atomic_write_json,
    atomic_write_text,
    load_json,
    load_yaml_file,
    read_jsonl,
    resolve_workspace,
    utc_now,
    write_jsonl_atomic,
    ws_path,
)
from handoff_builder import HYPE_PATTERNS, strip_bias_from_text  # noqa: E402

# ---------------------------------------------------------------------------
# Constants, Role Permissions, Budget Modes, Taxonomies
# ---------------------------------------------------------------------------

RESEARCH_SPACE_DIMENSIONS: tuple[tuple[str, str], ...] = (
    ("problem", "Core research problem itself across phrasings"),
    ("object", "Mathematical, physical, algorithmic, or empirical object studied"),
    ("method", "Algorithmic, analytical, or experimental methodology"),
    ("theory", "Underlying mathematical and theoretical foundations"),
    ("mechanism", "Core technical mechanism or structural trick"),
    ("objective", "Optimization objective, estimand, or evaluation metric"),
    ("assumption", "Key regularity, structural, or resource assumptions"),
    ("equivalence", "Mathematically equivalent or isomorphic problems in other communities"),
    ("generalization", "More general theories/frameworks that could subsume the claim"),
    ("application", "Same underlying structure studied under different application domains"),
    ("negative_result", "Counterexamples, lower bounds, impossibility theorems, failed baselines"),
    ("historical", "Classical foundational literature and older terminology"),
)

# Role access matrix: (allow_research_context, allow_venue_context, needs_strong_isolation)
LITERATURE_ROLE_ACCESS: dict[str, dict[str, Any]] = {
    "standalone_retrieval": {
        "title": "Standalone Venue-Blind Literature Retrieval Unit",
        "research_context": True,
        "venue_context": False,
        "isolation_priority": "strongly_recommended",
        "stage": "general_retrieval",
    },
    "search_planner": {
        "title": "Search Planner",
        "research_context": True,
        "venue_context": False,
        "isolation_priority": "recommended",
        "stage": "general_retrieval",
    },
    "literature_scout": {
        "title": "Literature Scout (Recall-First)",
        "research_context": True,
        "venue_context": False,
        "isolation_priority": "recommended",
        "stage": "general_retrieval",
    },
    "cross_domain_scout": {
        "title": "Cross-Domain Scout (Isomorphic & Adjacent Fields)",
        "research_context": True,
        "venue_context": False,
        "isolation_priority": "strongly_recommended",
        "stage": "general_retrieval",
    },
    "paper_reader": {
        "title": "Paper Reader (Objective Fact Extraction)",
        "research_context": False,
        "venue_context": False,
        "isolation_priority": "recommended",
        "stage": "general_retrieval",
    },
    "novelty_reviewer": {
        "title": "Novelty Reviewer (Adversarial Prior-Art Audit)",
        "research_context": True,
        "venue_context": False,
        "isolation_priority": "strongly_recommended",
        "stage": "general_retrieval",
    },
    "citation_verifier": {
        "title": "Citation Verifier (3-Way Claim-to-Source Audit)",
        "research_context": False,
        "venue_context": False,
        "isolation_priority": "strongly_recommended",
        "stage": "verification",
    },
    "research_strategist": {
        "title": "Research Strategist (2-Stage: Value First, Venue Second)",
        "research_context": True,
        "venue_context": False,  # Stage 1 forbids Venue Context; Stage 2 opts in via stage=2
        "isolation_priority": "recommended",
        "stage": "strategy_stage1",
    },
    "venue_analyst": {
        "title": "Venue Analyst (Stage-2 Publication Fit Only)",
        "research_context": True,
        "venue_context": True,
        "isolation_priority": "strongly_recommended",
        "stage": "venue_alignment_stage2",
    },
}

RETRIEVAL_BUDGET_MODES: dict[str, dict[str, Any]] = {
    "scout": {
        "stage": "Initial domain/direction exploration",
        "queries": "8-15",
        "candidates": "20-50",
        "full_text": "3-5",
        "min_queries_hint": 6,
        "min_full_text_hint": 2,
    },
    "screen": {
        "stage": "Candidate idea screening & pruning",
        "queries": "5-12",
        "candidates": "15-40",
        "full_text": "3-8",
        "min_queries_hint": 5,
        "min_full_text_hint": 2,
    },
    "deep": {
        "stage": "Deep specification & baseline lock",
        "queries": "30-60",
        "candidates": "80-200",
        "full_text": "10-25",
        "min_queries_hint": 15,
        "min_full_text_hint": 6,
    },
    "adversarial": {
        "stage": "Independent novelty conflict audit",
        "queries": "10-30",
        "candidates": "30-100",
        "full_text": "5-15",
        "min_queries_hint": 8,
        "min_full_text_hint": 4,
    },
    "targeted": {
        "stage": "Specific theorem, lemma, or baseline hurdle",
        "queries": "3-10",
        "candidates": "10-25",
        "full_text": "2-8",
        "min_queries_hint": 3,
        "min_full_text_hint": 1,
    },
    "refresh": {
        "stage": "Incremental update after assumption/method change",
        "queries": "dynamic (targeted to changed contributions)",
        "candidates": "dynamic",
        "full_text": "dynamic",
        "min_queries_hint": 2,
        "min_full_text_hint": 1,
    },
    "exhaustive": {
        "stage": "High-risk theory / conjecture / archival survey",
        "queries": "dynamic until saturation",
        "candidates": "dynamic until saturation",
        "full_text": "saturation-driven",
        "min_queries_hint": 20,
        "min_full_text_hint": 10,
    },
}

VALID_NOVELTY_STATUSES = {
    "already_solved",
    "direct_implication",
    "substantially_overlapping",
    "incremental_extension",
    "non_trivial_extension",
    "potentially_novel",
    "uncertain",
}

CONFLICT_NOVELTY_STATUSES = {
    "already_solved",
    "direct_implication",
    "substantially_overlapping",
}

VALID_SATURATION_STATUSES = {
    "COMPLETE",
    "SATURATED",
    "PARTIALLY_COMPLETE",
    "BUDGET_EXHAUSTED",
    "TOOL_LIMITED",
    "INSUFFICIENT_EVIDENCE",
}

VALID_CLAIM_SUPPORT_STATUSES = {
    "supported",
    "partial",
    "unsupported",
    "unverified",
}

ISOLATION_TIERS = {
    "L3": "Independent Agent Session with dedicated brief file and controlled workspace scope (High isolation)",
    "L2": "Native Subagent with explicit stripped context handoff (Moderately high isolation)",
    "L1": "Fresh session / context reset restored strictly from structured files (Medium isolation)",
    "L0": "Sequential role simulation in a single context (Low isolation — disclose as simulated, not truly independent)",
}

# Venue clause & persuasion bias scrubbers (EN + ZH)
VENUE_CLAUSE_PATTERNS: tuple[re.Pattern[str], ...] = (
    re.compile(r"[，,；;。]?\s*(?:目标(?:会议|期刊|投稿)?(?:为|是|定为|选为)?|面向|拟投|投稿(?:到|至|向)?)\s*[^，。,.;；\n]{1,72}", re.IGNORECASE),
    re.compile(r"[，,；;。]?\s*(?:使用|用|按|套用|采用)\s*[^，。,.;；\n]{1,64}?(?:模板|模版)", re.IGNORECASE),
    re.compile(r",?\s*\b(?:targeting|for\s+submission\s+to|submitted\s+to|aiming\s+for|targeted\s+at|target\s+venue\s*[:=]?)\s+[^.,;:\n]{1,72}", re.IGNORECASE),
    re.compile(r",?\s*\b(?:using|with|formatted\s+with)\s+(?:the\s+)?[^.,;:\n]{1,64}?\btemplate\b", re.IGNORECASE),
)

EXTRA_PERSUASION_PATTERNS: tuple[re.Pattern[str], ...] = (
    re.compile(r"[^。！？!\n]*(?:非常有创新性|极具创新性|极具突破性|没有任何创新性|毫无创新性|顶会\s*Oral|稳中|必中|录用水平|最佳论文|Best Paper|Strong Accept|Weak Accept|Oral 水平)[^。！？!\n]*[。！？!]?", re.IGNORECASE),
    re.compile(r"[^.!?\n]*(?:this\s+idea\s+(?:is\s+(?:extremely|very|highly)\s+novel|likely\s+has\s+no\s+novelty|has\s+zero\s+novelty)|expected\s+to\s+(?:reach|be)\s+(?:an?\s+)?oral|definitely\s+(?:novel|worth\s+accepting|not\s+novel))[^.!?\n]*[.!?]?", re.IGNORECASE),
)

GENERIC_TARGET_VENUES = {
    "",
    "none",
    "generic-preprint",
    "preprint",
    "arxiv",
}

PREPRINT_HINTS = (
    "arxiv",
    "biorxiv",
    "medrxiv",
    "chemrxiv",
    "ssrn",
    "openreview",
    "eprint",
    "preprint",
    "techrxiv",
    "psyarxiv",
    "socarxiv",
    "osfrxiv",
    "eartharxiv",
    "research square",
    "working paper",
    "hal-",
    "hal:",
    "hal ",
)


# ---------------------------------------------------------------------------
# Helpers: Catalog Lookup, Venue Stripping, Normalization
# ---------------------------------------------------------------------------

def _resolve_custom_dir(ws: Path, state: dict[str, Any]) -> Path | None:
    raw = state.get("custom_registry_dir")
    if isinstance(raw, str) and raw.strip():
        p = Path(raw)
        if not p.is_absolute():
            p = (ws / p).resolve()
        if p.exists():
            return p
    cand = ws / ".autoresearch" / "custom_registry"
    return cand if cand.exists() else None


def _load_venue_metadata(ws: Path, state: dict[str, Any]) -> tuple[dict[str, Any] | None, dict[str, Any] | None]:
    """Load active domain & venue catalog metadata if available."""
    try:
        from catalog_manager import load_catalog

        cat = load_catalog(custom_dir=_resolve_custom_dir(ws, state))
    except Exception:
        return None, None
    dom_id = state.get("domain_id")
    ven_id = state.get("venue_id") or state.get("target_venue")
    dom_meta = cat["domains"].get(dom_id) if isinstance(dom_id, str) else None
    ven_meta = cat["venues"].get(ven_id) if isinstance(ven_id, str) else None
    return dom_meta, ven_meta


def _collect_venue_tokens(venue_id: str | None, ven_meta: dict[str, Any] | None) -> list[str]:
    tokens: list[str] = []
    if venue_id and venue_id.strip().lower() not in GENERIC_TARGET_VENUES:
        tokens.append(venue_id.strip())
        tokens.append(venue_id.strip().replace("-", " "))
    if ven_meta:
        for field in ("short_name", "name"):
            val = ven_meta.get(field)
            if isinstance(val, str) and val.strip():
                tokens.append(val.strip())
        for alias in ven_meta.get("aliases") or []:
            if isinstance(alias, str) and alias.strip():
                tokens.append(alias.strip())
    # Keep longest first for clean multi-word scrubbing; drop 1-char noise
    uniq = sorted({t for t in tokens if len(t) >= 2}, key=len, reverse=True)
    return uniq


def _compile_token_patterns(tokens: list[str]) -> list[tuple[str, re.Pattern[str]]]:
    compiled: list[tuple[str, re.Pattern[str]]] = []
    for tok in tokens:
        low = tok.lower()
        if re.fullmatch(r"[a-z0-9/&-]+", low):
            pat = re.compile(rf"(?<![A-Za-z0-9]){re.escape(tok)}(?![A-Za-z0-9])", re.IGNORECASE)
        else:
            pat = re.compile(re.escape(tok), re.IGNORECASE)
        compiled.append((tok, pat))
    return compiled


def strip_venue_and_bias_from_text(
    text: str,
    venue_tokens: list[str] | None = None,
) -> tuple[str, dict[str, Any]]:
    """Deterministically strip target-venue clauses, venue names, and positive/negative bias."""
    if not text:
        return "", {"venue_clauses_removed": 0, "venue_tokens_removed": [], "bias_phrases_removed": 0}

    cleaned = text.strip()
    venue_clauses_removed = 0
    venue_tokens_removed: list[str] = []
    bias_removed = 0

    # 1. Remove positive/negative persuasion & tier-hype phrases (EN + ZH)
    for pat in EXTRA_PERSUASION_PATTERNS:
        cleaned, n = pat.subn(" ", cleaned)
        bias_removed += n
    cleaned, hype_hits = strip_bias_from_text(cleaned)
    bias_removed += hype_hits

    # 2. Remove explicit venue/template submission clauses
    for pat in VENUE_CLAUSE_PATTERNS:
        cleaned, n = pat.subn("", cleaned)
        venue_clauses_removed += n

    # 3. Remove any residual target venue tokens
    for tok, pat in _compile_token_patterns(venue_tokens or []):
        new_cleaned, n = pat.subn("", cleaned)
        if n > 0:
            venue_tokens_removed.append(tok)
            cleaned = new_cleaned

    # Normalize punctuation & whitespace left behind by clause stripping
    cleaned = re.sub(r"\s{2,}", " ", cleaned)
    cleaned = re.sub(r"[，,；;]+\s*(?=[。.!?]|$)", "", cleaned)
    cleaned = re.sub(r"\s+([，。,.;；:!?])", r"\1", cleaned)
    cleaned = cleaned.strip(" ，,；;:-。.!?")

    return cleaned, {
        "venue_clauses_removed": venue_clauses_removed,
        "venue_tokens_removed": venue_tokens_removed,
        "bias_phrases_removed": bias_removed,
    }


def scan_venue_and_bias_leakage(text: str, venue_tokens: list[str]) -> dict[str, Any]:
    """Deterministically audit whether a venue-blind brief leaked target venue tokens or hype."""
    leaked_venue: list[str] = []
    for tok, pat in _compile_token_patterns(venue_tokens):
        if pat.search(text):
            leaked_venue.append(tok)

    leaked_bias: list[str] = []
    for pat in (*HYPE_PATTERNS, *EXTRA_PERSUASION_PATTERNS):
        m = pat.search(text)
        if m:
            leaked_bias.append(m.group(0).strip()[:80])

    leaked_guide_paths = re.findall(r"references/venues/[^\s`\"')]+", text)

    return {
        "zero_venue_leakage": len(leaked_venue) == 0 and len(leaked_guide_paths) == 0,
        "zero_bias_leakage": len(leaked_bias) == 0,
        "leaked_venue_tokens": sorted(set(leaked_venue)),
        "leaked_venue_guide_paths": sorted(set(leaked_guide_paths)),
        "leaked_bias_phrases": leaked_bias,
    }


# ---------------------------------------------------------------------------
# 1. Context Separation: Research Context vs Venue Context
# ---------------------------------------------------------------------------

def ensure_literature_dirs(ws: Path) -> None:
    lit_root = ws_path(ws, "literature")
    for sub in (
        "context",
        "search",
        "search/briefs",
        "library",
        "library/reading_notes",
        "assessment",
        "verification",
    ):
        (lit_root / sub).mkdir(parents=True, exist_ok=True)


def build_split_contexts(
    workspace: str | Path,
    *,
    topic: str | None = None,
    idea: str | None = None,
    research_questions: list[str] | None = None,
    mathematical_definitions: list[str] | None = None,
    assumptions: list[str] | None = None,
    proposed_methods: list[str] | None = None,
    expected_contributions: list[str] | None = None,
    preserve_existing_fields: bool = True,
) -> dict[str, Any]:
    """Create/refresh separated `research_context.json` (venue-free) and `venue_context.json` (quarantined)."""
    ws = Path(workspace).resolve()
    ensure_literature_dirs(ws)

    state_p = ws_path(ws, "state")
    state = load_json(state_p) if state_p.is_file() else {}
    cfg = load_yaml_file(ws / "research.yaml") if (ws / "research.yaml").is_file() else {}
    env_caps = (
        load_json(ws_path(ws, "environment"))
        if ws_path(ws, "environment").is_file()
        else {}
    )

    dom_meta, ven_meta = _load_venue_metadata(ws, state)
    venue_id = state.get("venue_id") or cfg.get("venue_id")
    target_venue = state.get("target_venue") or cfg.get("target_venue")
    if isinstance(target_venue, str) and target_venue.strip().lower() in GENERIC_TARGET_VENUES:
        effective_venue_id = None
    else:
        effective_venue_id = venue_id or target_venue
    venue_tokens = _collect_venue_tokens(effective_venue_id, ven_meta)

    rc_path = ws_path(ws, "literature") / "context/research_context.json"
    prev_rc = load_json(rc_path) if (preserve_existing_fields and rc_path.is_file()) else {}

    raw_request = str(cfg.get("research_request") or state.get("research_request") or "")
    clean_request, strip_audit = strip_venue_and_bias_from_text(raw_request, venue_tokens)

    # Extract venue-free resource summary
    resource_constraints: dict[str, Any] = {}
    if env_caps:
        hw = env_caps.get("hardware") or {}
        resource_constraints = {
            "cpu_count": hw.get("cpu_count"),
            "gpu_available": bool(hw.get("gpu_available")),
            "ram_gb": hw.get("ram_gb"),
        }

    # Preserve existing structured fields if not explicitly overridden
    def _clean_list(vals: list[str] | None, fallback_key: str) -> list[str]:
        src = vals if vals is not None else list(prev_rc.get(fallback_key) or [])
        out: list[str] = []
        for item in src:
            c_item, _ = strip_venue_and_bias_from_text(str(item), venue_tokens)
            if c_item:
                out.append(c_item)
        return out

    raw_topic = topic if topic is not None else prev_rc.get("topic")
    raw_idea = idea if idea is not None else prev_rc.get("idea")
    clean_topic = strip_venue_and_bias_from_text(str(raw_topic), venue_tokens)[0] if raw_topic else None
    clean_idea = strip_venue_and_bias_from_text(str(raw_idea), venue_tokens)[0] if raw_idea else None

    # Derive clean fallback topic/idea from stripped request if unset
    entry_mode = state.get("entry_mode") or cfg.get("entry_mode") or "domain-driven"
    if not clean_topic and entry_mode in ("topic-driven", "idea-driven") and clean_request:
        clean_topic = clean_request
    if not clean_idea and entry_mode == "idea-driven" and clean_request:
        clean_idea = clean_request

    domain_guide_path = dom_meta.get("guide_path") if dom_meta else None
    if not domain_guide_path:
        for g in state.get("mode_guides") or []:
            if "references/domains/" in str(g):
                domain_guide_path = str(g)
                break

    venue_guide_path = ven_meta.get("guide_path") if ven_meta else None
    if not venue_guide_path:
        for g in state.get("mode_guides") or []:
            if "references/venues/" in str(g):
                venue_guide_path = str(g)
                break

    spec_version = str(prev_rc.get("spec_version") or "v1")
    now = utc_now()

    research_context: dict[str, Any] = {
        "schema_version": "1.0",
        "context_kind": "research_context_venue_free",
        "spec_version": spec_version,
        "entry_mode": entry_mode,
        "domain_id": state.get("domain_id") or cfg.get("domain_id") or "artificial-intelligence",
        "domain_name_en": dom_meta["name_en"] if dom_meta else (state.get("domain_id") or "General Research"),
        "domain_guide_path": domain_guide_path,
        "direction": state.get("direction_hint") or cfg.get("direction_hint") or prev_rc.get("direction"),
        "topic": clean_topic,
        "idea": clean_idea,
        "research_problem_statement": clean_request or clean_idea or clean_topic or "",
        "research_questions": _clean_list(research_questions, "research_questions"),
        "mathematical_definitions": _clean_list(mathematical_definitions, "mathematical_definitions"),
        "assumptions": _clean_list(assumptions, "assumptions"),
        "proposed_methods": _clean_list(proposed_methods, "proposed_methods"),
        "expected_contributions": _clean_list(expected_contributions, "expected_contributions"),
        "resource_constraints": resource_constraints,
        "venue_stripping_audit": strip_audit,
        "updated_at": now,
    }

    vc_path = ws_path(ws, "literature") / "context/venue_context.json"
    prev_vc = load_json(vc_path) if vc_path.is_file() else {}
    venue_context: dict[str, Any] = {
        "schema_version": "1.0",
        "context_kind": "venue_context_quarantined",
        "access_policy": "FORBIDDEN in Search Planner, Literature Scout, Cross-Domain Scout, Paper Reader, Novelty Reviewer, Citation Verifier, and Stage-1 Research Strategist. Load ONLY in Stage-2 Venue Analyst, Paper Writer, and Venue Reviewer.",
        "venue_id": effective_venue_id,
        "target_venue": ven_meta["short_name"] if ven_meta else effective_venue_id,
        "venue_name": ven_meta["name"] if ven_meta else effective_venue_id,
        "venue_type": ven_meta.get("venue_type") if ven_meta else ("preprint" if not effective_venue_id else "conference"),
        "page_limit": state.get("page_limit") or cfg.get("page_limit"),
        "venue_guide_path": venue_guide_path,
        "venue_tokens_for_audit": venue_tokens,
        "review_criteria": list(ven_meta.get("common_rejections") or []) if ven_meta else [],
        "writing_guidelines": [ven_meta["writing_style"]] if (ven_meta and ven_meta.get("writing_style")) else [],
        "historical_papers": list(prev_vc.get("historical_papers") or []),
        "restricted_venue_only_requested": bool(prev_vc.get("restricted_venue_only_requested", False)),
        "updated_at": now,
    }

    atomic_write_json(rc_path, research_context)
    atomic_write_json(vc_path, venue_context)

    return {
        "ok": True,
        "research_context_path": rc_path.relative_to(ws).as_posix(),
        "venue_context_path": vc_path.relative_to(ws).as_posix(),
        "research_context": research_context,
        "venue_context": venue_context,
    }


def _load_or_build_contexts(ws: Path) -> tuple[dict[str, Any], dict[str, Any]]:
    rc_path = ws_path(ws, "literature") / "context/research_context.json"
    vc_path = ws_path(ws, "literature") / "context/venue_context.json"
    if not rc_path.is_file() or not vc_path.is_file():
        res = build_split_contexts(ws)
        return res["research_context"], res["venue_context"]
    return load_json(rc_path), load_json(vc_path)


# ---------------------------------------------------------------------------
# 2. Isolation Tier Detection & Standalone Venue-Blind Retrieval Brief Builder
# ---------------------------------------------------------------------------

def detect_isolation_tier(workspace: Path, explicit_tier: str | None = None) -> dict[str, Any]:
    """Determine highest available context-isolation tier (L3/L2/L1/L0) honestly."""
    if explicit_tier and explicit_tier.upper() in ISOLATION_TIERS:
        tier = explicit_tier.upper()
        return {
            "tier": tier,
            "description": ISOLATION_TIERS[tier],
            "truly_independent": tier in ("L3", "L2"),
            "same_model_caveat": "Even under L2/L3 isolation, multiple sessions of the same base model share training priors and blind spots; treat consensus as a filter, never as proof.",
        }

    # Check if software/environment recorded subagent capability in environment_capabilities.json or state.json
    tier = "L1"
    env_path = ws_path(workspace, "environment")
    if env_path.is_file():
        try:
            env = load_json(env_path)
            caps = env.get("agent_isolation") or {}
            if caps.get("independent_session"):
                tier = "L3"
            elif caps.get("native_subagent"):
                tier = "L2"
            elif caps.get("context_reset"):
                tier = "L1"
            elif caps.get("same_context_only"):
                tier = "L0"
        except Exception:
            pass

    return {
        "tier": tier,
        "description": ISOLATION_TIERS[tier],
        "truly_independent": tier in ("L3", "L2"),
        "same_model_caveat": "Even under L2/L3 isolation, multiple sessions of the same base model share training priors and blind spots; treat consensus as a filter, never as proof.",
    }


def _role_mandate_lines(role: str, stage: int) -> list[str]:
    if role == "standalone_retrieval":
        return [
            "You are operating as a **completely independent, venue-blind scientific literature retrieval unit**.",
            "Treat this brief as if a researcher handed you ONLY the research problem/topic/idea below with ZERO information about where they hope to publish.",
            "",
            "### Mandatory Retrieval Protocol",
            "1. **Answer Question 1 first (*What has been done worldwide?*):** Ignore any presumed publication venue. Search across **all relevant conferences, peer-reviewed journals, workshops, doctoral theses, monographs/textbooks, code repositories, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, `TechRxiv`).",
            "2. **Dynamic 12-Dimension Research Space Expansion:** Do NOT merely permute the user's words. Decompose the problem across applicable dimensions: `Problem`, `Object`, `Method`, `Theory`, `Mechanism`, `Objective`, `Assumption`, `Equivalence`, `Generalization`, `Application`, `Negative-result`, and `Historical`.",
            "3. **Cross-Domain Community Discovery:** Starter domains are a compass, NEVER a whitelist. Identify adjacent mathematical, statistical, optimization, systems, physics, control, economic, or domain-science communities that study the same structure under different terminology.",
            "4. **Recall-First & Novelty-Killer Priority:** Never filter out a paper by venue prestige, citation count, or age. Papers that **already solve, subsume, generalize, or refute** this idea have the **HIGHEST** retrieval priority.",
            "5. **Recursive Citation Chasing:** For every closest paper, perform both **backward** (references cited) and **forward** (citing papers) citation chasing and log newly discovered communities/terms into `literature/search/research_space.json`.",
            "6. **Objective Logging & Saturation Discipline:** Log every executed search query (`easyaris lit log-query`) and every verified paper (`easyaris lit add-paper`, distinguishing `verified_full_text`, `verified_metadata_only`, `abstract_only`). Never declare completion casually — run `easyaris lit audit` to verify coverage and saturation.",
        ]
    if role == "search_planner":
        return [
            "You are an independent **Search Planner**.",
            "Decompose the research problem below into a complete, cross-disciplinary search space (`literature/search/research_space.json`) without assuming it belongs to any single academic community.",
            "Explicitly map: (1) alternative names across fields, (2) more general frameworks that could subsume the problem, (3) special cases, (4) classical historical roots, (5) adjacent disciplines & terminology, (6) candidate novelty-killing directions, and (7) independent search tasks (`literature/search/search_tasks.jsonl`).",
            "Do NOT prejudge novelty and do NOT introduce any venue filter.",
        ]
    if role == "literature_scout":
        return [
            "You are a recall-first **Literature Scout**.",
            "Find every work substantively related to the problem below across all conferences, journals, workshops, monographs, technical reports, open-source implementations, and preprints.",
            "Prioritize identical problems, stronger general theorems, classical origins, and latest preprints. Run forward & backward citation chasing on core hits. Papers that weaken or refute the current idea carry the HIGHEST priority.",
            "Record candidates and sources objectively; leave final novelty verdicts to the independent Novelty Reviewer.",
        ]
    if role == "cross_domain_scout":
        return [
            "You are a **Cross-Domain Scout** specializing in isomorphic problems across disciplines.",
            "Temporarily set aside the starter discipline label. Abstract the research problem into its bare mathematical objects, input-output relations, constraints, optimization objective, algorithmic operations, information model, and resource limits.",
            "Actively search adjacent communities (e.g., probability, statistics, optimization, control theory, operations research, econometrics, signal processing, numerical analysis, physics, theoretical CS) for equivalent problems under different terminology, classical special/general cases, and transferable techniques.",
            "For every candidate equivalence, specify the exact conceptual, mathematical, or algorithmic mapping — never claim equivalence from surface similarity alone.",
        ]
    if role == "paper_reader":
        return [
            "You are an independent **Paper Reader** focused strictly on objective technical fact extraction.",
            "Read the original full text (never rely on another agent's summary) and extract: exact problem statement, definitions/assumptions, technical steps, theorems/lemmas with parameter dependencies, experimental setup/baselines/results, author-stated limitations, uncovered regimes, and references to chase.",
            "Attach exact evidence locators (`Section`, `Page`, `Equation`, `Theorem`, `Table`, `Appendix`) and strictly separate: (a) explicit paper facts, (b) direct logical implications, and (c) your own inferences. Record exact reading scope if full text is unavailable.",
        ]
    if role == "novelty_reviewer":
        return [
            "You are an adversarial, independent **Novelty Reviewer**.",
            "Before trusting upstream candidate lists, ask independently: *If this core contribution was already solved, which community, mathematical formulation, or older terminology would hold it?* Generate your own fresh search queries and execute them.",
            "Hunt actively for: identical problems, renamed classic algorithms, subsuming general theorems, direct corollaries, trivial combinations, counterexamples/impossibility theorems, existing open-source implementations, and concurrent preprints.",
            "Assign each contribution one of the 7 verdicts (`already_solved`, `direct_implication`, `substantially_overlapping`, `incremental_extension`, `non_trivial_extension`, `potentially_novel`, `uncertain`) backed by concrete citations, theorem/assumption mappings, or algorithmic correspondences. Never invent conflicts to appear harsh, and never hide overlaps to encourage the author.",
        ]
    if role == "citation_verifier":
        return [
            "You are an independent **Citation Verifier**.",
            "Verify every citation along **three separate axes**: (1) paper genuinely exists (`metadata_verified`), (2) full text was accessed and actually contains the referenced theorem/result (`full_text_accessed`), and (3) the paper's actual conditions/hypotheses support the exact wording of the manuscript claim (`claim_support`: `supported` | `partial` | `unsupported` | `unverified`).",
            "Flag any scope inflation (e.g., citing a first-order stationary-point theorem as global non-convex convergence) with exact `missing_conditions` and `required_revision`.",
        ]
    if role == "research_strategist":
        if stage == 2:
            return [
                "You are the **Research Strategist (Stage 2 — Venue Alignment)**.",
                "Stage-1 global scientific value and venue-blind novelty review have already completed. Using BOTH the Research Context and the quarantined Venue Context below, evaluate which genuinely novel opportunities fit the target venue's contribution style, baseline expectations, and resource limits.",
                "NEVER override or hide a Stage-1 novelty conflict just because a topic sounds appealing for the target venue.",
            ]
        return [
            "You are the **Research Strategist (Stage 1 — Venue-Free Scientific Value)**.",
            "Without considering any target conference or journal, synthesize the evidence library and novelty review to answer: *What genuinely remains unsolved? Where is the sharpest real technical barrier? What contribution has standalone scientific value?*",
        ]
    # venue_analyst
    return [
        "You are the **Venue Analyst (Stage 2 Only — Publication Fit & Positioning)**.",
        "Global venue-blind literature retrieval and novelty review are already complete. Analyze the quarantined Venue Context below for audience framing, typical contribution style, benchmark/baseline norms, presentation conventions, and page limits.",
        "You may supplement missed venue-relevant works, but NEVER exclude or downrank valid cross-domain, archival-journal, or preprint literature discovered earlier.",
    ]


def build_retrieval_brief(
    workspace: str | Path,
    *,
    role: str = "standalone_retrieval",
    budget_mode: str = "scout",
    stage: int = 1,
    isolation_tier: str | None = None,
    venue_scoped_only: bool = False,
    out_stem: str | None = None,
) -> dict[str, Any]:
    """Generate a standalone, context-isolated retrieval/role prompt (.md + .json) with leakage audit."""
    if role not in LITERATURE_ROLE_ACCESS:
        raise ValueError(f"Unsupported literature role {role!r}; choose from {sorted(LITERATURE_ROLE_ACCESS)}")
    if budget_mode not in RETRIEVAL_BUDGET_MODES:
        raise ValueError(f"Unsupported budget mode {budget_mode!r}; choose from {sorted(RETRIEVAL_BUDGET_MODES)}")

    ws = Path(workspace).resolve()
    ensure_literature_dirs(ws)
    rc, vc = _load_or_build_contexts(ws)
    role_spec = LITERATURE_ROLE_ACCESS[role]
    budget = RETRIEVAL_BUDGET_MODES[budget_mode]
    iso = detect_isolation_tier(ws, explicit_tier=isolation_tier)

    allow_venue = bool(role_spec["venue_context"]) or (role == "research_strategist" and stage >= 2) or venue_scoped_only
    allow_rc = bool(role_spec["research_context"]) or (role == "research_strategist")
    venue_tokens = list(vc.get("venue_tokens_for_audit") or [])

    # Collect existing research_space & verified literature summaries (stripped for blind roles)
    space_path = ws_path(ws, "literature") / "search/research_space.json"
    space = load_json(space_path) if space_path.is_file() else None
    ledger_entries = read_jsonl(ws_path(ws, "literature") / "ledger.jsonl") if (ws_path(ws, "literature") / "ledger.jsonl").is_file() else []
    pending_tasks = [
        t for t in read_jsonl(ws_path(ws, "literature") / "search/search_tasks.jsonl")
        if t.get("status") in ("pending", "stale")
    ] if (ws_path(ws, "literature") / "search/search_tasks.jsonl").is_file() else []

    md_lines = [
        f"# Literature Sub-Unit Brief: {role_spec['title']}",
        "",
        f"- **Role:** `{role}` | **Budget Mode:** `{budget_mode}` ({budget['stage']})",
        f"- **Research Spec Version:** `{rc.get('spec_version', 'v1')}` | **Isolation Tier:** `{iso['tier']}` (`truly_independent={iso['truly_independent']}`)",
        f"- **Venue Context Included:** `{allow_venue}`"
        + (" *(EXPLICIT USER VENUE-SCOPED MODE — `global_novelty_sufficient: false`)*" if venue_scoped_only else (" *(STRICTLY QUARANTINED — VENUE-BLIND)*" if not allow_venue else " *(Stage-2 Venue Alignment Only)*")),
        f"- **Suggested Budget Envelope:** queries `{budget['queries']}` | candidates `{budget['candidates']}` | full-text reads `{budget['full_text']}` *(guidance only, not mechanical quota)*",
        "",
        "## Isolation & Epistemic Notice",
        f"- {iso['description']}",
        f"- {iso['same_model_caveat']}",
        "",
        "## Role Mandate",
        *_role_mandate_lines(role, stage),
        "",
    ]

    if allow_rc:
        md_lines.extend(
            [
                "## Research Context (Venue-Free & Bias-Stripped)",
                f"- **Starter Discipline (Compass Only, Not a Whitelist):** `{rc.get('domain_name_en')}` (`{rc.get('domain_id')}`)",
            ]
        )
        if rc.get("direction"):
            md_lines.append(f"- **Research Direction:** {rc['direction']}")
        if rc.get("topic"):
            md_lines.append(f"- **Topic:** {rc['topic']}")
        if rc.get("idea"):
            md_lines.append(f"- **Candidate Idea:** {rc['idea']}")
        if rc.get("research_problem_statement"):
            md_lines.append(f"- **Problem Statement (Venue-Stripped):** {rc['research_problem_statement']}")
        if rc.get("research_questions"):
            md_lines.append("- **Research Questions:**")
            for rq in rc["research_questions"]:
                md_lines.append(f"  - {rq}")
        if rc.get("mathematical_definitions"):
            md_lines.append("- **Mathematical Definitions / Objects:**")
            for md_def in rc["mathematical_definitions"]:
                md_lines.append(f"  - {md_def}")
        if rc.get("assumptions"):
            md_lines.append("- **Key Assumptions:**")
            for asm in rc["assumptions"]:
                md_lines.append(f"  - {asm}")
        if rc.get("proposed_methods"):
            md_lines.append("- **Proposed Methods / Mechanisms:**")
            for meth in rc["proposed_methods"]:
                md_lines.append(f"  - {meth}")
        if rc.get("expected_contributions"):
            md_lines.append("- **Expected Contributions to Stress-Test:**")
            for ec in rc["expected_contributions"]:
                md_lines.append(f"  - {ec}")
        if rc.get("resource_constraints"):
            md_lines.append(f"- **Local Compute Constraints:** `{json.dumps(rc['resource_constraints'], sort_keys=True)}`")
        md_lines.append("")

    if role in ("standalone_retrieval", "search_planner", "cross_domain_scout"):
        md_lines.extend(
            [
                "## 12-Dimension Research Space Checklist",
                "Evaluate each dimension independently (never recycle one keyword list with word swaps):",
            ]
        )
        for dim_key, dim_desc in RESEARCH_SPACE_DIMENSIONS:
            md_lines.append(f"- **`{dim_key}`**: {dim_desc}")
        md_lines.append("")

    if space and role in ("standalone_retrieval", "literature_scout", "cross_domain_scout", "novelty_reviewer"):
        comms = space.get("research_communities") or []
        if comms:
            md_lines.extend(["## Dynamically Discovered Research Communities"])
            for c in comms[:15]:
                kws = ", ".join(c.get("keywords") or [])
                md_lines.append(
                    f"- **{c.get('name')}** (`{c.get('relevance', 'related')}`, status=`{c.get('search_status', 'pending')}`): {c.get('reason', '')}"
                    + (f" | keywords: `{kws}`" if kws else "")
                )
            md_lines.append("")

    if pending_tasks and role in ("standalone_retrieval", "literature_scout", "cross_domain_scout", "novelty_reviewer"):
        md_lines.extend(["## Pending / Stale Incremental Search Tasks"])
        for t in pending_tasks[:15]:
            md_lines.append(
                f"- `{t.get('task_id')}` (`{t.get('status')}`, trigger=`{t.get('trigger', 'manual')}`): {t.get('query_intent')}"
            )
        md_lines.append("")

    if role in ("novelty_reviewer", "citation_verifier", "research_strategist", "venue_analyst") and ledger_entries:
        md_lines.extend(["## Current Verified Literature Snapshot (Objective Metadata Only)"])
        for p in ledger_entries[:30]:
            v_str = f" [{p.get('venue')}]" if p.get("venue") else ""
            # Scrub target venue name only if blind role shouldn't be steered? NO: discovered papers naturally
            # may come from any venue (including the target venue), so keep factual paper venue metadata!
            # Wait: for leakage audit, check ONLY context/instruction text above, not factual already-discovered paper titles.
            md_lines.append(
                f"- `{p.get('cite_key')}` ({p.get('year')}){v_str}: {p.get('title')} [`{p.get('verification_status')}`]"
            )
        md_lines.append("")

    if allow_venue:
        md_lines.extend(
            [
                "## Venue Context (Stage-2 Publication Fit Only — Never Restrict Global Prior-Art)",
                f"- **Target Venue:** `{vc.get('target_venue') or 'generic-preprint'}` ({vc.get('venue_name') or 'Generic Research Preprint'})",
                f"- **Venue Type:** `{vc.get('venue_type')}` | **Page Limit:** `{vc.get('page_limit') or 'flexible'}`",
            ]
        )
        if vc.get("venue_guide_path"):
            md_lines.append(f"- **Venue Style Guide:** `{vc['venue_guide_path']}`")
        if vc.get("writing_guidelines"):
            md_lines.append(f"- **Writing Style:** {'; '.join(vc['writing_guidelines'])}")
        if vc.get("review_criteria"):
            md_lines.append("- **Common Venue Rejection Criteria:**")
            for cr in vc["review_criteria"]:
                md_lines.append(f"  - {cr}")
        md_lines.append("")

    md_lines.extend(
        [
            "## Required Structured Output & CLI Logging",
            "- Log executed queries: `easyaris lit log-query \"<query>\" --source <arxiv|scholar|crossref|dblp|web> --community \"<community>\" --dimension <dimension>`",
            "- Upsert verified papers (auto-deduplicated by DOI/arXiv/title): `easyaris lit add-paper --cite-key <key> --title \"...\" --authors \"...\" --year <YYYY> --venue \"<venue or arXiv preprint>\" --status verified_full_text`",
            "- Run coverage & venue-bias audit before closing retrieval: `easyaris lit audit`",
            "",
        ]
    )

    md_text = "\n".join(md_lines)

    # Leakage audit checks ONLY instructions + Research Context (excluding factual already-discovered papers in ledger)
    audit_surface = md_text.split("## Current Verified Literature Snapshot", 1)[0]
    leakage_audit = scan_venue_and_bias_leakage(audit_surface, venue_tokens) if not allow_venue else {
        "zero_venue_leakage": None,
        "zero_bias_leakage": scan_venue_and_bias_leakage(audit_surface, [])["zero_bias_leakage"],
        "leaked_venue_tokens": [],
        "leaked_venue_guide_paths": [],
        "leaked_bias_phrases": [],
    }
    if not allow_venue and (not leakage_audit["zero_venue_leakage"] or not leakage_audit["zero_bias_leakage"]):
        raise RuntimeError(
            f"Context isolation violation in venue-blind brief for role={role!r}: {json.dumps(leakage_audit)}"
        )

    brief_id = out_stem or f"{role}_{budget_mode}_{rc.get('spec_version', 'v1')}"
    if out_stem:
        md_path = ws_path(ws, "literature") / "search/briefs" / f"{out_stem}.md"
        json_path = ws_path(ws, "literature") / "search/briefs" / f"{out_stem}.json"
    elif role == "standalone_retrieval":
        md_path = ws_path(ws, "literature") / "search/retrieval_brief.md"
        json_path = ws_path(ws, "literature") / "search/retrieval_brief.json"
    else:
        md_path = ws_path(ws, "literature") / "search/briefs" / f"{role}_brief.md"
        json_path = ws_path(ws, "literature") / "search/briefs" / f"{role}_brief.json"

    payload: dict[str, Any] = {
        "schema_version": "1.0",
        "brief_id": brief_id,
        "role": role,
        "stage": stage,
        "budget_mode": budget_mode,
        "budget_envelope": budget,
        "isolation": iso,
        "spec_version": rc.get("spec_version", "v1"),
        "venue_context_included": allow_venue,
        "venue_scoped_only": venue_scoped_only,
        "global_novelty_sufficient": not venue_scoped_only,
        "research_context": rc if allow_rc else None,
        "venue_context": vc if allow_venue else None,
        "leakage_audit": leakage_audit,
        "md_path": md_path.relative_to(ws).as_posix(),
        "generated_at": utc_now(),
    }

    atomic_write_text(md_path, md_text)
    atomic_write_json(json_path, payload)
    append_event(
        ws,
        "literature_brief_built",
        {
            "brief_id": brief_id,
            "role": role,
            "budget_mode": budget_mode,
            "isolation_tier": iso["tier"],
            "venue_context_included": allow_venue,
            "md_path": md_path.relative_to(ws).as_posix(),
        },
    )

    return {
        "ok": True,
        "brief_id": brief_id,
        "role": role,
        "budget_mode": budget_mode,
        "isolation_tier": iso["tier"],
        "venue_context_included": allow_venue,
        "global_novelty_sufficient": not venue_scoped_only,
        "research_context": rc if allow_rc else None,
        "leakage_audit": leakage_audit,
        "md_path": md_path.relative_to(ws).as_posix(),
        "json_path": json_path.relative_to(ws).as_posix(),
        "brief_markdown": md_text,
    }


# ---------------------------------------------------------------------------
# 3. Dynamic 12-Dimension Research Space Mapping
# ---------------------------------------------------------------------------

def init_or_update_research_space(
    workspace: str | Path,
    *,
    communities: list[dict[str, Any]] | None = None,
    dimensions: dict[str, list[str]] | None = None,
) -> dict[str, Any]:
    """Maintain `literature/search/research_space.json` with 12 dimensions and dynamic communities."""
    ws = Path(workspace).resolve()
    ensure_literature_dirs(ws)
    rc, _ = _load_or_build_contexts(ws)
    space_path = ws_path(ws, "literature") / "search/research_space.json"
    existing = load_json(space_path) if space_path.is_file() else {}

    dim_map: dict[str, Any] = dict(existing.get("dimensions") or {})
    for dim_key, dim_desc in RESEARCH_SPACE_DIMENSIONS:
        if dim_key not in dim_map:
            dim_map[dim_key] = {"description": dim_desc, "applicable": True, "queries_or_terms": []}
    if dimensions:
        for k, terms in dimensions.items():
            if k in dim_map:
                cur = list(dim_map[k].get("queries_or_terms") or [])
                for t in terms:
                    if t not in cur:
                        cur.append(t)
                dim_map[k]["queries_or_terms"] = cur

    comm_by_name: dict[str, dict[str, Any]] = {}
    for c in existing.get("research_communities") or []:
        if isinstance(c, dict) and c.get("name"):
            comm_by_name[str(c["name"]).strip().lower()] = dict(c)
    if communities:
        for c in communities:
            name = str(c.get("name") or "").strip()
            if not name:
                continue
            key = name.lower()
            prev_c = comm_by_name.get(key, {})
            merged_kw = list(dict.fromkeys(list(prev_c.get("keywords") or []) + list(c.get("keywords") or [])))
            comm_by_name[key] = {
                "name": name,
                "relevance": c.get("relevance") or prev_c.get("relevance") or "related",
                "reason": c.get("reason") or prev_c.get("reason") or "",
                "keywords": merged_kw,
                "search_status": c.get("search_status") or prev_c.get("search_status") or "pending",
            }

    space = {
        "schema_version": "1.0",
        "spec_version": rc.get("spec_version", "v1"),
        "primary_domain": rc.get("domain_name_en"),
        "domain_id": rc.get("domain_id"),
        "starter_domain_is_whitelist": False,
        "dimensions": dim_map,
        "research_communities": list(comm_by_name.values()),
        "updated_at": utc_now(),
    }
    atomic_write_json(space_path, space)
    return {
        "ok": True,
        "path": space_path.relative_to(ws).as_posix(),
        "community_count": len(space["research_communities"]),
        "space": space,
    }


# ---------------------------------------------------------------------------
# 4. Paper Deduplication, Multi-Version Linking, and Reading-Note Cache
# ---------------------------------------------------------------------------

VERIFICATION_RANK = {
    "unverified": 0,
    "abstract_only": 1,
    "verified_metadata_only": 2,
    "verified_full_text": 3,
}


def normalize_doi(raw: str | None) -> str | None:
    if not raw:
        return None
    m = re.search(r"(10\.\d{4,9}/[^\s\"'<>]+)", raw.strip(), re.IGNORECASE)
    if not m:
        return None
    return m.group(1).rstrip(".,;:)").lower()


def normalize_arxiv_id(raw: str | None) -> str | None:
    if not raw:
        return None
    m = re.search(r"(?:arxiv\s*[:/]\s*|arxiv\.org/(?:abs|pdf)/)?(\d{4}\.\d{4,5})(?:v\d+)?", raw.strip(), re.IGNORECASE)
    if m:
        return m.group(1)
    m_old = re.search(r"arxiv\s*[:/]\s*([a-z-]+/\d{7})(?:v\d+)?", raw.strip(), re.IGNORECASE)
    if m_old:
        return m_old.group(1).lower()
    return None


def normalize_title_key(title: str | None) -> str:
    if not title:
        return ""
    return re.sub(r"[^a-z0-9\u4e00-\u9fff]+", "", title.lower())


def _is_preprint_venue(venue: str | None, identifier: str | None = None) -> bool:
    v_low = (venue or "").strip().lower()
    if v_low == "hal":
        return True
    if any(h in v_low for h in PREPRINT_HINTS):
        return True
    if not v_low and identifier:
        i_low = identifier.strip().lower()
        return any(h in i_low for h in PREPRINT_HINTS)
    return False


def _merge_paper_records(existing: dict[str, Any], incoming: dict[str, Any]) -> dict[str, Any]:
    """Merge duplicate or preprint+published versions of the same work cleanly."""
    merged = dict(existing)

    # Track alternate versions (e.g., arXiv preprint linked to peer-reviewed venue)
    alts: list[dict[str, Any]] = list(merged.get("alternate_versions") or [])
    old_v = str(existing.get("venue") or "").strip()
    new_v = str(incoming.get("venue") or "").strip()
    old_id = str(existing.get("identifier") or "").strip()
    new_id = str(incoming.get("identifier") or "").strip()

    def _add_alt(v_str: str, id_str: str, yr: Any) -> None:
        if not v_str and not id_str:
            return
        sig = (v_str.lower(), id_str.lower())
        for a in alts:
            if (str(a.get("venue") or "").lower(), str(a.get("identifier") or "").lower()) == sig:
                return
        alts.append({"venue": v_str, "identifier": id_str, "year": yr})

    # Prefer published peer-reviewed venue over preprint when merging versions, preserving preprint link
    if old_v and new_v and old_v.lower() != new_v.lower():
        if _is_preprint_venue(old_v, old_id) and not _is_preprint_venue(new_v, new_id):
            _add_alt(old_v, old_id, existing.get("year"))
            merged["venue"] = new_v
            if incoming.get("year"):
                merged["year"] = incoming["year"]
            if new_id:
                merged["identifier"] = new_id
        else:
            _add_alt(new_v, new_id, incoming.get("year"))
    elif not old_v and new_v:
        merged["venue"] = new_v

    # Preserve canonical DOI and arXiv ID explicitly
    doi = normalize_doi(existing.get("doi")) or normalize_doi(old_id) or normalize_doi(incoming.get("doi")) or normalize_doi(new_id)
    arxiv = normalize_arxiv_id(existing.get("arxiv_id")) or normalize_arxiv_id(old_id) or normalize_arxiv_id(incoming.get("arxiv_id")) or normalize_arxiv_id(new_id)
    if doi:
        merged["doi"] = doi
    if arxiv:
        merged["arxiv_id"] = arxiv
    if alts:
        merged["alternate_versions"] = alts

    # Upgrade verification_status monotonically
    old_rank = VERIFICATION_RANK.get(str(existing.get("verification_status")), 0)
    new_rank = VERIFICATION_RANK.get(str(incoming.get("verification_status")), 0)
    if new_rank > old_rank:
        merged["verification_status"] = incoming["verification_status"]

    # Merge list metadata fields without losing prior notes
    for list_field in ("checked_claims", "communities", "tags", "citations_chased"):
        vals = list(existing.get(list_field) or []) + list(incoming.get(list_field) or [])
        if vals:
            merged[list_field] = list(dict.fromkeys(vals))

    for scalar_field in ("source_url_or_path", "comparison_notes", "community", "retrieval_dimension", "is_cross_domain", "is_negative_result", "found_via"):
        if incoming.get(scalar_field) and not merged.get(scalar_field):
            merged[scalar_field] = incoming[scalar_field]

    merged["updated_at"] = utc_now()
    return merged


def upsert_paper(
    workspace: str | Path,
    paper: dict[str, Any],
    *,
    reading_note: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Upsert a paper into `literature/ledger.jsonl` with DOI/arXiv/title deduplication and version linking."""
    ws = Path(workspace).resolve()
    ensure_literature_dirs(ws)
    ledger_path = ws_path(ws, "literature") / "ledger.jsonl"
    entries = read_jsonl(ledger_path) if ledger_path.is_file() else []

    entry = dict(paper)
    entry.setdefault("schema_version", "1.0")
    entry.setdefault("verification_status", "verified_metadata_only")
    entry.setdefault("verified_at", utc_now())

    inc_doi = normalize_doi(entry.get("doi")) or normalize_doi(entry.get("identifier")) or normalize_doi(entry.get("source_url_or_path"))
    inc_arxiv = normalize_arxiv_id(entry.get("arxiv_id")) or normalize_arxiv_id(entry.get("identifier")) or normalize_arxiv_id(entry.get("source_url_or_path"))
    inc_title = normalize_title_key(entry.get("title"))
    inc_key = str(entry.get("cite_key") or "").strip()

    if inc_doi:
        entry["doi"] = inc_doi
    if inc_arxiv:
        entry["arxiv_id"] = inc_arxiv

    matched_idx: int | None = None
    match_reason: str | None = None
    for idx, cur in enumerate(entries):
        if inc_key and cur.get("cite_key") == inc_key:
            matched_idx, match_reason = idx, "cite_key"
            break
        cur_doi = normalize_doi(cur.get("doi")) or normalize_doi(cur.get("identifier"))
        if inc_doi and cur_doi and inc_doi == cur_doi:
            matched_idx, match_reason = idx, "doi"
            break
        cur_arxiv = normalize_arxiv_id(cur.get("arxiv_id")) or normalize_arxiv_id(cur.get("identifier"))
        if inc_arxiv and cur_arxiv and inc_arxiv == cur_arxiv:
            matched_idx, match_reason = idx, "arxiv_id"
            break
        cur_title = normalize_title_key(cur.get("title"))
        if inc_title and cur_title and len(inc_title) >= 12 and inc_title == cur_title:
            matched_idx, match_reason = idx, "normalized_title"
            break

    if matched_idx is not None:
        merged = _merge_paper_records(entries[matched_idx], entry)
        entries[matched_idx] = merged
        action = "merged_duplicate"
        canonical_key = merged.get("cite_key")
    else:
        entries.append(entry)
        action = "inserted"
        canonical_key = entry.get("cite_key")

    write_jsonl_atomic(ledger_path, entries)

    note_rel = None
    if reading_note and canonical_key:
        note_path = ws_path(ws, "literature") / "library/reading_notes" / f"{re.sub(r'[^a-zA-Z0-9_-]+', '_', str(canonical_key))}.json"
        note_data = dict(reading_note)
        note_data.setdefault("paper_id", canonical_key)
        note_data.setdefault("updated_at", utc_now())
        atomic_write_json(note_path, note_data)
        note_rel = note_path.relative_to(ws).as_posix()

    return {
        "ok": True,
        "action": action,
        "match_reason": match_reason,
        "cite_key": canonical_key,
        "total_papers": len(entries),
        "reading_note_path": note_rel,
    }


def deduplicate_literature_ledger(workspace: str | Path) -> dict[str, Any]:
    """Deduplicate an entire `literature/ledger.jsonl` in place by DOI, arXiv ID, and normalized title."""
    ws = Path(workspace).resolve()
    ledger_path = ws_path(ws, "literature") / "ledger.jsonl"
    if not ledger_path.is_file():
        return {"ok": True, "before": 0, "after": 0, "merged_count": 0}
    raw = read_jsonl(ledger_path)
    before = len(raw)
    atomic_write_text(ledger_path, "")
    merged_count = 0
    for item in raw:
        res = upsert_paper(ws, item)
        if res["action"] == "merged_duplicate":
            merged_count += 1
    after = len(read_jsonl(ledger_path))
    return {"ok": True, "before": before, "after": after, "merged_count": merged_count}


# ---------------------------------------------------------------------------
# 5. Query Logging, Quantitative Venue Bias Detection & Coverage/Saturation Audit
# ---------------------------------------------------------------------------

def log_search_query(
    workspace: str | Path,
    *,
    query: str,
    source: str = "web",
    community: str | None = None,
    dimension: str = "problem",
    hits_found: int = 0,
    role: str = "literature_scout",
    chasing_direction: str | None = None,
) -> dict[str, Any]:
    """Append a deduplicated search query entry into `literature/search/search_history.jsonl`."""
    ws = Path(workspace).resolve()
    ensure_literature_dirs(ws)
    hist_path = ws_path(ws, "literature") / "search/search_history.jsonl"
    existing = read_jsonl(hist_path) if hist_path.is_file() else []
    q_norm = re.sub(r"\s+", " ", query.strip()).lower()
    for row in existing:
        if re.sub(r"\s+", " ", str(row.get("query") or "").strip()).lower() == q_norm and row.get("source") == source:
            return {"ok": True, "action": "already_logged", "query_count": len(existing)}

    rec = {
        "schema_version": "1.0",
        "query_id": f"Q-{len(existing) + 1:03d}",
        "query": query.strip(),
        "source": source.strip().lower(),
        "community": community,
        "dimension": dimension,
        "role": role,
        "chasing_direction": chasing_direction,
        "hits_found": int(hits_found),
        "executed_at": utc_now(),
    }
    existing.append(rec)
    write_jsonl_atomic(hist_path, existing)
    return {"ok": True, "action": "logged", "query_id": rec["query_id"], "query_count": len(existing)}


def _normalize_venue_bucket(raw: str) -> str:
    cleaned = re.sub(r"\b(?:19|20)\d{2}\b", "", raw).strip()
    cleaned = re.sub(r"\s+", " ", cleaned).strip(" -_,;:()[]")
    return cleaned


def audit_literature_coverage_and_bias(
    workspace: str | Path,
    *,
    budget_mode: str = "scout",
    tool_limited: bool = False,
    budget_exhausted: bool = False,
    concentration_justification: str | None = None,
) -> dict[str, Any]:
    """Run post-hoc quantitative coverage, Venue Bias (R_target, R_largest, H_venue), and saturation audit."""
    ws = Path(workspace).resolve()
    ensure_literature_dirs(ws)
    rc, vc = _load_or_build_contexts(ws)

    papers = read_jsonl(ws_path(ws, "literature") / "ledger.jsonl") if (ws_path(ws, "literature") / "ledger.jsonl").is_file() else []
    candidates = read_jsonl(ws_path(ws, "literature") / "library/candidates.jsonl") if (ws_path(ws, "literature") / "library/candidates.jsonl").is_file() else []
    queries = read_jsonl(ws_path(ws, "literature") / "search/search_history.jsonl") if (ws_path(ws, "literature") / "search/search_history.jsonl").is_file() else []
    tasks = read_jsonl(ws_path(ws, "literature") / "search/search_tasks.jsonl") if (ws_path(ws, "literature") / "search/search_tasks.jsonl").is_file() else []
    novelty_rows = read_jsonl(ws_path(ws, "literature") / "assessment/novelty_assessments.jsonl") if (ws_path(ws, "literature") / "assessment/novelty_assessments.jsonl").is_file() else []
    space = load_json(ws_path(ws, "literature") / "search/research_space.json") if (ws_path(ws, "literature") / "search/research_space.json").is_file() else {}

    target_venue_id = vc.get("venue_id")
    target_venue_label = vc.get("target_venue") or target_venue_id
    venue_tokens = list(vc.get("venue_tokens_for_audit") or [])
    target_matchers = _compile_token_patterns(venue_tokens)

    # Venue distribution among papers with known publication venues
    venue_counts: dict[str, int] = {}
    target_matches = 0
    other_venue_count = 0
    preprint_count = 0
    unknown_venue_count = 0
    known_pub_venue_count = 0
    full_text_count = 0
    cross_domain_count = 0
    negative_result_count = 0
    recent_count = 0
    classical_count = 0
    communities_seen: set[str] = set()
    first_authors: dict[str, int] = {}

    current_year = int(utc_now()[:4])
    primary_dom_low = str(rc.get("domain_name_en") or rc.get("domain_id") or "").lower()

    for p in papers:
        if p.get("verification_status") == "verified_full_text":
            full_text_count += 1
        if p.get("is_cross_domain"):
            cross_domain_count += 1
        if p.get("is_negative_result"):
            negative_result_count += 1

        comm = p.get("community")
        if isinstance(comm, str) and comm.strip():
            communities_seen.add(comm.strip().lower())
            if primary_dom_low and comm.strip().lower() != primary_dom_low and not p.get("is_cross_domain"):
                cross_domain_count += 1
        for c_extra in p.get("communities") or []:
            if isinstance(c_extra, str) and c_extra.strip():
                communities_seen.add(c_extra.strip().lower())

        yr = p.get("year")
        if isinstance(yr, int):
            if yr >= current_year - 2:
                recent_count += 1
            elif yr <= current_year - 5:
                classical_count += 1

        authors = p.get("authors") or []
        if isinstance(authors, list) and authors:
            fa = str(authors[0]).strip().lower()
            if fa:
                first_authors[fa] = first_authors.get(fa, 0) + 1

        v_raw = str(p.get("venue") or "").strip()
        id_raw = str(p.get("identifier") or "").strip()
        is_target = bool(target_matchers and v_raw and any(pat.search(v_raw) for _, pat in target_matchers))
        is_preprint = _is_preprint_venue(v_raw, id_raw)

        if is_target:
            target_matches += 1
            known_pub_venue_count += 1
            bucket = str(target_venue_label or target_venue_id or _normalize_venue_bucket(v_raw)).lower()
            venue_counts[bucket] = venue_counts.get(bucket, 0) + 1
        elif is_preprint:
            preprint_count += 1
            bucket = _normalize_venue_bucket(v_raw or "preprint").lower() or "preprint"
            venue_counts[bucket] = venue_counts.get(bucket, 0) + 1
        elif v_raw:
            other_venue_count += 1
            known_pub_venue_count += 1
            bucket = _normalize_venue_bucket(v_raw).lower() or v_raw.lower()
            venue_counts[bucket] = venue_counts.get(bucket, 0) + 1
        else:
            unknown_venue_count += 1

    # Known source denominator includes all papers with non-empty venue/preprint source
    known_source_total = target_matches + other_venue_count + preprint_count
    denom_pub = known_pub_venue_count if known_pub_venue_count > 0 else known_source_total

    r_target = round(target_matches / denom_pub, 4) if (target_venue_id and denom_pub > 0) else 0.0
    r_largest = round(max(venue_counts.values()) / known_source_total, 4) if (venue_counts and known_source_total > 0) else 0.0
    h_venue = round(
        sum((cnt / known_source_total) ** 2 for cnt in venue_counts.values()),
        4,
    ) if (venue_counts and known_source_total > 0) else 0.0

    # Query-level venue bias check (did search queries keep injecting target venue name?)
    queries_with_target_venue: list[str] = []
    sources_seen: set[str] = set()
    backward_cnt = 0
    forward_cnt = 0
    dimensions_covered: set[str] = set()
    for q in queries:
        q_txt = str(q.get("query") or "")
        if q.get("source"):
            sources_seen.add(str(q["source"]).lower())
        if q.get("community"):
            communities_seen.add(str(q["community"]).strip().lower())
        if q.get("dimension"):
            dimensions_covered.add(str(q["dimension"]).strip().lower())
        if q.get("chasing_direction") == "backward":
            backward_cnt += 1
        elif q.get("chasing_direction") == "forward":
            forward_cnt += 1
        if target_matchers and any(pat.search(q_txt) for _, pat in target_matchers):
            queries_with_target_venue.append(q_txt)

    for c_obj in space.get("research_communities") or []:
        if isinstance(c_obj, dict) and c_obj.get("search_status") == "completed" and c_obj.get("name"):
            communities_seen.add(str(c_obj["name"]).strip().lower())

    query_venue_leak_rate = round(len(queries_with_target_venue) / len(queries), 4) if queries else 0.0

    # Heuristic Venue Bias flags
    flags: list[dict[str, Any]] = []
    single_venue_tunnel_vision = False
    if target_venue_id and len(papers) >= 3 and target_matches >= 3 and other_venue_count == 0 and preprint_count == 0:
        single_venue_tunnel_vision = True
        flags.append({
            "code": "single_venue_tunnel_vision",
            "severity": "major",
            "detail": f"100% ({target_matches}/{len(papers)}) of logged papers come solely from target venue {target_venue_label!r} with 0 other venues and 0 preprints.",
        })
    elif target_venue_id and denom_pub >= 5 and r_target > 0.40:
        flags.append({
            "code": "target_venue_concentration_above_40pct",
            "severity": "major",
            "detail": f"R_target={r_target:.2f} (> 0.40): {target_matches}/{denom_pub} known-venue papers come from target venue {target_venue_label!r}.",
        })

    if known_source_total >= 5 and r_largest > 0.50 and not single_venue_tunnel_vision:
        flags.append({
            "code": "single_source_concentration_above_50pct",
            "severity": "warning",
            "detail": f"R_largest={r_largest:.2f} (> 0.50): one venue/source dominates the literature set.",
        })
    if known_source_total >= 5 and h_venue > 0.45:
        flags.append({
            "code": "high_venue_hhi_concentration",
            "severity": "warning",
            "detail": f"H_venue={h_venue:.2f} (> 0.45): publication source Herfindahl index indicates narrow venue concentration.",
        })
    if queries and len(queries_with_target_venue) >= 2 and query_venue_leak_rate > 0.25:
        flags.append({
            "code": "query_venue_name_bias",
            "severity": "major",
            "detail": f"{len(queries_with_target_venue)}/{len(queries)} ({query_venue_leak_rate:.0%}) executed queries explicitly included target venue {target_venue_label!r}.",
        })
    if len(papers) >= 5 and len(first_authors) == 1:
        flags.append({
            "code": "single_author_group_concentration",
            "severity": "warning",
            "detail": "All logged papers share a single first author; broaden search across independent research groups.",
        })
    if len(papers) >= 5 and recent_count == len(papers) and classical_count == 0:
        flags.append({
            "code": "recency_only_bias",
            "severity": "warning",
            "detail": "All logged papers are from the last 2 years with zero older foundational references; check historical roots.",
        })

    justified = bool(concentration_justification and concentration_justification.strip())
    if justified:
        for fl in flags:
            if fl["code"] != "query_venue_name_bias":
                fl["justified_override"] = True

    # Contribution coverage & stale novelty check
    expected_contribs = list(rc.get("expected_contributions") or [])
    assessed_ids = {str(n.get("contribution_id")) for n in novelty_rows if not n.get("stale")}
    stale_novelty = [n for n in novelty_rows if n.get("stale")]
    pending_tasks = [t for t in tasks if t.get("status") in ("pending", "stale")]

    # Saturation status
    b_spec = RETRIEVAL_BUDGET_MODES.get(budget_mode, RETRIEVAL_BUDGET_MODES["scout"])
    has_unjustified_major = any(f["severity"] == "major" and not f.get("justified_override") for f in flags)
    if tool_limited:
        saturation_status = "TOOL_LIMITED"
    elif budget_exhausted:
        saturation_status = "BUDGET_EXHAUSTED"
    elif len(papers) == 0 or full_text_count == 0:
        saturation_status = "INSUFFICIENT_EVIDENCE"
    elif has_unjustified_major or stale_novelty or pending_tasks:
        saturation_status = "PARTIALLY_COMPLETE"
    elif (
        len(papers) >= max(3, b_spec["min_full_text_hint"])
        and full_text_count >= b_spec["min_full_text_hint"]
        and (not queries or len(queries) >= b_spec["min_queries_hint"])
        and len(venue_counts) >= 2
    ):
        saturation_status = "SATURATED" if (cross_domain_count >= 1 and len(dimensions_covered) >= 3) else "COMPLETE"
    else:
        saturation_status = "PARTIALLY_COMPLETE"

    coverage_report = {
        "schema_version": "1.0",
        "generated_at": utc_now(),
        "spec_version": rc.get("spec_version", "v1"),
        "budget_mode": budget_mode,
        "saturation_status": saturation_status,
        "metrics": {
            "query_count": len(queries),
            "source_count": len(sources_seen),
            "community_count": len(communities_seen),
            "venue_count": len(venue_counts),
            "candidate_count": max(len(candidates), len(papers)),
            "unique_paper_count": len(papers),
            "full_text_count": full_text_count,
            "preprint_count": preprint_count,
            "backward_citation_count": backward_cnt,
            "forward_citation_count": forward_cnt,
            "dimensions_covered": sorted(dimensions_covered),
            "cross_domain_count": cross_domain_count,
            "negative_result_count": negative_result_count,
            "recent_work_count": recent_count,
            "classical_work_count": classical_count,
            "expected_contributions_count": len(expected_contribs),
            "fresh_novelty_assessments": len(assessed_ids),
            "stale_novelty_assessments": len(stale_novelty),
            "pending_search_tasks": len(pending_tasks),
        },
        "communities_covered": sorted(communities_seen),
        "venue_distribution": venue_counts,
    }

    venue_bias_report = {
        "schema_version": "1.0",
        "generated_at": utc_now(),
        "target_venue_id": target_venue_id,
        "target_venue_label": target_venue_label,
        "global_novelty_sufficient": not bool(vc.get("restricted_venue_only_requested", False)),
        "single_venue_tunnel_vision": single_venue_tunnel_vision,
        "indices": {
            "r_target": r_target,
            "r_largest": r_largest,
            "h_venue": h_venue,
            "query_venue_leak_rate": query_venue_leak_rate,
        },
        "counts": {
            "total_papers": len(papers),
            "known_publication_venue_papers": known_pub_venue_count,
            "target_venue_matches": target_matches,
            "other_venue_count": other_venue_count,
            "preprint_count": preprint_count,
            "unknown_venue_count": unknown_venue_count,
            "queries_with_target_venue": len(queries_with_target_venue),
        },
        "queries_flagged": queries_with_target_venue[:15],
        "flags": flags,
        "concentration_justification": concentration_justification,
        "action_required": has_unjustified_major,
        "guidance": (
            "Heuristic thresholds trigger supplementary venue-blind retrieval — NEVER pad irrelevant papers merely to satisfy diversity metrics; provide an evidence-backed `concentration_justification` if the topic is genuinely narrow or newly emerging."
        ),
    }

    cov_path = ws_path(ws, "literature") / "search/coverage_report.json"
    bias_path = ws_path(ws, "literature") / "verification/venue_bias_report.json"
    atomic_write_json(cov_path, coverage_report)
    atomic_write_json(bias_path, venue_bias_report)

    return {
        "ok": True,
        "saturation_status": saturation_status,
        "coverage_report_path": cov_path.relative_to(ws).as_posix(),
        "venue_bias_report_path": bias_path.relative_to(ws).as_posix(),
        "coverage": coverage_report,
        "venue_bias": venue_bias_report,
    }


# ---------------------------------------------------------------------------
# 6. Versioned Novelty Assessment & Continuous Incremental Spec Updates
# ---------------------------------------------------------------------------

def record_novelty_assessment(
    workspace: str | Path,
    *,
    contribution_id: str,
    novelty_status: str,
    evaluated_against: list[str],
    technical_basis: str,
    linked_assumptions: list[str] | None = None,
    linked_methods: list[str] | None = None,
    isolation_tier: str | None = None,
) -> dict[str, Any]:
    """Record a versioned, evidence-backed novelty verdict for one contribution."""
    if novelty_status not in VALID_NOVELTY_STATUSES:
        raise ValueError(f"Invalid novelty_status {novelty_status!r}; choose from {sorted(VALID_NOVELTY_STATUSES)}")
    if novelty_status in CONFLICT_NOVELTY_STATUSES:
        if not evaluated_against:
            raise ValueError(f"Novelty verdict {novelty_status!r} MUST cite concrete paper IDs in `evaluated_against`.")
        if len(technical_basis.strip()) < 12:
            raise ValueError(f"Novelty verdict {novelty_status!r} MUST provide concrete technical reduction/mapping in `technical_basis`.")

    ws = Path(workspace).resolve()
    ensure_literature_dirs(ws)
    rc, _ = _load_or_build_contexts(ws)
    iso = detect_isolation_tier(ws, explicit_tier=isolation_tier)

    path = ws_path(ws, "literature") / "assessment/novelty_assessments.jsonl"
    rows = read_jsonl(path) if path.is_file() else []
    rows = [r for r in rows if r.get("contribution_id") != contribution_id]

    rec = {
        "schema_version": "1.0",
        "research_spec_version": rc.get("spec_version", "v1"),
        "contribution_id": contribution_id,
        "novelty_status": novelty_status,
        "evaluated_against": list(dict.fromkeys(evaluated_against)),
        "technical_basis": technical_basis.strip(),
        "linked_assumptions": list(linked_assumptions or []),
        "linked_methods": list(linked_methods or []),
        "isolation_tier": iso["tier"],
        "last_reviewed": utc_now(),
        "stale": False,
        "stale_reason": None,
    }
    rows.append(rec)
    write_jsonl_atomic(path, rows)
    return {"ok": True, "record": rec, "path": path.relative_to(ws).as_posix()}


def bump_research_spec(
    workspace: str | Path,
    *,
    trigger: str,
    change_summary: str,
    topic: str | None = None,
    idea: str | None = None,
    add_assumptions: list[str] | None = None,
    add_methods: list[str] | None = None,
    add_contributions: list[str] | None = None,
    affected_contributions: list[str] | None = None,
    changed_assumptions: list[str] | None = None,
    changed_methods: list[str] | None = None,
) -> dict[str, Any]:
    """Increment `research_spec_version`, selectively mark impacted novelty verdicts `stale`, and queue incremental refresh tasks."""
    ws = Path(workspace).resolve()
    ensure_literature_dirs(ws)
    rc, vc = _load_or_build_contexts(ws)
    venue_tokens = list(vc.get("venue_tokens_for_audit") or [])

    old_ver = str(rc.get("spec_version") or "v1")
    m = re.match(r"v(\d+)$", old_ver)
    new_ver = f"v{int(m.group(1)) + 1}" if m else "v2"

    rc["spec_version"] = new_ver
    if topic:
        rc["topic"] = strip_venue_and_bias_from_text(topic, venue_tokens)[0]
    if idea:
        rc["idea"] = strip_venue_and_bias_from_text(idea, venue_tokens)[0]
    for field, additions in (
        ("assumptions", add_assumptions),
        ("proposed_methods", add_methods),
        ("expected_contributions", add_contributions),
    ):
        if additions:
            cur = list(rc.get(field) or [])
            for item in additions:
                c_item, _ = strip_venue_and_bias_from_text(item, venue_tokens)
                if c_item and c_item not in cur:
                    cur.append(c_item)
            rc[field] = cur
    rc["updated_at"] = utc_now()
    atomic_write_json(ws_path(ws, "literature") / "context/research_context.json", rc)

    # Selectively mark impacted novelty judgments stale while preserving unaffected ones
    nov_path = ws_path(ws, "literature") / "assessment/novelty_assessments.jsonl"
    nov_rows = read_jsonl(nov_path) if nov_path.is_file() else []
    affected_set = set(affected_contributions or [])
    changed_asm_set = {a.strip().lower() for a in (changed_assumptions or []) if a.strip()}
    changed_meth_set = {x.strip().lower() for x in (changed_methods or []) if x.strip()}

    marked_stale: list[str] = []
    preserved_fresh: list[str] = []
    for row in nov_rows:
        cid = str(row.get("contribution_id") or "")
        row_asms = {str(a).strip().lower() for a in (row.get("linked_assumptions") or [])}
        row_meths = {str(x).strip().lower() for x in (row.get("linked_methods") or [])}

        hit_direct = cid in affected_set
        hit_asm = bool(changed_asm_set and (row_asms & changed_asm_set))
        hit_meth = bool(changed_meth_set and (row_meths & changed_meth_set))
        hit_global = (not affected_set and not changed_asm_set and not changed_meth_set) and bool(topic or idea)

        if hit_direct or hit_asm or hit_meth or hit_global:
            row["stale"] = True
            row["stale_reason"] = f"spec bumped {old_ver}->{new_ver} ({trigger}): {change_summary}"
            marked_stale.append(cid)
        elif not row.get("stale"):
            preserved_fresh.append(cid)

    if nov_rows:
        write_jsonl_atomic(nov_path, nov_rows)

    # Enqueue targeted incremental refresh task
    tasks_path = ws_path(ws, "literature") / "search/search_tasks.jsonl"
    tasks = read_jsonl(tasks_path) if tasks_path.is_file() else []
    task_id = f"ST-{len(tasks) + 1:03d}"
    clean_summary, _ = strip_venue_and_bias_from_text(change_summary, venue_tokens)
    new_task = {
        "schema_version": "1.0",
        "task_id": task_id,
        "status": "pending",
        "mode": "refresh",
        "spec_version": new_ver,
        "trigger": trigger,
        "affected_contributions": marked_stale,
        "query_intent": clean_summary,
        "created_at": utc_now(),
    }
    tasks.append(new_task)
    write_jsonl_atomic(tasks_path, tasks)

    # Regenerate standalone venue-blind retrieval brief immediately for the new spec version
    brief_res = build_retrieval_brief(ws, role="standalone_retrieval", budget_mode="refresh")
    append_event(
        ws,
        "literature_spec_bumped",
        {
            "old_version": old_ver,
            "new_version": new_ver,
            "trigger": trigger,
            "marked_stale": marked_stale,
            "preserved_fresh": preserved_fresh,
            "task_id": task_id,
        },
    )

    return {
        "ok": True,
        "old_version": old_ver,
        "new_version": new_ver,
        "marked_stale": marked_stale,
        "preserved_fresh": preserved_fresh,
        "enqueued_task": new_task,
        "brief_path": brief_res["md_path"],
    }


# ---------------------------------------------------------------------------
# 7. 3-Way Citation Verification Audit
# ---------------------------------------------------------------------------

def record_citation_audit(
    workspace: str | Path,
    *,
    citation_key: str,
    claim_id: str,
    metadata_verified: bool,
    full_text_accessed: bool,
    claim_support: str,
    evidence_location: str | None = None,
    missing_conditions: list[str] | None = None,
    required_revision: str = "",
) -> dict[str, Any]:
    """Record a 3-way citation verification entry (exists / contains result / supports manuscript claim)."""
    if claim_support not in VALID_CLAIM_SUPPORT_STATUSES:
        raise ValueError(f"Invalid claim_support {claim_support!r}; choose from {sorted(VALID_CLAIM_SUPPORT_STATUSES)}")
    ws = Path(workspace).resolve()
    ensure_literature_dirs(ws)
    audit_path = ws_path(ws, "literature") / "verification/citation_audit.json"
    existing = load_json(audit_path) if audit_path.is_file() else {"schema_version": "1.0", "records": []}
    records: list[dict[str, Any]] = [
        r for r in (existing.get("records") or [])
        if not (r.get("citation_key") == citation_key and r.get("claim_id") == claim_id)
    ]
    needs_rev = (not metadata_verified) or (claim_support in ("partial", "unsupported", "unverified")) or bool(missing_conditions)
    rec = {
        "citation_key": citation_key,
        "claim_id": claim_id,
        "metadata_verified": bool(metadata_verified),
        "full_text_accessed": bool(full_text_accessed),
        "claim_support": claim_support,
        "evidence_location": evidence_location,
        "missing_conditions": list(missing_conditions or []),
        "required_revision": required_revision,
        "verification_status": "needs_revision" if needs_rev else "verified",
        "verified_at": utc_now(),
    }
    records.append(rec)
    payload = {
        "schema_version": "1.0",
        "updated_at": utc_now(),
        "total_checked": len(records),
        "needs_revision_count": sum(1 for r in records if r["verification_status"] == "needs_revision"),
        "records": records,
    }
    atomic_write_json(audit_path, payload)
    return {"ok": True, "record": rec, "path": audit_path.relative_to(ws).as_posix()}


# ---------------------------------------------------------------------------
# CLI Entrypoint (`easyaris lit ...`)
# ---------------------------------------------------------------------------

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="easyaris lit",
        description="Venue-decoupled literature retrieval, standalone brief builder, dedup, bias audit & incremental refresh.",
    )
    sub = parser.add_subparsers(dest="action", required=True)

    # `lit brief`
    p_brief = sub.add_parser("brief", help="Generate standalone venue-blind retrieval or role prompt (.md + .json)")
    p_brief.add_argument("-w", "--workspace", default=None)
    p_brief.add_argument("--role", default="standalone_retrieval", choices=sorted(LITERATURE_ROLE_ACCESS))
    p_brief.add_argument("--mode", dest="budget_mode", default="scout", choices=sorted(RETRIEVAL_BUDGET_MODES))
    p_brief.add_argument("--stage", type=int, default=1, choices=(1, 2))
    p_brief.add_argument("--isolation", default=None, choices=sorted(ISOLATION_TIERS))
    p_brief.add_argument("--venue-scoped-only", action="store_true", help="Explicit user opt-in to venue-only survey (marks global_novelty_sufficient=false)")
    p_brief.add_argument("--print-md", action="store_true", help="Print the Markdown brief directly to stdout")

    # `lit context`
    p_ctx = sub.add_parser("context", help="Initialize or refresh split Research Context (venue-free) and Venue Context")
    p_ctx.add_argument("-w", "--workspace", default=None)
    p_ctx.add_argument("--topic", default=None)
    p_ctx.add_argument("--idea", default=None)
    p_ctx.add_argument("--question", action="append", default=None)
    p_ctx.add_argument("--assumption", action="append", default=None)
    p_ctx.add_argument("--method", action="append", default=None)
    p_ctx.add_argument("--contribution", action="append", default=None)

    # `lit space`
    p_space = sub.add_parser("space", help="Create or update 12-dimension research_space.json and communities")
    p_space.add_argument("-w", "--workspace", default=None)
    p_space.add_argument("--add-community", default=None)
    p_space.add_argument("--relevance", default="direct")
    p_space.add_argument("--reason", default="")
    p_space.add_argument("--keywords", default="", help="Comma-separated keywords for the community")
    p_space.add_argument("--status", default="pending")

    # `lit log-query`
    p_q = sub.add_parser("log-query", help="Log an executed search query for coverage and venue-bias auditing")
    p_q.add_argument("query")
    p_q.add_argument("-w", "--workspace", default=None)
    p_q.add_argument("--source", default="web")
    p_q.add_argument("--community", default=None)
    p_q.add_argument("--dimension", default="problem")
    p_q.add_argument("--hits", type=int, default=0)
    p_q.add_argument("--role", default="literature_scout")
    p_q.add_argument("--chasing", default=None, choices=("backward", "forward"))

    # `lit add-paper`
    p_add = sub.add_parser("add-paper", help="Upsert a paper with automatic DOI/arXiv/title dedup & version linking")
    p_add.add_argument("-w", "--workspace", default=None)
    p_add.add_argument("--cite-key", required=True)
    p_add.add_argument("--title", required=True)
    p_add.add_argument("--authors", required=True, help="Comma-separated author names")
    p_add.add_argument("--year", type=int, required=True)
    p_add.add_argument("--venue", default="")
    p_add.add_argument("--identifier", default="")
    p_add.add_argument("--url", default="")
    p_add.add_argument("--community", default=None)
    p_add.add_argument("--cross-domain", action="store_true")
    p_add.add_argument("--negative-result", action="store_true")
    p_add.add_argument("--status", default="verified_metadata_only")

    # `lit dedup`
    p_dedup = sub.add_parser("dedup", help="Deduplicate literature/ledger.jsonl by DOI, arXiv ID, and title")
    p_dedup.add_argument("-w", "--workspace", default=None)

    # `lit audit`
    p_aud = sub.add_parser("audit", help="Run quantitative coverage, Venue Bias (R_target, R_largest, H_venue) & saturation audit")
    p_aud.add_argument("-w", "--workspace", default=None)
    p_aud.add_argument("--mode", dest="budget_mode", default="scout", choices=sorted(RETRIEVAL_BUDGET_MODES))
    p_aud.add_argument("--tool-limited", action="store_true")
    p_aud.add_argument("--budget-exhausted", action="store_true")
    p_aud.add_argument("--justify-concentration", default=None)

    # `lit novelty`
    p_nov = sub.add_parser("novelty", help="Record an evidence-backed 7-level novelty verdict for a contribution")
    p_nov.add_argument("-w", "--workspace", default=None)
    p_nov.add_argument("--contribution", required=True)
    p_nov.add_argument("--status", required=True, choices=sorted(VALID_NOVELTY_STATUSES))
    p_nov.add_argument("--against", default="", help="Comma-separated paper cite_keys")
    p_nov.add_argument("--basis", required=True)
    p_nov.add_argument("--assumptions", default="", help="Comma-separated linked assumptions")
    p_nov.add_argument("--methods", default="", help="Comma-separated linked methods")

    # `lit update-spec`
    p_bump = sub.add_parser("update-spec", help="Bump research_spec_version, mark impacted novelty verdicts stale & enqueue refresh")
    p_bump.add_argument("-w", "--workspace", default=None)
    p_bump.add_argument("--trigger", required=True)
    p_bump.add_argument("--summary", required=True)
    p_bump.add_argument("--topic", default=None)
    p_bump.add_argument("--idea", default=None)
    p_bump.add_argument("--affected", default="", help="Comma-separated contribution IDs")
    p_bump.add_argument("--changed-assumptions", default="")
    p_bump.add_argument("--changed-methods", default="")

    # `lit status`
    p_stat = sub.add_parser("status", help="Show concise literature subsystem status, bias metrics & saturation")
    p_stat.add_argument("-w", "--workspace", default=None)

    args = parser.parse_args(argv)
    try:
        ws = resolve_workspace(args.workspace, require_existing=True)
    except FileNotFoundError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    if args.action == "context":
        res = build_split_contexts(
            ws,
            topic=args.topic,
            idea=args.idea,
            research_questions=args.question,
            assumptions=args.assumption,
            proposed_methods=args.method,
            expected_contributions=args.contribution,
        )
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return 0

    if args.action == "brief":
        res = build_retrieval_brief(
            ws,
            role=args.role,
            budget_mode=args.budget_mode,
            stage=args.stage,
            isolation_tier=args.isolation,
            venue_scoped_only=args.venue_scoped_only,
        )
        if args.print_md:
            print(res["brief_markdown"])
        else:
            out = {k: v for k, v in res.items() if k != "brief_markdown"}
            print(json.dumps(out, indent=2, ensure_ascii=False))
        return 0

    if args.action == "space":
        comms = None
        if args.add_community:
            kws = [k.strip() for k in args.keywords.split(",") if k.strip()]
            comms = [{"name": args.add_community, "relevance": args.relevance, "reason": args.reason, "keywords": kws, "search_status": args.status}]
        res = init_or_update_research_space(ws, communities=comms)
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return 0

    if args.action == "log-query":
        res = log_search_query(
            ws,
            query=args.query,
            source=args.source,
            community=args.community,
            dimension=args.dimension,
            hits_found=args.hits,
            role=args.role,
            chasing_direction=args.chasing,
        )
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return 0

    if args.action == "add-paper":
        res = upsert_paper(
            ws,
            {
                "cite_key": args.cite_key,
                "title": args.title,
                "authors": [a.strip() for a in args.authors.split(",") if a.strip()],
                "year": args.year,
                "venue": args.venue,
                "identifier": args.identifier,
                "source_url_or_path": args.url,
                "community": args.community,
                "is_cross_domain": args.cross_domain,
                "is_negative_result": args.negative_result,
                "verification_status": args.status,
            },
        )
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return 0

    if args.action == "dedup":
        print(json.dumps(deduplicate_literature_ledger(ws), indent=2, ensure_ascii=False))
        return 0

    if args.action == "audit":
        res = audit_literature_coverage_and_bias(
            ws,
            budget_mode=args.budget_mode,
            tool_limited=args.tool_limited,
            budget_exhausted=args.budget_exhausted,
            concentration_justification=args.justify_concentration,
        )
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return 0

    if args.action == "novelty":
        res = record_novelty_assessment(
            ws,
            contribution_id=args.contribution,
            novelty_status=args.status,
            evaluated_against=[x.strip() for x in args.against.split(",") if x.strip()],
            technical_basis=args.basis,
            linked_assumptions=[x.strip() for x in args.assumptions.split(",") if x.strip()],
            linked_methods=[x.strip() for x in args.methods.split(",") if x.strip()],
        )
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return 0

    if args.action == "update-spec":
        res = bump_research_spec(
            ws,
            trigger=args.trigger,
            change_summary=args.summary,
            topic=args.topic,
            idea=args.idea,
            affected_contributions=[x.strip() for x in args.affected.split(",") if x.strip()],
            changed_assumptions=[x.strip() for x in args.changed_assumptions.split(",") if x.strip()],
            changed_methods=[x.strip() for x in args.changed_methods.split(",") if x.strip()],
        )
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return 0

    if args.action == "status":
        res = audit_literature_coverage_and_bias(ws)
        summary = {
            "ok": True,
            "saturation_status": res["saturation_status"],
            "spec_version": res["coverage"]["spec_version"],
            "indices": res["venue_bias"]["indices"],
            "metrics": res["coverage"]["metrics"],
            "flags": res["venue_bias"]["flags"],
        }
        print(json.dumps(summary, indent=2, ensure_ascii=False))
        return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())

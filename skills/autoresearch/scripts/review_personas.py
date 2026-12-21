#!/usr/bin/env python3
"""Shared multi-persona parallel reviewer registry and zero-averaging meta-review synthesis.

Used by both inner workflow blind reviews (`handoff_builder.py` at RED_TEAM / VERIFY)
and outer full-project peer reviews (`review_revision_engine.py` at peer-review / review-loop).
Python 3.10+ standard library only.
"""

from __future__ import annotations

import re
from typing import Any

VALID_PANEL_PRESETS = ("standard", "deep", "single")
DEFAULT_PANEL_PRESET = "standard"

VALID_EXECUTION_MODES = (
    "parallel_isolated_subagents",
    "sequential_isolated_sessions",
    "sequential_role_simulation",
)

SEVERITY_RANK = {"blocker": 3, "major": 2, "minor": 1}

REVIEWER_PERSONAS: dict[str, dict[str, Any]] = {
    "adversarial_skeptic": {
        "persona_id": "adversarial_skeptic",
        "name": "Adversarial Skeptic & Formalist",
        "short_label": "Skeptic / Formalist",
        "claude_agent": "reviewer-skeptic",
        "disposition": (
            "Counterexample-first formalist with zero tolerance for hidden assumptions, "
            "edge-case gaps, constant sloppiness, floating-point range lapses, or numerical-to-theorem leaps."
        ),
        "temperament_rules": [
            "Assume every headline theorem, bound, or guarantee fails until every step and hypothesis is verified airtight.",
            "Construct the smallest concrete counterexample first (n=1, 2, r=2, 2-atom distributions, boundary endpoints, rank-1 matrices, underflow/overflow limits).",
            "Audit every quantifier, ambient space, regularity/compactness/Slater condition, and upper-vs-lower bound class match.",
            "Reject finite-grid, PGD, or random-seed numerical checks presented as universal mathematical proof.",
            "Never soften a structural proof or definition gap to minor and never write polite filler.",
        ],
        "priority_checks": [
            "same_class_bound_mismatch",
            "hidden_regularity_assumptions",
            "degenerate_boundary_counterexamples",
            "numeric_to_theorem_conflation",
            "proof_step_and_constant_audit",
        ],
    },
    "empirical_pragmatist": {
        "persona_id": "empirical_pragmatist",
        "name": "Empirical Pragmatist & Stress-Tester",
        "short_label": "Empirical / Pragmatist",
        "claude_agent": "reviewer-pragmatist",
        "disposition": (
            "Skeptical methodologist and engineer who assumes apparent empirical gains come from "
            "weak or untuned baselines, leakage, cherry-picked seeds, or unfair compute/oracle budgets."
        ),
        "temperament_rules": [
            "Treat every claimed speedup, accuracy gain, or robustness margin as a possible experimental artifact until proven fair.",
            "Compare against trivial/analytical baselines (Jensen, constant cap, linear plug-in, serial reference) AND the strongest recent competitors under identical tuning and compute budgets.",
            "Check train/validation/test leakage, seed completeness, outlier handling, single-threaded timing fairness, and memory/scaling bottlenecks.",
            "Demand component-wise ablations for every architectural or algorithmic claim; stress-test failure regimes most likely to reverse the ranking.",
            "Audit recorded run manifests, raw metrics, and code reproducibility; flag any missing control or unrecorded run as at least major.",
        ],
        "priority_checks": [
            "trivial_and_strong_baseline_fairness",
            "compute_and_information_parity",
            "leakage_and_seed_stability",
            "missing_core_ablations",
            "implementation_and_reproducibility_audit",
        ],
    },
    "novelty_positioning_referee": {
        "persona_id": "novelty_positioning_referee",
        "name": "Cross-Community Novelty & Positioning Referee",
        "short_label": "Novelty / Cross-Domain",
        "claude_agent": "reviewer-novelty",
        "disposition": (
            "Cross-disciplinary senior referee skeptical of repackaged prior art, single-venue tunnel vision, "
            "and overclaimed generality beyond the tested scope."
        ),
        "temperament_rules": [
            "Test whether the central idea, algorithm, or theorem is already solved, renamed, or directly implied in adjacent communities (mathematics, statistics, optimization, control, systems, archival journals, monographs, and preprints such as arXiv, OpenReview, bioRxiv, SSRN, IACR ePrint).",
            "Flag single-venue literature tunnel vision (citing only prior editions of the target conference/journal) as at least major.",
            "Audit whether abstract, introduction, title, and headline claims strictly match the verified scope without overclaiming generality.",
            "Check citation accuracy: verify that compared references are verified_full_text and use compatible definitions and assumptions.",
            "Challenge weak problem motivation: ask whether the problem matters beyond a synthetic setup and whether the contribution is non-trivial.",
        ],
        "priority_checks": [
            "cross_community_prior_art_overlap",
            "single_venue_literature_tunnel_vision",
            "overclaimed_generality_and_scope",
            "problem_motivation_and_significance",
            "citation_to_claim_accuracy",
        ],
    },
    "constructive_strategist": {
        "persona_id": "constructive_strategist",
        "name": "Rigorous Clarity & Scope Strategist",
        "short_label": "Constructive Strategist",
        "claude_agent": "reviewer-strategist",
        "disposition": (
            "Demanding Area Chair perspective: preserves the exact same strict validity floor as all other panelists "
            "while isolating the smallest decisive repair, honest scope boundary, and exposition clarity gaps."
        ),
        "temperament_rules": [
            "Hold the exact same scientific validity bar as every other panelist: NEVER waive a blocker, soften a major flaw, or invent positive encouragement.",
            "For every real weakness found, diagnose the smallest decisive upstream repair (exact proof step, missing control experiment, or honest scope narrowing/downgrade).",
            "Audit symbol consistency, definition clarity, claim-to-evidence alignment across prose, tables, and figures, and transparent disclosure of negative results and limitations.",
            "Prevent both sycophantic passes AND unactionable nihilistic rejections by tying every critique to a verifiable acceptance criterion.",
        ],
        "priority_checks": [
            "minimal_decisive_repair_path",
            "honest_scope_and_limitation_alignment",
            "notation_and_definition_consistency",
            "figure_table_claim_synchronization",
            "reproducibility_and_reader_clarity",
        ],
    },
}

PANEL_PRESETS: dict[str, tuple[str, ...]] = {
    "standard": (
        "adversarial_skeptic",
        "empirical_pragmatist",
        "novelty_positioning_referee",
    ),
    "deep": (
        "adversarial_skeptic",
        "empirical_pragmatist",
        "novelty_positioning_referee",
        "constructive_strategist",
    ),
    "single": (),
}

_STOPWORDS = frozenset(
    {
        "the",
        "and",
        "for",
        "with",
        "from",
        "that",
        "this",
        "into",
        "are",
        "was",
        "were",
        "been",
        "have",
        "has",
        "not",
        "but",
        "all",
        "any",
        "can",
        "may",
        "must",
        "should",
        "only",
        "does",
        "did",
        "its",
        "their",
        "our",
        "your",
    }
)


def resolve_panel_personas(
    preset: str = DEFAULT_PANEL_PRESET,
    custom_personas: list[str] | None = None,
) -> list[str]:
    """Resolve ordered reviewer persona IDs from a preset name or explicit persona list."""
    if custom_personas:
        resolved: list[str] = []
        for raw in custom_personas:
            pid = str(raw).strip().lower().replace("-", "_")
            if not pid:
                continue
            if pid not in REVIEWER_PERSONAS:
                raise ValueError(
                    f"Unknown reviewer persona {raw!r}; choose from {sorted(REVIEWER_PERSONAS)}"
                )
            if pid not in resolved:
                resolved.append(pid)
        if not resolved:
            raise ValueError("custom_personas list resolved to empty.")
        return resolved

    p = str(preset or DEFAULT_PANEL_PRESET).strip().lower()
    if p not in PANEL_PRESETS:
        raise ValueError(f"Unknown panel preset {preset!r}; choose from {VALID_PANEL_PRESETS}")
    return list(PANEL_PRESETS[p])


def get_persona_spec(persona_id: str) -> dict[str, Any]:
    pid = str(persona_id).strip().lower().replace("-", "_")
    if pid not in REVIEWER_PERSONAS:
        raise ValueError(
            f"Unknown reviewer persona {persona_id!r}; choose from {sorted(REVIEWER_PERSONAS)}"
        )
    return dict(REVIEWER_PERSONAS[pid])


def render_persona_mandate_md(persona_id: str, *, scope_label: str = "inner_review") -> str:
    """Render the distinct temperament and blind-isolation mandate block for one panelist."""
    spec = get_persona_spec(persona_id)
    lines = [
        f"## Reviewer Persona & Disposition: {spec['name']} (`{spec['persona_id']}`)",
        "",
        f"- **Reviewing Disposition:** {spec['disposition']}",
        f"- **Shared Core Responsibility ({scope_label}):** You share the exact same full-scope substantive audit duties as all parallel panelists (problem scope, literature across all venues/preprints, proofs/theory, baselines/experiments, code/runs, and manuscript alignment). Apply your specific temperament deeply without deferring defects to another persona.",
        "- **Blind Panel Independence:** Do NOT read, inherit, or anchor on any other panelist's draft review, author self-praise, or simulated acceptance score. Form your independent falsification attempts first.",
        "- **Zero Simulated Scores:** Never output simulated numerical ratings or venue acceptance tiers. Set `simulated_score_disallowed: true`.",
        "",
        "### Persona Behavioral Directives",
    ]
    for rule in spec["temperament_rules"]:
        lines.append(f"- {rule}")
    lines.extend(
        [
            "",
            "### Mandatory Pre-Pass Falsification Log",
            "Before issuing `verdict: \"pass\"`, record at least one concrete falsification attempt in `attempted_falsifications` (claim tested, exact edge case/control/check run, expected failure mode, observed outcome, and artifact location). If a decisive check was not performed or an artifact is missing, withhold `pass` and issue `revise`.",
        ]
    )
    return "\n".join(lines)


def _normalize_issue_tokens(text: str) -> set[str]:
    clean = re.sub(r"[^a-z0-9\u4e00-\u9fff]+", " ", text.lower()).strip()
    tokens: set[str] = set()
    for tok in clean.split():
        if len(tok) <= 2 and tok.isascii():
            continue
        if tok in _STOPWORDS:
            continue
        tokens.add(tok)
    return tokens


def _issues_overlap(a: dict[str, Any], b: dict[str, Any]) -> bool:
    """Conservative overlap check used only to link clearly duplicate findings across personas."""
    s_a = str(a.get("summary", "")).strip().lower()
    s_b = str(b.get("summary", "")).strip().lower()
    if not s_a or not s_b:
        return False
    if s_a == s_b:
        return True
    claim_a = a.get("target_claim_id")
    claim_b = b.get("target_claim_id")
    if claim_a and claim_b and claim_a != claim_b:
        return False
    tok_a = _normalize_issue_tokens(s_a)
    tok_b = _normalize_issue_tokens(s_b)
    if not tok_a or not tok_b:
        return False
    inter = len(tok_a & tok_b)
    union = len(tok_a | tok_b)
    return (inter / union) >= 0.72


def synthesize_panel_findings(
    persona_submissions: dict[str, dict[str, Any]],
    *,
    baseline_issues: list[dict[str, Any]] | None = None,
    expected_personas: list[str] | None = None,
    id_prefix: str = "PNL",
    valid_verdicts: set[str] | None = None,
) -> dict[str, Any]:
    """Deterministically merge parallel multi-persona critiques with zero-averaging rules.

    Core invariants:
    1. A concrete blocker or major raised by EVEN ONE persona is NEVER voted down or downgraded.
    2. Overlapping issues merge conservatively, keeping the strictest severity and full persona attribution.
    3. Verdict or severity disagreements across personas are surfaced explicitly, never hidden.
    """
    allowed_verdicts = valid_verdicts or {"pass", "revise", "pivot", "reject"}
    recorded_ids = list(persona_submissions.keys())
    expected = list(expected_personas) if expected_personas is not None else list(recorded_ids)
    missing = [pid for pid in expected if pid not in persona_submissions]

    merged_issues: list[dict[str, Any]] = []
    # Keep baseline (e.g., deterministic pre-audit) issues first
    for base in baseline_issues or []:
        item = dict(base)
        item.setdefault("raised_by_personas", ["deterministic_audit"])
        merged_issues.append(item)

    persona_summaries: list[dict[str, Any]] = []
    combined_strengths: list[str] = []
    attempted_falsifications: list[dict[str, Any]] = []
    verdict_by_persona: dict[str, str] = {}

    next_seq = 1
    for pid, sub in persona_submissions.items():
        sub_issues = list(sub.get("issues") or [])
        sub_strengths = list(sub.get("strengths") or [])
        sub_fals = list(sub.get("attempted_falsifications") or [])
        raw_v = str(sub.get("verdict") or "").strip().lower()

        p_open_blk = sum(
            1 for i in sub_issues if str(i.get("severity", "")).lower() == "blocker" and str(i.get("status", "open")).lower() == "open"
        )
        p_open_maj = sum(
            1 for i in sub_issues if str(i.get("severity", "")).lower() == "major" and str(i.get("status", "open")).lower() == "open"
        )
        p_open_min = sum(
            1 for i in sub_issues if str(i.get("severity", "")).lower() == "minor" and str(i.get("status", "open")).lower() == "open"
        )

        # Enforce hard floor per persona: open blocker/major cannot yield 'pass'
        if raw_v not in allowed_verdicts:
            p_verdict = "revise" if (p_open_blk > 0 or p_open_maj > 0) else "pass"
        elif raw_v == "pass" and (p_open_blk > 0 or p_open_maj > 0):
            p_verdict = "revise"
        else:
            p_verdict = raw_v
        verdict_by_persona[pid] = p_verdict

        for s in sub_strengths:
            s_str = str(s).strip()
            if s_str and s_str not in combined_strengths:
                combined_strengths.append(s_str)

        for f_item in sub_fals:
            if isinstance(f_item, dict):
                entry = dict(f_item)
                entry.setdefault("persona_id", pid)
                attempted_falsifications.append(entry)
            elif isinstance(f_item, str) and f_item.strip():
                attempted_falsifications.append({"persona_id": pid, "detail": f_item.strip()})

        persona_summaries.append(
            {
                "persona_id": pid,
                "persona_name": REVIEWER_PERSONAS.get(pid, {}).get("name", pid),
                "verdict": p_verdict,
                "open_blockers": p_open_blk,
                "open_majors": p_open_maj,
                "open_minors": p_open_min,
                "total_issues": len(sub_issues),
                "attempted_falsifications_count": len(sub_fals),
                "isolation_mode": sub.get("isolation_mode", "unspecified"),
                "execution_mode": sub.get("execution_mode", "unspecified"),
                "summary": str(sub.get("summary") or "").strip(),
                "source_review_file": sub.get("source_review_file"),
            }
        )

        for raw_iss in sub_issues:
            sev = str(raw_iss.get("severity", "major")).lower()
            if sev not in SEVERITY_RANK:
                sev = "major"
            st = str(raw_iss.get("status", "open")).lower()
            if st not in ("open", "resolved", "wontfix_downgraded"):
                st = "open"
            summary_txt = str(raw_iss.get("summary", "")).strip()
            if not summary_txt:
                continue

            matched = None
            for existing in merged_issues:
                # Never collapse deterministic audit errors with persona findings unless text matches
                if _issues_overlap(existing, raw_iss):
                    matched = existing
                    break

            if matched is not None:
                raisers = list(matched.get("raised_by_personas") or [])
                if pid not in raisers:
                    raisers.append(pid)
                matched["raised_by_personas"] = raisers
                # Strictly preserve highest severity (never average down)
                old_sev = str(matched.get("severity", "minor")).lower()
                if SEVERITY_RANK.get(sev, 1) > SEVERITY_RANK.get(old_sev, 1):
                    matched["severity"] = sev
                # Open takes precedence over resolved if another independent persona still flags it
                if st == "open":
                    matched["status"] = "open"
                # Keep richer evidence / recommendation
                new_rec = str(raw_iss.get("recommendation") or "").strip()
                if len(new_rec) > len(str(matched.get("recommendation") or "")):
                    matched["recommendation"] = new_rec
                new_ev = str(raw_iss.get("counterexample_or_evidence") or "").strip()
                if len(new_ev) > len(str(matched.get("counterexample_or_evidence") or "")):
                    matched["counterexample_or_evidence"] = new_ev
                if not matched.get("target_claim_id") and raw_iss.get("target_claim_id"):
                    matched["target_claim_id"] = raw_iss.get("target_claim_id")
            else:
                new_item = dict(raw_iss)
                new_item["issue_id"] = raw_iss.get("issue_id") or f"{id_prefix}-{next_seq:03d}"
                new_item["severity"] = sev
                new_item["status"] = st
                new_item["summary"] = summary_txt
                new_item["raised_by_personas"] = [pid]
                merged_issues.append(new_item)
                next_seq += 1

    # Annotate consensus levels and surface panel disagreements explicitly
    total_recorded = max(1, len(recorded_ids))
    disagreements: list[dict[str, Any]] = []
    unique_critical_preserved = 0

    for iss in merged_issues:
        raisers = [r for r in (iss.get("raised_by_personas") or []) if r != "deterministic_audit"]
        if not raisers:
            iss["consensus_level"] = "deterministic_audit"
        elif len(raisers) >= len(recorded_ids) and len(recorded_ids) > 1:
            iss["consensus_level"] = "unanimous"
        elif len(raisers) > (total_recorded / 2.0) and len(recorded_ids) > 1:
            iss["consensus_level"] = "majority"
        else:
            iss["consensus_level"] = "unique_catch"
            if (
                len(recorded_ids) > 1
                and iss.get("status") == "open"
                and iss.get("severity") in ("blocker", "major")
            ):
                unique_critical_preserved += 1
                disagreements.append(
                    {
                        "type": "unique_severity_catch_preserved",
                        "issue_id": iss.get("issue_id"),
                        "severity": iss.get("severity"),
                        "raised_by": raisers,
                        "missed_by": [p for p in recorded_ids if p not in raisers],
                        "summary": iss.get("summary"),
                        "resolution_rule": "Preserved without dilution (anti-averaging rule: minority evidence-backed defects cannot be voted down).",
                    }
                )

    distinct_verdicts = sorted(set(verdict_by_persona.values()))
    if len(distinct_verdicts) > 1:
        disagreements.insert(
            0,
            {
                "type": "verdict_divergence",
                "verdicts_by_persona": verdict_by_persona,
                "resolution_rule": "Adopted strictest evidence-backed verdict across the panel rather than majority vote.",
            },
        )

    open_blockers = [i for i in merged_issues if i.get("severity") == "blocker" and i.get("status") == "open"]
    open_majors = [i for i in merged_issues if i.get("severity") == "major" and i.get("status") == "open"]
    open_minors = [i for i in merged_issues if i.get("severity") == "minor" and i.get("status") == "open"]

    # Compute anti-averaging meta-verdict
    if open_blockers:
        if any(verdict_by_persona.get(p) == "reject" for p in recorded_ids):
            meta_verdict = "reject"
        elif any(verdict_by_persona.get(p) == "pivot" for p in recorded_ids):
            meta_verdict = "pivot"
        else:
            meta_verdict = "revise"
    elif open_majors:
        meta_verdict = "revise"
    elif any(v in ("reject", "pivot", "revise") for v in verdict_by_persona.values()):
        meta_verdict = "revise"
    elif missing or not recorded_ids:
        meta_verdict = "pending_panel_review"
    else:
        meta_verdict = "pass"

    if not recorded_ids:
        qualitative_status = "pending_panel_review"
    elif missing:
        qualitative_status = "in_progress"
    else:
        qualitative_status = "recorded"

    return {
        "meta_verdict": meta_verdict,
        "qualitative_review_status": qualitative_status,
        "expected_personas": expected,
        "recorded_personas": recorded_ids,
        "missing_personas": missing,
        "persona_summaries": persona_summaries,
        "verdicts_by_persona": verdict_by_persona,
        "disagreements": disagreements,
        "unique_critical_preserved": unique_critical_preserved,
        "issues": merged_issues,
        "strengths": combined_strengths,
        "attempted_falsifications": attempted_falsifications,
        "open_blockers": len(open_blockers),
        "open_majors": len(open_majors),
        "open_minors": len(open_minors),
    }


def format_panel_synthesis_md(synthesis: dict[str, Any]) -> str:
    """Render the Panel Breakdown & Disagreement Matrix in clean Markdown."""
    lines = [
        "## Multi-Persona Review Panel Synthesis",
        "",
        f"- **Qualitative Review Status:** `{synthesis['qualitative_review_status']}` | **Meta-Verdict:** `{synthesis['meta_verdict']}`",
        f"- **Expected Panelists:** `{', '.join(synthesis['expected_personas']) or 'single_referee'}`",
        f"- **Recorded Panelists:** `{', '.join(synthesis['recorded_personas']) or 'none yet'}`",
    ]
    if synthesis.get("missing_personas"):
        lines.append(f"- **Awaiting Panelists:** `{', '.join(synthesis['missing_personas'])}`")
    if synthesis.get("unique_critical_preserved"):
        lines.append(
            f"- **Anti-Averaging Safeguard:** `{synthesis['unique_critical_preserved']}` minority/unique blocker or major defect(s) preserved without vote dilution."
        )

    summaries = synthesis.get("persona_summaries") or []
    if summaries:
        lines.extend(
            [
                "",
                "| Persona | Verdict | Blockers / Majors / Minors | Falsifications | Execution Mode |",
                "| :--- | :---: | :---: | :---: | :--- |",
            ]
        )
        for ps in summaries:
            lines.append(
                f"| **{ps['persona_name']}** (`{ps['persona_id']}`) | `{ps['verdict']}` | "
                f"{ps['open_blockers']} / {ps['open_majors']} / {ps['open_minors']} | "
                f"{ps['attempted_falsifications_count']} | `{ps['execution_mode']}` |"
            )

    disagreements = synthesis.get("disagreements") or []
    if disagreements:
        lines.extend(["", "### Panel Disagreements & Unique Catches (Not Averaged Away)", ""])
        for d in disagreements:
            if d["type"] == "verdict_divergence":
                pairs = ", ".join(f"`{k}`=`{v}`" for k, v in d["verdicts_by_persona"].items())
                lines.append(f"- **Verdict divergence:** {pairs}. _{d['resolution_rule']}_")
            else:
                raised = ", ".join(f"`{p}`" for p in d.get("raised_by", []))
                missed = ", ".join(f"`{p}`" for p in d.get("missed_by", []))
                lines.append(
                    f"- **`{d.get('issue_id')}` (`{d.get('severity')}`)** caught by {raised} "
                    f"(not flagged by {missed}): {d.get('summary')}"
                )
    else:
        lines.extend(["", "- _No inter-persona disagreements recorded._"])

    lines.append("")
    return "\n".join(lines)

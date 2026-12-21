#!/usr/bin/env python3
"""Build context-isolated, stripped handoff packets for blind review & independent verification."""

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

from _common import (  # noqa: E402
    append_event,
    atomic_write_json,
    atomic_write_text,
    load_json,
    read_jsonl,
    resolve_workspace,
    utc_now,
    ws_path,
    ws_rel,
)
from review_personas import (  # noqa: E402
    DEFAULT_PANEL_PRESET,
    REVIEWER_PERSONAS,
    VALID_EXECUTION_MODES,
    VALID_PANEL_PRESETS,
    format_panel_synthesis_md,
    get_persona_spec,
    render_persona_mandate_md,
    resolve_panel_personas,
    synthesize_panel_findings,
)
from run_recorder import RUN_MANIFEST_FILENAME  # noqa: E402

BLIND_ROLES = {"critical_reviewer", "independent_verifier"}
VALID_ROLES = {
    "topic_scout",
    "research_architect",
    "critical_reviewer",
    "theory_researcher",
    "execution_agent",
    "independent_verifier",
    "paper_writer",
    "supervisor",
}

# Field names that represent author self-praise, venue speculation, or persuasion bias
STRIPPED_FIELD_KEYS = {
    "self_assessment",
    "author_self_assessment",
    "simulated_score",
    "predicted_score",
    "expected_score",
    "target_tier",
    "venue_tier_hype",
    "author_confidence",
    "persuasion_notes",
    "selling_points",
    "hype",
    "marketing_pitch",
    "why_accept",
}

# Patterns of author self-praise, venue-tier hype, and simulated reviewer scores
HYPE_PATTERNS = [
    re.compile(r"\b(strong\s+accept|weak\s+accept|borderline\s+accept|clear\s+accept)\b", re.IGNORECASE),
    re.compile(r"\b(oral\s+presentation|oral\s+paper|oral\s+tier|spotlight\s+tier|best\s+paper)\b", re.IGNORECASE),
    re.compile(r"\b(?:score|rating)\s*[:=]?\s*\d+(?:\.\d+)?\s*/\s*10\b", re.IGNORECASE),
    re.compile(r"\b(groundbreaking|breakthrough\s+result|revolutionary|game[- ]changing)\b", re.IGNORECASE),
    re.compile(r"\b(clearly\s+beats\s+sota|decisively\s+outperforms\s+all|obviously\s+holds|guaranteed\s+accept)\b", re.IGNORECASE),
    re.compile(r"\b(elegant\s+and\s+novel|remarkable\s+novelty|compelling\s+oral)\b", re.IGNORECASE),
    re.compile(r"\b(oral|spotlight)\s*/\s*(oral|spotlight|accept)\b", re.IGNORECASE),
]


def strip_bias_from_text(text: str) -> tuple[str, int]:
    """Remove sentences or phrases containing author self-praise or simulated review scores."""
    if not text:
        return text, 0
    stripped_count = 0
    kept_sentences: list[str] = []
    # Split conservatively on sentence/newline boundaries
    chunks = re.split(r"(?<=[.!?])\s+|\n+", text)
    for chunk in chunks:
        c = chunk.strip()
        if not c:
            continue
        matched = any(pat.search(c) for pat in HYPE_PATTERNS)
        if matched:
            stripped_count += 1
        else:
            kept_sentences.append(c)
    return " ".join(kept_sentences).strip(), stripped_count


def sanitize_structure(obj: Any, counter: dict[str, int]) -> Any:
    """Recursively strip author self-praise fields and hype phrases for blind review."""
    if isinstance(obj, dict):
        cleaned: dict[str, Any] = {}
        for k, v in obj.items():
            if k.lower() in STRIPPED_FIELD_KEYS:
                counter["stripped_fields"] += 1
                continue
            cleaned[k] = sanitize_structure(v, counter)
        return cleaned
    if isinstance(obj, list):
        out = []
        for item in obj:
            val = sanitize_structure(item, counter)
            if isinstance(val, str) and not val:
                continue
            out.append(val)
        return out
    if isinstance(obj, str):
        cleaned_str, hits = strip_bias_from_text(obj)
        counter["stripped_phrases"] += hits
        return cleaned_str
    return obj


def _collect_referenced_artifacts(workspace: Path, rel_paths: list[str]) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    seen: set[str] = set()
    for rel in sorted(rel_paths):
        if rel in seen:
            continue
        seen.add(rel)
        full = workspace / rel
        if full.is_file():
            records.append(
                {
                    "path": rel,
                    "exists": True,
                    "size_bytes": full.stat().st_size,
                }
            )
        else:
            records.append({"path": rel, "exists": False, "size_bytes": 0})
    return records


def build_handoff_packet(
    workspace: str | Path,
    role: str,
    round_num: int | None = None,
    extra_artifacts: list[str] | None = None,
    *,
    persona: str | None = None,
    out_dir: Path | None = None,
    packet_stem_override: str | None = None,
    log_event: bool = True,
) -> dict[str, Any]:
    """Assemble a clean, token-efficient handoff packet (.md and .json) for isolated review."""
    if role not in VALID_ROLES:
        raise ValueError(f"Unsupported role {role!r}; choose from {sorted(VALID_ROLES)}")

    persona_spec = get_persona_spec(persona) if persona else None
    persona_id = persona_spec["persona_id"] if persona_spec else None

    ws = Path(workspace).resolve()
    state = load_json(ws_path(ws, "state"))
    rnd = round_num if round_num is not None else int(state.get("round", 0))
    is_blind = role in BLIND_ROLES or persona_id is not None
    strip_counter = {"stripped_fields": 0, "stripped_phrases": 0}

    # Load claims, literature, plans, proofs, recorded runs
    claims = read_jsonl(ws_path(ws, "claims") / "ledger.jsonl")
    literature = read_jsonl(ws_path(ws, "literature") / "ledger.jsonl")

    plans: list[dict[str, Any]] = []
    plans_dir = ws_path(ws, "plans")
    if plans_dir.exists():
        for pf in sorted(plans_dir.glob("*.json")):
            plans.append(load_json(pf))

    recorded_runs: list[dict[str, Any]] = []
    runs_dir = ws_path(ws, "runs")
    runs_prefix = ws_rel(ws, "runs")
    if runs_dir.exists():
        for rdir in sorted(runs_dir.iterdir()):
            if not rdir.is_dir():
                continue
            manifest_path = rdir / RUN_MANIFEST_FILENAME
            if not manifest_path.exists():
                continue
            run_meta = load_json(manifest_path)
            metrics_path = rdir / "metrics.json"
            metrics = load_json(metrics_path) if metrics_path.exists() else None
            recorded_runs.append(
                {
                    "run_id": rdir.name,
                    "run_manifest": f"{runs_prefix}/{rdir.name}/{RUN_MANIFEST_FILENAME}",
                    "status": run_meta.get("status", "completed"),
                    "command": run_meta.get("command", ""),
                    "file_count": run_meta.get("file_count"),
                    "metrics": metrics,
                }
            )

    # Gather artifact paths for reviewer reference
    artifact_paths: list[str] = list(extra_artifacts or [])
    proofs_dir = ws / "proofs"
    if proofs_dir.exists():
        for pf in sorted(proofs_dir.rglob("*")):
            if pf.is_file():
                artifact_paths.append(pf.relative_to(ws).as_posix())
    for c in claims:
        for pa in c.get("proof_artifacts") or []:
            artifact_paths.append(pa)
    for rr in recorded_runs:
        artifact_paths.append(rr["run_manifest"])

    if is_blind:
        claims = sanitize_structure(claims, strip_counter)
        plans = sanitize_structure(plans, strip_counter)
        literature = sanitize_structure(literature, strip_counter)
        recorded_runs = sanitize_structure(recorded_runs, strip_counter)

    referenced_artifacts = _collect_referenced_artifacts(ws, artifact_paths)

    dom_label = state.get("domain_id") or state.get("domain_profile")
    venue_quarantined = role == "topic_scout"
    raw_guides = list(state.get("mode_guides") or [])
    active_guides = (
        [g for g in raw_guides if "references/venues/" not in str(g)]
        if venue_quarantined
        else raw_guides
    )
    exposed_venue = None if venue_quarantined else state.get("venue_id")
    default_stem = f"r{rnd:02d}_{role}_{persona_id}" if persona_id else f"r{rnd:02d}_{role}"
    stem = packet_stem_override or default_stem

    base_instructions = (
        "Act strictly as an adversarial, counterexample-first technical referee. "
        "Do NOT issue simulated acceptance scores or venue-tier predictions. "
        "Audit ONLY the claims, definitions, proof artifacts, literature coverage (must be venue-agnostic across conferences, journals, and preprints), and raw experiment metrics below."
        if is_blind
        else (
            "Execute venue-blind literature scouting strictly from `literature/search/retrieval_brief.md` and `literature/context/research_context.json`. "
            "Target venue context is intentionally quarantined until Stage-2 alignment."
            if venue_quarantined
            else f"Execute role {role!r} strictly against the workspace artifacts listed below."
        )
    )
    if persona_spec:
        base_instructions = (
            f"Persona [{persona_spec['name']} / {persona_id}]: {persona_spec['disposition']} "
            + base_instructions
        )

    packet_body: dict[str, Any] = {
        "schema_version": "1.0",
        "packet_id": stem,
        "project_id": state.get("project_id"),
        "domain_id": dom_label,
        "venue_id": exposed_venue,
        "venue_context_quarantined": venue_quarantined,
        "literature_search_scope": state.get("literature_search_scope") or "all_venues_and_preprints",
        "mode_guides": active_guides,
        "current_state": state.get("current_state"),
        "round": rnd,
        "target_role": role,
        "reviewer_persona": persona_id,
        "reviewer_persona_spec": persona_spec,
        "blind_isolated": is_blind,
        "generated_at": utc_now(),
        "instructions": base_instructions,
        "plans": plans,
        "claims": claims,
        "literature": literature,
        "recorded_runs": recorded_runs,
        "referenced_artifacts": referenced_artifacts,
        "stripping_audit": strip_counter if is_blind else None,
    }

    guides_line = ", ".join(f"`{g}`" for g in active_guides) if active_guides else "_none_"
    lit_scope = packet_body["literature_search_scope"]
    venue_header_line = (
        f"- **Project:** `{state.get('project_id')}` | **Domain:** `{dom_label}` | **Venue Context:** `QUARANTINED (venue-blind retrieval)` | **State:** `{state.get('current_state')}`"
        if venue_quarantined
        else f"- **Project:** `{state.get('project_id')}` | **Domain:** `{dom_label}` | **Venue:** `{exposed_venue or 'generic-preprint'}` | **State:** `{state.get('current_state')}`"
    )
    title_suffix = f" / `{persona_id}`" if persona_id else ""
    md_lines = [
        f"# Handoff Packet: `{role}`{title_suffix} (Round {rnd})",
        "",
        venue_header_line,
        f"- **Packet ID:** `{stem}` | **Blind Review Isolation:** `{is_blind}`"
        + (f" | **Persona:** `{persona_id}`" if persona_id else ""),
        f"- **Literature Search Scope:** `{lit_scope}` (target venue sets rigor & formatting ONLY; always cover all relevant conferences, journals, and preprints)",
        f"- **Active Mode Guides:** {guides_line}",
        "",
        "## Mandate",
        packet_body["instructions"],
        "",
    ]
    if persona_id:
        md_lines.extend([render_persona_mandate_md(persona_id, scope_label=f"inner_{role}"), ""])

    md_lines.append("## Claims Ledger Snapshot")
    if claims:
        for c in claims:
            md_lines.append(
                f"- **{c.get('claim_id')}** (`{c.get('kind')}`, v{c.get('version', 1)}, "
                f"theory=`{c.get('theory_status')}`, exp=`{c.get('experimental_status')}`, "
                f"promo=`{c.get('allowed_in_manuscript_as')}`, stale=`{c.get('stale', False)}`): "
                f"{c.get('statement')}"
            )
    else:
        md_lines.append("- _No claims registered yet._")

    md_lines.extend(["", "## Experiment Runs & Raw Metrics"])
    if recorded_runs:
        for rr in recorded_runs:
            cmd_tag = f" | cmd=`{rr['command']}`" if rr.get("command") else ""
            md_lines.append(
                f"- **`{rr['run_id']}`** (status=`{rr['status']}`{cmd_tag}) | "
                f"metrics=`{json.dumps(rr['metrics'], sort_keys=True)}`"
            )
    else:
        md_lines.append("- _No recorded runs yet._")

    md_lines.extend(["", "## Literature Ledger Snapshot"])
    if literature:
        for lit in literature:
            venue_tag = f" [{lit.get('venue')}]" if lit.get("venue") else ""
            md_lines.append(
                f"- `{lit.get('cite_key')}` ({lit.get('year')}){venue_tag}: {lit.get('title')} "
                f"[status=`{lit.get('verification_status')}`]"
            )
    else:
        md_lines.append("- _No literature entries logged yet._")

    md_lines.extend(["", "## Referenced Artifacts"])
    if referenced_artifacts:
        for art in referenced_artifacts:
            md_lines.append(
                f"- `{art['path']}` | exists=`{art['exists']}` | size_bytes=`{art['size_bytes']}`"
            )
    else:
        md_lines.append("- _No artifact files indexed._")

    md_lines.append("")
    md_text = "\n".join(md_lines)

    handoffs_dir = out_dir if out_dir is not None else ws_path(ws, "handoffs")
    handoffs_dir.mkdir(parents=True, exist_ok=True)
    file_stem = persona_id if (out_dir is not None and persona_id) else stem
    md_path = handoffs_dir / f"{file_stem}.md"
    json_path = handoffs_dir / f"{file_stem}.json"

    atomic_write_text(md_path, md_text)
    atomic_write_json(json_path, packet_body)
    if log_event:
        append_event(
            ws,
            "handoff_built",
            {
                "packet_id": stem,
                "role": role,
                "reviewer_persona": persona_id,
                "round": rnd,
                "blind_isolated": is_blind,
                "md_path": md_path.relative_to(ws).as_posix(),
                "stripping_audit": strip_counter if is_blind else None,
            },
        )

    return {
        "ok": True,
        "packet_id": stem,
        "role": role,
        "reviewer_persona": persona_id,
        "round": rnd,
        "blind_isolated": is_blind,
        "md_path": str(md_path),
        "json_path": str(json_path),
        "stripping_audit": strip_counter if is_blind else None,
    }


def build_review_panel_packets(
    workspace: str | Path,
    *,
    role: str = "critical_reviewer",
    round_num: int | None = None,
    preset: str | None = None,
    personas: list[str] | None = None,
    extra_artifacts: list[str] | None = None,
) -> dict[str, Any]:
    """Generate parallel blind-review handoff packets for distinct reviewer personas.

    Every panelist receives the exact same stripped scientific evidence with a distinct
    reviewing temperament so defects missed by one mindset are caught concurrently.
    """
    if role not in BLIND_ROLES:
        raise ValueError(f"Panel review supports blind roles {sorted(BLIND_ROLES)}, got {role!r}")

    ws = Path(workspace).resolve()
    state = load_json(ws_path(ws, "state"))
    rnd = round_num if round_num is not None else int(state.get("round", 0))
    rr_cfg = state.get("review_revision_config") or {}
    eff_preset = preset or str(rr_cfg.get("panel_preset") or DEFAULT_PANEL_PRESET)
    resolved_personas = resolve_panel_personas(eff_preset, custom_personas=personas)

    if not resolved_personas:
        single = build_handoff_packet(ws, role=role, round_num=rnd, extra_artifacts=extra_artifacts)
        return {
            "ok": True,
            "panel_id": f"r{rnd:02d}_{role}_single",
            "role": role,
            "round": rnd,
            "preset": "single",
            "personas": [],
            "packets": [single],
            "manifest_path": None,
        }

    panel_id = f"r{rnd:02d}_{role}_panel"
    panel_dir = ws_path(ws, "handoffs") / panel_id
    panel_dir.mkdir(parents=True, exist_ok=True)
    reviews_rel = ws_rel(ws, "reviews")
    rev_prefix = "VER" if role == "independent_verifier" else "REV"

    packets: list[dict[str, Any]] = []
    manifest_members: list[dict[str, Any]] = []
    for pid in resolved_personas:
        spec = get_persona_spec(pid)
        pkt_id = f"r{rnd:02d}_{role}_{pid}"
        pkt = build_handoff_packet(
            ws,
            role=role,
            round_num=rnd,
            extra_artifacts=extra_artifacts,
            persona=pid,
            out_dir=panel_dir,
            packet_stem_override=pkt_id,
            log_event=False,
        )
        packets.append(pkt)
        expected_out = f"{reviews_rel}/{rev_prefix}-r{rnd:02d}-{pid}.json"
        manifest_members.append(
            {
                "persona_id": pid,
                "persona_name": spec["name"],
                "claude_agent": spec["claude_agent"],
                "disposition": spec["disposition"],
                "packet_id": pkt["packet_id"],
                "md_path": Path(pkt["md_path"]).relative_to(ws).as_posix(),
                "json_path": Path(pkt["json_path"]).relative_to(ws).as_posix(),
                "expected_review_output": expected_out,
            }
        )

    manifest = {
        "schema_version": "1.0",
        "panel_id": panel_id,
        "role": role,
        "round": rnd,
        "preset": eff_preset if not personas else "custom",
        "personas": resolved_personas,
        "anti_averaging_policy": (
            "All panelists review the exact same bias-stripped evidence independently and in parallel "
            "(L2/L3 isolated subagents or fresh CLI sessions; disclose L0 sequential_role_simulation honestly). "
            "Aggregate via `easyaris handoff aggregate` — never vote down a concrete blocker or major raised by a single persona."
        ),
        "members": manifest_members,
        "aggregate_command": (
            f"easyaris handoff aggregate --workspace {ws} --round {rnd} --files "
            + ",".join(m["expected_review_output"] for m in manifest_members)
        ),
        "generated_at": utc_now(),
    }
    manifest_path = atomic_write_json(panel_dir / "panel_manifest.json", manifest)

    append_event(
        ws,
        "handoff_panel_built",
        {
            "panel_id": panel_id,
            "role": role,
            "round": rnd,
            "preset": manifest["preset"],
            "personas": resolved_personas,
            "manifest_path": manifest_path.relative_to(ws).as_posix(),
        },
    )

    return {
        "ok": True,
        "panel_id": panel_id,
        "role": role,
        "round": rnd,
        "preset": manifest["preset"],
        "personas": resolved_personas,
        "panel_dir": panel_dir.relative_to(ws).as_posix(),
        "manifest_path": manifest_path.relative_to(ws).as_posix(),
        "members": manifest_members,
        "packets": packets,
    }


def aggregate_panel_reviews(
    workspace: str | Path,
    review_files: list[str | Path],
    *,
    round_num: int | None = None,
    review_id: str | None = None,
    expected_personas: list[str] | None = None,
    execution_mode: str = "parallel_isolated_subagents",
) -> dict[str, Any]:
    """Aggregate parallel persona review JSONs into a zero-averaging meta-review record."""
    if not review_files:
        raise ValueError("Provide at least one per-persona review JSON file to aggregate.")
    if execution_mode not in VALID_EXECUTION_MODES:
        raise ValueError(
            f"Invalid execution_mode {execution_mode!r}; choose from {VALID_EXECUTION_MODES}"
        )

    ws = Path(workspace).resolve()
    state = load_json(ws_path(ws, "state"))
    rnd = round_num if round_num is not None else int(state.get("round", 0))

    submissions: dict[str, dict[str, Any]] = {}
    member_files: list[str] = []
    for raw_f in review_files:
        p = Path(raw_f)
        full = p if p.is_absolute() else (ws / p)
        if not full.is_file():
            raise FileNotFoundError(f"Persona review file not found: {full}")
        data = load_json(full)
        rel = full.relative_to(ws).as_posix() if full.is_relative_to(ws) else str(full)
        member_files.append(rel)

        pid = str(data.get("reviewer_persona") or "").strip().lower()
        if not pid:
            # Infer persona from filename if omitted
            stem_low = full.stem.lower()
            for known in REVIEWER_PERSONAS:
                if known in stem_low:
                    pid = known
                    break
        if not pid:
            pid = str(data.get("reviewer_role") or full.stem)

        data_copy = dict(data)
        data_copy.setdefault("execution_mode", execution_mode)
        data_copy["source_review_file"] = rel
        submissions[pid] = data_copy

    synthesis = synthesize_panel_findings(
        submissions,
        expected_personas=expected_personas,
        id_prefix="PNL",
    )

    out_review_id = review_id or f"REV-r{rnd:02d}-panel"
    reviews_dir = ws_path(ws, "reviews")
    reviews_dir.mkdir(parents=True, exist_ok=True)

    meta_record: dict[str, Any] = {
        "schema_version": "1.0",
        "review_id": out_review_id,
        "round": rnd,
        "reviewer_role": "review_panel_meta",
        "isolation_mode": "subagent" if execution_mode == "parallel_isolated_subagents" else "adversarial_reset",
        "execution_mode": execution_mode,
        "simulated_score_disallowed": True,
        "qualitative_review_status": synthesis["qualitative_review_status"],
        "verdict": synthesis["meta_verdict"],
        "panel_members": synthesis["recorded_personas"],
        "expected_personas": synthesis["expected_personas"],
        "missing_personas": synthesis["missing_personas"],
        "persona_summaries": synthesis["persona_summaries"],
        "panel_disagreements": synthesis["disagreements"],
        "unique_critical_preserved": synthesis["unique_critical_preserved"],
        "source_review_files": member_files,
        "strengths": synthesis["strengths"],
        "attempted_falsifications": synthesis["attempted_falsifications"],
        "issues": synthesis["issues"],
        "summary": (
            f"Meta-review synthesis across {len(synthesis['recorded_personas'])} parallel persona(s) "
            f"({', '.join(synthesis['recorded_personas'])}): verdict={synthesis['meta_verdict']}, "
            f"open blockers={synthesis['open_blockers']}, majors={synthesis['open_majors']}, "
            f"minors={synthesis['open_minors']}. Unique critical catches preserved: {synthesis['unique_critical_preserved']}."
        ),
        "created_at": utc_now(),
    }

    out_json = atomic_write_json(reviews_dir / f"{out_review_id}.json", meta_record)
    summary_md = (
        f"# Inner Review Panel Meta-Synthesis — `{out_review_id}` (Round {rnd})\n\n"
        f"- **Execution Mode:** `{execution_mode}`\n"
        f"- **Source Reviews:** {', '.join(f'`{f}`' for f in member_files)}\n\n"
        + format_panel_synthesis_md(synthesis)
    )
    out_md = atomic_write_text(reviews_dir / f"{out_review_id}_summary.md", summary_md)

    append_event(
        ws,
        "handoff_panel_aggregated",
        {
            "review_id": out_review_id,
            "round": rnd,
            "execution_mode": execution_mode,
            "panel_members": synthesis["recorded_personas"],
            "verdict": synthesis["meta_verdict"],
            "open_blockers": synthesis["open_blockers"],
            "open_majors": synthesis["open_majors"],
            "unique_critical_preserved": synthesis["unique_critical_preserved"],
            "review_file": out_json.relative_to(ws).as_posix(),
        },
    )

    return {
        "ok": True,
        "review_id": out_review_id,
        "review_file": out_json.relative_to(ws).as_posix(),
        "summary_file": out_md.relative_to(ws).as_posix(),
        "verdict": synthesis["meta_verdict"],
        "qualitative_review_status": synthesis["qualitative_review_status"],
        "panel_members": synthesis["recorded_personas"],
        "missing_personas": synthesis["missing_personas"],
        "open_blockers": synthesis["open_blockers"],
        "open_majors": synthesis["open_majors"],
        "open_minors": synthesis["open_minors"],
        "unique_critical_preserved": synthesis["unique_critical_preserved"],
        "disagreements": synthesis["disagreements"],
        "record": meta_record,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build context-isolated handoff packets and multi-persona review panels.")
    sub = parser.add_subparsers(dest="action", required=True)

    p_build = sub.add_parser("build", help="Generate .md and .json handoff packet (single role or single persona)")
    p_build.add_argument("-w", "--workspace", default=None, type=Path)
    p_build.add_argument("--role", required=True, choices=sorted(VALID_ROLES))
    p_build.add_argument("--round", type=int, default=None)
    p_build.add_argument("--persona", default=None, choices=sorted(REVIEWER_PERSONAS), help="Optional reviewer disposition persona")
    p_build.add_argument("--artifact", action="append", default=[])

    p_panel = sub.add_parser("panel", help="Generate parallel multi-persona blind-review packets for RED_TEAM or VERIFY")
    p_panel.add_argument("-w", "--workspace", default=None, type=Path)
    p_panel.add_argument("--role", default="critical_reviewer", choices=sorted(BLIND_ROLES))
    p_panel.add_argument("--round", type=int, default=None)
    p_panel.add_argument("--preset", default=None, choices=VALID_PANEL_PRESETS, help="Panel preset: standard (3), deep (4), single")
    p_panel.add_argument("--personas", default=None, help="Comma-separated custom persona IDs overriding --preset")
    p_panel.add_argument("--artifact", action="append", default=[])

    p_agg = sub.add_parser("aggregate", help="Aggregate parallel persona review JSONs into a zero-averaging meta-review")
    p_agg.add_argument("-w", "--workspace", default=None, type=Path)
    p_agg.add_argument("--files", required=True, help="Comma-separated paths to per-persona review JSON files")
    p_agg.add_argument("--round", type=int, default=None)
    p_agg.add_argument("--review-id", default=None, help="Output meta-review ID (default: REV-r<NN>-panel)")
    p_agg.add_argument("--expected-personas", default=None, help="Optional comma-separated expected persona IDs")
    p_agg.add_argument("--execution-mode", default="parallel_isolated_subagents", choices=VALID_EXECUTION_MODES)

    args = parser.parse_args(argv)
    try:
        ws = resolve_workspace(args.workspace, require_existing=True)
        if args.action == "build":
            res = build_handoff_packet(
                workspace=ws,
                role=args.role,
                round_num=args.round,
                extra_artifacts=args.artifact,
                persona=args.persona,
            )
            print(json.dumps(res, indent=2, ensure_ascii=False))
            return 0
        if args.action == "panel":
            custom = [x.strip() for x in args.personas.split(",") if x.strip()] if args.personas else None
            res = build_review_panel_packets(
                workspace=ws,
                role=args.role,
                round_num=args.round,
                preset=args.preset,
                personas=custom,
                extra_artifacts=args.artifact,
            )
            print(json.dumps(res, indent=2, ensure_ascii=False))
            return 0
        if args.action == "aggregate":
            files = [x.strip() for x in args.files.split(",") if x.strip()]
            exp = [x.strip() for x in args.expected_personas.split(",") if x.strip()] if args.expected_personas else None
            res = aggregate_panel_reviews(
                workspace=ws,
                review_files=files,
                round_num=args.round,
                review_id=args.review_id,
                expected_personas=exp,
                execution_mode=args.execution_mode,
            )
            out = {k: v for k, v in res.items() if k != "record"}
            print(json.dumps(out, indent=2, ensure_ascii=False))
            return 0
    except (FileNotFoundError, ValueError) as exc:
        print(json.dumps({"ok": False, "error": str(exc)}, indent=2, ensure_ascii=False), file=sys.stderr)
        return 1
    return 1


if __name__ == "__main__":
    raise SystemExit(main())

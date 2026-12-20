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
    utc_now,
    ws_path,
    ws_rel,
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
) -> dict[str, Any]:
    """Assemble a clean, token-efficient handoff packet (.md and .json) for isolated review."""
    if role not in VALID_ROLES:
        raise ValueError(f"Unsupported role {role!r}; choose from {sorted(VALID_ROLES)}")

    ws = Path(workspace).resolve()
    state = load_json(ws_path(ws, "state"))
    rnd = round_num if round_num is not None else int(state.get("round", 0))
    is_blind = role in BLIND_ROLES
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
    stem = f"r{rnd:02d}_{role}"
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
        "blind_isolated": is_blind,
        "generated_at": utc_now(),
        "instructions": (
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
        ),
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
    md_lines = [
        f"# Handoff Packet: `{role}` (Round {rnd})",
        "",
        venue_header_line,
        f"- **Packet ID:** `{stem}` | **Blind Review Isolation:** `{is_blind}`",
        f"- **Literature Search Scope:** `{lit_scope}` (target venue sets rigor & formatting ONLY; always cover all relevant conferences, journals, and preprints)",
        f"- **Active Mode Guides:** {guides_line}",
        "",
        "## Mandate",
        packet_body["instructions"],
        "",
        "## Claims Ledger Snapshot",
    ]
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

    handoffs_dir = ws_path(ws, "handoffs")
    handoffs_dir.mkdir(parents=True, exist_ok=True)
    md_path = handoffs_dir / f"{stem}.md"
    json_path = handoffs_dir / f"{stem}.json"

    atomic_write_text(md_path, md_text)
    atomic_write_json(json_path, packet_body)
    append_event(
        ws,
        "handoff_built",
        {
            "packet_id": stem,
            "role": role,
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
        "round": rnd,
        "blind_isolated": is_blind,
        "md_path": str(md_path),
        "json_path": str(json_path),
        "stripping_audit": strip_counter if is_blind else None,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build context-isolated handoff packets.")
    sub = parser.add_subparsers(dest="action", required=True)

    p_build = sub.add_parser("build", help="Generate .md and .json handoff packet")
    p_build.add_argument("--workspace", required=True, type=Path)
    p_build.add_argument("--role", required=True, choices=sorted(VALID_ROLES))
    p_build.add_argument("--round", type=int, default=None)
    p_build.add_argument("--artifact", action="append", default=[])

    args = parser.parse_args(argv)
    if args.action == "build":
        res = build_handoff_packet(
            workspace=args.workspace,
            role=args.role,
            round_num=args.round,
            extra_artifacts=args.artifact,
        )
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())

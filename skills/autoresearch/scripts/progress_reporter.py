#!/usr/bin/env python3
"""Human-readable stage progress/deliverables reporter and structured human review controller.

Commands:
  - `report`: Inspect current stage progress, budgets, gates, branches, deliverables, and blockers
              in concise Markdown (default) or JSON (`--json`), optionally saving to `checkpoints/`.
  - `review`: Record structured human review feedback into `reviews/HUMAN_REV-*.json` and
              optionally approve, request revision, pause, or backtrack to an earlier stage.

Python 3.10+ standard library only.
"""

from __future__ import annotations

import argparse
import json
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
    detect_workspace_layout,
    load_json,
    read_jsonl,
    resolve_workspace,
    utc_now,
    ws_path,
    ws_rel,
)
from ledger_validator import validate_workspace  # noqa: E402
from state_manager import (  # noqa: E402
    ALLOWED_TRANSITIONS,
    STATES,
    BudgetExhaustedError,
    GateBlockedError,
    get_resume_summary,
    load_state,
    record_decision,
    save_state,
    transition_state,
    write_checkpoint,
)


def _list_rel_files(base: Path, subdir: str, limit: int = 20) -> list[str]:
    target = base / subdir
    if not target.exists():
        return []
    files = sorted(
        p.relative_to(base).as_posix()
        for p in target.rglob("*")
        if p.is_file() and not p.name.startswith(".") and "__pycache__" not in p.parts
    )
    return files[:limit]


def build_progress_report(workspace: str | Path) -> dict[str, Any]:
    """Assemble a unified, deterministic progress and deliverables report for a workspace."""
    ws = Path(workspace).resolve()
    layout = detect_workspace_layout(ws)
    state = load_state(ws)
    resume = get_resume_summary(ws)
    audit = validate_workspace(ws, propagate_stale=False)

    cur = state["current_state"]
    stage_idx = STATES.index(cur) if cur in STATES else 0
    total_stages = len(STATES)
    progress_pct = round(((stage_idx + 1) / total_stages) * 100)

    # Literature summary
    lit_entries = read_jsonl(ws_path(ws, "literature", layout=layout) / "ledger.jsonl")
    lit_by_status: dict[str, int] = {}
    for item in lit_entries:
        st = str(item.get("verification_status", "unknown"))
        lit_by_status[st] = lit_by_status.get(st, 0) + 1

    # Claims summary
    claims = read_jsonl(ws_path(ws, "claims", layout=layout) / "ledger.jsonl")
    claims_summary: list[dict[str, Any]] = []
    for c in claims:
        claims_summary.append(
            {
                "claim_id": c.get("claim_id"),
                "kind": c.get("kind"),
                "theory_status": c.get("theory_status"),
                "experimental_status": c.get("experimental_status"),
                "allowed_in_manuscript_as": c.get("allowed_in_manuscript_as"),
                "stale": bool(c.get("stale", False)),
                "statement": str(c.get("statement", ""))[:120],
            }
        )

    # Tracks detail
    tracks_detail: list[dict[str, Any]] = []
    tracks_file = ws_path(ws, "tracks", layout=layout) / "tracks.json"
    if tracks_file.exists():
        treg = load_json(tracks_file)
        for trk in treg.get("tracks", []):
            tracks_detail.append(
                {
                    "track_id": trk.get("track_id"),
                    "title": trk.get("title"),
                    "status": trk.get("status"),
                    "overall_score": trk.get("overall_score"),
                    "prune_reason": trk.get("prune_reason"),
                }
            )

    # Reviews & human feedback
    reviews_summary: list[dict[str, Any]] = []
    reviews_dir = ws_path(ws, "reviews", layout=layout)
    if reviews_dir.exists():
        for rf in sorted(reviews_dir.glob("*.json")):
            try:
                rv = load_json(rf)
            except Exception:
                continue
            reviews_summary.append(
                {
                    "review_id": rv.get("review_id", rf.stem),
                    "file": rf.relative_to(ws).as_posix(),
                    "round": rv.get("round"),
                    "reviewer_role": rv.get("reviewer_role"),
                    "verdict": rv.get("verdict"),
                    "open_issues": sum(
                        1 for iss in (rv.get("issues") or []) if iss.get("status") == "open"
                    ),
                    "summary": str(rv.get("summary", ""))[:140],
                }
            )

    # Runs inventory
    runs_summary: list[dict[str, Any]] = []
    runs_dir = ws_path(ws, "runs", layout=layout)
    invalid_set = set(audit["runs"]["invalid_runs"])
    if runs_dir.exists():
        for child in sorted(runs_dir.iterdir()):
            if child.is_dir():
                recorded = (child / "run_manifest.json").is_file()
                runs_summary.append(
                    {
                        "run_id": child.name,
                        "recorded": recorded,
                        "valid": recorded and child.name not in invalid_set,
                    }
                )

    env_p = ws_path(ws, "environment", layout=layout)
    env_cap = load_json(env_p) if env_p.exists() else {}
    loop_file = ws_path(ws, "revisions", layout=layout) / "loop_state.json"
    loop_info = load_json(loop_file) if loop_file.is_file() else None
    rr_cfg = state.get("review_revision_config") or {"default_rounds": 5, "review_mode": "internal"}
    hygiene = audit.get("hygiene") or {"layout_version": layout, "clean": True, "warnings": []}

    return {
        "schema_version": "1.0",
        "generated_at": utc_now(),
        "workspace": str(ws),
        "layout_version": layout,
        "project_id": state["project_id"],
        "title": state.get("title", state["project_id"]),
        "stage": {
            "current": cur,
            "index": stage_idx + 1,
            "total": total_stages,
            "progress_percent": progress_pct,
            "round": state.get("round", 0),
            "paused": bool(state.get("paused", False)),
            "pause_reason": state.get("pause_reason"),
            "stop_reason": state.get("stop_reason"),
            "terminal_outcome": state.get("terminal_outcome"),
            "allowed_next_states": sorted(ALLOWED_TRANSITIONS[cur]),
            "history_count": len(state.get("history", [])),
        },
        "configuration": {
            "entry_mode": state.get("entry_mode"),
            "oversight_mode": state.get("mode"),
            "progression_mode": state.get("progression_mode"),
            "domain_id": state.get("domain_id"),
            "direction_hint": state.get("direction_hint"),
            "venue_id": state.get("venue_id"),
            "template": state.get("template"),
            "workspace_venv_ready": bool(
                env_cap.get("workspace_venv", {}).get("exists", False)
            ),
            "review_revision_default_rounds": rr_cfg.get("default_rounds", 5),
        },
        "budget": resume["budget"],
        "gates": state.get("gates", {}),
        "tracks": tracks_detail,
        "review_loop": (
            {
                "loop_id": loop_info.get("loop_id"),
                "status": loop_info.get("status"),
                "current_round": loop_info.get("current_round"),
                "max_rounds": loop_info.get("max_rounds"),
                "rounds_remaining": loop_info.get("rounds_remaining"),
                "awaiting_user_decision": bool(loop_info.get("awaiting_user_after_round", False)),
            }
            if isinstance(loop_info, dict)
            else None
        ),
        "deliverables": {
            "literature_count": len(lit_entries),
            "literature_by_status": lit_by_status,
            "claims_count": len(claims),
            "claims": claims_summary,
            "proofs": _list_rel_files(ws, ws_rel(ws, "proofs", layout=layout)),
            "runs": runs_summary,
            "reviews": reviews_summary,
            "revisions": _list_rel_files(ws, ws_rel(ws, "revisions", layout=layout)),
            "decisions": _list_rel_files(ws, ws_rel(ws, "decisions", layout=layout)),
            "checkpoints": _list_rel_files(ws, ws_rel(ws, "checkpoints", layout=layout)),
            "manuscript": _list_rel_files(ws, ws_rel(ws, "manuscript", layout=layout)),
            "release": _list_rel_files(ws, ws_rel(ws, "release", layout=layout)),
        },
        "hygiene": {
            "layout_version": hygiene.get("layout_version", layout),
            "clean": bool(hygiene.get("clean", True)),
            "visible_root_dir_count": hygiene.get("visible_root_dir_count"),
            "warnings": hygiene.get("warnings", []),
        },
        "health": {
            "audit_ok": bool(audit["ok"]),
            "open_blockers": audit["reviews"]["open_blockers"],
            "stale_claims": audit["claims"]["stale_claims"],
            "unverified_theorem_promotions": audit["claims"]["unverified_theorem_promotions"],
            "invalid_runs": audit["runs"]["invalid_runs"],
            "errors": audit["errors"],
            "warnings": audit["warnings"],
        },
        "recommended_next_action": resume["recommended_next_action"],
    }


def format_progress_markdown(report: dict[str, Any]) -> str:
    """Render a concise, human-readable Markdown progress and deliverables review sheet."""
    st = report["stage"]
    cfg = report["configuration"]
    bud = report["budget"]
    deliv = report["deliverables"]
    health = report["health"]
    hyg = report.get("hygiene") or {}

    cur = st["current"]
    cur_idx = st["index"] - 1
    bar_parts = []
    for idx, name in enumerate(STATES):
        if idx < cur_idx:
            bar_parts.append(f"[x] {name}")
        elif idx == cur_idx:
            bar_parts.append(f"[*] {name}")
        else:
            bar_parts.append(f"[ ] {name}")

    lines: list[str] = [
        f"# EasyARIS Progress & Deliverables Report — {report['title']}",
        "",
        f"- **Workspace:** `{report['workspace']}` (layout `v{report.get('layout_version', '2.0')}` | hygiene=`{'clean' if hyg.get('clean', True) else 'needs tidy'}`)",
        f"- **Project ID:** `{report['project_id']}` | **Generated:** `{report['generated_at']}`",
        f"- **Stage:** `{cur}` ({st['index']}/{st['total']}, {st['progress_percent']}%) | **Round:** `{st['round']}` | **Paused:** `{st['paused']}`",
    ]
    if st.get("pause_reason"):
        lines.append(f"- **Pause Reason:** {st['pause_reason']}")
    if st.get("terminal_outcome"):
        lines.append(f"- **Terminal Outcome:** `{st['terminal_outcome']}`")

    tmpl = cfg.get("template")
    tmpl_str = f"`{tmpl.get('status')}` ({tmpl.get('source')})" if isinstance(tmpl, dict) else "`none`"
    lines.extend(
        [
            f"- **Modes:** `entry={cfg.get('entry_mode')}` | `oversight={cfg.get('oversight_mode')}` | `progression={cfg.get('progression_mode')}`",
            f"- **Domain / Venue:** `{cfg.get('domain_id')}` / `{cfg.get('venue_id') or 'generic-preprint'}` | **Template:** {tmpl_str} | **Workspace `.venv`:** `{cfg.get('workspace_venv_ready')}`",
            "",
            "## Workflow Progress",
            "",
            "```text",
            " -> ".join(bar_parts[:6]),
            " -> ".join(bar_parts[6:]),
            "```",
            "",
            "## Budget & Quality Gates",
            "",
            f"- **Remaining Budget:** rounds=`{bud['rounds_remaining']}`, wall_seconds=`{bud['wall_seconds_remaining']:.0f}`, execution_runs=`{bud['execution_runs_remaining']}`",
            "- **Gates:** " + ", ".join(f"`{k}={v}`" for k, v in report["gates"].items()),
            "",
            "## Deliverables Snapshot",
            "",
            f"- **Literature:** {deliv['literature_count']} entries ({deliv['literature_by_status'] or 'none'})",
            f"- **Claims:** {deliv['claims_count']} entries (stale: {len(health['stale_claims'])}, unverified theorem promotions: {len(health['unverified_theorem_promotions'])})",
            f"- **Proofs:** {len(deliv['proofs'])} file(s)" + (f" — {', '.join(deliv['proofs'][:5])}" if deliv["proofs"] else ""),
            f"- **Runs:** {len(deliv['runs'])} dir(s) (recorded: {sum(1 for r in deliv['runs'] if r['recorded'])}, invalid: {len(health['invalid_runs'])})",
            f"- **Reviews:** {len(deliv['reviews'])} file(s) (open blockers: {len(health['open_blockers'])}) | **Revisions:** {len(deliv.get('revisions', []))} file(s)",
            f"- **Manuscript:** {len(deliv['manuscript'])} file(s)" + (f" — {', '.join(deliv['manuscript'][:5])}" if deliv["manuscript"] else ""),
            f"- **Checkpoints:** {len(deliv['checkpoints'])} file(s) | **Release:** {len(deliv['release'])} file(s)",
        ]
    )
    rl = report.get("review_loop")
    if isinstance(rl, dict):
        lines.append(
            f"- **Review/Revision Loop:** `{rl['loop_id']}` | status=`{rl['status']}` | "
            f"round=`{rl['current_round']}/{rl['max_rounds']}` (remaining=`{rl['rounds_remaining']}`, "
            f"awaiting_user=`{rl['awaiting_user_decision']}`)"
        )

    if report["tracks"]:
        lines.extend(["", "## Research Branches", ""])
        lines.append("| Track | Status | Score | Title |")
        lines.append("| :--- | :--- | :--- | :--- |")
        for t in report["tracks"]:
            score = "-" if t["overall_score"] is None else str(t["overall_score"])
            lines.append(f"| `{t['track_id']}` | `{t['status']}` | {score} | {t['title']} |")

    if deliv["claims"]:
        lines.extend(["", "## Claims Overview", ""])
        lines.append("| ID | Kind | Theory | Experimental | Manuscript | Stale |")
        lines.append("| :--- | :--- | :--- | :--- | :--- | :--- |")
        for c in deliv["claims"][:15]:
            lines.append(
                f"| `{c['claim_id']}` | `{c['kind']}` | `{c['theory_status']}` | "
                f"`{c['experimental_status']}` | `{c['allowed_in_manuscript_as']}` | `{c['stale']}` |"
            )

    if deliv["reviews"]:
        lines.extend(["", "## Reviews & Human Feedback", ""])
        for rv in deliv["reviews"][-8:]:
            lines.append(
                f"- `{rv['review_id']}` (`{rv['reviewer_role']}`, verdict=`{rv['verdict']}`, open_issues=`{rv['open_issues']}`): {rv['summary']}"
            )

    lines.extend(["", "## Health & Next Action", ""])
    if health["open_blockers"]:
        for blk in health["open_blockers"]:
            lines.append(f"- **BLOCKER** `{blk['review_id']}/{blk['issue_id']}`: {blk['summary']}")
    if health["errors"]:
        for err in health["errors"][:8]:
            lines.append(f"- **ERROR:** {err}")
    if not health["open_blockers"] and not health["errors"]:
        lines.append("- **Audit status:** clean (no blockers or schema errors)")
    lines.append(f"- **Allowed Next States:** `{st['allowed_next_states']}`")
    lines.append(f"- **Recommended Next Action:** {report['recommended_next_action']}")
    lines.append("")
    return "\n".join(lines)


def _next_human_review_id(reviews_dir: Path) -> str:
    reviews_dir.mkdir(parents=True, exist_ok=True)
    existing = sorted(reviews_dir.glob("HUMAN_REV-*.json"))
    seq = len(existing) + 1
    while (reviews_dir / f"HUMAN_REV-{seq:03d}.json").exists():
        seq += 1
    return f"HUMAN_REV-{seq:03d}"


def record_human_review(
    workspace: str | Path,
    note: str,
    *,
    action: str = "note",
    severity: str = "major",
    to_state: str | None = None,
    claim_id: str | None = None,
) -> dict[str, Any]:
    """Persist structured human stage review feedback and optionally approve, pause, revise, or backtrack."""
    valid_actions = ("note", "approve", "revise", "pause", "backtrack")
    if action not in valid_actions:
        raise ValueError(f"Invalid review action {action!r}; choose from {valid_actions}")
    if severity not in ("blocker", "major", "minor"):
        raise ValueError(f"Invalid severity {severity!r}; choose from blocker, major, minor")
    if action == "backtrack" and not to_state:
        raise ValueError("--action backtrack requires --to <STATE>")

    ws = Path(workspace).resolve()
    state = load_state(ws)
    cur_state = state["current_state"]
    reviews_dir = ws_path(ws, "reviews")
    review_id = _next_human_review_id(reviews_dir)

    if action == "approve":
        verdict = "pass"
        issues: list[dict[str, Any]] = []
    elif action == "note":
        verdict = "pass"
        issues = [
            {
                "issue_id": f"HISS-{review_id[-3:]}",
                "severity": "minor",
                "category": "human_guidance",
                "target_claim_id": claim_id,
                "summary": note,
                "status": "resolved",
            }
        ]
    elif action == "backtrack":
        verdict = "pivot" if to_state in ("SCOUT", "SPECIFY") else "revise"
        issues = [
            {
                "issue_id": f"HISS-{review_id[-3:]}",
                "severity": severity,
                "category": "human_backtrack",
                "target_claim_id": claim_id,
                "summary": note,
                "status": "open",
            }
        ]
    else:  # revise or pause
        verdict = "revise"
        issues = [
            {
                "issue_id": f"HISS-{review_id[-3:]}",
                "severity": severity,
                "category": "human_review",
                "target_claim_id": claim_id,
                "summary": note,
                "status": "open",
            }
        ]

    review_record: dict[str, Any] = {
        "schema_version": "1.0",
        "review_id": review_id,
        "round": state.get("round", 0),
        "stage": cur_state,
        "target_artifact": claim_id or f"stage:{cur_state}",
        "reviewer_role": "human_researcher",
        "isolation_mode": "human",
        "simulated_score_disallowed": True,
        "verdict": verdict,
        "action": action,
        "issues": issues,
        "summary": note,
        "created_at": utc_now(),
    }
    rev_path = atomic_write_json(reviews_dir / f"{review_id}.json", review_record)
    append_event(
        ws,
        "human_review_recorded",
        {
            "review_id": review_id,
            "stage": cur_state,
            "action": action,
            "severity": severity,
            "to_state": to_state,
            "claim_id": claim_id,
            "summary": note,
        },
    )

    transitioned_to: str | None = None
    decision_id: str | None = None
    paused = bool(state.get("paused", False))

    if action == "approve" and paused:
        state["paused"] = False
        state["pause_reason"] = None
        save_state(ws, state)
        append_event(ws, "workflow_unpaused", {"by": review_id})
        paused = False
    elif action == "pause":
        state["paused"] = True
        state["pause_reason"] = note
        save_state(ws, state)
        append_event(ws, "workflow_paused", {"reason": note, "by": review_id})
        paused = True
    elif action == "backtrack":
        assert to_state is not None
        decision_id = f"DEC-{review_id}"
        dec_type = (
            "pivot_topic"
            if to_state == "SCOUT"
            else ("narrow_scope" if to_state == "SPECIFY" else "revise")
        )
        record_decision(
            ws,
            decision_id=decision_id,
            decision_type=dec_type,
            rationale=f"Human review ({review_id}): {note}",
            to_state=to_state,
            affected_claims=[claim_id] if claim_id else [],
            evidence_refs=[rev_path.relative_to(ws).as_posix()],
        )
        updated = transition_state(ws, to_state=to_state, note=f"Human backtrack ({review_id}): {note}")
        transitioned_to = updated["current_state"]

    next_hint = (
        f"Resumed after human approval ({review_id})."
        if action == "approve"
        else (
            f"Backtracked to {transitioned_to} per human review ({review_id})."
            if transitioned_to
            else (
                f"Paused awaiting further human direction ({review_id})."
                if action == "pause"
                else f"Address human feedback ({review_id}) in current stage."
            )
        )
    )
    cp_path = write_checkpoint(
        ws,
        summary_lines=[f"Human review `{review_id}` ({action}): {note}"],
        next_action=next_hint,
    )

    return {
        "ok": True,
        "review_id": review_id,
        "review_file": rev_path.relative_to(ws).as_posix(),
        "checkpoint": cp_path.relative_to(ws).as_posix(),
        "stage": transitioned_to or cur_state,
        "action": action,
        "verdict": verdict,
        "paused": paused,
        "decision_id": decision_id,
        "transitioned_to": transitioned_to,
    }


def main_report(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Display or save a human-readable progress and deliverables report."
    )
    parser.add_argument("workspace_pos", nargs="?", default=None, help="Optional workspace path (auto-detected if omitted)")
    parser.add_argument("-w", "--workspace", dest="workspace_opt", default=None, help="Target workspace path")
    parser.add_argument("--json", dest="as_json", action="store_true", help="Print structured JSON instead of Markdown")
    parser.add_argument("--save", action="store_true", help="Save Markdown report to checkpoints/REPORT_latest.md")
    parser.add_argument("--out", type=Path, default=None, help="Write report output to a specific file path")
    args = parser.parse_args(argv)

    try:
        ws = resolve_workspace(args.workspace_opt or args.workspace_pos, require_existing=True)
    except FileNotFoundError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    report = build_progress_report(ws)
    md = format_progress_markdown(report)

    if args.save:
        atomic_write_text(ws_path(ws, "checkpoints") / "REPORT_latest.md", md)
    if args.out is not None:
        if args.as_json:
            atomic_write_json(args.out, report)
        else:
            atomic_write_text(args.out, md)

    if args.as_json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(md)
    return 0


def main_review(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Record structured human review feedback and optionally approve, revise, pause, or backtrack."
    )
    parser.add_argument("note", help="Human review comment, approval note, or revision instruction")
    parser.add_argument("-w", "--workspace", default=None, help="Target workspace path (auto-detected if omitted)")
    parser.add_argument(
        "-a",
        "--action",
        default="note",
        choices=("note", "approve", "revise", "pause", "backtrack"),
        help="Review action (default: note)",
    )
    parser.add_argument(
        "--severity",
        default="major",
        choices=("blocker", "major", "minor"),
        help="Issue severity for revise/pause/backtrack (default: major)",
    )
    parser.add_argument("--to", dest="to_state", default=None, choices=STATES, help="Target state for --action backtrack")
    parser.add_argument("--claim", dest="claim_id", default=None, help="Optional claim ID (e.g. CLM-001)")
    args = parser.parse_args(argv)

    try:
        ws = resolve_workspace(args.workspace, require_existing=True)
        res = record_human_review(
            ws,
            note=args.note,
            action=args.action,
            severity=args.severity,
            to_state=args.to_state,
            claim_id=args.claim_id,
        )
    except (FileNotFoundError, ValueError, GateBlockedError, BudgetExhaustedError) as exc:
        print(json.dumps({"ok": False, "error": str(exc)}, indent=2, ensure_ascii=False), file=sys.stderr)
        return 1

    print(json.dumps(res, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main_report())

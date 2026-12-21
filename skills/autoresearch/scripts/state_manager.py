#!/usr/bin/env python3
"""Atomic state-machine controller, budget tracker, hard-gate blocker, and resume engine."""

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
    VALID_ENTRY_MODES,
    VALID_MODES,
    VALID_PROGRESSION_MODES,
    append_event,
    atomic_write_json,
    atomic_write_text,
    detect_workspace_layout,
    load_json,
    resolve_workspace,
    utc_now,
    ws_path,
)
from catalog_manager import load_catalog  # noqa: E402
from ledger_validator import VALID_DECISION_TYPES, validate_workspace  # noqa: E402

STATES = (
    "INIT",
    "SCOUT",
    "SELECT",
    "SPECIFY",
    "RED_TEAM",
    "EXECUTE",
    "VERIFY",
    "DECIDE",
    "WRITE_MODULAR",
    "POLISH_WHOLE",
    "PACKAGE",
    "STOP",
)

ALLOWED_TRANSITIONS: dict[str, set[str]] = {
    "INIT": {"SCOUT", "STOP"},
    "SCOUT": {"SELECT", "STOP"},
    "SELECT": {"SPECIFY", "SCOUT", "STOP"},
    "SPECIFY": {"RED_TEAM", "SELECT", "SCOUT", "STOP"},
    "RED_TEAM": {"EXECUTE", "SPECIFY", "SCOUT", "DECIDE", "STOP"},
    "EXECUTE": {"VERIFY", "DECIDE", "STOP"},
    "VERIFY": {"DECIDE", "EXECUTE", "STOP"},
    "DECIDE": {"WRITE_MODULAR", "EXECUTE", "SPECIFY", "SCOUT", "PACKAGE", "STOP"},
    "WRITE_MODULAR": {"POLISH_WHOLE", "VERIFY", "DECIDE", "STOP"},
    "POLISH_WHOLE": {"PACKAGE", "WRITE_MODULAR", "DECIDE", "STOP"},
    "PACKAGE": {"STOP"},
    "STOP": set(),
}

VALID_GATE_VALUES = {"pending", "pass", "conditional", "fail", "pending_red_team"}


class GateBlockedError(RuntimeError):
    """Raised when a hard scientific-integrity gate blocks a state transition."""

    def __init__(self, message: str, blockers: list[str]) -> None:
        super().__init__(message)
        self.blockers = blockers


class BudgetExhaustedError(RuntimeError):
    """Raised when round, wall-clock, or run budgets are exhausted."""


def load_state(workspace: str | Path) -> dict[str, Any]:
    ws = Path(workspace).resolve()
    state_path = ws_path(ws, "state")
    if not state_path.exists():
        raise FileNotFoundError(f"Workspace state file not found in {ws} (checked .autoresearch/state.json and state.json)")
    return load_json(state_path)


def save_state(workspace: str | Path, state: dict[str, Any]) -> Path:
    ws = Path(workspace).resolve()
    state["updated_at"] = utc_now()
    return atomic_write_json(ws_path(ws, "state"), state)


def check_budget_status(state: dict[str, Any]) -> dict[str, Any]:
    budget = state.get("budget", {})
    exhausted_reasons: list[str] = []

    rounds_used = budget.get("rounds_used", 0)
    max_rounds = budget.get("max_rounds", 12)
    if rounds_used >= max_rounds:
        exhausted_reasons.append(f"rounds_used ({rounds_used}) >= max_rounds ({max_rounds})")

    wall_used = float(budget.get("wall_seconds_used", 0.0))
    max_wall = float(budget.get("max_wall_seconds", 14400))
    if wall_used >= max_wall:
        exhausted_reasons.append(
            f"wall_seconds_used ({wall_used:.1f}) >= max_wall_seconds ({max_wall:.1f})"
        )

    runs_used = budget.get("execution_runs_used", 0)
    max_runs = budget.get("max_execution_runs", 25)
    if runs_used >= max_runs:
        exhausted_reasons.append(
            f"execution_runs_used ({runs_used}) >= max_execution_runs ({max_runs})"
        )

    return {
        "exhausted": len(exhausted_reasons) > 0,
        "reasons": exhausted_reasons,
        "rounds_remaining": max(0, max_rounds - rounds_used),
        "wall_seconds_remaining": max(0.0, max_wall - wall_used),
        "execution_runs_remaining": max(0, max_runs - runs_used),
        "tokens_used": budget.get("tokens_used", "unknown"),
        "cost_usd": budget.get("cost_usd", "unknown"),
    }


def evaluate_hard_gates(
    workspace: str | Path,
    target_state: str,
    outcome: str | None = None,
) -> list[str]:
    """Evaluate deterministic hard gates before entering WRITE_MODULAR or PACKAGE."""
    if target_state not in ("WRITE_MODULAR", "PACKAGE"):
        return []

    ws = Path(workspace).resolve()
    audit = validate_workspace(ws, propagate_stale=False)
    blockers: list[str] = []

    # Incomplete or broken experiment runs ALWAYS block regardless of outcome
    for run_id in audit["runs"]["invalid_runs"]:
        blockers.append(f"Incomplete or broken experiment run detected: runs/{run_id}")

    # Schema or citation integrity errors block verified writing/packaging
    for err in audit["errors"]:
        blockers.append(f"Validation error: {err}")

    # Unverified theorem/proposition/lemma/corollary promotion ALWAYS blocks
    # (Simulated scores like "Oral / Strong Accept" NEVER waive this check.)
    for item in audit["claims"]["unverified_theorem_promotions"]:
        blockers.append(f"Unverified theorem promotion: {item['reason']}")

    # Non-verified wrap-up outcomes (honest negative_result or incomplete_budget_stop)
    # are permitted to enter PACKAGE so negative/partial work can be released transparently,
    # PROVIDED no unverified theorem is still promoted and no recorded run is broken.
    is_honest_early_package = (
        target_state == "PACKAGE"
        and outcome in ("negative_result", "incomplete_budget_stop")
    )

    if not is_honest_early_package:
        for blk in audit["reviews"]["open_blockers"]:
            blockers.append(
                f"Open blocker review issue {blk['review_id']}/{blk['issue_id']}: {blk['summary']}"
            )
        for stale_cid in audit["claims"]["stale_claims"]:
            blockers.append(
                f"Unresolved stale claim {stale_cid}; re-verify or downgrade before proceeding"
            )
        # Also catch unpropagated upstream drift in claims
        for warn in audit["claims"]["warnings"]:
            if "out of sync with upstream" in warn:
                blockers.append(warn)

    return blockers


def transition_state(
    workspace: str | Path,
    to_state: str,
    note: str = "",
    increment_round: bool = False,
    add_wall_seconds: float = 0.0,
    outcome: str | None = None,
    stop_reason: str | None = None,
) -> dict[str, Any]:
    """Atomically transition the workspace state machine while enforcing budgets & hard gates."""
    if to_state not in STATES:
        raise ValueError(f"Unknown state {to_state!r}; valid states: {STATES}")

    ws = Path(workspace).resolve()
    state = load_state(ws)
    cur = state["current_state"]

    if to_state not in ALLOWED_TRANSITIONS[cur]:
        raise ValueError(
            f"Invalid state transition {cur!r} -> {to_state!r}. "
            f"Allowed from {cur!r}: {sorted(ALLOWED_TRANSITIONS[cur])}"
        )

    # Update elapsed time before checking budget
    if add_wall_seconds > 0:
        state["budget"]["wall_seconds_used"] = round(
            float(state["budget"].get("wall_seconds_used", 0.0)) + float(add_wall_seconds), 3
        )

    # Enforce budget exhaustion for non-wrap-up transitions
    budget_info = check_budget_status(state)
    wrap_up_states = {"DECIDE", "PACKAGE", "STOP"}
    if budget_info["exhausted"] and to_state not in wrap_up_states:
        state["stop_reason"] = "budget_exhausted"
        save_state(ws, state)
        append_event(
            ws,
            "budget_exhausted_block",
            {"attempted_to_state": to_state, "reasons": budget_info["reasons"]},
        )
        raise BudgetExhaustedError(
            f"Budget exhausted ({'; '.join(budget_info['reasons'])}); "
            "transition to DECIDE, PACKAGE (--outcome incomplete_budget_stop), or STOP."
        )

    # Enforce hard scientific-integrity gates
    blockers = evaluate_hard_gates(ws, to_state, outcome=outcome)
    if blockers:
        append_event(
            ws,
            "transition_blocked_by_gate",
            {"from_state": cur, "to_state": to_state, "blockers": blockers},
        )
        raise GateBlockedError(
            f"Hard gate blocked transition {cur} -> {to_state} ({len(blockers)} blocker(s)):\n"
            + "\n".join(f"  - {b}" for b in blockers),
            blockers=blockers,
        )

    if increment_round:
        state["round"] = int(state.get("round", 0)) + 1
        state["budget"]["rounds_used"] = int(state["budget"].get("rounds_used", 0)) + 1

    now = utc_now()
    state["previous_state"] = cur
    state["current_state"] = to_state
    state["paused"] = False
    state["pause_reason"] = None
    if outcome is not None:
        state["terminal_outcome"] = outcome
    if stop_reason is not None:
        state["stop_reason"] = stop_reason
    elif to_state == "STOP" and budget_info["exhausted"] and not state.get("stop_reason"):
        state["stop_reason"] = "budget_exhausted"

    state.setdefault("history", []).append(
        {
            "timestamp": now,
            "from_state": cur,
            "to_state": to_state,
            "round": state["round"],
            "note": note,
        }
    )
    save_state(ws, state)
    append_event(
        ws,
        "state_transition",
        {
            "from_state": cur,
            "to_state": to_state,
            "round": state["round"],
            "note": note,
            "outcome": outcome,
        },
    )
    return state


def record_decision(
    workspace: str | Path,
    decision_id: str,
    decision_type: str,
    rationale: str,
    to_state: str | None = None,
    affected_claims: list[str] | None = None,
    evidence_refs: list[str] | None = None,
    human_approval_required: bool = False,
    human_approved: bool | None = None,
) -> dict[str, Any]:
    """Write a structured decision record into decisions/<decision_id>.json."""
    if decision_type not in VALID_DECISION_TYPES:
        raise ValueError(f"Invalid decision_type {decision_type!r}; choose from {sorted(VALID_DECISION_TYPES)}")
    ws = Path(workspace).resolve()
    state = load_state(ws)
    record: dict[str, Any] = {
        "schema_version": "1.0",
        "decision_id": decision_id,
        "round": state["round"],
        "from_state": state["current_state"],
        "to_state": to_state or state["current_state"],
        "decision_type": decision_type,
        "rationale": rationale,
        "affected_claims": affected_claims or [],
        "evidence_refs": evidence_refs or [],
        "human_approval_required": human_approval_required,
        "human_approved": human_approved,
        "created_at": utc_now(),
    }
    out_path = ws_path(ws, "decisions") / f"{decision_id}.json"
    atomic_write_json(out_path, record)
    append_event(ws, "decision_recorded", {"decision_id": decision_id, "decision_type": decision_type})
    return record


def write_checkpoint(
    workspace: str | Path,
    summary_lines: list[str],
    next_action: str,
) -> Path:
    """Write a concise human-readable checkpoint markdown file under process/checkpoints/ (or v1 checkpoints/)."""
    ws = Path(workspace).resolve()
    state = load_state(ws)
    rnd = state["round"]
    cp_name = f"CP_r{rnd:02d}_{state['current_state'].lower()}.md"
    cp_path = ws_path(ws, "checkpoints") / cp_name
    budget = state["budget"]
    gates = state["gates"]

    lines = [
        f"# Checkpoint: Round {rnd} ({state['current_state']})",
        "",
        f"- **Project:** `{state['project_id']}` | **Domain:** `{state.get('domain_id') or state.get('domain_profile', 'unspecified')}` | **Venue:** `{state.get('venue_id') or 'generic-preprint'}`",
        f"- **Modes:** entry=`{state.get('entry_mode', 'domain-driven')}` | oversight=`{state['mode']}` | progression=`{state.get('progression_mode', 'adaptive')}` | paused=`{state['paused']}`",
        f"- **Budget:** rounds `{budget['rounds_used']}/{budget['max_rounds']}`, "
        f"runs `{budget['execution_runs_used']}/{budget['max_execution_runs']}`, "
        f"wall `{budget['wall_seconds_used']:.1f}s/{budget['max_wall_seconds']}s`, "
        f"tokens `{budget.get('tokens_used', 'unknown')}`",
        "",
        "## Gate Summary",
    ]
    for k, v in gates.items():
        lines.append(f"- `{k}`: `{v}`")
    lines.extend(["", "## Milestone Summary"])
    for item in summary_lines or ["No additional notes recorded."]:
        lines.append(f"- {item}")
    lines.extend(["", "## Next Step", f"- {next_action}", ""])
    atomic_write_text(cp_path, "\n".join(lines))

    rel = cp_path.relative_to(ws).as_posix()
    if rel not in state.setdefault("checkpoints", []):
        state["checkpoints"].append(rel)
    save_state(ws, state)
    append_event(ws, "checkpoint_written", {"checkpoint": rel, "state": state["current_state"]})
    return cp_path


def get_resume_summary(workspace: str | Path) -> dict[str, Any]:
    """Compute a deterministic resume report for interrupted CLI/IDE sessions."""
    ws = Path(workspace).resolve()
    state = load_state(ws)
    audit = validate_workspace(ws, propagate_stale=False)
    budget_info = check_budget_status(state)

    tracks_summary = None
    tracks_file = ws_path(ws, "tracks") / "tracks.json"
    if tracks_file.exists():
        treg = load_json(tracks_file)
        tracks_summary = {
            "progression_mode": treg.get("progression_mode"),
            "primary_track_id": treg.get("primary_track_id"),
            "total_tracks": len(treg.get("tracks", [])),
            "active_or_promoted": sum(
                1 for t in treg.get("tracks", []) if t.get("status") in ("active", "promoted")
            ),
            "pruned": sum(1 for t in treg.get("tracks", []) if t.get("status") == "pruned"),
        }

    cur = state["current_state"]
    if cur == "STOP":
        recommendation = "Workflow has terminated cleanly. Inspect release/ for deliverables."
    elif state.get("paused"):
        recommendation = (
            f"Workflow is paused ({state.get('pause_reason')}). "
            "Collect user input, then run `state unpause`."
        )
    elif budget_info["exhausted"]:
        recommendation = (
            "Budget exhausted. Record a stop_budget decision, run `release`, and transition to STOP."
        )
    elif audit["runs"]["invalid_runs"]:
        recommendation = (
            f"Incomplete or broken experiment run(s) detected: {audit['runs']['invalid_runs']}. "
            "Check run outputs and manifests before continuing."
        )
    elif audit["claims"]["stale_claims"]:
        recommendation = (
            f"Resolve stale claim(s) {audit['claims']['stale_claims']} before advancing to WRITE_MODULAR."
        )
    elif audit["reviews"]["open_blockers"]:
        recommendation = (
            f"Resolve {len(audit['reviews']['open_blockers'])} open blocker issue(s) "
            "or downgrade affected claims honestly."
        )
    elif (
        cur == "INIT"
        and (state.get("custom_domain_auto_created") or state.get("custom_venue_auto_created"))
    ):
        recommendation = (
            "Auto-customized domain/venue guide(s) were scaffolded in INIT. Review and enrich "
            f"the active guide(s) in {state.get('mode_guides', [])}, then transition to SCOUT."
        )
    else:
        allowed = sorted(ALLOWED_TRANSITIONS[cur])
        recommendation = f"Continue from state {cur}. Valid next transitions: {allowed}."

    return {
        "workspace": str(ws),
        "project_id": state["project_id"],
        "current_state": cur,
        "round": state["round"],
        "entry_mode": state.get("entry_mode", "domain-driven"),
        "mode": state["mode"],
        "progression_mode": state.get("progression_mode", "adaptive"),
        "domain_id": state.get("domain_id") or state.get("domain_profile"),
        "domain_in_catalog": state.get("domain_in_catalog", True),
        "custom_domain_auto_created": state.get("custom_domain_auto_created", False),
        "direction_hint": state.get("direction_hint"),
        "venue_id": state.get("venue_id"),
        "venue_in_catalog": state.get("venue_in_catalog", True),
        "custom_venue_auto_created": state.get("custom_venue_auto_created", False),
        "custom_registry_dir": state.get("custom_registry_dir"),
        "mode_guides": state.get("mode_guides", []),
        "paused": state.get("paused", False),
        "pause_reason": state.get("pause_reason"),
        "stop_reason": state.get("stop_reason"),
        "terminal_outcome": state.get("terminal_outcome"),
        "budget": budget_info,
        "gates": state.get("gates", {}),
        "tracks": tracks_summary,
        "open_blockers_count": len(audit["reviews"]["open_blockers"]),
        "stale_claims": audit["claims"]["stale_claims"],
        "invalid_runs": audit["runs"]["invalid_runs"],
        "allowed_next_states": sorted(ALLOWED_TRANSITIONS[cur]),
        "recommended_next_action": recommendation,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Manage autoresearch workspace state machine.")
    sub = parser.add_subparsers(dest="action", required=True)

    p_status = sub.add_parser("status", help="Show current state.json")
    p_status.add_argument("--workspace", required=True, type=Path)

    p_resume = sub.add_parser("resume", help="Compute crash-safe resume summary")
    p_resume.add_argument("--workspace", required=True, type=Path)

    p_trans = sub.add_parser("transition", help="Transition to a new state with gate checks")
    p_trans.add_argument("--workspace", required=True, type=Path)
    p_trans.add_argument("--to", required=True, choices=STATES)
    p_trans.add_argument("--note", default="")
    p_trans.add_argument("--increment-round", action="store_true")
    p_trans.add_argument("--add-wall-seconds", type=float, default=0.0)
    p_trans.add_argument(
        "--outcome",
        default=None,
        choices=("verified_draft", "negative_result", "incomplete_budget_stop"),
    )
    p_trans.add_argument("--stop-reason", default=None)

    p_pause = sub.add_parser("pause", help="Pause workflow for human input")
    p_pause.add_argument("--workspace", required=True, type=Path)
    p_pause.add_argument("--reason", required=True)

    p_unpause = sub.add_parser("unpause", help="Clear pause flag")
    p_unpause.add_argument("--workspace", required=True, type=Path)

    p_gate = sub.add_parser("set-gate", help="Update a quality gate status")
    p_gate.add_argument("--workspace", required=True, type=Path)
    p_gate.add_argument("--gate", required=True)
    p_gate.add_argument("--value", required=True, choices=sorted(VALID_GATE_VALUES))

    p_run = sub.add_parser("record-run", help="Record execution run count and elapsed wall seconds")
    p_run.add_argument("--workspace", required=True, type=Path)
    p_run.add_argument("--wall-seconds", type=float, default=0.0)
    p_run.add_argument("--runs", type=int, default=1)

    p_dec = sub.add_parser("decide", help="Record a structured decision record")
    p_dec.add_argument("--workspace", required=True, type=Path)
    p_dec.add_argument("--decision-id", required=True)
    p_dec.add_argument("--type", required=True, choices=sorted(VALID_DECISION_TYPES))
    p_dec.add_argument("--rationale", required=True)
    p_dec.add_argument("--to", default=None, choices=STATES)
    p_dec.add_argument("--claim", action="append", default=[])
    p_dec.add_argument("--evidence", action="append", default=[])

    p_cp = sub.add_parser("checkpoint", help="Write a human-readable checkpoint markdown file")
    p_cp.add_argument("--workspace", required=True, type=Path)
    p_cp.add_argument("--summary", action="append", default=[])
    p_cp.add_argument("--next-action", required=True)

    args = parser.parse_args(argv)

    if args.action == "status":
        print(json.dumps(load_state(args.workspace), indent=2, ensure_ascii=False))
        return 0

    if args.action == "resume":
        print(json.dumps(get_resume_summary(args.workspace), indent=2, ensure_ascii=False))
        return 0

    if args.action == "transition":
        try:
            updated = transition_state(
                args.workspace,
                to_state=args.to,
                note=args.note,
                increment_round=args.increment_round,
                add_wall_seconds=args.add_wall_seconds,
                outcome=args.outcome,
                stop_reason=args.stop_reason,
            )
            print(json.dumps(updated, indent=2, ensure_ascii=False))
            return 0
        except (GateBlockedError, BudgetExhaustedError, ValueError) as exc:
            print(json.dumps({"ok": False, "error": str(exc)}, indent=2), file=sys.stderr)
            return 1

    if args.action == "pause":
        state = load_state(args.workspace)
        state["paused"] = True
        state["pause_reason"] = args.reason
        save_state(args.workspace, state)
        append_event(args.workspace, "workflow_paused", {"reason": args.reason})
        print(json.dumps({"ok": True, "paused": True, "reason": args.reason}, indent=2))
        return 0

    if args.action == "unpause":
        state = load_state(args.workspace)
        state["paused"] = False
        state["pause_reason"] = None
        save_state(args.workspace, state)
        append_event(args.workspace, "workflow_unpaused", {})
        print(json.dumps({"ok": True, "paused": False}, indent=2))
        return 0

    if args.action == "set-gate":
        state = load_state(args.workspace)
        if args.gate not in state.get("gates", {}):
            print(f"Unknown gate: {args.gate}", file=sys.stderr)
            return 1
        state["gates"][args.gate] = args.value
        save_state(args.workspace, state)
        append_event(args.workspace, "gate_updated", {"gate": args.gate, "value": args.value})
        print(json.dumps({"ok": True, "gate": args.gate, "value": args.value}, indent=2))
        return 0

    if args.action == "record-run":
        state = load_state(args.workspace)
        state["budget"]["execution_runs_used"] = int(
            state["budget"].get("execution_runs_used", 0)
        ) + args.runs
        state["budget"]["wall_seconds_used"] = round(
            float(state["budget"].get("wall_seconds_used", 0.0)) + args.wall_seconds, 3
        )
        save_state(args.workspace, state)
        append_event(
            args.workspace,
            "execution_recorded",
            {"runs_added": args.runs, "wall_seconds_added": args.wall_seconds},
        )
        print(json.dumps(state["budget"], indent=2))
        return 0

    if args.action == "decide":
        rec = record_decision(
            args.workspace,
            decision_id=args.decision_id,
            decision_type=args.type,
            rationale=args.rationale,
            to_state=args.to,
            affected_claims=args.claim,
            evidence_refs=args.evidence,
        )
        print(json.dumps(rec, indent=2, ensure_ascii=False))
        return 0

    if args.action == "checkpoint":
        cp = write_checkpoint(args.workspace, summary_lines=args.summary, next_action=args.next_action)
        print(json.dumps({"ok": True, "checkpoint": str(cp)}, indent=2))
        return 0

    return 1


def _resolve_workspace_custom_dir(ws: Path, state: dict[str, Any]) -> Path | None:
    rel = state.get("custom_registry_dir")
    if not rel:
        return None
    p = Path(rel)
    if not p.is_absolute():
        p = (ws / p).resolve()
    return p if p.exists() else None


def _format_guide_ref_for_ws(guide_path: str, is_custom: bool, custom_dir: Path | None, ws: Path) -> str:
    if not is_custom or custom_dir is None:
        return guide_path
    abs_guide = (custom_dir / guide_path).resolve()
    try:
        return abs_guide.relative_to(ws).as_posix()
    except ValueError:
        return str(abs_guide)


def _sync_research_yaml_scalars(ws: Path, updates: dict[str, Any]) -> None:
    """Update matching top-level or nested budget scalar lines in research.yaml if present."""
    yaml_path = ws / "research.yaml"
    if not yaml_path.is_file() or not updates:
        return
    lines = yaml_path.read_text(encoding="utf-8").splitlines()
    new_lines: list[str] = []
    in_budgets = False
    for line in lines:
        stripped = line.strip()
        if line and not line.startswith(" ") and stripped.endswith(":"):
            in_budgets = stripped == "budgets:"
            new_lines.append(line)
            continue
        if in_budgets and line.startswith("  ") and ":" in stripped:
            key = stripped.split(":", 1)[0].strip()
            budget_key = f"budgets.{key}"
            if budget_key in updates:
                new_lines.append(f"  {key}: {updates[budget_key]}")
                continue
        if not line.startswith(" ") and ":" in stripped:
            key = stripped.split(":", 1)[0].strip()
            if key in updates:
                val = updates[key]
                val_str = "null" if val is None else str(val)
                new_lines.append(f"{key}: {val_str}")
                continue
        new_lines.append(line)
    atomic_write_text(yaml_path, "\n".join(new_lines) + "\n")


def get_workspace_config(workspace: str | Path) -> dict[str, Any]:
    """Return the active workspace parameters (modes, domain/venue, budgets, and review loop rounds)."""
    ws = Path(workspace).resolve()
    state = load_state(ws)
    budget = state.get("budget") or {}
    rr_cfg = state.get("review_revision_config") or {}
    max_wall = int(budget.get("max_wall_seconds", 14400))

    page_limit = state.get("page_limit")
    if page_limit is None and (ws / "research.yaml").is_file():
        m = re.search(r"(?m)^page_limit:\s*(\d+)\s*$", (ws / "research.yaml").read_text(encoding="utf-8"))
        if m:
            page_limit = int(m.group(1))

    active_loop = None
    loop_file = ws_path(ws, "revisions") / "loop_state.json"
    if loop_file.is_file():
        try:
            loop = load_json(loop_file)
            if loop.get("status") in ("running", "awaiting_user_decision"):
                active_loop = {
                    "loop_id": loop.get("loop_id"),
                    "status": loop.get("status"),
                    "current_round": loop.get("current_round"),
                    "max_rounds": loop.get("max_rounds"),
                    "rounds_remaining": loop.get("rounds_remaining"),
                }
        except Exception:
            active_loop = None

    return {
        "workspace": str(ws),
        "layout_version": detect_workspace_layout(ws),
        "project_id": state.get("project_id"),
        "current_state": state.get("current_state"),
        "entry_mode": state.get("entry_mode"),
        "mode": state.get("mode"),
        "progression_mode": state.get("progression_mode"),
        "domain_id": state.get("domain_id"),
        "venue_id": state.get("venue_id"),
        "target_venue": state.get("target_venue") or state.get("venue_id") or "generic-preprint",
        "page_limit": page_limit,
        "review_rounds": int(rr_cfg.get("default_rounds", 5)),
        "review_panel": str(rr_cfg.get("panel_preset", "standard")),
        "max_rounds": int(budget.get("max_rounds", 12)),
        "max_wall_seconds": max_wall,
        "max_hours": round(max_wall / 3600.0, 2),
        "max_execution_runs": int(budget.get("max_execution_runs", 25)),
        "mode_guides": list(state.get("mode_guides") or []),
        "active_review_loop": active_loop,
    }


def update_workspace_config(
    workspace: str | Path,
    *,
    review_rounds: int | None = None,
    review_panel: str | None = None,
    max_rounds: int | None = None,
    max_wall_seconds: int | None = None,
    max_hours: float | None = None,
    max_execution_runs: int | None = None,
    entry_mode: str | None = None,
    mode: str | None = None,
    progression_mode: str | None = None,
    domain_id: str | None = None,
    venue_id: str | None = None,
    page_limit: int | None = None,
) -> dict[str, Any]:
    """Atomically update workspace parameters and sync state.json, tracks.json, loop_state.json, and research.yaml."""
    ws = Path(workspace).resolve()
    state = load_state(ws)
    changed: dict[str, dict[str, Any]] = {}
    yaml_updates: dict[str, Any] = {}
    notes: list[str] = []

    if max_hours is not None and max_wall_seconds is not None:
        raise ValueError("Pass either --max-hours or --max-wall-seconds, not both.")
    if max_hours is not None:
        if max_hours <= 0:
            raise ValueError("max_hours must be > 0")
        max_wall_seconds = int(round(max_hours * 3600))

    if review_rounds is not None:
        if review_rounds < 1 or review_rounds > 50:
            raise ValueError("review_rounds must be between 1 and 50")
        rr_cfg = state.setdefault(
            "review_revision_config",
            {"default_rounds": 5, "panel_preset": "standard", "review_mode": "internal", "require_user_continue_each_round": True},
        )
        old_val = int(rr_cfg.get("default_rounds", 5))
        rr_cfg["default_rounds"] = int(review_rounds)
        changed["review_rounds"] = {"from": old_val, "to": int(review_rounds)}

        # Also sync an active review/revision loop when the new cap is >= current round
        loop_file = ws_path(ws, "revisions") / "loop_state.json"
        if loop_file.is_file():
            loop = load_json(loop_file)
            if loop.get("status") in ("running", "awaiting_user_decision"):
                cur_r = int(loop.get("current_round", 0))
                if int(review_rounds) >= cur_r:
                    loop["max_rounds"] = int(review_rounds)
                    loop["rounds_remaining"] = max(0, int(review_rounds) - cur_r)
                    loop["updated_at"] = utc_now()
                    atomic_write_json(loop_file, loop)
                    notes.append(
                        f"Active loop {loop.get('loop_id')} updated to max_rounds={review_rounds} "
                        f"(rounds_remaining={loop['rounds_remaining']})."
                    )
                else:
                    notes.append(
                        f"Workspace default review_rounds set to {review_rounds}; active loop "
                        f"{loop.get('loop_id')} is already on round {cur_r} and was left unchanged."
                    )

    if review_panel is not None:
        from review_personas import VALID_PANEL_PRESETS  # local import avoids import-order fragility

        if review_panel not in VALID_PANEL_PRESETS:
            raise ValueError(f"Unsupported review_panel {review_panel!r}; choose from {VALID_PANEL_PRESETS}")
        rr_cfg = state.setdefault(
            "review_revision_config",
            {"default_rounds": 5, "panel_preset": "standard", "review_mode": "internal", "require_user_continue_each_round": True},
        )
        old_panel = str(rr_cfg.get("panel_preset", "standard"))
        rr_cfg["panel_preset"] = review_panel
        changed["review_panel"] = {"from": old_panel, "to": review_panel}

    budget = state.setdefault("budget", {})
    if max_rounds is not None:
        if max_rounds < 1:
            raise ValueError("max_rounds must be >= 1")
        old_val = int(budget.get("max_rounds", 12))
        budget["max_rounds"] = int(max_rounds)
        changed["max_rounds"] = {"from": old_val, "to": int(max_rounds)}
        yaml_updates["budgets.max_rounds"] = int(max_rounds)

    if max_wall_seconds is not None:
        if max_wall_seconds < 60:
            raise ValueError("max_wall_seconds must be >= 60")
        old_val = int(budget.get("max_wall_seconds", 14400))
        budget["max_wall_seconds"] = int(max_wall_seconds)
        changed["max_wall_seconds"] = {"from": old_val, "to": int(max_wall_seconds)}
        yaml_updates["budgets.max_wall_seconds"] = int(max_wall_seconds)

    if max_execution_runs is not None:
        if max_execution_runs < 1:
            raise ValueError("max_execution_runs must be >= 1")
        old_val = int(budget.get("max_execution_runs", 25))
        budget["max_execution_runs"] = int(max_execution_runs)
        changed["max_execution_runs"] = {"from": old_val, "to": int(max_execution_runs)}
        yaml_updates["budgets.max_execution_runs"] = int(max_execution_runs)

    if entry_mode is not None:
        if entry_mode not in VALID_ENTRY_MODES:
            raise ValueError(f"Unsupported entry_mode {entry_mode!r}; choose from {VALID_ENTRY_MODES}")
        old_val = state.get("entry_mode")
        state["entry_mode"] = entry_mode
        changed["entry_mode"] = {"from": old_val, "to": entry_mode}
        yaml_updates["entry_mode"] = entry_mode

    if mode is not None:
        if mode not in VALID_MODES:
            raise ValueError(f"Unsupported mode {mode!r}; choose from {VALID_MODES}")
        old_val = state.get("mode")
        state["mode"] = mode
        changed["mode"] = {"from": old_val, "to": mode}
        yaml_updates["mode"] = mode

    if progression_mode is not None:
        if progression_mode not in VALID_PROGRESSION_MODES:
            raise ValueError(
                f"Unsupported progression_mode {progression_mode!r}; choose from {VALID_PROGRESSION_MODES}"
            )
        old_val = state.get("progression_mode")
        state["progression_mode"] = progression_mode
        changed["progression_mode"] = {"from": old_val, "to": progression_mode}
        yaml_updates["progression_mode"] = progression_mode
        tracks_file = ws_path(ws, "tracks") / "tracks.json"
        if tracks_file.is_file():
            treg = load_json(tracks_file)
            treg["progression_mode"] = progression_mode
            treg["updated_at"] = utc_now()
            atomic_write_json(tracks_file, treg)

    if domain_id is not None or venue_id is not None:
        custom_dir = _resolve_workspace_custom_dir(ws, state)
        cat = load_catalog(custom_dir=custom_dir)

        resolved_domain = domain_id if domain_id is not None else state.get("domain_id")
        resolved_venue = venue_id if venue_id is not None else state.get("venue_id")

        if venue_id is not None:
            if venue_id not in cat["venues"]:
                raise ValueError(f"Unknown venue {venue_id!r}. Run `easyaris catalog list-venues`.")
            v_obj = cat["venues"][venue_id]
            if domain_id is None and v_obj.get("domain_id") in cat["domains"]:
                resolved_domain = v_obj["domain_id"]
        else:
            v_obj = cat["venues"].get(resolved_venue) if resolved_venue else None

        if resolved_domain not in cat["domains"]:
            raise ValueError(f"Unknown domain {resolved_domain!r}. Run `easyaris catalog list-domains`.")
        d_obj = cat["domains"][resolved_domain]

        if resolved_domain != state.get("domain_id"):
            changed["domain_id"] = {"from": state.get("domain_id"), "to": resolved_domain}
            state["domain_id"] = resolved_domain
            yaml_updates["domain_id"] = resolved_domain

        if venue_id is not None:
            if resolved_venue != state.get("venue_id"):
                changed["venue_id"] = {"from": state.get("venue_id"), "to": resolved_venue}
            state["venue_id"] = resolved_venue
            state["target_venue"] = resolved_venue
            yaml_updates["venue_id"] = resolved_venue
            yaml_updates["target_venue"] = resolved_venue
            if page_limit is None and v_obj and v_obj.get("typical_page_limit"):
                old_pl = state.get("page_limit")
                state["page_limit"] = int(v_obj["typical_page_limit"])
                changed["page_limit"] = {"from": old_pl, "to": state["page_limit"]}
                yaml_updates["page_limit"] = state["page_limit"]

        guides = [
            "references/usage-modes.md",
            _format_guide_ref_for_ws(
                d_obj["guide_path"],
                d_obj.get("source") == "custom" and custom_dir is not None,
                custom_dir,
                ws,
            ),
        ]
        if v_obj:
            v_ref = _format_guide_ref_for_ws(
                v_obj["guide_path"],
                v_obj.get("source") == "custom" and custom_dir is not None,
                custom_dir,
                ws,
            )
            if v_ref not in guides:
                guides.append(v_ref)
        state["mode_guides"] = guides

    if page_limit is not None:
        if page_limit < 1:
            raise ValueError("page_limit must be >= 1")
        old_val = state.get("page_limit")
        state["page_limit"] = int(page_limit)
        changed["page_limit"] = {"from": old_val, "to": int(page_limit)}
        yaml_updates["page_limit"] = int(page_limit)

    if changed:
        save_state(ws, state)
        _sync_research_yaml_scalars(ws, yaml_updates)
        append_event(ws, "workspace_config_updated", {"changed": changed})

    return {
        "ok": True,
        "workspace": str(ws),
        "changed": changed,
        "notes": notes,
        "config": get_workspace_config(ws),
    }


def format_workspace_config(cfg: dict[str, Any], changed: dict[str, Any] | None = None, notes: list[str] | None = None) -> str:
    lines = [
        f"# EasyARIS Workspace Configuration — `{cfg.get('project_id')}`",
        "",
        f"- **Workspace:** `{cfg['workspace']}` (stage: `{cfg.get('current_state')}`)",
        f"- **Research Starting Point (`entry_mode`):** `{cfg.get('entry_mode')}`",
        f"- **Oversight Mode (`mode`):** `{cfg.get('mode')}`",
        f"- **Progression Strategy (`progression_mode`):** `{cfg.get('progression_mode')}`",
        f"- **Domain / Venue:** `{cfg.get('domain_id')}` / `{cfg.get('venue_id') or cfg.get('target_venue')}` (page limit: `{cfg.get('page_limit')}`)",
        f"- **Review–Revision Default Rounds (`--review-rounds`):** `{cfg.get('review_rounds')}` | **Review Panel (`--review-panel`):** `{cfg.get('review_panel', 'standard')}`",
        f"- **Workflow Budget:** `max_rounds={cfg.get('max_rounds')}` | `max_execution_runs={cfg.get('max_execution_runs')}` | `max_wall_seconds={cfg.get('max_wall_seconds')}` ({cfg.get('max_hours')}h)",
    ]
    if cfg.get("active_review_loop"):
        lp = cfg["active_review_loop"]
        lines.append(
            f"- **Active Review Loop:** `{lp['loop_id']}` — Round `{lp['current_round']}/{lp['max_rounds']}` "
            f"(remaining: `{lp['rounds_remaining']}`, status: `{lp['status']}`)"
        )
    if changed:
        lines.extend(["", "**Updated:**"])
        for k, diff in changed.items():
            lines.append(f"- `{k}`: `{diff['from']}` -> `{diff['to']}`")
    if notes:
        lines.extend(["", "**Notes:**"])
        for n in notes:
            lines.append(f"- {n}")
    lines.append("")
    return "\n".join(lines)


def main_config(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="easyaris config",
        description="View or update workspace parameters (review rounds, review panel preset, budget limits, modes, domain/venue, page limit).",
    )
    parser.add_argument("workspace_pos", nargs="?", default=None, help="Optional workspace directory (auto-detected if omitted)")
    parser.add_argument("-w", "--workspace", dest="workspace_opt", default=None, help="Workspace directory")
    parser.add_argument("--review-rounds", "--default-review-rounds", dest="review_rounds", type=int, default=None, help="Default Review–Revision Loop rounds (1-50, default: 5)")
    parser.add_argument("--review-panel", dest="review_panel", default=None, choices=("standard", "deep", "single"), help="Default parallel multi-persona review panel preset: standard (3), deep (4), single")
    parser.add_argument("--max-rounds", type=int, default=None, help="Maximum research workflow rounds (default: 12)")
    parser.add_argument("--max-runs", "--max-execution-runs", dest="max_runs", type=int, default=None, help="Maximum experiment execution runs (default: 25)")
    parser.add_argument("--max-wall-seconds", type=int, default=None, help="Maximum wall-clock budget in seconds (default: 14400)")
    parser.add_argument("--max-hours", type=float, default=None, help="Maximum wall-clock budget in hours (convenience alias for --max-wall-seconds)")
    parser.add_argument("--mode", default=None, choices=VALID_MODES, help="Human oversight mode")
    parser.add_argument("--entry-mode", default=None, choices=VALID_ENTRY_MODES, help="Research starting point")
    parser.add_argument("--progression", dest="progression_mode", default=None, choices=VALID_PROGRESSION_MODES, help="Idea progression strategy")
    parser.add_argument("--domain", dest="domain_id", default=None, help="Domain ID (24 built-in or custom)")
    parser.add_argument("--venue", dest="venue_id", default=None, help="Target conference/journal venue ID")
    parser.add_argument("--page-limit", type=int, default=None, help="Target manuscript page limit")
    parser.add_argument("--json", dest="as_json", action="store_true", help="Print structured JSON output")
    args = parser.parse_args(argv)

    try:
        ws = resolve_workspace(args.workspace_opt or args.workspace_pos, require_existing=True)
        has_updates = any(
            v is not None
            for v in (
                args.review_rounds,
                args.review_panel,
                args.max_rounds,
                args.max_runs,
                args.max_wall_seconds,
                args.max_hours,
                args.mode,
                args.entry_mode,
                args.progression_mode,
                args.domain_id,
                args.venue_id,
                args.page_limit,
            )
        )
        if has_updates:
            res = update_workspace_config(
                ws,
                review_rounds=args.review_rounds,
                review_panel=args.review_panel,
                max_rounds=args.max_rounds,
                max_wall_seconds=args.max_wall_seconds,
                max_hours=args.max_hours,
                max_execution_runs=args.max_runs,
                entry_mode=args.entry_mode,
                mode=args.mode,
                progression_mode=args.progression_mode,
                domain_id=args.domain_id,
                venue_id=args.venue_id,
                page_limit=args.page_limit,
            )
            if args.as_json:
                print(json.dumps(res, indent=2, ensure_ascii=False))
            else:
                print(format_workspace_config(res["config"], changed=res["changed"], notes=res["notes"]))
            return 0

        cfg = get_workspace_config(ws)
        if args.as_json:
            print(json.dumps({"ok": True, "config": cfg}, indent=2, ensure_ascii=False))
        else:
            print(format_workspace_config(cfg))
        return 0
    except (FileNotFoundError, ValueError) as exc:
        print(json.dumps({"ok": False, "error": str(exc)}, indent=2, ensure_ascii=False), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

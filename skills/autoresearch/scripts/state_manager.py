#!/usr/bin/env python3
"""Atomic state-machine controller, budget tracker, hard-gate blocker, and resume engine."""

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
    load_json,
    utc_now,
)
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
    state_path = ws / "state.json"
    if not state_path.exists():
        raise FileNotFoundError(f"Workspace state.json not found in {ws}")
    return load_json(state_path)


def save_state(workspace: str | Path, state: dict[str, Any]) -> Path:
    ws = Path(workspace).resolve()
    state["updated_at"] = utc_now()
    return atomic_write_json(ws / "state.json", state)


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

    # Tampered runs ALWAYS block regardless of outcome
    for run_id in audit["runs"]["tampered_runs"]:
        blockers.append(f"Tampered sealed archive detected: runs/{run_id}")

    # Schema or citation integrity errors block verified writing/packaging
    for err in audit["errors"]:
        blockers.append(f"Validation error: {err}")

    # Unverified theorem/proposition/lemma/corollary promotion ALWAYS blocks
    # (Simulated scores like "Oral / Strong Accept" NEVER waive this check.)
    for item in audit["claims"]["unverified_theorem_promotions"]:
        blockers.append(f"Unverified theorem promotion: {item['reason']}")

    # Non-verified wrap-up outcomes (honest negative_result or incomplete_budget_stop)
    # are permitted to enter PACKAGE so negative/partial work can be released transparently,
    # PROVIDED no unverified theorem is still promoted and no archive is tampered.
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
    out_path = ws / "decisions" / f"{decision_id}.json"
    atomic_write_json(out_path, record)
    append_event(ws, "decision_recorded", {"decision_id": decision_id, "decision_type": decision_type})
    return record


def write_checkpoint(
    workspace: str | Path,
    summary_lines: list[str],
    next_action: str,
) -> Path:
    """Write a concise human-readable checkpoint markdown file under checkpoints/."""
    ws = Path(workspace).resolve()
    state = load_state(ws)
    rnd = state["round"]
    cp_name = f"CP_r{rnd:02d}_{state['current_state'].lower()}.md"
    cp_path = ws / "checkpoints" / cp_name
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
    tracks_file = ws / "tracks" / "tracks.json"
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
    elif audit["runs"]["tampered_runs"]:
        recommendation = (
            f"Tampered sealed archive(s) detected: {audit['runs']['tampered_runs']}. "
            "Investigate before continuing."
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
        "tampered_runs": audit["runs"]["tampered_runs"],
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


if __name__ == "__main__":
    raise SystemExit(main())

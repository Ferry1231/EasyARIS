#!/usr/bin/env python3
"""Multi-track idea progression manager supporting focused, multi-candidate, adaptive, and portfolio strategies.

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
    VALID_PROGRESSION_MODES,
    append_event,
    atomic_write_json,
    detect_workspace_layout,
    load_json,
    utc_now,
    ws_path,
)

VALID_TRACK_STATUSES = {"active", "promoted", "parked", "pruned", "completed", "failed"}
VALID_FALSIFICATION_STATUSES = {"untested", "passed", "warning", "refuted"}


def _tracks_file(workspace: Path) -> Path:
    return ws_path(workspace, "tracks") / "tracks.json"


def _load_tracks(workspace: Path) -> dict[str, Any]:
    path = _tracks_file(workspace)
    if path.exists():
        return load_json(path)
    state_path = ws_path(workspace, "state")
    prog = "focused"
    if state_path.exists():
        st = load_json(state_path)
        prog = st.get("progression_mode", "focused")
    return {
        "schema_version": "1.0",
        "progression_mode": prog,
        "primary_track_id": None,
        "updated_at": utc_now(),
        "tracks": [],
    }


def _save_tracks(workspace: Path, registry: dict[str, Any]) -> Path:
    registry["updated_at"] = utc_now()
    return atomic_write_json(_tracks_file(workspace), registry)


def _find_track(registry: dict[str, Any], track_id: str) -> dict[str, Any]:
    for t in registry["tracks"]:
        if t["track_id"] == track_id:
            return t
    raise KeyError(f"Track {track_id!r} not found in tracks.json")


def add_track(
    workspace: str | Path,
    *,
    track_id: str,
    title: str,
    hypothesis: str,
    falsification_probe: str = "",
    budget_share: float = 0.0,
) -> dict[str, Any]:
    """Register a candidate or independent research track."""
    ws = Path(workspace).resolve()
    reg = _load_tracks(ws)
    if any(t["track_id"] == track_id for t in reg["tracks"]):
        raise FileExistsError(f"Track {track_id!r} already exists.")

    prog = reg.get("progression_mode", "focused")
    active_count = sum(1 for t in reg["tracks"] if t["status"] in ("active", "promoted"))
    if prog == "focused" and active_count >= 1:
        raise ValueError(
            "Progression mode is 'focused' (1 active track max). "
            "Prune/park the current track or switch progression_mode to 'multi-candidate'/'adaptive'/'portfolio'."
        )

    entry: dict[str, Any] = {
        "track_id": track_id,
        "title": title,
        "hypothesis": hypothesis,
        "falsification_probe": falsification_probe,
        "status": "active",
        "budget_share": round(float(budget_share), 3),
        "early_evidence": {
            "verifiability": None,
            "baseline_beat": None,
            "novelty": None,
            "resource_fit": None,
            "composite_score": None,
            "falsification_status": "untested",
            "evidence_notes": "",
        },
        "subproject_path": None,
        "prune_reason": None,
        "created_at": utc_now(),
        "updated_at": utc_now(),
    }
    reg["tracks"].append(entry)
    if prog == "focused" and reg["primary_track_id"] is None:
        reg["primary_track_id"] = track_id
        entry["status"] = "promoted"
        if entry["budget_share"] == 0.0:
            entry["budget_share"] = 1.0

    _save_tracks(ws, reg)
    append_event(ws, "track_added", {"track_id": track_id, "progression_mode": prog, "title": title})
    return entry


def score_track(
    workspace: str | Path,
    *,
    track_id: str,
    verifiability: float,
    baseline_beat: float,
    novelty: float,
    resource_fit: float,
    falsification_status: str = "passed",
    evidence_notes: str = "",
) -> dict[str, Any]:
    """Attach objective early-evidence scores (1-5 scale) to a candidate track."""
    if falsification_status not in VALID_FALSIFICATION_STATUSES:
        raise ValueError(
            f"Invalid falsification_status {falsification_status!r}; choose from {sorted(VALID_FALSIFICATION_STATUSES)}"
        )
    for name, val in (
        ("verifiability", verifiability),
        ("baseline_beat", baseline_beat),
        ("novelty", novelty),
        ("resource_fit", resource_fit),
    ):
        if not (0.0 <= float(val) <= 5.0):
            raise ValueError(f"{name} must be in [0, 5], got {val}")

    ws = Path(workspace).resolve()
    reg = _load_tracks(ws)
    track = _find_track(reg, track_id)

    # Objective geometric/weighted composite; refuted probe zeros composite automatically
    if falsification_status == "refuted":
        composite = 0.0
    else:
        composite = round(
            0.30 * float(verifiability)
            + 0.30 * float(baseline_beat)
            + 0.25 * float(novelty)
            + 0.15 * float(resource_fit),
            3,
        )

    track["early_evidence"] = {
        "verifiability": float(verifiability),
        "baseline_beat": float(baseline_beat),
        "novelty": float(novelty),
        "resource_fit": float(resource_fit),
        "composite_score": composite,
        "falsification_status": falsification_status,
        "evidence_notes": evidence_notes,
    }
    track["updated_at"] = utc_now()
    _save_tracks(ws, reg)
    append_event(
        ws,
        "track_scored",
        {
            "track_id": track_id,
            "composite_score": composite,
            "falsification_status": falsification_status,
        },
    )
    return track


def prune_track(workspace: str | Path, *, track_id: str, reason: str) -> dict[str, Any]:
    """Prune a weaker or falsified candidate track while preserving its audit trail."""
    ws = Path(workspace).resolve()
    reg = _load_tracks(ws)
    track = _find_track(reg, track_id)
    track["status"] = "pruned"
    track["budget_share"] = 0.0
    track["prune_reason"] = reason
    track["updated_at"] = utc_now()
    if reg.get("primary_track_id") == track_id:
        reg["primary_track_id"] = None
    _save_tracks(ws, reg)
    append_event(ws, "track_pruned", {"track_id": track_id, "reason": reason})
    return track


def focus_track(
    workspace: str | Path,
    *,
    track_id: str,
    rationale: str = "",
) -> dict[str, Any]:
    """Concentrate resources on a single winning track (adaptive convergence / selection)."""
    ws = Path(workspace).resolve()
    reg = _load_tracks(ws)
    winner = _find_track(reg, track_id)
    if winner["status"] == "pruned":
        raise ValueError(f"Cannot promote pruned track {track_id!r}.")
    if winner["early_evidence"].get("falsification_status") == "refuted":
        raise ValueError(f"Cannot promote track {track_id!r} whose early falsification probe was refuted.")

    parked: list[str] = []
    for t in reg["tracks"]:
        if t["track_id"] == track_id:
            t["status"] = "promoted"
            t["budget_share"] = 1.0
            t["updated_at"] = utc_now()
        elif t["status"] in ("active", "promoted"):
            t["status"] = "parked"
            t["budget_share"] = 0.0
            t["updated_at"] = utc_now()
            parked.append(t["track_id"])

    reg["primary_track_id"] = track_id
    _save_tracks(ws, reg)
    append_event(
        ws,
        "track_focused",
        {"primary_track_id": track_id, "parked_tracks": parked, "rationale": rationale},
    )
    return {
        "ok": True,
        "primary_track_id": track_id,
        "parked_tracks": parked,
        "rationale": rationale,
    }


def init_portfolio_subproject(
    workspace: str | Path,
    *,
    track_id: str,
    skip_probe: bool = True,
) -> dict[str, Any]:
    """Initialize an isolated child research workspace under tracks/<track_id>/ for portfolio mode."""
    from init_project import init_workspace  # local import to avoid circularity

    ws = Path(workspace).resolve()
    reg = _load_tracks(ws)
    if reg.get("progression_mode") != "portfolio":
        raise ValueError(
            f"init-subproject requires progression_mode='portfolio', got {reg.get('progression_mode')!r}"
        )
    track = _find_track(reg, track_id)
    parent_layout = detect_workspace_layout(ws)
    parent_state = load_json(ws_path(ws, "state", layout=parent_layout))

    sub_ws = ws_path(ws, "tracks", layout=parent_layout) / track_id
    raw_custom_dir = parent_state.get("custom_registry_dir")
    parent_custom_dir: Path | None = None
    if raw_custom_dir:
        cpath = Path(raw_custom_dir)
        parent_custom_dir = cpath.resolve() if cpath.is_absolute() else (ws / cpath).resolve()

    summary = init_workspace(
        workspace=sub_ws,
        project_id=f"{parent_state['project_id']}-{track_id.lower()}",
        title=track["title"],
        research_request=track["hypothesis"],
        domain=parent_state.get("domain_id") or "artificial-intelligence",
        venue=parent_state.get("venue_id"),
        entry_mode="idea-driven",
        mode=parent_state.get("mode", "review-on-demand"),
        progression_mode="focused",
        max_rounds=max(2, int(parent_state["budget"]["max_rounds"] // max(1, len(reg["tracks"])))),
        custom_dir=parent_custom_dir,
        layout=parent_layout,
        skip_probe=skip_probe,
        force=False,
    )
    rel_sub = sub_ws.relative_to(ws).as_posix()
    track["subproject_path"] = rel_sub
    track["updated_at"] = utc_now()
    _save_tracks(ws, reg)
    append_event(ws, "portfolio_subproject_initialized", {"track_id": track_id, "subproject_path": rel_sub})
    return {"ok": True, "track_id": track_id, "subproject": summary}


def get_track_status(workspace: str | Path) -> dict[str, Any]:
    ws = Path(workspace).resolve()
    reg = _load_tracks(ws)
    ranked = sorted(
        reg["tracks"],
        key=lambda t: (
            t["status"] not in ("promoted", "active"),
            -(t["early_evidence"].get("composite_score") or -1.0),
            t["track_id"],
        ),
    )
    return {
        "workspace": str(ws),
        "progression_mode": reg.get("progression_mode"),
        "primary_track_id": reg.get("primary_track_id"),
        "total_tracks": len(ranked),
        "active_or_promoted": sum(1 for t in ranked if t["status"] in ("active", "promoted")),
        "pruned": sum(1 for t in ranked if t["status"] == "pruned"),
        "parked": sum(1 for t in ranked if t["status"] == "parked"),
        "tracks": ranked,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Manage multi-idea progression tracks.")
    sub = parser.add_subparsers(dest="action", required=True)

    p_st = sub.add_parser("status", help="Show ranked track status and budget allocation")
    p_st.add_argument("--workspace", required=True, type=Path)

    p_add = sub.add_parser("add", help="Register a new candidate/portfolio idea track")
    p_add.add_argument("--workspace", required=True, type=Path)
    p_add.add_argument("--id", dest="track_id", required=True)
    p_add.add_argument("--title", required=True)
    p_add.add_argument("--hypothesis", required=True)
    p_add.add_argument("--falsification-probe", default="")
    p_add.add_argument("--budget-share", type=float, default=0.0)

    p_sc = sub.add_parser("score", help="Score a track on objective early evidence")
    p_sc.add_argument("--workspace", required=True, type=Path)
    p_sc.add_argument("--id", dest="track_id", required=True)
    p_sc.add_argument("--verifiability", type=float, required=True)
    p_sc.add_argument("--baseline-beat", type=float, required=True)
    p_sc.add_argument("--novelty", type=float, required=True)
    p_sc.add_argument("--resource-fit", type=float, required=True)
    p_sc.add_argument("--falsification-status", default="passed", choices=sorted(VALID_FALSIFICATION_STATUSES))
    p_sc.add_argument("--notes", default="")

    p_pr = sub.add_parser("prune", help="Prune a weaker or refuted track")
    p_pr.add_argument("--workspace", required=True, type=Path)
    p_pr.add_argument("--id", dest="track_id", required=True)
    p_pr.add_argument("--reason", required=True)

    p_fo = sub.add_parser("focus", help="Promote winning track and park others (adaptive convergence)")
    p_fo.add_argument("--workspace", required=True, type=Path)
    p_fo.add_argument("--id", dest="track_id", required=True)
    p_fo.add_argument("--rationale", default="")

    p_sub = sub.add_parser("init-subproject", help="Scaffold an isolated child workspace (portfolio mode)")
    p_sub.add_argument("--workspace", required=True, type=Path)
    p_sub.add_argument("--id", dest="track_id", required=True)
    p_sub.add_argument("--with-probe", action="store_true")

    args = parser.parse_args(argv)

    if args.action == "status":
        print(json.dumps(get_track_status(args.workspace), indent=2, ensure_ascii=False))
        return 0
    if args.action == "add":
        res = add_track(
            args.workspace,
            track_id=args.track_id,
            title=args.title,
            hypothesis=args.hypothesis,
            falsification_probe=args.falsification_probe,
            budget_share=args.budget_share,
        )
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return 0
    if args.action == "score":
        res = score_track(
            args.workspace,
            track_id=args.track_id,
            verifiability=args.verifiability,
            baseline_beat=args.baseline_beat,
            novelty=args.novelty,
            resource_fit=args.resource_fit,
            falsification_status=args.falsification_status,
            evidence_notes=args.notes,
        )
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return 0
    if args.action == "prune":
        res = prune_track(args.workspace, track_id=args.track_id, reason=args.reason)
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return 0
    if args.action == "focus":
        res = focus_track(args.workspace, track_id=args.track_id, rationale=args.rationale)
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return 0
    if args.action == "init-subproject":
        res = init_portfolio_subproject(
            args.workspace, track_id=args.track_id, skip_probe=not args.with_probe
        )
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())

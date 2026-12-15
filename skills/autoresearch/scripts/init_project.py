#!/usr/bin/env python3
"""Initialize a standardized, auditable autoresearch workspace."""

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
    VALID_MODES,
    VALID_PROFILES,
    append_event,
    atomic_write_json,
    atomic_write_text,
    dump_simple_yaml,
    utc_now,
)
from env_probe import probe_environment  # noqa: E402

WORKSPACE_DIRS = (
    "topics",
    "literature",
    "claims",
    "plans",
    "proofs",
    "experiments",
    "src",
    "runs",
    "reviews",
    "decisions",
    "evidence",
    "checkpoints",
    "handoffs",
    "manuscript",
    "manuscript/figures",
    "manuscript/tables",
    "release",
)

WORKSPACE_GITIGNORE = """# Autoresearch workspace scratch artifacts
__pycache__/
*.py[cod]
*.aux
*.bbl
*.blg
*.fdb_latexmk
*.fls
*.log
*.out
*.synctex.gz
.ar_tmp/
manuscript/figures/qa_pass*/
"""


def init_workspace(
    workspace: str | Path,
    project_id: str,
    title: str,
    coarse_domain: str,
    profile: str = "ml-theory-ot",
    mode: str = "review-on-demand",
    target_venue: str = "generic-preprint",
    page_limit: int = 9,
    max_rounds: int = 12,
    max_wall_seconds: int = 14400,
    max_execution_runs: int = 25,
    skip_probe: bool = False,
    force: bool = False,
) -> dict[str, Any]:
    """Scaffold a clean autoresearch workspace with config, state, ledgers, and env probe."""
    if profile not in VALID_PROFILES:
        raise ValueError(f"Unsupported profile {profile!r}; choose from {VALID_PROFILES}")
    if mode not in VALID_MODES:
        raise ValueError(f"Unsupported mode {mode!r}; choose from {VALID_MODES}")

    ws = Path(workspace).resolve()
    if (ws / "state.json").exists() and not force:
        raise FileExistsError(
            f"Workspace already initialized at {ws} (pass --force to reinitialize)"
        )

    ws.mkdir(parents=True, exist_ok=True)
    for rel in WORKSPACE_DIRS:
        (ws / rel).mkdir(parents=True, exist_ok=True)

    now = utc_now()
    config: dict[str, Any] = {
        "schema_version": "1.0",
        "project_id": project_id,
        "title": title,
        "coarse_domain": coarse_domain,
        "domain_profile": profile,
        "mode": mode,
        "target_venue": target_venue,
        "page_limit": page_limit,
        "created_at": now,
        "budgets": {
            "max_rounds": max_rounds,
            "max_wall_seconds": max_wall_seconds,
            "max_execution_runs": max_execution_runs,
            "token_budget": "unknown",
            "cost_budget_usd": "unknown",
        },
        "guardrails": {
            "allow_auto_submit": False,
            "require_sealed_runs": True,
            "require_blind_review": True,
            "allow_unverified_citations": False,
            "min_figure_qa_passes": 2,
        },
    }
    atomic_write_text(ws / "research.yaml", dump_simple_yaml(config))
    atomic_write_text(ws / ".gitignore", WORKSPACE_GITIGNORE)

    # Create empty canonical ledgers if not present
    for ledger_rel in ("claims/ledger.jsonl", "literature/ledger.jsonl"):
        ledger_path = ws / ledger_rel
        if not ledger_path.exists() or force:
            atomic_write_text(ledger_path, "")

    probe_report = None
    if not skip_probe:
        probe_report = probe_environment()
        atomic_write_json(ws / "environment_capabilities.json", probe_report)

    state: dict[str, Any] = {
        "schema_version": "1.0",
        "project_id": project_id,
        "title": title,
        "current_state": "INIT",
        "previous_state": None,
        "mode": mode,
        "domain_profile": profile,
        "round": 0,
        "started_at": now,
        "updated_at": now,
        "paused": False,
        "pause_reason": None,
        "stop_reason": None,
        "terminal_outcome": None,
        "budget": {
            "max_rounds": max_rounds,
            "rounds_used": 0,
            "max_wall_seconds": max_wall_seconds,
            "wall_seconds_used": 0.0,
            "max_execution_runs": max_execution_runs,
            "execution_runs_used": 0,
            "tokens_used": "unknown",
            "cost_usd": "unknown",
        },
        "gates": {
            "G0_capabilities": "pass" if probe_report is not None else "pending",
            "G1_literature": "pending",
            "G2_specification": "pending",
            "G3_theory": "pending",
            "G4_experiments": "pending",
            "G5_verification": "pending",
            "G6_claim_evidence": "pending",
            "G7_deliverables": "pending",
        },
        "active_topic_id": None,
        "active_plan_id": None,
        "checkpoints": [],
        "sealed_runs": [],
        "history": [
            {
                "timestamp": now,
                "from_state": None,
                "to_state": "INIT",
                "round": 0,
                "note": "Workspace initialized",
            }
        ],
    }
    atomic_write_json(ws / "state.json", state)
    if force and (ws / "events.jsonl").exists():
        atomic_write_text(ws / "events.jsonl", "")
    append_event(
        ws,
        "project_initialized",
        {
            "project_id": project_id,
            "domain_profile": profile,
            "mode": mode,
            "probed": probe_report is not None,
        },
    )

    return {
        "workspace": str(ws),
        "project_id": project_id,
        "domain_profile": profile,
        "mode": mode,
        "current_state": "INIT",
        "probed": probe_report is not None,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Initialize an autoresearch workspace.")
    parser.add_argument("--workspace", required=True, type=Path, help="Target workspace directory")
    parser.add_argument("--project-id", required=True, help="Short slug identifier for the project")
    parser.add_argument("--title", default="Untitled Research Project", help="Working project title")
    parser.add_argument("--domain", default="", help="Coarse research domain description")
    parser.add_argument("--profile", default="ml-theory-ot", choices=VALID_PROFILES)
    parser.add_argument("--mode", default="review-on-demand", choices=VALID_MODES)
    parser.add_argument("--target-venue", default="generic-preprint")
    parser.add_argument("--page-limit", type=int, default=9)
    parser.add_argument("--max-rounds", type=int, default=12)
    parser.add_argument("--max-wall-seconds", type=int, default=14400)
    parser.add_argument("--max-execution-runs", type=int, default=25)
    parser.add_argument("--skip-probe", action="store_true")
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args(argv)

    summary = init_workspace(
        workspace=args.workspace,
        project_id=args.project_id,
        title=args.title,
        coarse_domain=args.domain,
        profile=args.profile,
        mode=args.mode,
        target_venue=args.target_venue,
        page_limit=args.page_limit,
        max_rounds=args.max_rounds,
        max_wall_seconds=args.max_wall_seconds,
        max_execution_runs=args.max_execution_runs,
        skip_probe=args.skip_probe,
        force=args.force,
    )
    print(json.dumps(summary, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

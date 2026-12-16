#!/usr/bin/env python3
"""Initialize a standardized, auditable autoresearch workspace.

Supports both:
  1. Zero-friction single-sentence initialization via `--prompt "..."` (auto-infers
     entry_mode, oversight mode, progression_mode, discipline, venue, and mode guides).
  2. Explicit structured flags (`--entry-mode`, `--mode`, `--progression`, `--discipline`,
     `--venue`, or legacy `--profile`).
"""

from __future__ import annotations

import argparse
import hashlib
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
    VALID_PROFILES,
    VALID_PROGRESSION_MODES,
    append_event,
    atomic_write_json,
    atomic_write_text,
    dump_simple_yaml,
    utc_now,
)
from catalog_manager import load_catalog  # noqa: E402
from env_probe import probe_environment  # noqa: E402
from mode_router import infer_research_config  # noqa: E402

WORKSPACE_DIRS = (
    "topics",
    "tracks",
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

LEGACY_PROFILE_TO_DISCIPLINE = {
    "math-combinatorics": "mathematics",
    "ml-theory-ot": "algorithms-learning-theory",
    "theo-hep-physics": "physics",
    "cs-ai-systems": "artificial-intelligence",
}


def _auto_project_id(prompt: str, discipline_id: str, venue_id: str | None) -> str:
    base = f"{discipline_id}-{venue_id}" if venue_id else discipline_id
    clean = re.sub(r"[^a-z0-9-]+", "-", base.lower()).strip("-")[:36]
    suffix = hashlib.sha256(prompt.encode("utf-8")).hexdigest()[:6]
    return f"{clean}-{suffix}"


def init_workspace(
    workspace: str | Path,
    project_id: str | None = None,
    title: str | None = None,
    coarse_domain: str = "",
    prompt: str | None = None,
    profile: str | None = None,
    discipline: str | None = None,
    venue: str | None = None,
    entry_mode: str | None = None,
    mode: str | None = None,
    progression_mode: str | None = None,
    target_venue: str | None = None,
    page_limit: int | None = None,
    max_rounds: int = 12,
    max_wall_seconds: int = 14400,
    max_execution_runs: int = 25,
    custom_dir: Path | None = None,
    skip_probe: bool = False,
    force: bool = False,
) -> dict[str, Any]:
    """Scaffold a clean autoresearch workspace with 3-axis modes, discipline/venue guides, and state."""
    inferred: dict[str, Any] | None = None
    cat = load_catalog(custom_dir=custom_dir)

    if prompt:
        inferred = infer_research_config(
            prompt,
            entry_mode=entry_mode,
            oversight_mode=mode,
            progression_mode=progression_mode,
            discipline_id=discipline,
            venue_id=venue,
            custom_dir=custom_dir,
        )
        resolved_entry = inferred["entry_mode"]
        resolved_mode = inferred["oversight_mode"]
        resolved_progression = inferred["progression_mode"]
        resolved_discipline = inferred["discipline_id"]
        resolved_venue = inferred["venue_id"]
        resolved_profile = profile or inferred["legacy_profile"]
        resolved_page_limit = page_limit if page_limit is not None else inferred["page_limit"]
        resolved_target_venue = target_venue or resolved_venue or "generic-preprint"
        resolved_guides = list(inferred["mode_guides"])
        resolved_domain = coarse_domain or prompt
    else:
        resolved_entry = entry_mode or "domain-driven"
        resolved_mode = mode or "review-on-demand"
        resolved_progression = progression_mode or ("focused" if resolved_entry == "idea-driven" else "focused")
        if venue and venue in cat["venues"]:
            v_obj = cat["venues"][venue]
            resolved_venue = venue
            resolved_discipline = discipline or v_obj["discipline_id"]
        else:
            resolved_venue = venue
            resolved_discipline = discipline or LEGACY_PROFILE_TO_DISCIPLINE.get(
                profile or "ml-theory-ot", "algorithms-learning-theory"
            )

        if resolved_discipline not in cat["disciplines"]:
            raise ValueError(
                f"Unknown discipline {resolved_discipline!r}. Run `ar_cli.py catalog list-disciplines`."
            )
        disc_obj = cat["disciplines"][resolved_discipline]
        if resolved_venue and resolved_venue not in cat["venues"]:
            raise ValueError(
                f"Unknown venue {resolved_venue!r}. Run `ar_cli.py catalog list-venues`."
            )
        resolved_profile = profile or disc_obj.get("legacy_profile", "ml-theory-ot")
        v_obj = cat["venues"][resolved_venue] if resolved_venue else None
        resolved_page_limit = (
            page_limit
            if page_limit is not None
            else (v_obj.get("typical_page_limit") if v_obj and v_obj.get("typical_page_limit") else 9)
        )
        resolved_target_venue = target_venue or resolved_venue or "generic-preprint"
        resolved_guides = ["references/usage-modes.md", disc_obj["guide_path"]]
        if v_obj:
            resolved_guides.append(v_obj["guide_path"])
        resolved_domain = coarse_domain

    if resolved_profile not in VALID_PROFILES:
        raise ValueError(f"Unsupported profile {resolved_profile!r}; choose from {VALID_PROFILES}")
    if resolved_mode not in VALID_MODES:
        raise ValueError(f"Unsupported mode {resolved_mode!r}; choose from {VALID_MODES}")
    if resolved_entry not in VALID_ENTRY_MODES:
        raise ValueError(f"Unsupported entry_mode {resolved_entry!r}; choose from {VALID_ENTRY_MODES}")
    if resolved_progression not in VALID_PROGRESSION_MODES:
        raise ValueError(
            f"Unsupported progression_mode {resolved_progression!r}; choose from {VALID_PROGRESSION_MODES}"
        )

    resolved_project_id = project_id or _auto_project_id(
        resolved_domain or "research", resolved_discipline, resolved_venue
    )
    resolved_title = title or (
        f"{cat['disciplines'][resolved_discipline]['name_en']} Research Study"
        + (f" ({cat['venues'][resolved_venue]['short_name']})" if resolved_venue else "")
    )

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
        "project_id": resolved_project_id,
        "title": resolved_title,
        "coarse_domain": resolved_domain,
        "entry_mode": resolved_entry,
        "mode": resolved_mode,
        "progression_mode": resolved_progression,
        "discipline_id": resolved_discipline,
        "venue_id": resolved_venue,
        "domain_profile": resolved_profile,
        "target_venue": resolved_target_venue,
        "page_limit": resolved_page_limit,
        "mode_guides": resolved_guides,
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

    for ledger_rel in ("claims/ledger.jsonl", "literature/ledger.jsonl"):
        ledger_path = ws / ledger_rel
        if not ledger_path.exists() or force:
            atomic_write_text(ledger_path, "")

    atomic_write_json(
        ws / "tracks" / "tracks.json",
        {
            "schema_version": "1.0",
            "progression_mode": resolved_progression,
            "primary_track_id": None,
            "updated_at": now,
            "tracks": [],
        },
    )

    probe_report = None
    if not skip_probe:
        probe_report = probe_environment()
        atomic_write_json(ws / "environment_capabilities.json", probe_report)

    state: dict[str, Any] = {
        "schema_version": "1.0",
        "project_id": resolved_project_id,
        "title": resolved_title,
        "current_state": "INIT",
        "previous_state": None,
        "entry_mode": resolved_entry,
        "mode": resolved_mode,
        "progression_mode": resolved_progression,
        "discipline_id": resolved_discipline,
        "venue_id": resolved_venue,
        "domain_profile": resolved_profile,
        "mode_guides": resolved_guides,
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
            "project_id": resolved_project_id,
            "entry_mode": resolved_entry,
            "mode": resolved_mode,
            "progression_mode": resolved_progression,
            "discipline_id": resolved_discipline,
            "venue_id": resolved_venue,
            "domain_profile": resolved_profile,
            "probed": probe_report is not None,
        },
    )

    return {
        "workspace": str(ws),
        "project_id": resolved_project_id,
        "entry_mode": resolved_entry,
        "mode": resolved_mode,
        "progression_mode": resolved_progression,
        "discipline_id": resolved_discipline,
        "venue_id": resolved_venue,
        "domain_profile": resolved_profile,
        "page_limit": resolved_page_limit,
        "mode_guides": resolved_guides,
        "current_state": "INIT",
        "probed": probe_report is not None,
        "inferred_summary": inferred["human_summary"] if inferred else None,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Initialize an autoresearch workspace.")
    parser.add_argument("--workspace", required=True, type=Path, help="Target workspace directory")
    parser.add_argument(
        "--prompt",
        default=None,
        help="Optional single-sentence CN/EN request; auto-infers modes, discipline, and venue",
    )
    parser.add_argument("--project-id", default=None, help="Short slug identifier (auto-derived if omitted)")
    parser.add_argument("--title", default=None, help="Working project title")
    parser.add_argument("--domain", default="", help="Coarse research domain description")
    parser.add_argument("--entry-mode", default=None, choices=VALID_ENTRY_MODES)
    parser.add_argument("--mode", default=None, choices=VALID_MODES)
    parser.add_argument("--progression", dest="progression_mode", default=None, choices=VALID_PROGRESSION_MODES)
    parser.add_argument("--discipline", default=None, help="Discipline ID (24 built-in or custom)")
    parser.add_argument("--venue", default=None, help="Target conference/journal venue ID")
    parser.add_argument("--profile", default=None, choices=VALID_PROFILES, help="Legacy integrity profile")
    parser.add_argument("--target-venue", default=None)
    parser.add_argument("--page-limit", type=int, default=None)
    parser.add_argument("--max-rounds", type=int, default=12)
    parser.add_argument("--max-wall-seconds", type=int, default=14400)
    parser.add_argument("--max-execution-runs", type=int, default=25)
    parser.add_argument("--custom-dir", type=Path, default=None)
    parser.add_argument("--skip-probe", action="store_true")
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args(argv)

    summary = init_workspace(
        workspace=args.workspace,
        project_id=args.project_id,
        title=args.title,
        coarse_domain=args.domain,
        prompt=args.prompt,
        profile=args.profile,
        discipline=args.discipline,
        venue=args.venue,
        entry_mode=args.entry_mode,
        mode=args.mode,
        progression_mode=args.progression_mode,
        target_venue=args.target_venue,
        page_limit=args.page_limit,
        max_rounds=args.max_rounds,
        max_wall_seconds=args.max_wall_seconds,
        max_execution_runs=args.max_execution_runs,
        custom_dir=args.custom_dir,
        skip_probe=args.skip_probe,
        force=args.force,
    )
    print(json.dumps(summary, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

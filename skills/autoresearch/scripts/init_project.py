#!/usr/bin/env python3
"""Initialize a standardized, auditable autoresearch workspace.

Supports both:
  1. Zero-friction single-sentence initialization via `--prompt "..."` (auto-infers
     4-level entry_mode, oversight mode, progression_mode, domain, direction_hint,
     venue, and style guides — and automatically scaffolds custom domain/venue
     templates & guides when the prompt falls outside the 24 built-in domains or
     97 built-in venues).
  2. Explicit structured flags (`--entry-mode`, `--mode`, `--progression`, `--domain`, `--venue`).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import zlib
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from _common import (  # noqa: E402
    LAYOUT_VERSION_LEGACY,
    LAYOUT_VERSION_STANDARD,
    VALID_ENTRY_MODES,
    VALID_MODES,
    VALID_PROGRESSION_MODES,
    append_event,
    atomic_write_json,
    atomic_write_text,
    dump_simple_yaml,
    has_workspace_state,
    utc_now,
    ws_path,
)
from catalog_manager import load_catalog  # noqa: E402
from env_probe import probe_environment  # noqa: E402
from env_setup import plan_environment_setup, setup_workspace_environment  # noqa: E402
from mode_router import infer_research_config  # noqa: E402
from template_manager import apply_template  # noqa: E402
from workspace_manager import WORKSPACE_GITIGNORE_V2, render_workspace_readme  # noqa: E402

WORKSPACE_DIRS_V2 = (
    ".autoresearch/scratch",
    "manuscript",
    "manuscript/figures",
    "manuscript/tables",
    "src",
    "experiments/specs",
    "experiments/runs",
    "proofs",
    "process/literature",
    "process/planning/topics",
    "process/planning/tracks",
    "process/planning/plans",
    "process/verification/claims",
    "process/verification/decisions",
    "process/verification/evidence",
    "process/review/reviews",
    "process/review/revisions",
    "process/review/handoffs",
    "process/checkpoints",
    "release",
)

WORKSPACE_DIRS_V1 = (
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
    "revisions",
    "decisions",
    "evidence",
    "checkpoints",
    "handoffs",
    "manuscript",
    "manuscript/figures",
    "manuscript/tables",
    "release",
)

WORKSPACE_DIRS = WORKSPACE_DIRS_V2
WORKSPACE_GITIGNORE = WORKSPACE_GITIGNORE_V2


def _auto_project_id(prompt: str, domain_id: str, venue_id: str | None) -> str:
    base = f"{domain_id}-{venue_id}" if venue_id else domain_id
    clean = re.sub(r"[^a-z0-9-]+", "-", base.lower()).strip("-")[:36]
    suffix = f"{zlib.crc32(prompt.encode('utf-8')) & 0xFFFFFFFF:08x}"[:6]
    return f"{clean}-{suffix}"


def _format_guide_ref(guide_path: str, is_custom_in_dir: bool, custom_dir: Path | None, ws: Path) -> str:
    if not is_custom_in_dir or custom_dir is None:
        return guide_path
    abs_guide = (custom_dir / guide_path).resolve()
    try:
        return abs_guide.relative_to(ws).as_posix()
    except ValueError:
        return str(abs_guide)


def init_workspace(
    workspace: str | Path,
    project_id: str | None = None,
    title: str | None = None,
    research_request: str = "",
    prompt: str | None = None,
    domain: str | None = None,
    venue: str | None = None,
    entry_mode: str | None = None,
    mode: str | None = None,
    progression_mode: str | None = None,
    target_venue: str | None = None,
    page_limit: int | None = None,
    template_source: str | None = None,
    allow_template_network: bool = False,
    auto_setup_venv: bool = False,
    max_rounds: int = 12,
    max_wall_seconds: int = 14400,
    max_execution_runs: int = 25,
    default_review_rounds: int = 5,
    review_panel: str = "standard",
    custom_dir: Path | None = None,
    auto_customize: bool = True,
    layout: str = "standard",
    skip_probe: bool = False,
    force: bool = False,
) -> dict[str, Any]:
    """Scaffold a clean autoresearch workspace with 3-axis modes, 24-domain/venue style guides, template binding, and state."""
    ws = Path(workspace).resolve()
    if has_workspace_state(ws) and not force:
        raise FileExistsError(
            f"Workspace already initialized at {ws} (pass --force to reinitialize)"
        )
    if layout not in ("standard", "legacy", LAYOUT_VERSION_STANDARD, LAYOUT_VERSION_LEGACY):
        raise ValueError("layout must be 'standard' (2.0) or 'legacy' (1.0)")
    resolved_layout = LAYOUT_VERSION_LEGACY if layout in ("legacy", LAYOUT_VERSION_LEGACY) else LAYOUT_VERSION_STANDARD
    if default_review_rounds < 1 or default_review_rounds > 50:
        raise ValueError("default_review_rounds must be between 1 and 50")
    if review_panel not in ("standard", "deep", "single"):
        raise ValueError("review_panel must be 'standard', 'deep', or 'single'")
    if max_rounds < 1:
        raise ValueError("max_rounds must be >= 1")
    if max_wall_seconds < 60:
        raise ValueError("max_wall_seconds must be >= 60")
    if max_execution_runs < 1:
        raise ValueError("max_execution_runs must be >= 1")

    inferred: dict[str, Any] | None = None
    effective_custom_dir: Path | None = custom_dir.expanduser().resolve() if custom_dir else None
    domain_in_catalog = True
    venue_in_catalog = True
    custom_domain_auto_created = False
    custom_venue_auto_created = False
    custom_guides_created: list[str] = []

    if prompt:
        preview = infer_research_config(
            prompt,
            entry_mode=entry_mode,
            oversight_mode=mode,
            progression_mode=progression_mode,
            domain_id=domain,
            venue_id=venue,
            custom_dir=effective_custom_dir,
            auto_create_custom=False,
        )
        needs_auto_custom = auto_customize and (
            preview.get("needs_custom_domain") or preview.get("needs_custom_venue")
        )
        if needs_auto_custom:
            if effective_custom_dir is None:
                effective_custom_dir = (ws / ".autoresearch" / "custom_registry").resolve()
            ws.mkdir(parents=True, exist_ok=True)
            inferred = infer_research_config(
                prompt,
                entry_mode=entry_mode,
                oversight_mode=mode,
                progression_mode=progression_mode,
                domain_id=domain,
                venue_id=venue,
                custom_dir=effective_custom_dir,
                auto_create_custom=True,
            )
        else:
            inferred = preview

        cat = load_catalog(custom_dir=effective_custom_dir)
        resolved_entry = inferred["entry_mode"]
        resolved_mode = inferred["oversight_mode"]
        resolved_progression = inferred["progression_mode"]
        resolved_domain = inferred["domain_id"]
        resolved_direction = inferred["direction_hint"]
        resolved_venue = inferred["venue_id"]
        resolved_page_limit = page_limit if page_limit is not None else inferred["page_limit"]
        resolved_target_venue = target_venue or resolved_venue or "generic-preprint"
        domain_in_catalog = bool(inferred.get("domain_in_catalog", True))
        venue_in_catalog = bool(inferred.get("venue_in_catalog", True))
        custom_domain_auto_created = bool(inferred.get("custom_domain_auto_created", False))
        custom_venue_auto_created = bool(inferred.get("custom_venue_auto_created", False))
        custom_guides_created = list(inferred.get("custom_guides_created", []))

        resolved_guides = ["references/usage-modes.md"]
        dom_meta = cat["domains"].get(resolved_domain)
        if dom_meta:
            resolved_guides.append(
                _format_guide_ref(
                    dom_meta["guide_path"],
                    dom_meta.get("source") == "custom" and effective_custom_dir is not None,
                    effective_custom_dir,
                    ws,
                )
            )
        elif inferred.get("mode_guides"):
            resolved_guides.extend(g for g in inferred["mode_guides"] if g not in resolved_guides)

        if resolved_venue:
            ven_meta = cat["venues"].get(resolved_venue)
            if ven_meta:
                v_ref = _format_guide_ref(
                    ven_meta["guide_path"],
                    ven_meta.get("source") == "custom" and effective_custom_dir is not None,
                    effective_custom_dir,
                    ws,
                )
                if v_ref not in resolved_guides:
                    resolved_guides.append(v_ref)

        resolved_request = research_request or prompt
    else:
        cat = load_catalog(custom_dir=effective_custom_dir)
        resolved_entry = entry_mode or "domain-driven"
        resolved_mode = mode or "review-on-demand"
        resolved_direction = None
        if progression_mode:
            resolved_progression = progression_mode
        elif resolved_entry == "idea-driven":
            resolved_progression = "focused"
        elif resolved_entry == "topic-driven":
            resolved_progression = "multi-candidate"
        else:
            resolved_progression = "adaptive"

        if venue and venue in cat["venues"]:
            v_obj = cat["venues"][venue]
            resolved_venue = venue
            resolved_domain = domain or v_obj["domain_id"]
        else:
            resolved_venue = venue
            resolved_domain = domain or "artificial-intelligence"

        if resolved_domain not in cat["domains"]:
            raise ValueError(
                f"Unknown domain {resolved_domain!r}. Run `ar_cli.py catalog list-domains`."
            )
        dom_obj = cat["domains"][resolved_domain]
        if resolved_venue and resolved_venue not in cat["venues"]:
            raise ValueError(
                f"Unknown venue {resolved_venue!r}. Run `ar_cli.py catalog list-venues`."
            )
        v_obj = cat["venues"][resolved_venue] if resolved_venue else None
        resolved_page_limit = (
            page_limit
            if page_limit is not None
            else (v_obj.get("typical_page_limit") if v_obj and v_obj.get("typical_page_limit") else 9)
        )
        resolved_target_venue = target_venue or resolved_venue or "generic-preprint"
        resolved_guides = [
            "references/usage-modes.md",
            _format_guide_ref(
                dom_obj["guide_path"],
                dom_obj.get("source") == "custom" and effective_custom_dir is not None,
                effective_custom_dir,
                ws,
            ),
        ]
        if v_obj:
            resolved_guides.append(
                _format_guide_ref(
                    v_obj["guide_path"],
                    v_obj.get("source") == "custom" and effective_custom_dir is not None,
                    effective_custom_dir,
                    ws,
                )
            )
        resolved_request = research_request

    if resolved_mode not in VALID_MODES:
        raise ValueError(f"Unsupported mode {resolved_mode!r}; choose from {VALID_MODES}")
    if resolved_entry not in VALID_ENTRY_MODES:
        raise ValueError(f"Unsupported entry_mode {resolved_entry!r}; choose from {VALID_ENTRY_MODES}")
    if resolved_progression not in VALID_PROGRESSION_MODES:
        raise ValueError(
            f"Unsupported progression_mode {resolved_progression!r}; choose from {VALID_PROGRESSION_MODES}"
        )

    dom_name_for_title = (
        cat["domains"][resolved_domain]["name_en"]
        if resolved_domain in cat["domains"]
        else (inferred["domain_name_en"] if inferred else resolved_domain)
    )
    venue_short_for_title = (
        cat["venues"][resolved_venue]["short_name"]
        if (resolved_venue and resolved_venue in cat["venues"])
        else (inferred["venue_short_name"] if (inferred and resolved_venue) else None)
    )

    resolved_project_id = project_id or _auto_project_id(
        resolved_request or "research", resolved_domain, resolved_venue
    )
    resolved_title = title or (
        f"{dom_name_for_title} Research Study"
        + (f" ({venue_short_for_title})" if venue_short_for_title else "")
    )

    ws.mkdir(parents=True, exist_ok=True)
    dirs_to_create = WORKSPACE_DIRS_V1 if resolved_layout == LAYOUT_VERSION_LEGACY else WORKSPACE_DIRS_V2
    for rel in dirs_to_create:
        (ws / rel).mkdir(parents=True, exist_ok=True)

    custom_registry_rel: str | None = None
    if effective_custom_dir is not None and (
        custom_domain_auto_created or custom_venue_auto_created or custom_dir is not None
    ):
        try:
            custom_registry_rel = effective_custom_dir.relative_to(ws).as_posix()
        except ValueError:
            custom_registry_rel = str(effective_custom_dir)

    now = utc_now()
    config: dict[str, Any] = {
        "schema_version": "1.0",
        "layout_version": resolved_layout,
        "project_id": resolved_project_id,
        "title": resolved_title,
        "research_request": resolved_request,
        "entry_mode": resolved_entry,
        "mode": resolved_mode,
        "progression_mode": resolved_progression,
        "domain_id": resolved_domain,
        "domain_in_catalog": domain_in_catalog,
        "custom_domain_auto_created": custom_domain_auto_created,
        "direction_hint": resolved_direction,
        "venue_id": resolved_venue,
        "venue_in_catalog": venue_in_catalog,
        "custom_venue_auto_created": custom_venue_auto_created,
        "target_venue": resolved_target_venue,
        "literature_search_scope": "all_venues_and_preprints",
        "page_limit": resolved_page_limit,
        "custom_registry_dir": custom_registry_rel,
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
            "require_recorded_runs": True,
            "require_blind_review": True,
            "allow_unverified_citations": False,
            "venue_restricted_literature_search": False,
            "min_figure_qa_passes": 2,
        },
    }
    atomic_write_text(ws / "research.yaml", dump_simple_yaml(config))
    atomic_write_text(ws / ".gitignore", WORKSPACE_GITIGNORE)

    for ledger_key in ("claims", "literature"):
        ledger_path = ws_path(ws, ledger_key, layout=resolved_layout) / "ledger.jsonl"
        if not ledger_path.exists() or force:
            atomic_write_text(ledger_path, "")

    atomic_write_json(
        ws_path(ws, "tracks", layout=resolved_layout) / "tracks.json",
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
        probe_report = probe_environment(workspace=ws)
        atomic_write_json(ws_path(ws, "environment", layout=resolved_layout), probe_report)

    state: dict[str, Any] = {
        "schema_version": "1.0",
        "layout_version": resolved_layout,
        "project_id": resolved_project_id,
        "title": resolved_title,
        "current_state": "INIT",
        "previous_state": None,
        "entry_mode": resolved_entry,
        "mode": resolved_mode,
        "progression_mode": resolved_progression,
        "domain_id": resolved_domain,
        "domain_in_catalog": domain_in_catalog,
        "custom_domain_auto_created": custom_domain_auto_created,
        "direction_hint": resolved_direction,
        "venue_id": resolved_venue,
        "target_venue": resolved_target_venue,
        "literature_search_scope": "all_venues_and_preprints",
        "page_limit": resolved_page_limit,
        "venue_in_catalog": venue_in_catalog,
        "custom_venue_auto_created": custom_venue_auto_created,
        "custom_registry_dir": custom_registry_rel,
        "mode_guides": resolved_guides,
        "template": None,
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
        "review_revision_config": {
            "default_rounds": int(default_review_rounds),
            "panel_preset": review_panel,
            "review_mode": "internal",
            "require_user_continue_each_round": True,
        },
        "checkpoints": [],
        "recorded_runs": [],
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
    atomic_write_json(ws_path(ws, "state", layout=resolved_layout), state)
    events_p = ws_path(ws, "events", layout=resolved_layout)
    if force and events_p.exists():
        atomic_write_text(events_p, "")
    append_event(
        ws,
        "project_initialized",
        {
            "project_id": resolved_project_id,
            "layout_version": resolved_layout,
            "entry_mode": resolved_entry,
            "mode": resolved_mode,
            "progression_mode": resolved_progression,
            "domain_id": resolved_domain,
            "domain_in_catalog": domain_in_catalog,
            "custom_domain_auto_created": custom_domain_auto_created,
            "direction_hint": resolved_direction,
            "venue_id": resolved_venue,
            "venue_in_catalog": venue_in_catalog,
            "custom_venue_auto_created": custom_venue_auto_created,
            "custom_registry_dir": custom_registry_rel,
            "literature_search_scope": "all_venues_and_preprints",
            "probed": probe_report is not None,
        },
    )
    if custom_domain_auto_created or custom_venue_auto_created:
        append_event(
            ws,
            "custom_mode_auto_created",
            {
                "domain_id": resolved_domain,
                "venue_id": resolved_venue,
                "custom_registry_dir": custom_registry_rel,
                "custom_guides_created": custom_guides_created,
            },
        )

    effective_template = template_source or (
        inferred["template_request"]["source"]
        if (inferred and inferred.get("template_request"))
        else None
    )
    template_result: dict[str, Any] | None = None
    if effective_template:
        template_result = apply_template(
            workspace=ws,
            source=effective_template,
            venue_id=resolved_venue,
            title=resolved_title,
            page_limit=resolved_page_limit,
            allow_network=allow_template_network,
            overwrite=force,
        )
        config["template"] = {
            "status": template_result["status"],
            "source_kind": template_result["source_kind"],
            "source": template_result["source"],
            "main_tex": template_result.get("main_tex"),
            "document_class": template_result.get("document_class"),
            "column_layout": template_result.get("column_layout"),
        }
        atomic_write_text(ws / "research.yaml", dump_simple_yaml(config))

    env_setup_result: dict[str, Any] | None = None
    env_plan: dict[str, Any] | None = None
    if auto_setup_venv:
        env_setup_result = setup_workspace_environment(ws, domain_id=resolved_domain)
        env_plan = {
            "tier1_workspace_venv": env_setup_result["tier1_workspace_venv"],
            "tier2_system_actions_requiring_confirmation": env_setup_result[
                "tier2_system_actions_requiring_confirmation"
            ],
        }
    elif probe_report is not None:
        env_plan = plan_environment_setup(ws, domain_id=resolved_domain, probe_report=probe_report)

    from literature_engine import (  # local import avoids import-order fragility
        build_retrieval_brief,
        build_split_contexts,
        init_or_update_research_space,
    )

    split_ctx = build_split_contexts(ws, preserve_existing_fields=False)
    init_or_update_research_space(ws)
    brief_mode = "screen" if resolved_entry == "idea-driven" else "scout"
    lit_brief = build_retrieval_brief(ws, role="standalone_retrieval", budget_mode=brief_mode)

    if resolved_layout == LAYOUT_VERSION_STANDARD:
        atomic_write_text(ws / "README.md", render_workspace_readme(ws))

    return {
        "workspace": str(ws),
        "layout_version": resolved_layout,
        "project_id": resolved_project_id,
        "entry_mode": resolved_entry,
        "mode": resolved_mode,
        "progression_mode": resolved_progression,
        "domain_id": resolved_domain,
        "domain_in_catalog": domain_in_catalog,
        "custom_domain_auto_created": custom_domain_auto_created,
        "direction_hint": resolved_direction,
        "venue_id": resolved_venue,
        "venue_in_catalog": venue_in_catalog,
        "custom_venue_auto_created": custom_venue_auto_created,
        "custom_registry_dir": custom_registry_rel,
        "custom_guides_created": custom_guides_created,
        "literature_search_scope": "all_venues_and_preprints",
        "research_context": split_ctx["research_context_path"],
        "venue_context": split_ctx["venue_context_path"],
        "retrieval_brief": lit_brief["md_path"],
        "template": template_result,
        "environment_plan": env_plan,
        "environment_setup": env_setup_result,
        "page_limit": resolved_page_limit,
        "mode_guides": resolved_guides,
        "current_state": "INIT",
        "probed": probe_report is not None,
        "inferred_summary": inferred["human_summary"] if inferred else None,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Initialize an autoresearch workspace.")
    parser.add_argument("-w", "--workspace", default=None, type=Path, help="Target workspace directory (default: ./research_workspace)")
    parser.add_argument(
        "-p",
        "--prompt",
        default=None,
        help="Optional single-sentence CN/EN request; auto-infers modes, domain, venue & template (auto-customizing unlisted fields)",
    )
    parser.add_argument("--project-id", default=None, help="Short slug identifier (auto-derived if omitted)")
    parser.add_argument("--title", default=None, help="Working project title")
    parser.add_argument("--request", dest="research_request", default="", help="Free-text research description")
    parser.add_argument("--entry-mode", default=None, choices=VALID_ENTRY_MODES)
    parser.add_argument("--mode", default=None, choices=VALID_MODES)
    parser.add_argument("--progression", dest="progression_mode", default=None, choices=VALID_PROGRESSION_MODES)
    parser.add_argument("--domain", "--discipline", dest="domain", default=None, help="Domain ID (24 built-in or custom)")
    parser.add_argument("--venue", default=None, help="Target conference/journal venue ID")
    parser.add_argument("--target-venue", default=None)
    parser.add_argument("--page-limit", type=int, default=None)
    parser.add_argument(
        "--template",
        dest="template_source",
        default=None,
        help="Optional LaTeX template source: local path/.zip/dir, venue/class name, or remote URL",
    )
    parser.add_argument(
        "--allow-template-network",
        action="store_true",
        help="Explicit user approval to download a remote http(s) LaTeX template URL during init",
    )
    parser.add_argument(
        "--auto-setup-venv",
        action="store_true",
        help="Automatically create <workspace>/.venv and install missing Tier-1 Python packages during init",
    )
    parser.add_argument("--max-rounds", type=int, default=12)
    parser.add_argument("--max-wall-seconds", type=int, default=14400)
    parser.add_argument("--max-execution-runs", type=int, default=25)
    parser.add_argument("--review-rounds", type=int, default=5, help="Default review/revision loop rounds (1-50, default: 5)")
    parser.add_argument("--review-panel", default="standard", choices=("standard", "deep", "single"), help="Parallel multi-persona review panel preset (default: standard)")
    parser.add_argument("--custom-dir", type=Path, default=None)
    parser.add_argument(
        "--no-auto-customize",
        action="store_true",
        help="Disable automatic custom domain/venue guide creation for out-of-catalog prompts",
    )
    parser.add_argument(
        "--layout",
        default="standard",
        choices=("standard", "legacy"),
        help="Workspace directory layout: 'standard' (Layout v2.0, default) or 'legacy' (v1.0 flat)",
    )
    parser.add_argument("--skip-probe", action="store_true")
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args(argv)

    summary = init_workspace(
        workspace=args.workspace or Path("./research_workspace"),
        project_id=args.project_id,
        title=args.title,
        research_request=args.research_request,
        prompt=args.prompt,
        domain=args.domain,
        venue=args.venue,
        entry_mode=args.entry_mode,
        mode=args.mode,
        progression_mode=args.progression_mode,
        target_venue=args.target_venue,
        page_limit=args.page_limit,
        template_source=args.template_source,
        allow_template_network=args.allow_template_network,
        auto_setup_venv=args.auto_setup_venv,
        max_rounds=args.max_rounds,
        max_wall_seconds=args.max_wall_seconds,
        max_execution_runs=args.max_execution_runs,
        default_review_rounds=args.review_rounds,
        review_panel=args.review_panel,
        custom_dir=args.custom_dir,
        auto_customize=not args.no_auto_customize,
        layout=args.layout,
        skip_probe=args.skip_probe,
        force=args.force,
    )
    print(json.dumps(summary, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

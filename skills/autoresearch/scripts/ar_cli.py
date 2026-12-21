#!/usr/bin/env python3
"""Unified, ergonomic CLI entrypoint for EasyARIS (stdlib-only).

Supports both concise daily commands (`easyaris start`, `infer`, `report`, `review`,
`status`, `pause`, `resume`, `check`, `env`, `template`, `tracks`, `audit`, `release`)
and the full low-level verification toolkit (`init`, `probe`, `catalog`, `track`,
`state`, `validate`, `run`, `handoff`, `fig-render`, `paper-audit`).
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from _common import (  # noqa: E402
    VALID_ENTRY_MODES,
    VALID_MODES,
    VALID_PROGRESSION_MODES,
    append_event,
    resolve_workspace,
)
import build_release_bundle  # noqa: E402
import catalog_manager  # noqa: E402
import env_probe  # noqa: E402
import env_setup  # noqa: E402
import figure_qa  # noqa: E402
import handoff_builder  # noqa: E402
import init_project  # noqa: E402
import ledger_validator  # noqa: E402
import literature_engine  # noqa: E402
import mode_router  # noqa: E402
import paper_auditor  # noqa: E402
import progress_reporter  # noqa: E402
import review_revision_engine  # noqa: E402
import run_recorder  # noqa: E402
import skill_updater  # noqa: E402
import state_manager  # noqa: E402
import template_manager  # noqa: E402
import track_manager  # noqa: E402
import workspace_manager  # noqa: E402


def _cmd_review(argv: list[str]) -> int:
    """Smart review router: peer-review subcommands vs. concise human stage feedback."""
    if argv and argv[0] in ("run", "rubric", "prompt", "import", "record"):
        return int(review_revision_engine.main_peer_review(argv))
    return int(progress_reporter.main_review(argv))


def _cmd_start(argv: list[str]) -> int:
    """One-line zero-friction bootstrap: infer modes/domain/venue/template, init workspace & setup .venv."""
    parser = argparse.ArgumentParser(
        prog="easyaris start",
        description="Initialize an EasyARIS workspace from one sentence (with template binding & optional .venv auto-setup).",
    )
    parser.add_argument("prompt", help="Single-sentence research request (EN or ZH)")
    parser.add_argument("-w", "--workspace", type=Path, default=Path("./research_workspace"), help="Target workspace dir (default: ./research_workspace)")
    parser.add_argument("--domain", default=None, help="Optional domain ID override")
    parser.add_argument("--venue", default=None, help="Optional target venue ID override")
    parser.add_argument("--entry-mode", default=None, choices=VALID_ENTRY_MODES)
    parser.add_argument("--mode", default=None, choices=VALID_MODES)
    parser.add_argument("--progression", default=None, choices=VALID_PROGRESSION_MODES)
    parser.add_argument("--page-limit", type=int, default=None, help="Optional target manuscript page limit")
    parser.add_argument("--max-rounds", type=int, default=12, help="Maximum research workflow rounds (default: 12)")
    parser.add_argument("--max-runs", "--max-execution-runs", dest="max_runs", type=int, default=25, help="Maximum experiment execution runs (default: 25)")
    parser.add_argument("--max-wall-seconds", type=int, default=None, help="Maximum wall-clock budget in seconds (default: 14400)")
    parser.add_argument("--max-hours", type=float, default=None, help="Maximum wall-clock budget in hours (convenience alias for --max-wall-seconds)")
    parser.add_argument("--review-rounds", type=int, default=5, help="Default Review–Revision Loop rounds (1-50, default: 5)")
    parser.add_argument("--review-panel", default="standard", choices=("standard", "deep", "single"), help="Parallel multi-persona review panel preset: standard (3), deep (4), single")
    parser.add_argument("--template", dest="template_source", default=None, help="Optional local/.zip/named/URL LaTeX template")
    parser.add_argument("--allow-template-network", action="store_true", help="Approve downloading a remote template URL")
    parser.add_argument("--layout", default="standard", choices=("standard", "legacy"), help="Workspace layout: standard (v2.0, default) or legacy (v1.0)")
    parser.add_argument("--no-venv", action="store_true", help="Skip automatic <workspace>/.venv creation/install")
    parser.add_argument("--skip-probe", action="store_true", help="Skip local environment probing")
    parser.add_argument("--force", action="store_true", help="Overwrite an existing workspace")
    parser.add_argument("--json", dest="as_json", action="store_true", help="Print full JSON summary")
    args = parser.parse_args(argv)

    if args.max_hours is not None and args.max_wall_seconds is not None:
        print("Error: pass either --max-hours or --max-wall-seconds, not both.", file=sys.stderr)
        return 1
    if args.max_hours is not None:
        if args.max_hours <= 0:
            print("Error: --max-hours must be > 0.", file=sys.stderr)
            return 1
        resolved_wall = int(round(args.max_hours * 3600))
    else:
        resolved_wall = args.max_wall_seconds if args.max_wall_seconds is not None else 14400

    summary = init_project.init_workspace(
        workspace=args.workspace,
        prompt=args.prompt,
        domain=args.domain,
        venue=args.venue,
        entry_mode=args.entry_mode,
        mode=args.mode,
        progression_mode=args.progression,
        page_limit=args.page_limit,
        max_rounds=args.max_rounds,
        max_wall_seconds=resolved_wall,
        max_execution_runs=args.max_runs,
        default_review_rounds=args.review_rounds,
        review_panel=args.review_panel,
        template_source=args.template_source,
        allow_template_network=args.allow_template_network,
        layout=args.layout,
        auto_setup_venv=not args.no_venv,
        skip_probe=args.skip_probe,
        force=args.force,
    )
    if args.as_json:
        print(json.dumps(summary, indent=2, ensure_ascii=False))
        return 0

    print(f"Workspace ready: {summary['workspace']} (layout v{summary.get('layout_version', '2.0')})")
    if summary.get("inferred_summary"):
        print(summary["inferred_summary"])
    if summary.get("retrieval_brief"):
        print(f"Venue-blind retrieval brief: {summary['retrieval_brief']} (Venue Context quarantined in {summary.get('venue_context')})")
    tmpl = summary.get("template")
    if isinstance(tmpl, dict):
        print(f"Template: {tmpl.get('status')} ({tmpl.get('source')})")
        if tmpl.get("requires_user_confirmation"):
            print(f"Action required: {tmpl.get('confirmation_prompt')}")
    env_plan = summary.get("environment_plan") or {}
    t1 = env_plan.get("tier1_workspace_venv") or {}
    t2 = env_plan.get("tier2_system_actions_requiring_confirmation") or []
    if t1:
        print(
            f"Workspace .venv: exists={t1.get('venv_exists')} | "
            f"missing_tier1={len(t1.get('missing_packages', []))}"
        )
    if t2:
        print(f"Optional system installs (ask-once): {len(t2)} item(s) — run `easyaris env --plan` to inspect.")
    print("Next: inspect `easyaris lit brief`, view progress with `easyaris report`, keep files tidy with `easyaris tidy`, or package results with `easyaris pack`.")
    return 0


def _cmd_status(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(prog="easyaris status", description="Show concise workspace status & resume summary.")
    parser.add_argument("workspace_pos", nargs="?", default=None)
    parser.add_argument("-w", "--workspace", dest="workspace_opt", default=None)
    args = parser.parse_args(argv)
    try:
        ws = resolve_workspace(args.workspace_opt or args.workspace_pos, require_existing=True)
    except FileNotFoundError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    print(json.dumps(state_manager.get_resume_summary(ws), indent=2, ensure_ascii=False))
    return 0


def _cmd_pause(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(prog="easyaris pause", description="Pause the active research workflow.")
    parser.add_argument("reason_pos", nargs="?", default=None, help="Pause reason")
    parser.add_argument("-r", "--reason", dest="reason_opt", default=None)
    parser.add_argument("-w", "--workspace", default=None)
    args = parser.parse_args(argv)
    reason = args.reason_opt or args.reason_pos or "Paused by user for review"
    try:
        ws = resolve_workspace(args.workspace, require_existing=True)
    except FileNotFoundError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    state = state_manager.load_state(ws)
    state["paused"] = True
    state["pause_reason"] = reason
    state_manager.save_state(ws, state)
    append_event(ws, "workflow_paused", {"reason": reason})
    print(json.dumps({"ok": True, "workspace": str(ws), "paused": True, "reason": reason}, indent=2, ensure_ascii=False))
    return 0


def _cmd_resume(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(prog="easyaris resume", description="Unpause (if paused) and print resume summary.")
    parser.add_argument("workspace_pos", nargs="?", default=None)
    parser.add_argument("-w", "--workspace", dest="workspace_opt", default=None)
    args = parser.parse_args(argv)
    try:
        ws = resolve_workspace(args.workspace_opt or args.workspace_pos, require_existing=True)
    except FileNotFoundError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    state = state_manager.load_state(ws)
    if state.get("paused"):
        state["paused"] = False
        state["pause_reason"] = None
        state_manager.save_state(ws, state)
        append_event(ws, "workflow_unpaused", {})
    print(json.dumps(state_manager.get_resume_summary(ws), indent=2, ensure_ascii=False))
    return 0


def _cmd_check(argv: list[str]) -> int:
    """Concise alias for `validate --propagate-stale` with auto-workspace discovery."""
    if "--propagate-stale" not in argv and "-h" not in argv and "--help" not in argv:
        argv = [*argv, "--propagate-stale"]
    return int(ledger_validator.main(argv))


def _cmd_tracks(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(prog="easyaris tracks", description="Show research candidate tracks and scores.")
    parser.add_argument("workspace_pos", nargs="?", default=None)
    parser.add_argument("-w", "--workspace", dest="workspace_opt", default=None)
    args = parser.parse_args(argv)
    try:
        ws = resolve_workspace(args.workspace_opt or args.workspace_pos, require_existing=True)
    except FileNotFoundError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return int(track_manager.main(["status", "--workspace", str(ws)]))


EVERYDAY_COMMANDS = {
    "start": ("Initialize workspace, template & .venv from one sentence", _cmd_start),
    "infer": ("Preview inferred modes, domain, venue & template from one sentence", mode_router.main),
    "lit": ("Venue-blind literature retrieval brief, 12D space, dedup, bias audit & incremental refresh", literature_engine.main),
    "config": ("View or update rounds, modes, budgets, domain/venue & page limit", state_manager.main_config),
    "report": ("Inspect stage progress, deliverables, gates & blockers (Markdown/JSON)", progress_reporter.main_report),
    "peer-review": ("Run domain/venue-routed independent paper/research review on full deliverables", review_revision_engine.main_peer_review),
    "revise": ("Project-wide revision: (a) internal review, (b) external prompt, (c) external review", review_revision_engine.main_revise),
    "review-loop": ("Auto multi-round review/revision loop (default 5 rounds, report + stop/continue)", review_revision_engine.main_review_loop),
    "review": ("Record human feedback note / approve / backtrack (or run `review run|prompt|import`)", _cmd_review),
    "status": ("Show concise workspace status & resume summary (auto-detects workspace)", _cmd_status),
    "pause": ("Pause workflow at the current stage for human review", _cmd_pause),
    "resume": ("Unpause workflow (if paused) and print resume summary", _cmd_resume),
    "check": ("Validate ledgers, citations, run manifests & propagate stale claims", _cmd_check),
    "tidy": ("Audit & organize process/result folders into Layout v2.0 (migrates v1, cleans clutter)", workspace_manager.main_tidy),
    "pack": ("One-click build structured release/ deliverables and export clean portable ZIP", workspace_manager.main_pack),
    "env": ("Auto-setup workspace .venv Python packages & plan system installs", env_setup.main),
    "template": ("Bind local/URL (consent-gated) or venue LaTeX templates", template_manager.main),
    "tracks": ("List research candidate branches, scores, and pruned history", _cmd_tracks),
    "audit": ("Audit LaTeX manuscript sources, captions, citations & PDF", paper_auditor.main),
    "release": ("Build final standardized release/ deliverable tree (--zip for portable archive)", build_release_bundle.main),
    "update": ("Check for updates or safely update installed EasyARIS skill copies", skill_updater.main),
}

ADVANCED_COMMANDS = {
    "organize": ("Alias for tidy (audit/organize workspace & migrate legacy v1 -> Layout v2.0)", workspace_manager.main_tidy),
    "package": ("Alias for pack (one-click structured release/ bundle + portable ZIP)", workspace_manager.main_pack),
    "literature": ("Alias for lit (venue-blind literature retrieval & bias auditing)", literature_engine.main),
    "set": ("Short alias for config (view or update workspace parameters)", state_manager.main_config),
    "loop": ("Short alias for review-loop (multi-round internal review & revision)", review_revision_engine.main_review_loop),
    "init": ("Initialize a workspace with full explicit flags", init_project.main),
    "probe": ("Probe OS, hardware, TeX, solvers, and Python packages", env_probe.main),
    "setup-env": ("Alias for env (workspace .venv setup & Tier-2 system plan)", env_setup.main),
    "env-setup": ("Alias for env", env_setup.main),
    "catalog": ("Browse 24 domains & 97 venues, or register custom styles", catalog_manager.main),
    "track": ("Full branch lifecycle manager (add, score, prune, focus, init-subproject)", track_manager.main),
    "state": ("Full state-machine controller (transition, set-gate, decide, checkpoint)", state_manager.main),
    "validate": ("Full ledger & run validator with fine-grained flags", ledger_validator.main),
    "run": ("Record or verify reproducible experiment run manifests", run_recorder.main),
    "handoff": ("Build stripped blind-review handoff packets", handoff_builder.main),
    "fig-render": ("Compile TikZ or execute Matplotlib script & run 300 DPI QA", figure_qa.main),
    "fig-qa": ("Alias for fig-render", figure_qa.main),
    "paper-audit": ("Alias for audit (LaTeX/PDF static & compiled auditor)", paper_auditor.main),
}

COMMANDS = {**EVERYDAY_COMMANDS, **ADVANCED_COMMANDS}


def _print_help() -> None:
    print("usage: easyaris <command> [args...]\n")
    print("EasyARIS — concise stdlib-only CLI for auditable AI research workflows.")
    print("Tip: inside a workspace (or with EASYARIS_WORKSPACE set), `-w <dir>` can be omitted.\n")
    print("everyday commands:")
    for name, (desc, _) in EVERYDAY_COMMANDS.items():
        print(f"  {name:<12} {desc}")
    print("\nworkflow & verification commands:")
    for name, (desc, _) in ADVANCED_COMMANDS.items():
        print(f"  {name:<12} {desc}")
    print("\nExamples:")
    print('  easyaris infer "Find a feasible topic in optimal transport targeting ICML."')
    print('  easyaris start "Research KV cache compression targeting ICML using ./icml.zip template"')
    print("  easyaris config --review-rounds 3 --max-rounds 15 --max-runs 30 --mode guided")
    print("  easyaris report --save")
    print("  easyaris peer-review")
    print("  easyaris revise --mode internal   # or --mode external-prompt / --mode external --file rev.md")
    print("  easyaris review-loop start --rounds 5")
    print("  easyaris update --check           # or `easyaris update --all-installed`")
    print("\nRun `easyaris <command> --help` for subcommand options.")


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if not args or args[0] in ("-h", "--help", "help"):
        _print_help()
        return 0
    if args[0] in ("-V", "--version"):
        print("easyaris / autoresearch-kit 0.3.0")
        return 0

    cmd = args[0]
    rest = args[1:]
    if cmd not in COMMANDS:
        print(f"Unknown command: {cmd!r}\n", file=sys.stderr)
        _print_help()
        return 2

    _, handler = COMMANDS[cmd]
    return int(handler(rest))


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Unified CLI entrypoint for the autoresearch-skill deterministic stdlib toolkit."""

from __future__ import annotations

import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import archive_sealer  # noqa: E402
import build_release_bundle  # noqa: E402
import catalog_manager  # noqa: E402
import env_probe  # noqa: E402
import env_setup  # noqa: E402
import figure_qa  # noqa: E402
import handoff_builder  # noqa: E402
import init_project  # noqa: E402
import ledger_validator  # noqa: E402
import mode_router  # noqa: E402
import paper_auditor  # noqa: E402
import state_manager  # noqa: E402
import template_manager  # noqa: E402
import track_manager  # noqa: E402

COMMANDS = {
    "probe": ("Probe OS, hardware, TeX, solvers, and optional packages", env_probe.main),
    "setup-env": ("Auto-setup workspace .venv Python packages & plan confirmation-gated system installs", env_setup.main),
    "env-setup": ("Alias for setup-env", env_setup.main),
    "infer": ("Infer 4-level entry mode, oversight, progression, domain, venue & template from one sentence", mode_router.main),
    "catalog": ("Browse 24 domains & 97 venues, or register custom domain/venue style modes", catalog_manager.main),
    "init": ("Initialize a standardized workspace (explicit flags or zero-friction --prompt)", init_project.main),
    "template": ("Bind local/URL (consent-gated) or layout-matched conference LaTeX templates", template_manager.main),
    "track": ("Manage idea progression tracks (focused, multi-candidate, adaptive, portfolio)", track_manager.main),
    "state": ("Manage state machine transitions, budgets, gates, and resume", state_manager.main),
    "validate": ("Validate ledgers, schemas, citations, seals, and stale claim DAG", ledger_validator.main),
    "seal": ("Create or verify immutable SHA-256 run archives", archive_sealer.main),
    "handoff": ("Build context-isolated blind-review handoff packets", handoff_builder.main),
    "fig-render": ("Compile TikZ or execute Matplotlib script and run 300 DPI QA", figure_qa.main),
    "fig-qa": ("Alias for fig-render", figure_qa.main),
    "paper-audit": ("Lint LaTeX sources, captions, code leaks, citations, logs, and PDF", paper_auditor.main),
    "release": ("Build final hashed release bundle with honest outcome status", build_release_bundle.main),
}


def _print_help() -> None:
    print("usage: ar_cli.py <command> [args...]\n")
    print("Deterministic Python stdlib toolkit for autoresearch-skill.\n")
    print("commands:")
    for name, (desc, _) in COMMANDS.items():
        print(f"  {name:<14} {desc}")
    print("\nRun `ar_cli.py <command> --help` for subcommand options.")


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if not args or args[0] in ("-h", "--help", "help"):
        _print_help()
        return 0
    if args[0] in ("-V", "--version"):
        print("autoresearch-kit 0.3.0")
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

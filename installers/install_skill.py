#!/usr/bin/env python3
"""Cross-platform universal installer for autoresearch-skill across 6+ AI hosts.

Python 3.10+ standard library only. Supports:
  - Hosts: codex, claude-code, antigravity, trae, dsh, workbuddy, agents, all
  - Scopes: global, workspace
  - Modes: copy (default; safest on Windows/sandboxes), symlink (optional on Unix)
  - Extras: --legacy-codex, --install-plugin (Claude Code), --target-dir (dsh/custom)
  - Utilities: --export-zip <path>, --dry-run, --uninstall
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
import zipfile
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILL_SOURCE = REPO_ROOT / "skills" / "autoresearch"
CLAUDE_PLUGIN_SOURCE = REPO_ROOT / "plugins" / "claude-code"

SUPPORTED_HOSTS = (
    "codex",
    "claude-code",
    "antigravity",
    "trae",
    "dsh",
    "workbuddy",
    "agents",
)

IGNORE_PATTERNS = shutil.ignore_patterns(
    "__pycache__",
    "*.pyc",
    "*.pyo",
    ".DS_Store",
    "*.tmp",
)


def _resolve_home(home_override: Path | None) -> Path:
    if home_override is not None:
        return home_override.expanduser().resolve()
    env_home = os.environ.get("HOME") or os.environ.get("USERPROFILE")
    if env_home:
        return Path(env_home).expanduser().resolve()
    return Path.home().resolve()


def resolve_target_paths(
    host: str,
    scope: str,
    home_dir: Path,
    workspace_dir: Path | None = None,
    legacy_codex: bool = False,
    target_dir: Path | None = None,
) -> list[dict[str, Any]]:
    """Compute exact destination paths for a given host and scope."""
    if scope == "workspace":
        if workspace_dir is None:
            raise ValueError("--workspace is required when --scope workspace is used")
        ws = workspace_dir.expanduser().resolve()
    else:
        ws = None

    targets: list[dict[str, Any]] = []

    if host == "agents":
        dest = (ws / ".agents" / "skills" / "autoresearch") if ws else (home_dir / ".agents" / "skills" / "autoresearch")
        targets.append({"host": "agents", "kind": "skill", "path": dest})

    elif host == "codex":
        dest = (ws / ".agents" / "skills" / "autoresearch") if ws else (home_dir / ".agents" / "skills" / "autoresearch")
        targets.append({"host": "codex", "kind": "skill", "path": dest})
        if legacy_codex and scope == "global":
            targets.append(
                {
                    "host": "codex-legacy",
                    "kind": "skill",
                    "path": home_dir / ".codex" / "skills" / "autoresearch",
                }
            )

    elif host == "claude-code":
        dest = (ws / ".claude" / "skills" / "autoresearch") if ws else (home_dir / ".claude" / "skills" / "autoresearch")
        targets.append({"host": "claude-code", "kind": "skill", "path": dest})

    elif host == "antigravity":
        dest = (
            (ws / ".agents" / "skills" / "autoresearch")
            if ws
            else (home_dir / ".gemini" / "config" / "skills" / "autoresearch")
        )
        targets.append({"host": "antigravity", "kind": "skill", "path": dest})

    elif host == "trae":
        dest = (ws / ".trae" / "skills" / "autoresearch") if ws else (home_dir / ".trae" / "skills" / "autoresearch")
        targets.append({"host": "trae", "kind": "skill", "path": dest})

    elif host == "workbuddy":
        dest = (
            (ws / ".workbuddy" / "skills" / "autoresearch")
            if ws
            else (home_dir / ".workbuddy" / "skills" / "autoresearch")
        )
        targets.append({"host": "workbuddy", "kind": "skill", "path": dest})

    elif host == "dsh":
        if target_dir is not None:
            dest = target_dir.expanduser().resolve()
            if dest.name != "autoresearch":
                dest = dest / "autoresearch"
        elif ws is not None:
            dest = ws / ".agents" / "skills" / "autoresearch"
        else:
            dest = home_dir / ".agents" / "skills" / "autoresearch"
        targets.append({"host": "dsh", "kind": "skill", "path": dest})

    else:
        raise ValueError(f"Unknown host: {host!r}")

    return targets


def _remove_path(dest: Path) -> None:
    if dest.is_symlink() or dest.is_file():
        dest.unlink()
    elif dest.is_dir():
        shutil.rmtree(dest)


def _install_one(src: Path, dest: Path, mode: str, dry_run: bool) -> dict[str, Any]:
    action = "symlink" if mode == "symlink" else "copy"
    if dry_run:
        return {
            "action": f"dry_run_{action}",
            "source": str(src),
            "destination": str(dest),
            "ok": True,
        }

    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() or dest.is_symlink():
        _remove_path(dest)

    if mode == "symlink":
        if os.name == "nt":
            # Fallback safely if Windows symlink privilege is unavailable
            try:
                dest.symlink_to(src, target_is_directory=True)
            except OSError:
                shutil.copytree(src, dest, ignore=IGNORE_PATTERNS)
                action = "copy_fallback_windows"
        else:
            dest.symlink_to(src, target_is_directory=True)
    else:
        shutil.copytree(src, dest, ignore=IGNORE_PATTERNS)

    return {
        "action": action,
        "source": str(src),
        "destination": str(dest),
        "ok": True,
    }


def _install_claude_plugin(
    scope: str,
    home_dir: Path,
    workspace_dir: Path | None,
    dry_run: bool,
) -> dict[str, Any]:
    base = (workspace_dir.expanduser().resolve() / ".claude") if (scope == "workspace" and workspace_dir) else (home_dir / ".claude")
    dest = base / "plugins" / "autoresearch"
    if dry_run:
        return {
            "host": "claude-code-plugin",
            "action": "dry_run_copy_plugin",
            "source": str(CLAUDE_PLUGIN_SOURCE),
            "destination": str(dest),
            "ok": True,
        }
    if dest.exists() or dest.is_symlink():
        _remove_path(dest)
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(CLAUDE_PLUGIN_SOURCE, dest, ignore=IGNORE_PATTERNS)
    # Sync single-source-of-truth skill inside the installed plugin bundle
    synced_skill = dest / "skills" / "autoresearch"
    if synced_skill.exists() or synced_skill.is_symlink():
        _remove_path(synced_skill)
    synced_skill.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(SKILL_SOURCE, synced_skill, ignore=IGNORE_PATTERNS)
    return {
        "host": "claude-code-plugin",
        "action": "copy_plugin_with_synced_skill",
        "source": str(CLAUDE_PLUGIN_SOURCE),
        "destination": str(dest),
        "ok": True,
    }


def export_skill_zip(zip_path: str | Path, dry_run: bool = False) -> dict[str, Any]:
    """Export a clean autoresearch skill .zip archive (for WorkBuddy / ChatGPT / Codex upload)."""
    out = Path(zip_path).expanduser().resolve()
    files_added: list[str] = []

    for fpath in sorted(SKILL_SOURCE.rglob("*")):
        if not fpath.is_file():
            continue
        if "__pycache__" in fpath.parts or fpath.suffix in (".pyc", ".pyo") or fpath.name == ".DS_Store":
            continue
        arcname = (Path("autoresearch") / fpath.relative_to(SKILL_SOURCE)).as_posix()
        files_added.append(arcname)

    if dry_run:
        return {
            "action": "dry_run_export_zip",
            "zip_path": str(out),
            "file_count": len(files_added),
            "ok": True,
        }

    out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for arcname in files_added:
            rel = Path(arcname).relative_to("autoresearch")
            zf.write(SKILL_SOURCE / rel, arcname=arcname)

    return {
        "action": "export_zip",
        "zip_path": str(out),
        "file_count": len(files_added),
        "size_bytes": out.stat().st_size,
        "ok": True,
    }


def run_installer(
    hosts: list[str],
    scope: str = "global",
    mode: str | None = None,
    workspace: Path | None = None,
    home: Path | None = None,
    legacy_codex: bool = False,
    install_plugin: bool = False,
    target_dir: Path | None = None,
    export_zip: Path | None = None,
    dry_run: bool = False,
    uninstall: bool = False,
) -> dict[str, Any]:
    if not SKILL_SOURCE.is_dir():
        raise FileNotFoundError(f"Skill source directory not found: {SKILL_SOURCE}")

    resolved_mode = mode or "copy"
    home_dir = _resolve_home(home)
    operations: list[dict[str, Any]] = []
    notes: list[str] = []

    if export_zip is not None:
        operations.append(export_skill_zip(export_zip, dry_run=dry_run))

    expanded_hosts: list[str] = []
    for h in hosts:
        if h == "all":
            expanded_hosts.extend(SUPPORTED_HOSTS)
        else:
            expanded_hosts.append(h)

    seen_destinations: set[Path] = set()
    for host in expanded_hosts:
        for target in resolve_target_paths(
            host=host,
            scope=scope,
            home_dir=home_dir,
            workspace_dir=workspace,
            legacy_codex=legacy_codex,
            target_dir=target_dir,
        ):
            dest: Path = target["path"]
            if dest in seen_destinations:
                operations.append(
                    {
                        "host": target["host"],
                        "action": "deduplicated_same_path",
                        "destination": str(dest),
                        "ok": True,
                    }
                )
            else:
                seen_destinations.add(dest)

                if uninstall:
                    existed = dest.exists() or dest.is_symlink()
                    if not dry_run and existed:
                        _remove_path(dest)
                    operations.append(
                        {
                            "host": target["host"],
                            "action": "dry_run_uninstall" if dry_run else ("removed" if existed else "not_present"),
                            "destination": str(dest),
                            "ok": True,
                        }
                    )
                else:
                    res = _install_one(SKILL_SOURCE, dest, mode=resolved_mode, dry_run=dry_run)
                    res["host"] = target["host"]
                    operations.append(res)

            if host == "dsh" and not uninstall:
                notes.append(
                    "DeepSeek Harness (dsh): register the copied skill path in your dsh skill paths "
                    f"({dest}) and optionally install the Cordis bridge plugin in plugins/dsh/ "
                    "(`cd plugins/dsh && npm install && npm run build`)."
                )

        if host == "claude-code" and install_plugin:
            if uninstall:
                base = (workspace.expanduser().resolve() / ".claude") if (scope == "workspace" and workspace) else (home_dir / ".claude")
                p_dest = base / "plugins" / "autoresearch"
                existed = p_dest.exists() or p_dest.is_symlink()
                if not dry_run and existed:
                    _remove_path(p_dest)
                operations.append(
                    {
                        "host": "claude-code-plugin",
                        "action": "dry_run_uninstall" if dry_run else ("removed" if existed else "not_present"),
                        "destination": str(p_dest),
                        "ok": True,
                    }
                )
            else:
                operations.append(_install_claude_plugin(scope, home_dir, workspace, dry_run=dry_run))

    return {
        "ok": True,
        "skill_source": str(SKILL_SOURCE),
        "scope": scope,
        "mode": resolved_mode,
        "dry_run": dry_run,
        "uninstall": uninstall,
        "operations": operations,
        "notes": notes,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Install, uninstall, or package autoresearch-skill across AI coding hosts."
    )
    parser.add_argument(
        "--host",
        action="append",
        choices=list(SUPPORTED_HOSTS) + ["all"],
        help="Target host(s). May be specified multiple times. Use 'all' for all hosts.",
    )
    parser.add_argument("--scope", choices=("global", "workspace"), default="global")
    parser.add_argument("--workspace", type=Path, default=None, help="Workspace path when --scope workspace")
    parser.add_argument("--home", type=Path, default=None, help="Override home directory (useful for testing)")
    parser.add_argument(
        "--mode",
        choices=("copy", "symlink"),
        default="copy",
        help="Install mode: 'copy' (default, portable) or 'symlink' (optional on Unix)",
    )
    parser.add_argument(
        "--legacy-codex",
        action="store_true",
        help="Also install to legacy ~/.codex/skills/autoresearch when --host codex",
    )
    parser.add_argument(
        "--install-plugin",
        action="store_true",
        help="Also install native Claude Code plugin + isolated reviewer/verifier subagents",
    )
    parser.add_argument(
        "--target-dir",
        type=Path,
        default=None,
        help="Custom target directory (used for dsh skill registration)",
    )
    parser.add_argument(
        "--export-zip",
        type=Path,
        default=None,
        help="Build a clean .zip bundle for WorkBuddy / ChatGPT / Codex skill upload",
    )
    parser.add_argument("--dry-run", action="store_true", help="Print planned operations without writing files")
    parser.add_argument("--uninstall", action="store_true", help="Remove installed skill from target host(s)")

    args = parser.parse_args(argv)
    hosts = args.host or ([] if args.export_zip else ["agents"])

    result = run_installer(
        hosts=hosts,
        scope=args.scope,
        mode=args.mode,
        workspace=args.workspace,
        home=args.home,
        legacy_codex=args.legacy_codex,
        install_plugin=args.install_plugin,
        target_dir=args.target_dir,
        export_zip=args.export_zip,
        dry_run=args.dry_run,
        uninstall=args.uninstall,
    )
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

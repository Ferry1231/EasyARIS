#!/usr/bin/env python3
"""Cross-platform universal installer for EasyARIS AutoResearch Skill across 23 AI coding tools.

Python 3.10+ standard library only. Supports:
  - Software: claude-code, antigravity, codex, cursor, devin, factory-droid, gemini-cli,
              github-copilot, grok-build, kimi-code, opencode, pi, qwen-code, hermes,
              muse, trae, dsh, tokenworks, workbuddy, codebuddy, qoder, qoder-cn, zcode,
              minimax-code, agents, all
  - Scopes: global, workspace
  - Modes: copy (default; safest on Windows/sandboxes), symlink (optional on Unix)
  - Extras: --legacy-codex, --install-plugin (Claude Code & MiniMax Code), --target-dir (dsh/tokenworks/custom)
  - Utilities: --export-zip <path>, --dry-run, --uninstall
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILL_SOURCE = REPO_ROOT / "skills" / "autoresearch"
CLAUDE_PLUGIN_SOURCE = REPO_ROOT / "plugins" / "claude-code"
MINIMAX_MANIFEST_SOURCE = REPO_ROOT / ".minimax-plugin" / "plugin.json"
MINIMAX_ICON_REL = Path("assets") / "readme" / "logo.png"

SUPPORTED_HOSTS = (
    "claude-code",
    "antigravity",
    "codex",
    "cursor",
    "devin",
    "factory-droid",
    "gemini-cli",
    "github-copilot",
    "grok-build",
    "kimi-code",
    "opencode",
    "pi",
    "qwen-code",
    "hermes",
    "muse",
    "trae",
    "dsh",
    "tokenworks",
    "workbuddy",
    "codebuddy",
    "qoder",
    "qoder-cn",
    "zcode",
    "minimax-code",
    "agents",
)
SUPPORTED_SOFTWARE = SUPPORTED_HOSTS

HOST_ALIASES: dict[str, str] = {
    "claude": "claude-code",
    "agy": "antigravity",
    "cursor-agent": "cursor",
    "droid": "factory-droid",
    "gemini": "gemini-cli",
    "copilot": "github-copilot",
    "grok": "grok-build",
    "kimi": "kimi-code",
    "qwen": "qwen-code",
    "trae-cli": "trae",
    "traecli": "trae",
    "ustc-tokenworks": "tokenworks",
    "token-works": "tokenworks",
    "ciyuangongfang": "tokenworks",
    "workbuddy-cli": "codebuddy",
    "qodercli": "qoder",
    "qodercn": "qoder-cn",
    "qoderclicn": "qoder-cn",
    "zcode-cli": "zcode",
    "z-code": "zcode",
    "minimax": "minimax-code",
    "mcode": "minimax-code",
}

HOST_NATIVE_TIPS: dict[str, str] = {
    "claude-code": (
        "Claude Code CLI also supports non-interactive shell commands: "
        "`claude plugin marketplace add Ferry1231/EasyARIS` then "
        "`claude plugin install autoresearch@easyaris-marketplace` "
        "(or `/plugin marketplace add Ferry1231/EasyARIS` inside a session)."
    ),
    "antigravity": (
        "Antigravity CLI (`agy`) supports direct GitHub plugin install: "
        "`agy plugin install https://github.com/Ferry1231/EasyARIS` "
        "(manage via `agy plugin list|enable|disable|uninstall`)."
    ),
    "codex": (
        "Codex CLI also supports custom GitHub marketplace install: "
        "`codex plugin marketplace add Ferry1231/EasyARIS`, then enable `autoresearch` in `/plugins`."
    ),
    "cursor": (
        "Cursor Desktop (renamed to Grok Build Desktop / Agents Window on Nov 30, 2026) and Grok Bot "
        "still use `.cursor-plugin/plugin.json` and `.cursor-plugin/marketplace.json`. "
        "Legacy `cursor-agent` and `~/.cursor/skills/autoresearch` keep working; for the unified Grok Build 2.0 CLI, "
        "use `grok plugin install Ferry1231/EasyARIS --trust`."
    ),
    "devin": (
        "Devin CLI supports direct GitHub or local-linked plugin install: "
        "`devin plugins install Ferry1231/EasyARIS` or `devin plugins install --local ./EasyARIS`."
    ),
    "factory-droid": (
        "Factory Droid CLI supports custom GitHub marketplace install: "
        "`droid plugin marketplace add https://github.com/Ferry1231/EasyARIS` then "
        "`droid plugin install autoresearch@easyaris-marketplace --scope user`."
    ),
    "gemini-cli": (
        "Gemini CLI supports direct GitHub or local extension install via root `gemini-extension.json`: "
        "`gemini extensions install https://github.com/Ferry1231/EasyARIS` or `gemini extensions install ./EasyARIS`."
    ),
    "github-copilot": (
        "GitHub Copilot CLI supports direct plugin install (`copilot plugin install Ferry1231/EasyARIS`), "
        "custom GitHub marketplace (`copilot plugin marketplace add Ferry1231/EasyARIS` + "
        "`copilot plugin install autoresearch@easyaris-marketplace`), and direct skills (`copilot skill add ./skills/autoresearch`)."
    ),
    "grok-build": (
        "Grok Build CLI (`grok`) requires `--trust` to activate plugin skills: "
        "`grok plugin marketplace add Ferry1231/EasyARIS && grok plugin install autoresearch@easyaris-marketplace --trust` "
        "(or `grok plugin install Ferry1231/EasyARIS --trust`). Verify with `grok inspect`."
    ),
    "kimi-code": (
        "Kimi Code CLI supports shell install (`kimi plugin install https://github.com/Ferry1231/EasyARIS` "
        "or `kimi plugin install ./EasyARIS`) as well as in-session `/plugins install https://github.com/Ferry1231/EasyARIS`."
    ),
    "opencode": (
        "OpenCode CLI supports direct GitHub plugin loading via `opencode.json` "
        "(V1: `\"plugin\": [\"autoresearch@git+https://github.com/Ferry1231/EasyARIS.git\"]`; "
        "V2 2.0.4+: `\"plugins\": [\"autoresearch@git+https://github.com/Ferry1231/EasyARIS.git\"]`)."
    ),
    "pi": (
        "Pi CLI supports direct GitHub package install (`pi install git:github.com/Ferry1231/EasyARIS`) "
        "and temporary local testing (`pi -e /path/to/EasyARIS`)."
    ),
    "qwen-code": (
        "Qwen Code CLI supports direct GitHub extension install (`qwen extensions install https://github.com/Ferry1231/EasyARIS`) "
        "and local development linking (`qwen extensions link .`) via root `qwen-extension.json`."
    ),
    "hermes": (
        "Hermes Agent CLI supports direct GitHub or local plugin install: "
        "`hermes plugins install Ferry1231/EasyARIS --enable`."
    ),
    "muse": (
        "Muse CLI supports native plugin install from a local clone: "
        "`muse plugins install ./EasyARIS && muse plugins approve autoresearch`."
    ),
    "trae": (
        "TRAE CLI (`traecli` / TraeCode CLI 2.0) also supports custom GitHub marketplace install: "
        "`traecli plugin marketplace add Ferry1231/EasyARIS` then `traecli plugin install autoresearch@easyaris-marketplace`."
    ),
    "tokenworks": (
        "USTC TokenWorks (Desktop v0.2.201+ / DeepSeek Harness runtime) supports native zero-build GitHub plugin install: "
        "open sidebar Plugins -> Add Plugin and paste `https://github.com/Ferry1231/EasyARIS` "
        "(keep the default npm/China mirror source; do NOT paste the GitHub URL into Custom registry), "
        "or import `skills/autoresearch/` via Skills -> Import Folder."
    ),
    "workbuddy": (
        "WorkBuddy Desktop supports GUI ZIP upload (`./install.sh --export-zip ./autoresearch-skill.zip`). "
        "For WorkBuddy / CodeBuddy Code CLI (`codebuddy`), also run `--software codebuddy` or "
        "`codebuddy plugin marketplace add Ferry1231/EasyARIS && codebuddy plugin install autoresearch@easyaris-marketplace`."
    ),
    "codebuddy": (
        "CodeBuddy Code CLI (`codebuddy`, the companion CLI for WorkBuddy) supports custom GitHub marketplace install: "
        "`codebuddy plugin marketplace add Ferry1231/EasyARIS` then "
        "`codebuddy plugin install autoresearch@easyaris-marketplace`, or local testing via `codebuddy --plugin-dir ./EasyARIS`."
    ),
    "qoder": (
        "Qoder (International, qoder.com) uses `.qoder-plugin/plugin.json` & `.qoder-plugin/marketplace.json`: "
        "`qoder plugins marketplace add https://github.com/Ferry1231/EasyARIS.git && "
        "qoder plugins install autoresearch@easyaris-marketplace` (or `qoder plugins install ./EasyARIS` / `qoder --plugin-dir ./EasyARIS`)."
    ),
    "qoder-cn": (
        "Qoder CN (China Edition, qoder.cn, formerly Lingma) shares `.qoder-plugin/` manifests and uses `~/.qoder-cn/skills/`: "
        "`qodercn plugins marketplace add https://github.com/Ferry1231/EasyARIS.git && "
        "qodercn plugins install autoresearch@easyaris-marketplace` (or `qoderclicn` on earlier releases / local clone `./EasyARIS`)."
    ),
    "zcode": (
        "ZCode (Desktop & `zcode` CLI) reads `.zcode-plugin/plugin.json` and `.claude-plugin/marketplace.json`: "
        "run `zcode plugins marketplace add Ferry1231/EasyARIS && zcode plugins install autoresearch@easyaris-marketplace --scope user "
        "&& zcode plugins enable autoresearch@easyaris-marketplace`, or in ZCode Desktop open Plugin Marketplace -> Add -> Add plugin marketplace -> `Ferry1231/EasyARIS`."
    ),
    "minimax-code": (
        "MiniMax Code (Desktop & `mcode` CLI) reads `.minimax-plugin/plugin.json` (Plugin V1) and `.claude-plugin/marketplace.json`: "
        "in MiniMax Code Desktop open Plugins -> Add marketplace -> `Ferry1231/EasyARIS`; for `mcode` CLI local plugins, "
        "run with `--install-plugin` to stage `~/.minimax/plugins/autoresearch` and verify via `mcode plugin list --available --marketplace local` or `/plugins` (Ctrl+R)."
    ),
}

IGNORE_PATTERNS = shutil.ignore_patterns(
    "__pycache__",
    "*.pyc",
    "*.pyo",
    ".DS_Store",
    "*.tmp",
)


def normalize_host(host: str) -> str:
    key = host.strip().lower()
    return HOST_ALIASES.get(key, key)


def _resolve_home(home_override: Path | None) -> Path:
    if home_override is not None:
        return home_override.expanduser().resolve()
    env_home = os.environ.get("HOME") or os.environ.get("USERPROFILE")
    if env_home:
        return Path(env_home).expanduser().resolve()
    return Path.home().resolve()


def _resolve_tokenworks_data_dir(home_dir: Path, home_override: Path | None) -> Path:
    """Resolve USTC TokenWorks isolated DSH runtime directory across Windows/macOS/Linux."""
    if home_override is None:
        env_dir = os.environ.get("TOKENWORKS_DATA_DIR")
        if env_dir:
            return Path(env_dir).expanduser().resolve()
    if sys.platform == "win32":
        if home_override is None:
            appdata = os.environ.get("APPDATA")
            if appdata:
                return Path(appdata).expanduser().resolve() / "tokenworks-desktop-harness"
        return home_dir / "AppData" / "Roaming" / "tokenworks-desktop-harness"
    if sys.platform == "darwin":
        return home_dir / "Library" / "Application Support" / "tokenworks-desktop-harness"
    if home_override is None:
        xdg_cfg = os.environ.get("XDG_CONFIG_HOME")
        if xdg_cfg:
            return Path(xdg_cfg).expanduser().resolve() / "tokenworks-desktop-harness"
    return home_dir / ".config" / "tokenworks-desktop-harness"


def resolve_target_paths(
    host: str,
    scope: str,
    home_dir: Path,
    workspace_dir: Path | None = None,
    legacy_codex: bool = False,
    target_dir: Path | None = None,
    home_override: Path | None = None,
) -> list[dict[str, Any]]:
    """Compute exact destination paths for a given host and scope."""
    host = normalize_host(host)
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

    elif host == "cursor":
        dest = (ws / ".cursor" / "skills" / "autoresearch") if ws else (home_dir / ".cursor" / "skills" / "autoresearch")
        targets.append({"host": "cursor", "kind": "skill", "path": dest})

    elif host == "devin":
        dest = (
            (ws / ".agents" / "skills" / "autoresearch")
            if ws
            else (home_dir / ".config" / "devin" / "skills" / "autoresearch")
        )
        targets.append({"host": "devin", "kind": "skill", "path": dest})

    elif host == "factory-droid":
        dest = (ws / ".factory" / "skills" / "autoresearch") if ws else (home_dir / ".factory" / "skills" / "autoresearch")
        targets.append({"host": "factory-droid", "kind": "skill", "path": dest})

    elif host == "gemini-cli":
        dest = (ws / ".gemini" / "skills" / "autoresearch") if ws else (home_dir / ".gemini" / "skills" / "autoresearch")
        targets.append({"host": "gemini-cli", "kind": "skill", "path": dest})

    elif host == "github-copilot":
        dest = (
            (ws / ".github" / "skills" / "autoresearch")
            if ws
            else (home_dir / ".copilot" / "skills" / "autoresearch")
        )
        targets.append({"host": "github-copilot", "kind": "skill", "path": dest})

    elif host == "grok-build":
        dest = (ws / ".grok" / "skills" / "autoresearch") if ws else (home_dir / ".grok" / "skills" / "autoresearch")
        targets.append({"host": "grok-build", "kind": "skill", "path": dest})

    elif host == "kimi-code":
        dest = (ws / ".kimi" / "skills" / "autoresearch") if ws else (home_dir / ".kimi" / "skills" / "autoresearch")
        targets.append({"host": "kimi-code", "kind": "skill", "path": dest})

    elif host == "opencode":
        dest = (
            (ws / ".opencode" / "skills" / "autoresearch")
            if ws
            else (home_dir / ".config" / "opencode" / "skills" / "autoresearch")
        )
        targets.append({"host": "opencode", "kind": "skill", "path": dest})

    elif host == "pi":
        dest = (
            (ws / ".pi" / "skills" / "autoresearch")
            if ws
            else (home_dir / ".pi" / "agent" / "skills" / "autoresearch")
        )
        targets.append({"host": "pi", "kind": "skill", "path": dest})

    elif host == "qwen-code":
        dest = (ws / ".qwen" / "skills" / "autoresearch") if ws else (home_dir / ".qwen" / "skills" / "autoresearch")
        targets.append({"host": "qwen-code", "kind": "skill", "path": dest})

    elif host == "hermes":
        dest = (ws / ".hermes" / "skills" / "autoresearch") if ws else (home_dir / ".hermes" / "skills" / "autoresearch")
        targets.append({"host": "hermes", "kind": "skill", "path": dest})

    elif host == "muse":
        dest = (ws / ".muse" / "skills" / "autoresearch") if ws else (home_dir / ".muse" / "skills" / "autoresearch")
        targets.append({"host": "muse", "kind": "skill", "path": dest})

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

    elif host == "codebuddy":
        dest = (
            (ws / ".codebuddy" / "skills" / "autoresearch")
            if ws
            else (home_dir / ".codebuddy" / "skills" / "autoresearch")
        )
        targets.append({"host": "codebuddy", "kind": "skill", "path": dest})

    elif host == "qoder":
        dest = (
            (ws / ".qoder" / "skills" / "autoresearch")
            if ws
            else (home_dir / ".qoder" / "skills" / "autoresearch")
        )
        targets.append({"host": "qoder", "kind": "skill", "path": dest})

    elif host == "qoder-cn":
        dest = (
            (ws / ".qoder" / "skills" / "autoresearch")
            if ws
            else (home_dir / ".qoder-cn" / "skills" / "autoresearch")
        )
        targets.append({"host": "qoder-cn", "kind": "skill", "path": dest})

    elif host == "zcode":
        dest = (
            (ws / ".zcode" / "skills" / "autoresearch")
            if ws
            else (home_dir / ".zcode" / "skills" / "autoresearch")
        )
        targets.append({"host": "zcode", "kind": "skill", "path": dest})

    elif host == "minimax-code":
        dest = (
            (ws / ".minimax" / "skills" / "autoresearch")
            if ws
            else (home_dir / ".agents" / "skills" / "autoresearch")
        )
        targets.append({"host": "minimax-code", "kind": "skill", "path": dest})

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

    elif host == "tokenworks":
        if target_dir is not None:
            dest = target_dir.expanduser().resolve()
            if dest.name != "autoresearch":
                dest = dest / "autoresearch"
        elif ws is not None:
            dest = ws / ".dsh" / "skills" / "autoresearch"
        else:
            dest = _resolve_tokenworks_data_dir(home_dir, home_override) / "skills" / "autoresearch"
        targets.append({"host": "tokenworks", "kind": "skill", "path": dest})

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
    base = (
        (workspace_dir.expanduser().resolve() / ".claude")
        if (scope == "workspace" and workspace_dir)
        else (home_dir / ".claude")
    )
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


def _resolve_minimax_data_dir(home_dir: Path, home_override: Path | None) -> Path:
    if home_override is None:
        env_dir = os.environ.get("MINIMAX_DATA_DIR") or os.environ.get("MAVIS_DATA_DIR")
        if env_dir:
            return Path(env_dir).expanduser().resolve()
    return home_dir / ".minimax"


def _install_minimax_plugin(
    home_dir: Path,
    home_override: Path | None,
    dry_run: bool,
) -> dict[str, Any]:
    """Stage a self-contained MiniMax Plugin V1 package under ~/.minimax/plugins/autoresearch."""
    dest = _resolve_minimax_data_dir(home_dir, home_override) / "plugins" / "autoresearch"
    if dry_run:
        return {
            "host": "minimax-code-plugin",
            "action": "dry_run_copy_minimax_plugin",
            "source": str(MINIMAX_MANIFEST_SOURCE),
            "destination": str(dest),
            "ok": True,
        }
    if dest.exists() or dest.is_symlink():
        _remove_path(dest)
    (dest / ".minimax-plugin").mkdir(parents=True, exist_ok=True)
    shutil.copy2(MINIMAX_MANIFEST_SOURCE, dest / ".minimax-plugin" / "plugin.json")
    icon_src = REPO_ROOT / MINIMAX_ICON_REL
    if icon_src.is_file():
        icon_dest = dest / MINIMAX_ICON_REL
        icon_dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(icon_src, icon_dest)
    synced_skill = dest / "skills" / "autoresearch"
    synced_skill.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(SKILL_SOURCE, synced_skill, ignore=IGNORE_PATTERNS)
    return {
        "host": "minimax-code-plugin",
        "action": "copy_minimax_plugin_v1",
        "source": str(MINIMAX_MANIFEST_SOURCE),
        "destination": str(dest),
        "ok": True,
    }


def export_skill_zip(zip_path: str | Path, dry_run: bool = False) -> dict[str, Any]:
    """Export a clean autoresearch skill .zip archive for GUI skill upload."""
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
    for raw_h in hosts:
        h = normalize_host(raw_h)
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
            home_override=home,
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
                    "DeepSeek Harness (dsh): copied skill to "
                    f"{dest}. You can also install the zero-build native Cordis skill bundle directly via "
                    "`dsh plugin add github:Ferry1231/EasyARIS` (uses root `package.json` + `cordis.patch.yml`)."
                )
            elif host in HOST_NATIVE_TIPS and not uninstall:
                tip = HOST_NATIVE_TIPS[host]
                if tip not in notes:
                    notes.append(tip)

        if host == "claude-code" and install_plugin:
            if uninstall:
                base = (
                    (workspace.expanduser().resolve() / ".claude")
                    if (scope == "workspace" and workspace)
                    else (home_dir / ".claude")
                )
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

        if host == "minimax-code" and install_plugin:
            if uninstall:
                m_dest = _resolve_minimax_data_dir(home_dir, home) / "plugins" / "autoresearch"
                existed = m_dest.exists() or m_dest.is_symlink()
                if not dry_run and existed:
                    _remove_path(m_dest)
                operations.append(
                    {
                        "host": "minimax-code-plugin",
                        "action": "dry_run_uninstall" if dry_run else ("removed" if existed else "not_present"),
                        "destination": str(m_dest),
                        "ok": True,
                    }
                )
            else:
                operations.append(_install_minimax_plugin(home_dir, home, dry_run=dry_run))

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


def run_updater(
    hosts: list[str] | None = None,
    scope: str = "global",
    workspace: Path | None = None,
    home: Path | None = None,
    legacy_codex: bool = False,
    install_plugin: bool = False,
    target_dir: Path | None = None,
    export_zip: Path | None = None,
    no_pull: bool = False,
    dry_run: bool = False,
) -> dict[str, Any]:
    """Pull latest EasyARIS commits (if in a git clone) and refresh all already-installed skill copies."""
    home_dir = _resolve_home(home)
    operations: list[dict[str, Any]] = []
    notes: list[str] = []

    # Step 1: Optionally git pull if running inside a git clone
    if not no_pull and (REPO_ROOT / ".git").exists():
        if dry_run:
            operations.append(
                {
                    "action": "dry_run_git_pull",
                    "repo_root": str(REPO_ROOT),
                    "ok": True,
                }
            )
        else:
            proc = subprocess.run(
                ["git", "pull", "--ff-only"],
                cwd=str(REPO_ROOT),
                capture_output=True,
                text=True,
                check=False,
                timeout=60,
            )
            if proc.returncode != 0:
                notes.append(
                    f"git pull skipped/failed ({(proc.stderr or proc.stdout).strip()}); "
                    "refreshing installed skills from current local checkout."
                )
            else:
                operations.append(
                    {
                        "action": "git_pull",
                        "repo_root": str(REPO_ROOT),
                        "detail": proc.stdout.strip() or "Already up to date.",
                        "ok": True,
                    }
                )

    # Step 2: Refresh explicitly requested software OR auto-discover every existing installation
    candidate_hosts = (
        [normalize_host(h) for h in hosts]
        if hosts
        else list(SUPPORTED_HOSTS)
    )
    explicit = bool(hosts)
    seen_dests: set[Path] = set()
    refreshed = 0

    for host in candidate_hosts:
        if host == "all":
            continue
        for target in resolve_target_paths(
            host=host,
            scope=scope,
            home_dir=home_dir,
            workspace_dir=workspace,
            legacy_codex=legacy_codex,
            target_dir=target_dir,
            home_override=home,
        ):
            dest: Path = target["path"]
            if dest in seen_dests:
                continue
            exists = dest.exists() or dest.is_symlink()
            if not explicit and not exists:
                continue
            seen_dests.add(dest)

            if dest.is_symlink():
                operations.append(
                    {
                        "host": target["host"],
                        "action": "symlink_already_live",
                        "destination": str(dest),
                        "target": str(dest.resolve()),
                        "ok": True,
                    }
                )
                refreshed += 1
            else:
                op = _install_one(SKILL_SOURCE, dest, mode="copy", dry_run=dry_run)
                op["host"] = target["host"]
                op["action"] = "dry_run_update" if dry_run else "updated"
                operations.append(op)
                refreshed += 1

    # Also refresh native Claude Code plugin copy if present (or explicitly requested)
    claude_base = (
        (workspace.expanduser().resolve() / ".claude")
        if (scope == "workspace" and workspace)
        else (home_dir / ".claude")
    )
    claude_plugin_dest = claude_base / "plugins" / "autoresearch"
    if claude_plugin_dest.exists() or (
        install_plugin and (not explicit or "claude-code" in candidate_hosts or "all" in candidate_hosts)
    ):
        operations.append(_install_claude_plugin(scope, home_dir, workspace, dry_run=dry_run))
        refreshed += 1

    # Also refresh local MiniMax Code V1 plugin copy if present (or explicitly requested)
    minimax_plugin_dest = _resolve_minimax_data_dir(home_dir, home) / "plugins" / "autoresearch"
    if minimax_plugin_dest.exists() or (
        install_plugin and (not explicit or "minimax-code" in candidate_hosts or "all" in candidate_hosts)
    ):
        operations.append(_install_minimax_plugin(home_dir, home, dry_run=dry_run))
        refreshed += 1

    if export_zip is not None:
        operations.append(export_skill_zip(export_zip, dry_run=dry_run))

    if refreshed == 0 and export_zip is None:
        notes.append(
            "No existing EasyARIS skill installations were detected in this scope. "
            "Run `./install.sh --software <name>` to install first."
        )
    else:
        notes.append("Restart or open a fresh session in your AI software if it caches skills at startup.")

    return {
        "ok": True,
        "skill_source": str(SKILL_SOURCE),
        "scope": scope,
        "update": True,
        "dry_run": dry_run,
        "refreshed_count": refreshed,
        "operations": operations,
        "notes": notes,
    }


def main(argv: list[str] | None = None) -> int:
    valid_choices = sorted(set(SUPPORTED_HOSTS) | set(HOST_ALIASES.keys()) | {"all"})
    parser = argparse.ArgumentParser(
        description="Install, update, uninstall, or package EasyARIS AutoResearch Skill across 23 AI coding tools."
    )
    parser.add_argument(
        "--software",
        "--host",
        dest="software",
        action="append",
        choices=valid_choices,
        help="Target software. May be specified multiple times. Use 'all' for all supported software.",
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
        help="Also install to legacy ~/.codex/skills/autoresearch when --software codex",
    )
    parser.add_argument(
        "--install-plugin",
        action="store_true",
        help="Also install native local plugin package for Claude Code (~/.claude/plugins) or MiniMax Code (~/.minimax/plugins)",
    )
    parser.add_argument(
        "--target-dir",
        type=Path,
        default=None,
        help="Custom target directory (used for dsh / tokenworks skill registration)",
    )
    parser.add_argument(
        "--export-zip",
        type=Path,
        default=None,
        help="Build a clean .zip bundle for WorkBuddy / GUI skill upload",
    )
    parser.add_argument("--update", action="store_true", help="Pull latest repo commits and refresh already-installed skill copies")
    parser.add_argument("--no-pull", action="store_true", help="Skip `git pull` during --update (refresh from current checkout only)")
    parser.add_argument("--dry-run", action="store_true", help="Print planned operations without writing files")
    parser.add_argument("--uninstall", action="store_true", help="Remove installed skill from target software")

    args = parser.parse_args(argv)
    if args.update:
        result = run_updater(
            hosts=args.software,
            scope=args.scope,
            workspace=args.workspace,
            home=args.home,
            legacy_codex=args.legacy_codex,
            install_plugin=args.install_plugin,
            target_dir=args.target_dir,
            export_zip=args.export_zip,
            no_pull=args.no_pull,
            dry_run=args.dry_run,
        )
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return 0

    targets = args.software or ([] if args.export_zip else ["agents"])

    result = run_installer(
        hosts=targets,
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

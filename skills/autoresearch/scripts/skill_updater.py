#!/usr/bin/env python3
"""Built-in stdlib-only self-updater for EasyARIS AutoResearch Skill.

Allows users who installed EasyARIS via ANY method (Agent prompt, npx skills add,
gh skill install, ZIP upload, manual copy, or local git clone) to:
  1. Check installed version/commit vs. latest upstream (`easyaris update --check`).
  2. Atomically update installed skill copies from GitHub or a local repo/ZIP
     (`easyaris update` / `easyaris update --all-installed`).
  3. Generate a fresh GUI upload `.zip` bundle directly from the latest release/main
     (`easyaris update --export-zip ./autoresearch-skill.zip`).

Python 3.10+ standard library only. Never modifies user research workspaces.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
import zipfile
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from _common import SKILL_DIR, atomic_write_json, load_json, utc_now  # noqa: E402

DEFAULT_REPO = "Ferry1231/EasyARIS"
DEFAULT_REF = "main"
VERSION_MARKER_FILE = ".easyaris_version.json"
BUILTIN_FALLBACK_VERSION = "0.3.0"

IGNORE_PATTERNS = shutil.ignore_patterns(
    "__pycache__",
    "*.pyc",
    "*.pyo",
    ".DS_Store",
    "*.tmp",
)

# Canonical global skill paths across all 23 supported AI coding software families
GLOBAL_SKILL_RELATIVE_PATHS: tuple[tuple[str, tuple[str, ...]], ...] = (
    ("agents", (".agents", "skills", "autoresearch")),
    ("claude-code", (".claude", "skills", "autoresearch")),
    ("antigravity", (".gemini", "config", "skills", "autoresearch")),
    ("codex-legacy", (".codex", "skills", "autoresearch")),
    ("cursor", (".cursor", "skills", "autoresearch")),
    ("devin", (".config", "devin", "skills", "autoresearch")),
    ("factory-droid", (".factory", "skills", "autoresearch")),
    ("gemini-cli", (".gemini", "skills", "autoresearch")),
    ("github-copilot", (".copilot", "skills", "autoresearch")),
    ("grok-build", (".grok", "skills", "autoresearch")),
    ("kimi-code", (".kimi", "skills", "autoresearch")),
    ("opencode", (".config", "opencode", "skills", "autoresearch")),
    ("pi", (".pi", "agent", "skills", "autoresearch")),
    ("qwen-code", (".qwen", "skills", "autoresearch")),
    ("hermes", (".hermes", "skills", "autoresearch")),
    ("muse", (".muse", "skills", "autoresearch")),
    ("trae", (".trae", "skills", "autoresearch")),
    ("dsh", (".dsh", "skills", "autoresearch")),
    ("workbuddy", (".workbuddy", "skills", "autoresearch")),
    ("codebuddy", (".codebuddy", "skills", "autoresearch")),
    ("qoder", (".qoder", "skills", "autoresearch")),
    ("qoder-cn", (".qoder-cn", "skills", "autoresearch")),
    ("zcode", (".zcode", "skills", "autoresearch")),
)

WORKSPACE_SKILL_RELATIVE_PATHS: tuple[tuple[str, tuple[str, ...]], ...] = (
    ("agents", (".agents", "skills", "autoresearch")),
    ("claude-code", (".claude", "skills", "autoresearch")),
    ("cursor", (".cursor", "skills", "autoresearch")),
    ("factory-droid", (".factory", "skills", "autoresearch")),
    ("gemini-cli", (".gemini", "skills", "autoresearch")),
    ("github-copilot", (".github", "skills", "autoresearch")),
    ("grok-build", (".grok", "skills", "autoresearch")),
    ("kimi-code", (".kimi", "skills", "autoresearch")),
    ("opencode", (".opencode", "skills", "autoresearch")),
    ("pi", (".pi", "skills", "autoresearch")),
    ("qwen-code", (".qwen", "skills", "autoresearch")),
    ("hermes", (".hermes", "skills", "autoresearch")),
    ("muse", (".muse", "skills", "autoresearch")),
    ("trae", (".trae", "skills", "autoresearch")),
    ("dsh", (".dsh", "skills", "autoresearch")),
    ("workbuddy", (".workbuddy", "skills", "autoresearch")),
    ("codebuddy", (".codebuddy", "skills", "autoresearch")),
    ("qoder", (".qoder", "skills", "autoresearch")),
    ("zcode", (".zcode", "skills", "autoresearch")),
    ("minimax-code", (".minimax", "skills", "autoresearch")),
)


def _resolve_home(home_override: Path | None = None) -> Path:
    if home_override is not None:
        return home_override.expanduser().resolve()
    env_home = os.environ.get("HOME") or os.environ.get("USERPROFILE")
    if env_home:
        return Path(env_home).expanduser().resolve()
    return Path.home().resolve()


def _detect_git_repo_root(path: Path) -> Path | None:
    """Return the enclosing EasyARIS git repo root if `path` lives inside a git clone."""
    cur = path.resolve()
    for candidate in (cur, *cur.parents):
        if (candidate / ".git").exists() and (candidate / "skills" / "autoresearch" / "SKILL.md").is_file():
            return candidate
    return None


def _read_pyproject_version(repo_root: Path) -> str | None:
    pyproject = repo_root / "pyproject.toml"
    if not pyproject.is_file():
        return None
    text = pyproject.read_text(encoding="utf-8", errors="replace")
    m = re.search(r'^version\s*=\s*"([^"]+)"', text, flags=re.MULTILINE)
    return m.group(1).strip() if m else None


def _git_head_sha(repo_root: Path) -> str | None:
    try:
        proc = subprocess.run(
            ["git", "rev-parse", "--short=12", "HEAD"],
            cwd=str(repo_root),
            capture_output=True,
            text=True,
            check=False,
            timeout=10,
        )
        if proc.returncode == 0:
            return proc.stdout.strip() or None
    except (OSError, subprocess.SubprocessError):
        return None
    return None


def _git_is_dirty(repo_root: Path) -> bool:
    try:
        proc = subprocess.run(
            ["git", "status", "--porcelain"],
            cwd=str(repo_root),
            capture_output=True,
            text=True,
            check=False,
            timeout=10,
        )
        return proc.returncode == 0 and bool(proc.stdout.strip())
    except (OSError, subprocess.SubprocessError):
        return False


def compute_skill_fingerprint(skill_dir: Path) -> str:
    """Deterministic content digest across skill files to detect local updates."""
    h = hashlib.blake2b(digest_size=8)
    root = skill_dir.resolve()
    for fpath in sorted(root.rglob("*")):
        if not fpath.is_file():
            continue
        if (
            "__pycache__" in fpath.parts
            or fpath.suffix in (".pyc", ".pyo")
            or fpath.name in (".DS_Store", VERSION_MARKER_FILE)
        ):
            continue
        rel = fpath.relative_to(root).as_posix()
        h.update(rel.encode("utf-8"))
        h.update(b"\0")
        h.update(fpath.read_bytes())
        h.update(b"\0")
    return h.hexdigest()


def inspect_installed_skill(skill_dir: Path) -> dict[str, Any]:
    """Read version, commit, install kind, and content fingerprint of a skill directory."""
    raw = skill_dir.expanduser()
    is_symlink = raw.is_symlink()
    resolved = raw.resolve()
    repo_root = _detect_git_repo_root(resolved)
    marker_path = resolved / VERSION_MARKER_FILE
    marker = load_json(marker_path) if marker_path.is_file() else {}

    version = (
        marker.get("version")
        or (_read_pyproject_version(repo_root) if repo_root else None)
        or BUILTIN_FALLBACK_VERSION
    )
    commit = marker.get("commit") or (_git_head_sha(repo_root) if repo_root else None)

    if is_symlink:
        kind = "symlink"
    elif repo_root is not None and resolved == (repo_root / "skills" / "autoresearch").resolve():
        kind = "git_clone"
    else:
        kind = "copied_skill"

    return {
        "path": str(raw),
        "resolved_path": str(resolved),
        "exists": resolved.is_dir() and (resolved / "SKILL.md").is_file(),
        "install_kind": kind,
        "git_repo_root": str(repo_root) if repo_root else None,
        "version": version,
        "commit": commit,
        "ref": marker.get("ref", DEFAULT_REF),
        "updated_at": marker.get("updated_at"),
        "fingerprint": compute_skill_fingerprint(resolved) if (resolved / "SKILL.md").is_file() else None,
    }


def _tokenworks_candidate_skill_paths(home_dir: Path, home_override: Path | None) -> list[Path]:
    paths: list[Path] = []
    if home_override is None:
        tw_env = os.environ.get("TOKENWORKS_DATA_DIR")
        if tw_env:
            paths.append(Path(tw_env).expanduser().resolve() / "skills" / "autoresearch")
        appdata = os.environ.get("APPDATA")
        if appdata:
            paths.append(Path(appdata).expanduser().resolve() / "tokenworks-desktop-harness" / "skills" / "autoresearch")
        xdg_cfg = os.environ.get("XDG_CONFIG_HOME")
        if xdg_cfg:
            paths.append(Path(xdg_cfg).expanduser().resolve() / "tokenworks-desktop-harness" / "skills" / "autoresearch")
    paths.extend(
        [
            home_dir / ".config" / "tokenworks-desktop-harness" / "skills" / "autoresearch",
            home_dir / "Library" / "Application Support" / "tokenworks-desktop-harness" / "skills" / "autoresearch",
            home_dir / "AppData" / "Roaming" / "tokenworks-desktop-harness" / "skills" / "autoresearch",
        ]
    )
    return paths


def discover_installed_skills(
    *,
    home: Path | None = None,
    workspace: Path | None = None,
    include_active: bool = True,
) -> list[dict[str, Any]]:
    """Find installed EasyARIS autoresearch skill copies across all 23 software paths."""
    home_dir = _resolve_home(home)
    found: list[dict[str, Any]] = []
    seen_raw: set[Path] = set()

    def _consider(label: str, path: Path) -> None:
        raw = path.expanduser()
        if raw in seen_raw:
            return
        if not (raw.exists() or raw.is_symlink()):
            return
        resolved = raw.resolve()
        if not (resolved / "SKILL.md").is_file():
            return
        seen_raw.add(raw)
        info = inspect_installed_skill(raw)
        info["software"] = label
        found.append(info)

    if include_active and (SKILL_DIR / "SKILL.md").is_file():
        _consider("active", SKILL_DIR)

    for label, rel_parts in GLOBAL_SKILL_RELATIVE_PATHS:
        _consider(label, home_dir.joinpath(*rel_parts))

    for tw_path in _tokenworks_candidate_skill_paths(home_dir, home):
        _consider("tokenworks", tw_path)

    # Also detect manual Claude Code and local MiniMax Code plugin copies if present
    claude_plugin_skill = home_dir / ".claude" / "plugins" / "autoresearch" / "skills" / "autoresearch"
    _consider("claude-code-plugin", claude_plugin_skill)
    minimax_plugin_skill = home_dir / ".minimax" / "plugins" / "autoresearch" / "skills" / "autoresearch"
    _consider("minimax-code-plugin", minimax_plugin_skill)

    if workspace is not None:
        ws = workspace.expanduser().resolve()
        for label, rel_parts in WORKSPACE_SKILL_RELATIVE_PATHS:
            _consider(f"{label} (workspace)", ws.joinpath(*rel_parts))

    return found


def _validate_skill_tree(skill_dir: Path) -> None:
    if not (skill_dir / "SKILL.md").is_file():
        raise ValueError(f"Invalid skill source (missing SKILL.md): {skill_dir}")
    if not (skill_dir / "scripts" / "ar_cli.py").is_file():
        raise ValueError(f"Invalid skill source (missing scripts/ar_cli.py): {skill_dir}")


def _safe_extract_zip(zip_path: Path, extract_dir: Path) -> None:
    """Extract a zip archive safely with Zip-Slip path traversal protection."""
    base = extract_dir.resolve()
    with zipfile.ZipFile(zip_path, "r") as zf:
        for member in zf.infolist():
            dest = (base / member.filename).resolve()
            if dest != base and base not in dest.parents:
                raise ValueError(f"Unsafe Zip-Slip path in archive: {member.filename!r}")
        zf.extractall(base)


def _locate_skill_in_extracted_dir(root: Path) -> tuple[Path, str | None]:
    """Locate `SKILL.md` inside an extracted repo or exported skill archive."""
    # Direct skill archive: root/autoresearch/SKILL.md or root/SKILL.md
    if (root / "SKILL.md").is_file():
        return root, _read_pyproject_version(root)
    if (root / "autoresearch" / "SKILL.md").is_file():
        return root / "autoresearch", None
    if (root / "skills" / "autoresearch" / "SKILL.md").is_file():
        return root / "skills" / "autoresearch", _read_pyproject_version(root)

    # GitHub archive wrapper: root/<repo>-<ref>/skills/autoresearch/SKILL.md
    for child in sorted(root.iterdir()):
        if not child.is_dir():
            continue
        candidate = child / "skills" / "autoresearch"
        if (candidate / "SKILL.md").is_file():
            return candidate, _read_pyproject_version(child)
        if (child / "SKILL.md").is_file():
            return child, _read_pyproject_version(child)

    raise ValueError(f"Could not find EasyARIS skills/autoresearch/SKILL.md inside {root}")


def _http_get_bytes(url: str, timeout: int = 20) -> bytes:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "EasyARIS-Skill-Updater/0.3",
            "Accept": "application/vnd.github+json, application/octet-stream, */*",
        },
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


def fetch_remote_metadata(repo: str = DEFAULT_REPO, ref: str = DEFAULT_REF) -> dict[str, Any]:
    """Fetch latest commit SHA and pyproject.toml version from GitHub (stdlib urllib)."""
    commit_sha: str | None = None
    commit_date: str | None = None
    commit_message: str | None = None
    version: str | None = None
    errors: list[str] = []

    api_url = f"https://api.github.com/repos/{repo}/commits/{ref}"
    try:
        raw = _http_get_bytes(api_url, timeout=15)
        data = json.loads(raw.decode("utf-8"))
        sha = str(data.get("sha") or "")
        commit_sha = sha[:12] if sha else None
        commit_obj = data.get("commit") or {}
        commit_date = (commit_obj.get("committer") or {}).get("date")
        msg = str(commit_obj.get("message") or "").splitlines()
        commit_message = msg[0] if msg else None
    except (urllib.error.URLError, TimeoutError, OSError, ValueError) as exc:
        errors.append(f"GitHub commit check failed ({api_url}): {exc}")

    raw_pyproject_url = f"https://raw.githubusercontent.com/{repo}/{ref}/pyproject.toml"
    try:
        py_bytes = _http_get_bytes(raw_pyproject_url, timeout=15)
        m = re.search(r'^version\s*=\s*"([^"]+)"', py_bytes.decode("utf-8", errors="replace"), flags=re.MULTILINE)
        if m:
            version = m.group(1).strip()
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        errors.append(f"GitHub version check failed ({raw_pyproject_url}): {exc}")

    return {
        "ok": commit_sha is not None or version is not None,
        "repo": repo,
        "ref": ref,
        "version": version,
        "commit": commit_sha,
        "commit_date": commit_date,
        "commit_message": commit_message,
        "errors": errors,
    }


def _export_skill_zip(src_skill_dir: Path, zip_path: Path, dry_run: bool = False) -> dict[str, Any]:
    out = zip_path.expanduser().resolve()
    files_added: list[str] = []
    for fpath in sorted(src_skill_dir.rglob("*")):
        if not fpath.is_file():
            continue
        if (
            "__pycache__" in fpath.parts
            or fpath.suffix in (".pyc", ".pyo")
            or fpath.name in (".DS_Store", VERSION_MARKER_FILE)
        ):
            continue
        arcname = (Path("autoresearch") / fpath.relative_to(src_skill_dir)).as_posix()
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
            zf.write(src_skill_dir / rel, arcname=arcname)
    return {
        "action": "export_zip",
        "zip_path": str(out),
        "file_count": len(files_added),
        "size_bytes": out.stat().st_size,
        "ok": True,
    }


def _atomic_replace_skill_dir(
    src_skill_dir: Path,
    dest_dir: Path,
    marker_payload: dict[str, Any],
    *,
    dry_run: bool = False,
) -> dict[str, Any]:
    """Atomically replace a copied skill directory with rollback safety on failure."""
    dest = dest_dir.expanduser().resolve()
    if dry_run:
        return {
            "action": "dry_run_replace",
            "source": str(src_skill_dir),
            "destination": str(dest),
            "ok": True,
        }

    dest.parent.mkdir(parents=True, exist_ok=True)
    pid = os.getpid()
    staging = dest.parent / f".{dest.name}.easyaris_new_{pid}"
    backup = dest.parent / f".{dest.name}.easyaris_bak_{pid}"

    for tmp in (staging, backup):
        if tmp.exists() or tmp.is_symlink():
            shutil.rmtree(tmp) if tmp.is_dir() and not tmp.is_symlink() else tmp.unlink()

    shutil.copytree(src_skill_dir, staging, ignore=IGNORE_PATTERNS)
    atomic_write_json(staging / VERSION_MARKER_FILE, marker_payload)

    had_existing = dest.exists() or dest.is_symlink()
    try:
        if had_existing:
            dest.rename(backup)
        staging.rename(dest)
    except Exception:
        # Roll back cleanly so the user never loses their working skill
        if backup.exists() and not dest.exists():
            backup.rename(dest)
        if staging.exists():
            shutil.rmtree(staging, ignore_errors=True)
        raise
    else:
        if backup.exists() or backup.is_symlink():
            shutil.rmtree(backup, ignore_errors=True) if backup.is_dir() and not backup.is_symlink() else backup.unlink(missing_ok=True)

    return {
        "action": "updated",
        "source": str(src_skill_dir),
        "destination": str(dest),
        "fingerprint": compute_skill_fingerprint(dest),
        "ok": True,
    }


def _download_github_archive(repo: str, ref: str, tmp_dir: Path) -> Path:
    """Download GitHub branch/tag zipball cleanly into tmp_dir."""
    urls = [
        f"https://github.com/{repo}/archive/refs/heads/{ref}.zip",
        f"https://github.com/{repo}/archive/refs/tags/{ref}.zip",
    ]
    last_err: Exception | None = None
    zip_out = tmp_dir / "upstream.zip"
    for url in urls:
        try:
            data = _http_get_bytes(url, timeout=30)
            zip_out.write_bytes(data)
            return zip_out
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            last_err = exc
    raise RuntimeError(
        f"Failed to download EasyARIS archive for {repo}@{ref} from GitHub: {last_err}. "
        "Check your network connection or pass `--source <local_repo_or_zip>`."
    )


def _pull_git_clone(repo_root: Path, ref: str, *, force: bool = False, dry_run: bool = False) -> dict[str, Any]:
    before = _git_head_sha(repo_root)
    if _git_is_dirty(repo_root) and not force:
        raise RuntimeError(
            f"Local EasyARIS git clone at {repo_root} has uncommitted changes. "
            "Commit/stash them first, or pass `--force` / `--source <path>`."
        )
    if dry_run:
        return {
            "action": "dry_run_git_pull",
            "repo_root": str(repo_root),
            "ref": ref,
            "before_commit": before,
            "ok": True,
        }
    proc = subprocess.run(
        ["git", "pull", "--ff-only", "origin", ref],
        cwd=str(repo_root),
        capture_output=True,
        text=True,
        check=False,
        timeout=60,
    )
    if proc.returncode != 0:
        raise RuntimeError(
            f"`git pull --ff-only origin {ref}` failed in {repo_root}: {(proc.stderr or proc.stdout).strip()}"
        )
    after = _git_head_sha(repo_root)
    return {
        "action": "git_pull_updated" if before != after else "git_pull_already_up_to_date",
        "repo_root": str(repo_root),
        "ref": ref,
        "before_commit": before,
        "after_commit": after,
        "ok": True,
    }


def check_for_updates(
    *,
    repo: str = DEFAULT_REPO,
    ref: str = DEFAULT_REF,
    source: Path | None = None,
    home: Path | None = None,
    workspace: Path | None = None,
) -> dict[str, Any]:
    """Read-only check comparing installed skill copies against upstream or a local source."""
    installed = discover_installed_skills(home=home, workspace=workspace, include_active=True)
    active = installed[0] if installed else inspect_installed_skill(SKILL_DIR)

    if source is not None:
        src_path = source.expanduser().resolve()
        with tempfile.TemporaryDirectory() as td:
            if src_path.is_file() and src_path.suffix.lower() == ".zip":
                ext = Path(td) / "ext"
                ext.mkdir(parents=True, exist_ok=True)
                _safe_extract_zip(src_path, ext)
                src_skill, src_ver = _locate_skill_in_extracted_dir(ext)
                src_commit = None
            elif src_path.is_dir():
                src_skill, src_ver = _locate_skill_in_extracted_dir(src_path)
                git_root = _detect_git_repo_root(src_skill)
                src_commit = _git_head_sha(git_root) if git_root else None
            else:
                raise FileNotFoundError(f"Update source not found: {src_path}")
            _validate_skill_tree(src_skill)
            src_fp = compute_skill_fingerprint(src_skill)
            upstream = {
                "ok": True,
                "source": str(src_path),
                "version": src_ver or BUILTIN_FALLBACK_VERSION,
                "commit": src_commit,
                "fingerprint": src_fp,
            }
            update_available = bool(active.get("fingerprint") != src_fp)
    else:
        upstream = fetch_remote_metadata(repo=repo, ref=ref)
        update_available = False
        if upstream.get("ok"):
            if upstream.get("commit") and active.get("commit"):
                update_available = upstream["commit"] != active["commit"]
            elif upstream.get("version") and active.get("version"):
                update_available = upstream["version"] != active["version"]
            else:
                # Installed via copy/ZIP without a commit marker — recommend updating if upstream reachable
                update_available = True

    return {
        "ok": True,
        "active": active,
        "installed_locations": installed,
        "upstream": upstream,
        "update_available": update_available,
    }


def run_skill_update(
    *,
    repo: str = DEFAULT_REPO,
    ref: str = DEFAULT_REF,
    source: Path | None = None,
    targets: list[Path] | None = None,
    all_installed: bool = False,
    export_zip: Path | None = None,
    home: Path | None = None,
    workspace: Path | None = None,
    dry_run: bool = False,
    force: bool = False,
) -> dict[str, Any]:
    """Update EasyARIS skill copies safely from GitHub, local git clone, or local directory/ZIP."""
    operations: list[dict[str, Any]] = []
    notes: list[str] = []

    # Determine target destinations to update
    target_entries: list[dict[str, Any]] = []
    if targets:
        for t in targets:
            raw = t.expanduser()
            info = inspect_installed_skill(raw) if (raw.exists() or raw.is_symlink()) else {
                "path": str(raw),
                "resolved_path": str(raw.resolve()),
                "exists": False,
                "install_kind": "copied_skill",
                "git_repo_root": None,
                "software": "custom_target",
            }
            target_entries.append(info)
    elif all_installed:
        target_entries = discover_installed_skills(home=home, workspace=workspace, include_active=True)
    else:
        # Update active skill + any non-active copies if active is the git clone
        active_info = inspect_installed_skill(SKILL_DIR)
        active_info["software"] = "active"
        target_entries = [active_info]

    with tempfile.TemporaryDirectory() as td:
        tmp_root = Path(td)
        src_skill_dir: Path
        resolved_version: str = BUILTIN_FALLBACK_VERSION
        resolved_commit: str | None = None
        source_desc: str
        updated_git_roots: set[Path] = set()

        if source is not None:
            src_path = source.expanduser().resolve()
            if src_path.is_file() and src_path.suffix.lower() == ".zip":
                ext = tmp_root / "extracted"
                ext.mkdir(parents=True, exist_ok=True)
                _safe_extract_zip(src_path, ext)
                src_skill_dir, ver = _locate_skill_in_extracted_dir(ext)
                resolved_version = ver or BUILTIN_FALLBACK_VERSION
                source_desc = f"local_zip:{src_path}"
            elif src_path.is_dir():
                src_skill_dir, ver = _locate_skill_in_extracted_dir(src_path)
                resolved_version = ver or BUILTIN_FALLBACK_VERSION
                git_root = _detect_git_repo_root(src_skill_dir)
                resolved_commit = _git_head_sha(git_root) if git_root else None
                source_desc = f"local_dir:{src_path}"
            else:
                raise FileNotFoundError(f"Update source not found: {src_path}")
            _validate_skill_tree(src_skill_dir)
        else:
            # Check if we are running from inside a local git clone of EasyARIS
            local_git_root = _detect_git_repo_root(SKILL_DIR)
            if local_git_root is not None:
                pull_op = _pull_git_clone(local_git_root, ref=ref, force=force, dry_run=dry_run)
                operations.append(pull_op)
                updated_git_roots.add(local_git_root.resolve())
                src_skill_dir = local_git_root / "skills" / "autoresearch"
                resolved_version = _read_pyproject_version(local_git_root) or BUILTIN_FALLBACK_VERSION
                resolved_commit = _git_head_sha(local_git_root)
                source_desc = f"git_pull:{local_git_root}@{ref}"
            else:
                meta = fetch_remote_metadata(repo=repo, ref=ref)
                resolved_version = meta.get("version") or BUILTIN_FALLBACK_VERSION
                resolved_commit = meta.get("commit")
                zip_file = _download_github_archive(repo=repo, ref=ref, tmp_dir=tmp_root)
                ext = tmp_root / "github_extracted"
                ext.mkdir(parents=True, exist_ok=True)
                _safe_extract_zip(zip_file, ext)
                src_skill_dir, ver = _locate_skill_in_extracted_dir(ext)
                if ver:
                    resolved_version = ver
                _validate_skill_tree(src_skill_dir)
                source_desc = f"github:{repo}@{ref}"

        marker_payload = {
            "schema_version": "1.0",
            "version": resolved_version,
            "repo": repo,
            "ref": ref,
            "commit": resolved_commit,
            "source": source_desc,
            "updated_at": utc_now(),
        }

        seen_dests: set[Path] = set()
        for entry in target_entries:
            raw_dest = Path(entry["path"]).expanduser()
            resolved_dest = raw_dest.resolve()
            if resolved_dest in seen_dests:
                continue
            seen_dests.add(resolved_dest)

            # Skip replacing the source directory onto itself (e.g. git clone already pulled)
            if resolved_dest == src_skill_dir.resolve():
                operations.append(
                    {
                        "software": entry.get("software", "active"),
                        "action": "already_at_source",
                        "destination": str(raw_dest),
                        "fingerprint": compute_skill_fingerprint(resolved_dest),
                        "ok": True,
                    }
                )
                continue

            # Never overwrite a local git clone's tracked skill tree with a copied zip/dir source
            if entry.get("install_kind") == "git_clone":
                operations.append(
                    {
                        "software": entry.get("software", "active"),
                        "action": "git_clone_protected",
                        "destination": str(raw_dest),
                        "fingerprint": compute_skill_fingerprint(resolved_dest),
                        "ok": True,
                    }
                )
                notes.append(
                    f"Protected local git clone at {raw_dest}; update the git repository with `git pull` instead of overwriting it from a copied archive."
                )
                continue

            if entry.get("install_kind") == "symlink":
                link_repo = _detect_git_repo_root(resolved_dest)
                if link_repo and link_repo.resolve() in updated_git_roots:
                    operations.append(
                        {
                            "software": entry.get("software", "symlink"),
                            "action": "symlink_already_updated",
                            "destination": str(raw_dest),
                            "target": str(resolved_dest),
                            "ok": True,
                        }
                    )
                    continue
                if link_repo and source is None:
                    pull_op = _pull_git_clone(link_repo, ref=ref, force=force, dry_run=dry_run)
                    pull_op["software"] = entry.get("software", "symlink")
                    operations.append(pull_op)
                    updated_git_roots.add(link_repo.resolve())
                    continue
                notes.append(
                    f"Skipped symlink at {raw_dest} -> {resolved_dest}; update its target repository directly."
                )
                operations.append(
                    {
                        "software": entry.get("software", "symlink"),
                        "action": "symlink_skipped",
                        "destination": str(raw_dest),
                        "target": str(resolved_dest),
                        "ok": True,
                    }
                )
                continue

            op = _atomic_replace_skill_dir(src_skill_dir, raw_dest, marker_payload, dry_run=dry_run)
            op["software"] = entry.get("software", "installed")
            operations.append(op)

        if export_zip is not None:
            operations.append(_export_skill_zip(src_skill_dir, export_zip, dry_run=dry_run))

    notes.append(
        "Restart your AI coding software or open a fresh session if it caches skills at startup."
    )
    return {
        "ok": True,
        "repo": repo,
        "ref": ref,
        "version": resolved_version,
        "commit": resolved_commit,
        "source": source_desc,
        "dry_run": dry_run,
        "operations": operations,
        "notes": notes,
    }


def _format_check_output(res: dict[str, Any]) -> str:
    active = res["active"]
    up = res["upstream"]
    lines = [
        "# EasyARIS Skill Update Check",
        "",
        f"- **Installed Version:** `{active.get('version')}` (commit: `{active.get('commit') or 'unknown'}`, mode: `{active.get('install_kind')}`)",
        f"- **Active Skill Path:** `{active.get('path')}`",
    ]
    if up.get("ok"):
        lines.append(
            f"- **Latest Upstream:** `{up.get('version') or 'unknown'}` "
            f"(commit: `{up.get('commit') or 'local'}`, ref: `{up.get('ref', 'local')}`)"
        )
        if up.get("commit_message"):
            lines.append(f"- **Latest Commit Message:** {up['commit_message']}")
        status_txt = "Update available — run `easyaris update` (or `easyaris update --all-installed`)." if res["update_available"] else "Already up to date."
        lines.append(f"- **Status:** {status_txt}")
    else:
        lines.append(f"- **Upstream Check:** Could not reach GitHub ({'; '.join(up.get('errors') or [])})")

    locs = res.get("installed_locations") or []
    if locs:
        lines.extend(["", f"**Detected Installations ({len(locs)}):**"])
        for loc in locs:
            lines.append(f"- `{loc.get('software')}`: `{loc.get('path')}` (`{loc.get('install_kind')}`)")
    lines.append("")
    return "\n".join(lines)


def _format_update_output(res: dict[str, Any]) -> str:
    prefix = "[DRY RUN] " if res.get("dry_run") else ""
    lines = [
        f"# {prefix}EasyARIS Skill Update",
        "",
        f"- **Source:** `{res.get('source')}`",
        f"- **Version:** `{res.get('version')}` (commit: `{res.get('commit') or 'unknown'}`)",
        "",
        "**Operations:**",
    ]
    for op in res.get("operations") or []:
        target = op.get("destination") or op.get("repo_root") or op.get("zip_path") or ""
        sw = f"[{op['software']}] " if op.get("software") else ""
        lines.append(f"- {sw}`{op.get('action')}` -> `{target}`")
    if res.get("notes"):
        lines.extend(["", "**Next:**"])
        for n in res["notes"]:
            lines.append(f"- {n}")
    lines.append("")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="easyaris update",
        description="Check for EasyARIS skill updates or update installed skill directories safely.",
    )
    parser.add_argument("--check", action="store_true", help="Check installed vs. latest upstream version without modifying files")
    parser.add_argument("--dry-run", action="store_true", help="Preview planned update operations without writing files")
    parser.add_argument("--ref", default=DEFAULT_REF, help="Git branch or tag to update from (default: main)")
    parser.add_argument("--repo", default=DEFAULT_REPO, help="GitHub owner/repo (default: Ferry1231/EasyARIS)")
    parser.add_argument("--source", type=Path, default=None, help="Local EasyARIS repo dir, skill dir, or .zip archive (offline update)")
    parser.add_argument("--target", dest="targets", action="append", type=Path, default=None, help="Explicit installed skill path to update (repeatable)")
    parser.add_argument("--all-installed", action="store_true", help="Auto-detect and update all installed EasyARIS skill copies across all 23 software paths")
    parser.add_argument("--export-zip", type=Path, default=None, help="Also export a fresh autoresearch-skill.zip for GUI Upload Skill tools")
    parser.add_argument("--home", type=Path, default=None, help="Override home directory (useful for testing)")
    parser.add_argument("-w", "--workspace", type=Path, default=None, help="Optional project directory to also scan for project-local skill installs")
    parser.add_argument("--force", action="store_true", help="Proceed even if local git clone has uncommitted changes")
    parser.add_argument("--json", dest="as_json", action="store_true", help="Print structured JSON output")
    args = parser.parse_args(argv)

    try:
        if args.check:
            res = check_for_updates(
                repo=args.repo,
                ref=args.ref,
                source=args.source,
                home=args.home,
                workspace=args.workspace,
            )
            if args.as_json:
                print(json.dumps(res, indent=2, ensure_ascii=False))
            else:
                print(_format_check_output(res))
            return 0

        res = run_skill_update(
            repo=args.repo,
            ref=args.ref,
            source=args.source,
            targets=args.targets,
            all_installed=args.all_installed,
            export_zip=args.export_zip,
            home=args.home,
            workspace=args.workspace,
            dry_run=args.dry_run,
            force=args.force,
        )
        if args.as_json:
            print(json.dumps(res, indent=2, ensure_ascii=False))
        else:
            print(_format_update_output(res))
        return 0
    except (FileNotFoundError, ValueError, RuntimeError) as exc:
        print(json.dumps({"ok": False, "error": str(exc)}, indent=2, ensure_ascii=False), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

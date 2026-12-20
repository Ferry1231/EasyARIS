#!/usr/bin/env python3
"""Workspace hygiene auditor, standardized process/result organizer, and one-click packager.

Standardizes EasyARIS research workspaces into a clean, researcher-grade Layout v2.0:
  - manuscript/   : Active LaTeX manuscript, figures/, tables/, references.bib, compiled PDF
  - src/          : Clean runnable source code
  - experiments/  : Experiment specs/ and recorded runs/<run-id>/ (with metrics & plot_data/)
  - proofs/       : Line-by-line mathematical proofs & formal verification scripts
  - process/      : Categorized intermediate workflow artifacts
                      literature/ | planning/ | verification/ | review/ | checkpoints/
  - release/      : Publication-ready structured deliverables (paper/, code/, proofs/,
                    results/, reports/, README.md, manifest.json + one-click .zip)
  - .autoresearch/: Internal engine state (state.json, events.jsonl, environment.json,
                    custom_registry/, scratch/)

Python 3.10+ standard library only.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import sys
import zipfile
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from _common import (  # noqa: E402
    LAYOUT_VERSION_LEGACY,
    LAYOUT_VERSION_STANDARD,
    STANDARD_ROOT_DIRS,
    STANDARD_ROOT_FILES,
    append_event,
    atomic_write_json,
    atomic_write_text,
    detect_workspace_layout,
    dump_simple_yaml,
    load_json,
    load_yaml_file,
    read_jsonl,
    resolve_workspace,
    utc_now,
    write_jsonl_atomic,
    ws_path,
    ws_rel,
)

LEGACY_V1_ROOT_DIRS: dict[str, str] = {
    "literature": "process/literature",
    "topics": "process/planning/topics",
    "tracks": "process/planning/tracks",
    "plans": "process/planning/plans",
    "claims": "process/verification/claims",
    "decisions": "process/verification/decisions",
    "evidence": "process/verification/evidence",
    "reviews": "process/review/reviews",
    "revisions": "process/review/revisions",
    "handoffs": "process/review/handoffs",
    "checkpoints": "process/checkpoints",
    "runs": "experiments/runs",
}

LEGACY_V1_ROOT_FILES: dict[str, str] = {
    "state.json": ".autoresearch/state.json",
    "events.jsonl": ".autoresearch/events.jsonl",
    "environment_capabilities.json": ".autoresearch/environment.json",
}

SCRATCH_DIR_NAMES = frozenset(
    {"tmp", "temp", "scratch", "cache", ".ar_tmp", "logs", "log", "debug", "bak", "backup"}
)

MISPLACED_DATA_DIRS: dict[str, str] = {
    "plot_data": "experiments/plot_data",
    "figures": "manuscript/figures",
    "figs": "manuscript/figures",
    "tables": "manuscript/tables",
}

BUILD_JUNK_SUFFIXES = frozenset(
    {
        ".aux",
        ".fls",
        ".fdb_latexmk",
        ".synctex.gz",
        ".toc",
        ".lof",
        ".lot",
        ".out",
        ".nav",
        ".snm",
        ".vrb",
        ".blg",
        ".pyc",
        ".pyo",
        ".tmp",
        ".bak",
    }
)

BUILD_JUNK_FILENAMES = frozenset({".DS_Store", "Thumbs.db"})
BUILD_JUNK_DIRNAMES = frozenset({"__pycache__", ".pytest_cache", ".mypy_cache", ".ar_tmp"})

WORKSPACE_GITIGNORE_V2 = """# EasyARIS standardized workspace ignore rules
__pycache__/
*.py[cod]
.pytest_cache/
.venv/
.DS_Store
Thumbs.db
*.aux
*.bbl
*.blg
*.fdb_latexmk
*.fls
*.log
*.out
*.synctex.gz
*.toc
.autoresearch/scratch/
.ar_tmp/
manuscript/figures/qa_pass*/
"""


def _is_build_junk_file(name: str) -> bool:
    if name in BUILD_JUNK_FILENAMES:
        return True
    if name.endswith(".synctex.gz"):
        return True
    lower = name.lower()
    return any(lower.endswith(suf) for suf in BUILD_JUNK_SUFFIXES)


def _suggest_destination_for_root_file(name: str) -> str:
    lower = name.lower()
    if lower.endswith((".tex", ".bib", ".cls", ".sty")):
        return "manuscript/"
    if lower.endswith(".py"):
        return "src/ (if reusable code) or .autoresearch/scratch/ (if temporary)"
    if lower.endswith((".pdf", ".png", ".svg", ".eps")):
        return "manuscript/figures/ (if paper figure) or process/literature/library/ (if reference paper)"
    if lower.endswith((".json", ".jsonl", ".csv", ".tsv", ".npz", ".npy")):
        return "experiments/ (if experiment data) or .autoresearch/scratch/ (if temporary)"
    if lower.endswith(".md"):
        return "proofs/ (if derivation) or process/checkpoints/ (if note)"
    return ".autoresearch/scratch/"


def audit_workspace_hygiene(workspace: str | Path) -> dict[str, Any]:
    """Inspect workspace organization against the standardized EasyARIS Layout v2.0 rules."""
    ws = Path(workspace).resolve()
    layout = detect_workspace_layout(ws)

    legacy_root_dirs: list[str] = []
    legacy_root_files: list[str] = []
    stray_scratch_dirs: list[str] = []
    misplaced_dirs: list[dict[str, str]] = []
    unknown_root_dirs: list[str] = []
    build_junk_root_files: list[str] = []
    stray_root_files: list[dict[str, str]] = []
    build_clutter_items: list[str] = []

    if ws.exists():
        for entry in sorted(ws.iterdir(), key=lambda p: p.name):
            name = entry.name
            if entry.is_dir():
                if name in STANDARD_ROOT_DIRS:
                    continue
                if name in LEGACY_V1_ROOT_DIRS:
                    legacy_root_dirs.append(name)
                elif name.lower() in SCRATCH_DIR_NAMES:
                    stray_scratch_dirs.append(name)
                elif name.lower() in MISPLACED_DATA_DIRS:
                    misplaced_dirs.append(
                        {"path": name, "suggested_target": MISPLACED_DATA_DIRS[name.lower()]}
                    )
                else:
                    unknown_root_dirs.append(name)
            else:
                if name in STANDARD_ROOT_FILES:
                    continue
                if name in LEGACY_V1_ROOT_FILES:
                    legacy_root_files.append(name)
                elif _is_build_junk_file(name) or name.lower().endswith(".log"):
                    build_junk_root_files.append(name)
                else:
                    stray_root_files.append(
                        {"path": name, "suggested_target": _suggest_destination_for_root_file(name)}
                    )

        # Scan recursively for disposable build/cache clutter (skipping .venv, .git, release)
        for root_str, dirnames, filenames in os.walk(ws):
            root_path = Path(root_str)
            rel_root = root_path.relative_to(ws)
            if rel_root.parts and rel_root.parts[0] in (".venv", ".git"):
                dirnames[:] = []
                continue
            pruned_dirs: list[str] = []
            for dname in sorted(dirnames):
                child_rel = (rel_root / dname).as_posix() if rel_root.parts else dname
                if dname in BUILD_JUNK_DIRNAMES:
                    build_clutter_items.append(child_rel + "/")
                    continue
                if (
                    rel_root.as_posix() == "manuscript/figures"
                    and re.fullmatch(r"qa_pass\d+", dname)
                ):
                    build_clutter_items.append(child_rel + "/")
                    continue
                if dname in (".venv", ".git"):
                    continue
                pruned_dirs.append(dname)
            dirnames[:] = pruned_dirs

            for fname in sorted(filenames):
                if not rel_root.parts:
                    continue  # root files already classified above
                if _is_build_junk_file(fname):
                    build_clutter_items.append((rel_root / fname).as_posix())

    needs_migration = layout != LAYOUT_VERSION_STANDARD or bool(legacy_root_dirs or legacy_root_files)
    has_readme = (ws / "README.md").is_file()

    warnings: list[str] = []
    if needs_migration:
        warnings.append(
            f"Workspace uses legacy flat layout ({len(legacy_root_dirs)} flat dirs, {len(legacy_root_files)} root engine files); "
            "run `easyaris tidy` to organize into standardized Layout v2.0."
        )
    if stray_scratch_dirs:
        warnings.append(
            f"Stray scratch directories at workspace root ({', '.join(stray_scratch_dirs)}); "
            "move into `.autoresearch/scratch/` via `easyaris tidy`."
        )
    if misplaced_dirs:
        names = ", ".join(item["path"] for item in misplaced_dirs)
        warnings.append(
            f"Misplaced top-level directories ({names}); organize via `easyaris tidy`."
        )
    if unknown_root_dirs:
        warnings.append(
            f"Unstandardized top-level directories ({', '.join(unknown_root_dirs)}); "
            "classify into `manuscript/`, `src/`, `experiments/`, `proofs/`, `process/`, or `.autoresearch/scratch/`."
        )
    if build_junk_root_files:
        warnings.append(
            f"Build/temp files at workspace root ({len(build_junk_root_files)} file(s)); clean via `easyaris tidy --clean-build`."
        )
    if stray_root_files:
        names = ", ".join(item["path"] for item in stray_root_files[:5])
        warnings.append(
            f"Uncategorized files at workspace root ({names}); move to their standardized folders."
        )
    if build_clutter_items:
        warnings.append(
            f"Build/cache clutter detected ({len(build_clutter_items)} item(s), e.g. {build_clutter_items[0]}); "
            "clean via `easyaris tidy --clean-build`."
        )

    clean = (
        not needs_migration
        and not stray_scratch_dirs
        and not misplaced_dirs
        and not unknown_root_dirs
        and not build_junk_root_files
        and not stray_root_files
        and not build_clutter_items
    )

    visible_root_dirs = sorted(
        entry.name for entry in ws.iterdir() if entry.is_dir() and not entry.name.startswith(".")
    ) if ws.exists() else []

    return {
        "workspace": str(ws),
        "layout_version": layout,
        "clean": clean,
        "needs_migration": needs_migration,
        "has_readme": has_readme,
        "visible_root_dir_count": len(visible_root_dirs),
        "visible_root_dirs": visible_root_dirs,
        "legacy_root_dirs": legacy_root_dirs,
        "legacy_root_files": legacy_root_files,
        "stray_scratch_dirs": stray_scratch_dirs,
        "misplaced_dirs": misplaced_dirs,
        "unknown_root_dirs": unknown_root_dirs,
        "build_junk_root_files": build_junk_root_files,
        "stray_root_files": stray_root_files,
        "build_clutter_count": len(build_clutter_items),
        "build_clutter_sample": build_clutter_items[:20],
        "warnings": warnings,
    }


def _count_files(path: Path) -> int:
    if not path.is_dir():
        return 0
    total = 0
    for f in path.rglob("*"):
        if f.is_file() and not f.name.startswith(".") and "__pycache__" not in f.parts:
            total += 1
    return total


def render_workspace_readme(workspace: str | Path) -> str:
    """Render a concise, human-readable README.md summarizing the workspace layout and current status."""
    ws = Path(workspace).resolve()
    layout = detect_workspace_layout(ws)
    state_p = ws_path(ws, "state", layout=layout)
    state = load_json(state_p) if state_p.is_file() else {}
    cfg = load_yaml_file(ws / "research.yaml") if (ws / "research.yaml").is_file() else {}

    title = cfg.get("title") or state.get("title") or ws.name
    project_id = state.get("project_id") or cfg.get("project_id") or ws.name
    domain = state.get("domain_id") or cfg.get("domain_id") or "unspecified"
    venue = state.get("venue_id") or cfg.get("target_venue") or "generic-preprint"
    stage = state.get("current_state") or "INIT"
    entry_mode = state.get("entry_mode") or cfg.get("entry_mode") or "domain-driven"
    oversight = state.get("mode") or cfg.get("mode") or "review-on-demand"
    progression = state.get("progression_mode") or cfg.get("progression_mode") or "adaptive"

    manuscript_n = _count_files(ws_path(ws, "manuscript", layout=layout))
    src_n = _count_files(ws_path(ws, "src", layout=layout))
    runs_dir = ws_path(ws, "runs", layout=layout)
    run_n = sum(1 for d in runs_dir.iterdir() if d.is_dir()) if runs_dir.is_dir() else 0
    proofs_n = _count_files(ws_path(ws, "proofs", layout=layout))
    lit_rows = read_jsonl(ws_path(ws, "literature", layout=layout) / "ledger.jsonl")
    claim_rows = read_jsonl(ws_path(ws, "claims", layout=layout) / "ledger.jsonl")
    release_n = _count_files(ws_path(ws, "release", layout=layout))

    lines = [
        f"# {title}",
        "",
        f"- **Project ID:** `{project_id}` | **Layout:** `v{layout}` | **Stage:** `{stage}`",
        f"- **Domain / Target Venue:** `{domain}` / `{venue}`",
        f"- **Modes:** starting point=`{entry_mode}` | oversight=`{oversight}` | progression=`{progression}`",
        "",
        "## Workspace Directory Map",
        "",
        "| Folder | Role | Current Contents |",
        "| :--- | :--- | :--- |",
        f"| `manuscript/` | Paper source, figures, tables, bibliography & compiled PDF | `{manuscript_n}` file(s) |",
        f"| `src/` | Clean runnable research & baseline code | `{src_n}` file(s) |",
        f"| `experiments/` | Experiment specs (`specs/`) and recorded runs (`runs/<run-id>/`) | `{run_n}` run(s) |",
        f"| `proofs/` | Mathematical proofs, lemmas & formal verification files | `{proofs_n}` file(s) |",
        f"| `process/` | Standardized research process archive (`literature/`, `planning/`, `verification/`, `review/`, `checkpoints/`) | `{len(lit_rows)}` papers · `{len(claim_rows)}` claims |",
        f"| `release/` | Final publication-ready deliverable package (`paper/`, `code/`, `proofs/`, `results/`, `reports/`) | `{release_n}` file(s) |",
        "| `.autoresearch/` | Internal workflow state (`state.json`, `events.jsonl`, `environment.json`, `scratch/`) | Managed by CLI |",
        "",
        "## Everyday Commands",
        "",
        "```bash",
        "easyaris report                      # Live progress, deliverables, gates & hygiene status",
        "easyaris check                       # Validate ledgers, citations, runs & workspace hygiene",
        "easyaris tidy --clean-build          # Organize process files & clean build/cache clutter",
        "easyaris pack --tidy                 # Assemble clean release/ folder + portable ZIP archive",
        "```",
        "",
    ]
    return "\n".join(lines)


def _unique_dest_path(dst: Path) -> Path:
    if not dst.exists():
        return dst
    stem = dst.stem
    suffix = dst.suffix
    idx = 1
    while True:
        cand = dst.with_name(f"{stem}_migrated{idx}{suffix}")
        if not cand.exists():
            return cand
        idx += 1


def _merge_move_dir(src: Path, dst: Path, *, dry_run: bool, actions: list[dict[str, str]], ws: Path) -> None:
    """Safely move directory contents from src into dst without ever overwriting existing files."""
    if not src.exists():
        return
    src_rel = src.relative_to(ws).as_posix()
    dst_rel = dst.relative_to(ws).as_posix()
    if not dst.exists():
        actions.append({"action": "move_dir", "from": src_rel, "to": dst_rel})
        if not dry_run:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(src), str(dst))
        return

    for child in sorted(src.iterdir(), key=lambda p: p.name):
        target = dst / child.name
        if child.is_dir():
            _merge_move_dir(child, target, dry_run=dry_run, actions=actions, ws=ws)
        else:
            if target.exists():
                # Skip identical empty placeholder files (e.g. empty ledger.jsonl)
                if child.stat().st_size == 0:
                    actions.append({"action": "drop_empty_duplicate", "from": child.relative_to(ws).as_posix(), "to": target.relative_to(ws).as_posix()})
                    if not dry_run:
                        child.unlink(missing_ok=True)
                    continue
                if target.stat().st_size == 0:
                    actions.append({"action": "replace_empty_placeholder", "from": child.relative_to(ws).as_posix(), "to": target.relative_to(ws).as_posix()})
                    if not dry_run:
                        shutil.move(str(child), str(target))
                    continue
                target = _unique_dest_path(target)
            actions.append(
                {
                    "action": "move_file",
                    "from": child.relative_to(ws).as_posix(),
                    "to": target.relative_to(ws).as_posix(),
                }
            )
            if not dry_run:
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.move(str(child), str(target))

    if not dry_run and src.exists():
        try:
            src.rmdir()
        except OSError:
            pass


def _rewrite_v1_rel_path(val: str) -> str:
    """Rewrite a legacy v1 workspace-relative path string to its standardized Layout v2.0 equivalent."""
    clean = val.strip().lstrip("./")
    if clean in LEGACY_V1_ROOT_FILES:
        return LEGACY_V1_ROOT_FILES[clean]
    for old_prefix, new_prefix in LEGACY_V1_ROOT_DIRS.items():
        if clean == old_prefix:
            return new_prefix
        if clean.startswith(old_prefix + "/"):
            return new_prefix + clean[len(old_prefix):]
    return val


def _rewrite_migrated_references(ws: Path) -> list[str]:
    """Update workspace-relative path references after migrating a v1 workspace to Layout v2.0."""
    updated_files: list[str] = []

    state_p = ws_path(ws, "state", layout=LAYOUT_VERSION_STANDARD)
    if state_p.is_file():
        st = load_json(state_p)
        st["layout_version"] = LAYOUT_VERSION_STANDARD
        if isinstance(st.get("checkpoints"), list):
            new_cps = []
            for item in st["checkpoints"]:
                if isinstance(item, str):
                    new_cps.append(_rewrite_v1_rel_path(item))
                elif isinstance(item, dict) and isinstance(item.get("path"), str):
                    updated_item = dict(item)
                    updated_item["path"] = _rewrite_v1_rel_path(item["path"])
                    new_cps.append(updated_item)
                else:
                    new_cps.append(item)
            st["checkpoints"] = new_cps
        if isinstance(st.get("recorded_runs"), list):
            new_runs = []
            for item in st["recorded_runs"]:
                if isinstance(item, str):
                    new_runs.append(_rewrite_v1_rel_path(item))
                elif isinstance(item, dict) and isinstance(item.get("path"), str):
                    updated_item = dict(item)
                    updated_item["path"] = _rewrite_v1_rel_path(item["path"])
                    new_runs.append(updated_item)
                else:
                    new_runs.append(item)
            st["recorded_runs"] = new_runs
        st["updated_at"] = utc_now()
        atomic_write_json(state_p, st)
        updated_files.append(state_p.relative_to(ws).as_posix())

    yaml_p = ws / "research.yaml"
    if yaml_p.is_file():
        try:
            cfg = load_yaml_file(yaml_p)
            if cfg.get("layout_version") != LAYOUT_VERSION_STANDARD:
                cfg["layout_version"] = LAYOUT_VERSION_STANDARD
                atomic_write_text(yaml_p, dump_simple_yaml(cfg))
                updated_files.append("research.yaml")
        except Exception:
            pass

    claims_p = ws_path(ws, "claims", layout=LAYOUT_VERSION_STANDARD) / "ledger.jsonl"
    if claims_p.is_file():
        claims = read_jsonl(claims_p)
        changed = False
        for c in claims:
            for field in ("evidence_runs", "proof_artifacts"):
                vals = c.get(field)
                if isinstance(vals, list):
                    new_vals = [_rewrite_v1_rel_path(v) if isinstance(v, str) else v for v in vals]
                    if new_vals != vals:
                        c[field] = new_vals
                        changed = True
        if changed:
            write_jsonl_atomic(claims_p, claims)
            updated_files.append(claims_p.relative_to(ws).as_posix())

    dec_dir = ws_path(ws, "decisions", layout=LAYOUT_VERSION_STANDARD)
    if dec_dir.is_dir():
        for dec_f in sorted(dec_dir.glob("*.json")):
            try:
                dec = load_json(dec_f)
            except Exception:
                continue
            refs = dec.get("evidence_refs")
            if isinstance(refs, list):
                new_refs = [_rewrite_v1_rel_path(r) if isinstance(r, str) else r for r in refs]
                if new_refs != refs:
                    dec["evidence_refs"] = new_refs
                    atomic_write_json(dec_f, dec)
                    updated_files.append(dec_f.relative_to(ws).as_posix())

    return updated_files


def tidy_workspace(
    workspace: str | Path,
    *,
    dry_run: bool = False,
    clean_build: bool = False,
    purge_scratch: bool = False,
    update_readme: bool = True,
) -> dict[str, Any]:
    """Organize a messy or legacy v1 workspace into the standardized EasyARIS Layout v2.0."""
    ws = Path(workspace).resolve()
    before = audit_workspace_hygiene(ws)
    actions: list[dict[str, str]] = []
    removed_items: list[str] = []
    rewritten_refs: list[str] = []

    # Ensure standard v2 skeleton directories exist when migrating or tidying
    standard_v2_dirs = (
        ".autoresearch/scratch",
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

    migrated = False
    if before["needs_migration"]:
        migrated = True
        if not dry_run:
            for rel in standard_v2_dirs:
                (ws / rel).mkdir(parents=True, exist_ok=True)

        # 1. Move legacy root engine files -> .autoresearch/
        for old_name, new_rel in LEGACY_V1_ROOT_FILES.items():
            src_f = ws / old_name
            dst_f = ws / new_rel
            if src_f.is_file():
                target = dst_f if not dst_f.exists() else _unique_dest_path(dst_f)
                actions.append({"action": "move_file", "from": old_name, "to": target.relative_to(ws).as_posix()})
                if not dry_run:
                    target.parent.mkdir(parents=True, exist_ok=True)
                    shutil.move(str(src_f), str(target))

        # 2. Move flat experiments/* task/report files into experiments/specs/ before moving runs/
        exp_dir = ws / "experiments"
        if exp_dir.is_dir():
            for child in sorted(exp_dir.iterdir(), key=lambda p: p.name):
                if child.name in ("specs", "runs", "plot_data"):
                    continue
                dst = exp_dir / "specs" / child.name
                if child.is_dir():
                    _merge_move_dir(child, dst, dry_run=dry_run, actions=actions, ws=ws)
                else:
                    target = dst if not dst.exists() else _unique_dest_path(dst)
                    actions.append(
                        {
                            "action": "move_file",
                            "from": child.relative_to(ws).as_posix(),
                            "to": target.relative_to(ws).as_posix(),
                        }
                    )
                    if not dry_run:
                        target.parent.mkdir(parents=True, exist_ok=True)
                        shutil.move(str(child), str(target))

        # 3. Move legacy v1 directories -> process/* and experiments/runs/
        for old_dir_name, new_rel in LEGACY_V1_ROOT_DIRS.items():
            src_d = ws / old_dir_name
            if src_d.is_dir():
                _merge_move_dir(src_d, ws / new_rel, dry_run=dry_run, actions=actions, ws=ws)

    # 4. Organize stray scratch directories at root -> .autoresearch/scratch/<name>
    for sname in before["stray_scratch_dirs"]:
        src_d = ws / sname
        if src_d.is_dir():
            dst_d = ws / ".autoresearch" / "scratch" / sname.lstrip(".")
            _merge_move_dir(src_d, dst_d, dry_run=dry_run, actions=actions, ws=ws)

    # 5. Organize misplaced data/figure/table directories at root
    for item in before["misplaced_dirs"]:
        src_d = ws / item["path"]
        dst_d = ws / item["suggested_target"]
        if src_d.is_dir():
            _merge_move_dir(src_d, dst_d, dry_run=dry_run, actions=actions, ws=ws)

    # 6. Handle build/temp junk files at workspace root
    for fname in before["build_junk_root_files"]:
        src_f = ws / fname
        if not src_f.is_file():
            continue
        if clean_build:
            actions.append({"action": "remove_build_junk", "from": fname, "to": ""})
            removed_items.append(fname)
            if not dry_run:
                src_f.unlink(missing_ok=True)
        else:
            dst_f = _unique_dest_path(ws / ".autoresearch" / "scratch" / "build_junk" / fname)
            actions.append({"action": "move_file", "from": fname, "to": dst_f.relative_to(ws).as_posix()})
            if not dry_run:
                dst_f.parent.mkdir(parents=True, exist_ok=True)
                shutil.move(str(src_f), str(dst_f))

    # 7. Clean disposable build/cache clutter across subdirectories when --clean-build is set
    if clean_build:
        for root_str, dirnames, filenames in os.walk(ws):
            root_path = Path(root_str)
            rel_root = root_path.relative_to(ws)
            if rel_root.parts and rel_root.parts[0] in (".venv", ".git"):
                dirnames[:] = []
                continue
            kept_dirs: list[str] = []
            for dname in sorted(dirnames):
                child = root_path / dname
                rel_child = child.relative_to(ws).as_posix()
                is_qa_pass = (
                    rel_root.as_posix() == "manuscript/figures"
                    and bool(re.fullmatch(r"qa_pass\d+", dname))
                )
                if dname in BUILD_JUNK_DIRNAMES or is_qa_pass:
                    actions.append({"action": "remove_build_junk", "from": rel_child + "/", "to": ""})
                    removed_items.append(rel_child + "/")
                    if not dry_run:
                        shutil.rmtree(child, ignore_errors=True)
                    continue
                if dname in (".venv", ".git"):
                    continue
                kept_dirs.append(dname)
            dirnames[:] = kept_dirs

            for fname in sorted(filenames):
                if not rel_root.parts:
                    continue
                if _is_build_junk_file(fname):
                    fpath = root_path / fname
                    rel_f = fpath.relative_to(ws).as_posix()
                    actions.append({"action": "remove_build_junk", "from": rel_f, "to": ""})
                    removed_items.append(rel_f)
                    if not dry_run:
                        fpath.unlink(missing_ok=True)

    # 8. Optional scratch purge (only when explicitly requested)
    if purge_scratch:
        scratch_dir = ws / ".autoresearch" / "scratch"
        if scratch_dir.is_dir():
            for child in sorted(scratch_dir.iterdir(), key=lambda p: p.name):
                rel_c = child.relative_to(ws).as_posix()
                actions.append({"action": "purge_scratch", "from": rel_c, "to": ""})
                removed_items.append(rel_c)
                if not dry_run:
                    if child.is_dir():
                        shutil.rmtree(child, ignore_errors=True)
                    else:
                        child.unlink(missing_ok=True)

    # 9. Rewrite internal relative path pointers after migration
    if migrated and not dry_run:
        rewritten_refs = _rewrite_migrated_references(ws)

    # 10. Refresh workspace README.md and .gitignore
    readme_written = False
    if update_readme and not dry_run:
        atomic_write_text(ws / "README.md", render_workspace_readme(ws))
        readme_written = True
        gitignore_p = ws / ".gitignore"
        if not gitignore_p.exists() or ".autoresearch/scratch/" not in gitignore_p.read_text(encoding="utf-8"):
            atomic_write_text(gitignore_p, WORKSPACE_GITIGNORE_V2)

    if not dry_run and (actions or migrated or readme_written):
        if ws_path(ws, "state").is_file():
            append_event(
                ws,
                "workspace_organized",
                {
                    "migrated_to_v2": migrated,
                    "action_count": len(actions),
                    "removed_count": len(removed_items),
                    "clean_build": clean_build,
                    "purge_scratch": purge_scratch,
                },
            )

    after = audit_workspace_hygiene(ws) if not dry_run else before
    unclassified_items = [
        *[
            {"path": d + "/", "kind": "directory", "suggested_target": "manuscript/, src/, experiments/, proofs/, process/, or .autoresearch/scratch/"}
            for d in after["unknown_root_dirs"]
        ],
        *[
            {"path": item["path"], "kind": "file", "suggested_target": item["suggested_target"]}
            for item in after["stray_root_files"]
        ],
    ]

    return {
        "ok": True,
        "workspace": str(ws),
        "dry_run": dry_run,
        "migrated_to_v2": migrated,
        "layout_version_before": before["layout_version"],
        "layout_version_after": LAYOUT_VERSION_STANDARD if (dry_run and migrated) else after["layout_version"],
        "clean_after": after["clean"],
        "action_count": len(actions),
        "actions": actions,
        "removed_items": removed_items,
        "rewritten_references": rewritten_refs,
        "readme_updated": readme_written,
        "unclassified_items": unclassified_items,
        "hygiene_after": after,
    }


def _safe_zip_add_dir(
    zf: zipfile.ZipFile,
    src_dir: Path,
    arc_prefix: str,
    *,
    exclude_zip_files: bool = True,
) -> int:
    """Recursively add files from src_dir into zf under arc_prefix with clean POSIX paths."""
    added = 0
    if not src_dir.is_dir():
        return 0
    for fpath in sorted(src_dir.rglob("*")):
        if not fpath.is_file():
            continue
        rel = fpath.relative_to(src_dir)
        if any(part in BUILD_JUNK_DIRNAMES or part in (".venv", ".git") for part in rel.parts):
            continue
        if _is_build_junk_file(fpath.name):
            continue
        if exclude_zip_files and fpath.suffix.lower() == ".zip":
            continue
        arcname = f"{arc_prefix}/{rel.as_posix()}"
        zf.write(fpath, arcname=arcname)
        added += 1
    return added


def pack_workspace(
    workspace: str | Path,
    *,
    tidy: bool = False,
    clean_build: bool = True,
    output_zip: str | Path | None = None,
    create_zip: bool = True,
    include_process: bool = False,
    host_model: str = "unspecified",
) -> dict[str, Any]:
    """One-click standardize, assemble clean release/ deliverables, and export a portable ZIP archive."""
    from build_release_bundle import build_release_bundle

    ws = Path(workspace).resolve()
    tidy_result: dict[str, Any] | None = None
    if tidy:
        tidy_result = tidy_workspace(ws, dry_run=False, clean_build=clean_build, update_readme=True)

    manifest = build_release_bundle(ws, host_model=host_model)

    # Refresh workspace README after release bundle is assembled
    if detect_workspace_layout(ws) == LAYOUT_VERSION_STANDARD or (ws / "README.md").is_file():
        atomic_write_text(ws / "README.md", render_workspace_readme(ws))

    release_dir = ws_path(ws, "release")
    project_slug = re.sub(r"[^a-zA-Z0-9._-]+", "-", str(manifest.get("project_id") or ws.name)).strip("-") or "research"
    zip_path_str: str | None = None
    zip_file_count = 0
    zip_size_bytes = 0

    if create_zip:
        if output_zip is not None:
            target_zip = Path(output_zip).expanduser().resolve()
        else:
            target_zip = release_dir / f"{project_slug}_deliverables.zip"
        target_zip.parent.mkdir(parents=True, exist_ok=True)
        root_arc = f"{project_slug}_deliverables"
        with zipfile.ZipFile(target_zip, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            zip_file_count += _safe_zip_add_dir(zf, release_dir, root_arc, exclude_zip_files=True)
            if include_process:
                layout = detect_workspace_layout(ws)
                if layout == LAYOUT_VERSION_STANDARD and (ws / "process").is_dir():
                    zip_file_count += _safe_zip_add_dir(zf, ws / "process", f"{root_arc}/process_archive")
                else:
                    for legacy_dir in LEGACY_V1_ROOT_DIRS:
                        if legacy_dir == "runs":
                            continue
                        ld = ws / legacy_dir
                        if ld.is_dir():
                            zip_file_count += _safe_zip_add_dir(
                                zf, ld, f"{root_arc}/process_archive/{legacy_dir}"
                            )
        zip_size_bytes = target_zip.stat().st_size
        zip_path_str = str(target_zip)

    hygiene = audit_workspace_hygiene(ws)
    append_event(
        ws,
        "deliverables_packed",
        {
            "bundle_status": manifest.get("bundle_status"),
            "release_file_count": manifest.get("file_count", 0),
            "zip_path": zip_path_str,
            "zip_file_count": zip_file_count,
            "include_process": include_process,
            "workspace_clean": hygiene["clean"],
        },
    )

    return {
        "ok": True,
        "workspace": str(ws),
        "layout_version": hygiene["layout_version"],
        "bundle_status": manifest.get("bundle_status"),
        "release_dir": str(release_dir),
        "release_sections": manifest.get("sections", {}),
        "release_file_count": manifest.get("file_count", 0),
        "zip_path": zip_path_str,
        "zip_file_count": zip_file_count,
        "zip_size_bytes": zip_size_bytes,
        "include_process": include_process,
        "tidy": tidy_result,
        "hygiene": hygiene,
    }


def _format_hygiene_text(report: dict[str, Any]) -> str:
    status = "CLEAN" if report["clean"] else "NEEDS ATTENTION"
    lines = [
        f"Workspace Hygiene: {status} (layout v{report['layout_version']})",
        f"Workspace: {report['workspace']}",
        f"Visible top-level folders ({report['visible_root_dir_count']}): {', '.join(report['visible_root_dirs']) or '(none)'}",
    ]
    if report["warnings"]:
        lines.append("Findings:")
        for w in report["warnings"]:
            lines.append(f"  - {w}")
    else:
        lines.append("Findings: None — process and result folders follow standardized Layout v2.0.")
    return "\n".join(lines)


def _format_pack_text(result: dict[str, Any]) -> str:
    lines = [
        f"Packed Deliverables: {result['release_dir']}",
        f"Bundle Status: {result['bundle_status']} | Layout: v{result['layout_version']} | Release Files: {result['release_file_count']}",
    ]
    sections = result.get("release_sections") or {}
    if sections:
        lines.append("Standardized release/ sections:")
        for sec, count in sections.items():
            lines.append(f"  - release/{sec}/ ({count} file(s))")
    if result.get("zip_path"):
        kb = result["zip_size_bytes"] / 1024.0
        lines.append(f"Portable ZIP: {result['zip_path']} ({result['zip_file_count']} files, {kb:.1f} KB)")
    if not result["hygiene"]["clean"]:
        lines.append("Note: workspace still has unorganized items — run `easyaris tidy --clean-build` or `easyaris pack --tidy`.")
    return "\n".join(lines)


def main_tidy(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="easyaris tidy",
        description="Audit workspace hygiene, organize process/result folders into Layout v2.0, and clean build clutter.",
    )
    parser.add_argument("workspace_pos", nargs="?", default=None, help="Optional workspace path (auto-detected if omitted)")
    parser.add_argument("-w", "--workspace", dest="workspace_opt", default=None)
    parser.add_argument("--check", action="store_true", help="Read-only hygiene audit without modifying files")
    parser.add_argument("--strict", action="store_true", help="With --check, exit non-zero if any clutter or legacy flat layout is found")
    parser.add_argument("--dry-run", action="store_true", help="Preview exact organization actions without changing disk")
    parser.add_argument("--clean-build", action="store_true", help="Also remove disposable build/cache clutter (__pycache__, *.aux, qa_pass*)")
    parser.add_argument("--purge-scratch", action="store_true", help="Empty .autoresearch/scratch/ temporary files")
    parser.add_argument("--no-readme", action="store_true", help="Do not regenerate workspace README.md")
    parser.add_argument("--json", dest="as_json", action="store_true", help="Output structured JSON")
    args = parser.parse_args(argv)

    try:
        ws = resolve_workspace(args.workspace_opt or args.workspace_pos, require_existing=True)
    except FileNotFoundError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    if args.check:
        report = audit_workspace_hygiene(ws)
        if args.as_json:
            print(json.dumps(report, indent=2, ensure_ascii=False))
        else:
            print(_format_hygiene_text(report))
        return 0 if (report["clean"] or not args.strict) else 1

    res = tidy_workspace(
        ws,
        dry_run=args.dry_run,
        clean_build=args.clean_build,
        purge_scratch=args.purge_scratch,
        update_readme=not args.no_readme,
    )
    if args.as_json:
        print(json.dumps(res, indent=2, ensure_ascii=False))
    else:
        mode_tag = "[DRY RUN] " if res["dry_run"] else ""
        print(
            f"{mode_tag}Workspace organized: {res['workspace']} "
            f"(layout v{res['layout_version_before']} -> v{res['layout_version_after']}, "
            f"{res['action_count']} action(s), clean={res['clean_after']})"
        )
        for act in res["actions"][:25]:
            arrow = f" -> {act['to']}" if act["to"] else ""
            print(f"  - [{act['action']}] {act['from']}{arrow}")
        if len(res["actions"]) > 25:
            print(f"  ... and {len(res['actions']) - 25} more action(s)")
        if res["unclassified_items"]:
            print("Left untouched (please place manually):")
            for item in res["unclassified_items"]:
                print(f"  - {item['path']}  (suggested: {item['suggested_target']})")
    return 0


def main_pack(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="easyaris pack",
        description="One-click organize workspace, build structured release/ deliverables, and export a clean ZIP archive.",
    )
    parser.add_argument("workspace_pos", nargs="?", default=None, help="Optional workspace path (auto-detected if omitted)")
    parser.add_argument("-w", "--workspace", dest="workspace_opt", default=None)
    parser.add_argument("--tidy", action="store_true", help="Organize workspace and migrate legacy flat folders before packing")
    parser.add_argument("--no-clean-build", action="store_true", help="With --tidy, keep build/cache clutter instead of removing it")
    parser.add_argument("-o", "--output", dest="output_zip", default=None, help="Optional custom output .zip file path")
    parser.add_argument("--no-zip", action="store_true", help="Only build structured release/ directory without creating a .zip archive")
    parser.add_argument("--include-process", action="store_true", help="Also archive process/ trail inside process_archive/ in the ZIP")
    parser.add_argument("--model", "--host-model", dest="host_model", default="unspecified")
    parser.add_argument("--json", dest="as_json", action="store_true", help="Output structured JSON")
    args = parser.parse_args(argv)

    try:
        ws = resolve_workspace(args.workspace_opt or args.workspace_pos, require_existing=True)
    except FileNotFoundError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    res = pack_workspace(
        ws,
        tidy=args.tidy,
        clean_build=not args.no_clean_build,
        output_zip=args.output_zip,
        create_zip=not args.no_zip,
        include_process=args.include_process,
        host_model=args.host_model,
    )
    if args.as_json:
        print(json.dumps(res, indent=2, ensure_ascii=False))
    else:
        print(_format_pack_text(res))
    return 0


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("pack", "package"):
        return main_pack(argv[1:])
    if argv and argv[0] in ("tidy", "organize", "clean"):
        return main_tidy(argv[1:])
    return main_tidy(argv)


if __name__ == "__main__":
    raise SystemExit(main())

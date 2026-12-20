#!/usr/bin/env python3
"""Reproducible experiment run recorder and completeness checker (stdlib-only).

Records clean, human-readable run metadata (`run_manifest.json`) capturing the exact
command, script, seeds, exit status, raw metrics, and generated output files so
experiments remain easy to inspect, audit, and reproduce.
"""

from __future__ import annotations

import argparse
import datetime as _dt
import json
import math
import sys
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from _common import (  # noqa: E402
    append_event,
    atomic_write_json,
    has_workspace_state,
    load_json,
    utc_now,
    ws_path,
)

RUN_MANIFEST_FILENAME = "run_manifest.json"
VALID_RUN_STATUSES = ("completed", "failed_documented")


def _iter_run_files(run_dir: Path) -> list[Path]:
    files: list[Path] = []
    for path in sorted(run_dir.rglob("*")):
        if not path.is_file():
            continue
        if path.name == RUN_MANIFEST_FILENAME or path.name.endswith(".tmp"):
            continue
        files.append(path)
    return files


def _check_finite_json(obj: Any, prefix: str = "") -> list[str]:
    bad: list[str] = []
    if isinstance(obj, float):
        if math.isnan(obj) or math.isinf(obj):
            bad.append(prefix or "<root>")
    elif isinstance(obj, dict):
        for k, v in obj.items():
            sub = f"{prefix}.{k}" if prefix else str(k)
            bad.extend(_check_finite_json(v, sub))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            bad.extend(_check_finite_json(v, f"{prefix}[{i}]"))
    return bad


def record_run(
    run_dir: str | Path,
    workspace: str | Path | None = None,
    *,
    command: str = "",
    script: str = "",
    seeds: list[int | str] | None = None,
    config: dict[str, Any] | None = None,
    exit_code: int = 0,
    status: str = "completed",
    note: str = "",
    overwrite: bool = False,
) -> dict[str, Any]:
    """Write a reproducible `run_manifest.json` for an experiment run directory.

    Refuses to overwrite an existing `run_manifest.json` by default so prior
    experiment runs are preserved cleanly; create a new run ID for follow-up runs
    or pass `overwrite=True` explicitly.
    """
    rdir = Path(run_dir).resolve()
    if not rdir.is_dir():
        raise FileNotFoundError(f"Run directory does not exist: {rdir}")
    if status not in VALID_RUN_STATUSES:
        raise ValueError(f"Invalid run status {status!r}; expected one of {VALID_RUN_STATUSES}")
    if status == "completed" and exit_code != 0:
        raise ValueError(
            f"Run marked 'completed' must have exit_code == 0 (got {exit_code}). "
            "Use status='failed_documented' for a recorded failure."
        )

    manifest_path = rdir / RUN_MANIFEST_FILENAME
    if manifest_path.exists() and not overwrite:
        raise FileExistsError(
            f"Run directory already has a recorded manifest ({manifest_path}). "
            "Create a new run ID (e.g. experiments/runs/run_002) for follow-up runs, or pass --overwrite explicitly."
        )

    # Validate metrics.json if present before recording
    metrics_path = rdir / "metrics.json"
    has_metrics = metrics_path.is_file()
    if has_metrics:
        try:
            metrics_obj = json.loads(metrics_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            raise ValueError(f"Invalid JSON in {metrics_path}: {exc}") from exc
        bad_floats = _check_finite_json(metrics_obj)
        if bad_floats:
            raise ValueError(f"Non-finite values (NaN/Inf) found in metrics.json at: {', '.join(bad_floats[:5])}")

    file_entries: list[dict[str, Any]] = []
    plot_data_files: list[str] = []
    for fpath in _iter_run_files(rdir):
        rel = fpath.relative_to(rdir).as_posix()
        st = fpath.stat()
        modified_at = _dt.datetime.fromtimestamp(
            st.st_mtime, tz=_dt.timezone.utc
        ).strftime("%Y-%m-%dT%H:%M:%SZ")
        file_entries.append(
            {
                "path": rel,
                "size_bytes": st.st_size,
                "modified_at": modified_at,
            }
        )
        if rel.startswith("plot_data/"):
            plot_data_files.append(rel)

    manifest: dict[str, Any] = {
        "schema_version": "1.0",
        "run_id": rdir.name,
        "recorded_at": utc_now(),
        "status": status,
        "exit_code": int(exit_code),
        "command": command.strip(),
        "script": script.strip(),
        "seeds": list(seeds) if seeds is not None else [],
        "config": dict(config) if config is not None else {},
        "note": note,
        "has_metrics": has_metrics,
        "plot_data_files": plot_data_files,
        "file_count": len(file_entries),
        "files": file_entries,
    }
    atomic_write_json(manifest_path, manifest)

    ws_dir = Path(workspace).resolve() if workspace else _infer_workspace(rdir)
    if ws_dir and has_workspace_state(ws_dir):
        state_file = ws_path(ws_dir, "state")
        state = load_json(state_file)
        rel_run = _safe_rel(rdir, ws_dir)
        recorded_runs = state.setdefault("recorded_runs", [])
        recorded_runs = [item for item in recorded_runs if item.get("run_id") != rdir.name]
        recorded_runs.append(
            {
                "run_id": rdir.name,
                "path": rel_run,
                "status": status,
                "exit_code": int(exit_code),
                "file_count": len(file_entries),
                "recorded_at": manifest["recorded_at"],
            }
        )
        state["recorded_runs"] = recorded_runs
        state["updated_at"] = utc_now()
        atomic_write_json(state_file, state)
        append_event(
            ws_dir,
            "run_recorded",
            {
                "run_id": rdir.name,
                "status": status,
                "exit_code": int(exit_code),
                "file_count": len(file_entries),
            },
        )

    return manifest


def verify_run(run_dir: str | Path) -> dict[str, Any]:
    """Check that a recorded experiment run directory is complete, parseable, and reproducible."""
    rdir = Path(run_dir).resolve()
    manifest_path = rdir / RUN_MANIFEST_FILENAME
    errors: list[str] = []
    warnings: list[str] = []

    if not rdir.is_dir():
        return {
            "ok": False,
            "run_dir": str(rdir),
            "errors": [f"Run directory missing: {rdir}"],
            "warnings": [],
        }
    if not manifest_path.exists():
        return {
            "ok": False,
            "run_dir": str(rdir),
            "errors": [f"Missing {RUN_MANIFEST_FILENAME} in {rdir}"],
            "warnings": [],
        }

    try:
        manifest = load_json(manifest_path)
    except (json.JSONDecodeError, ValueError) as exc:
        return {
            "ok": False,
            "run_dir": str(rdir),
            "errors": [f"Corrupted {RUN_MANIFEST_FILENAME}: {exc}"],
            "warnings": [],
        }

    status = manifest.get("status", "completed")
    exit_code = manifest.get("exit_code", 0)
    if status not in VALID_RUN_STATUSES:
        errors.append(f"Invalid run status in {RUN_MANIFEST_FILENAME}: {status!r}")
    if status == "completed" and exit_code != 0:
        errors.append(f"Run marked completed but exit_code={exit_code}")

    if not manifest.get("command") and not manifest.get("script"):
        warnings.append("No invocation command or script path logged in run_manifest.json")

    recorded = {entry["path"]: entry for entry in manifest.get("files", []) if isinstance(entry, dict) and entry.get("path")}
    current_files = {p.relative_to(rdir).as_posix(): p for p in _iter_run_files(rdir)}

    for rel in sorted(recorded.keys()):
        entry = recorded[rel]
        if rel not in current_files:
            errors.append(f"Missing recorded output file: {rel}")
            continue
        fpath = current_files[rel]
        st = fpath.stat()
        expected_size = entry.get("size_bytes")
        if isinstance(expected_size, int) and expected_size > 0 and st.st_size == 0:
            errors.append(f"Recorded output file became empty: {rel}")
        if fpath.suffix.lower() == ".json":
            try:
                parsed = json.loads(fpath.read_text(encoding="utf-8"))
                bad_floats = _check_finite_json(parsed)
                if bad_floats:
                    errors.append(f"Non-finite values (NaN/Inf) in {rel}: {', '.join(bad_floats[:3])}")
            except json.JSONDecodeError as exc:
                errors.append(f"Invalid JSON in {rel}: {exc}")

    if manifest.get("has_metrics") and "metrics.json" not in current_files:
        errors.append("metrics.json was recorded but is now missing")

    if not recorded and not current_files:
        warnings.append("Run directory contains no output files")

    return {
        "ok": len(errors) == 0,
        "run_id": manifest.get("run_id", rdir.name),
        "run_dir": str(rdir),
        "status": status,
        "exit_code": exit_code,
        "command": manifest.get("command", ""),
        "file_count": len(recorded),
        "errors": errors,
        "warnings": warnings,
    }


def _infer_workspace(run_dir: Path) -> Path | None:
    cur = run_dir.resolve().parent
    for _ in range(4):
        if has_workspace_state(cur):
            return cur
        if cur.parent == cur:
            break
        cur = cur.parent
    return None


def _safe_rel(path: Path, base: Path) -> str:
    try:
        return path.relative_to(base).as_posix()
    except ValueError:
        return str(path)


def _parse_seeds(raw_seeds: list[str] | None) -> list[int | str]:
    out: list[int | str] = []
    for item in raw_seeds or []:
        for tok in str(item).split(","):
            val = tok.strip()
            if not val:
                continue
            try:
                out.append(int(val))
            except ValueError:
                out.append(val)
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Record or check reproducible experiment run manifests.")
    sub = parser.add_subparsers(dest="action", required=True)

    p_rec = sub.add_parser("record", help="Record reproducible metadata (run_manifest.json) for a run directory")
    p_rec.add_argument("--run-dir", required=True, type=Path)
    p_rec.add_argument("-w", "--workspace", type=Path, default=None)
    p_rec.add_argument("--command", default="", help="Exact command used to run this experiment")
    p_rec.add_argument("--script", default="", help="Entry script path (e.g. src/train.py)")
    p_rec.add_argument("--seed", dest="seeds", action="append", default=None, help="Random seed(s), repeatable or comma-separated")
    p_rec.add_argument("--exit-code", type=int, default=0, help="Process exit code (default: 0)")
    p_rec.add_argument("--status", choices=VALID_RUN_STATUSES, default="completed")
    p_rec.add_argument("--note", default="")
    p_rec.add_argument("--overwrite", action="store_true", help="Allow updating an existing run_manifest.json")

    p_chk = sub.add_parser("check", aliases=["verify"], help="Verify completeness and JSON validity of a recorded run")
    p_chk.add_argument("--run-dir", required=True, type=Path)

    args = parser.parse_args(argv)
    if args.action == "record":
        manifest = record_run(
            args.run_dir,
            workspace=args.workspace,
            command=args.command,
            script=args.script,
            seeds=_parse_seeds(args.seeds),
            exit_code=args.exit_code,
            status=args.status,
            note=args.note,
            overwrite=args.overwrite,
        )
        print(json.dumps(manifest, indent=2, ensure_ascii=False))
        return 0

    result = verify_run(args.run_dir)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

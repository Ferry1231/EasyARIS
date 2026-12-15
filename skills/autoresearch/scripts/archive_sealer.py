#!/usr/bin/env python3
"""Immutable run archive sealer and SHA-256 + mtime tamper verifier."""

from __future__ import annotations

import argparse
import datetime as _dt
import json
import sys
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from _common import (  # noqa: E402
    append_event,
    atomic_write_json,
    load_json,
    sha256_file,
    sha256_text,
    utc_now,
)

SEAL_FILENAME = "seal_manifest.json"


def _iter_run_files(run_dir: Path) -> list[Path]:
    files: list[Path] = []
    for path in sorted(run_dir.rglob("*")):
        if not path.is_file():
            continue
        if path.name == SEAL_FILENAME or path.name.endswith(".tmp"):
            continue
        files.append(path)
    return files


def seal_run(
    run_dir: str | Path,
    workspace: str | Path | None = None,
    note: str = "",
) -> dict[str, Any]:
    """Seal a completed run directory into an immutable SHA-256 + mtime manifest.

    Refuses to overwrite an existing seal_manifest.json to preserve archive immutability.
    """
    rdir = Path(run_dir).resolve()
    if not rdir.is_dir():
        raise FileNotFoundError(f"Run directory does not exist: {rdir}")

    manifest_path = rdir / SEAL_FILENAME
    if manifest_path.exists():
        raise FileExistsError(
            f"Run directory is already sealed ({manifest_path}). "
            "Never overwrite sealed archives; create a new run ID instead."
        )

    file_entries: list[dict[str, Any]] = []
    digest_lines: list[str] = []
    for fpath in _iter_run_files(rdir):
        rel = fpath.relative_to(rdir).as_posix()
        st = fpath.stat()
        digest = sha256_file(fpath)
        mtime_iso = _dt.datetime.fromtimestamp(
            st.st_mtime, tz=_dt.timezone.utc
        ).strftime("%Y-%m-%dT%H:%M:%SZ")
        file_entries.append(
            {
                "path": rel,
                "sha256": digest,
                "size_bytes": st.st_size,
                "mtime_ns": st.st_mtime_ns,
                "mtime_iso": mtime_iso,
            }
        )
        digest_lines.append(f"{digest}  {rel}")

    bundle_sha256 = sha256_text("\n".join(digest_lines) + ("\n" if digest_lines else ""))
    manifest: dict[str, Any] = {
        "schema_version": "1.0",
        "run_id": rdir.name,
        "sealed_at": utc_now(),
        "immutable": True,
        "note": note,
        "file_count": len(file_entries),
        "bundle_sha256": bundle_sha256,
        "files": file_entries,
    }
    atomic_write_json(manifest_path, manifest)

    # Optionally link into workspace state.json & events.jsonl
    ws_path = Path(workspace).resolve() if workspace else _infer_workspace(rdir)
    if ws_path and (ws_path / "state.json").exists():
        state = load_json(ws_path / "state.json")
        rel_run = _safe_rel(rdir, ws_path)
        sealed_runs = state.setdefault("sealed_runs", [])
        if not any(item.get("run_id") == rdir.name for item in sealed_runs):
            sealed_runs.append(
                {
                    "run_id": rdir.name,
                    "path": rel_run,
                    "bundle_sha256": bundle_sha256,
                    "sealed_at": manifest["sealed_at"],
                }
            )
            state["updated_at"] = utc_now()
            atomic_write_json(ws_path / "state.json", state)
        append_event(
            ws_path,
            "run_sealed",
            {
                "run_id": rdir.name,
                "file_count": len(file_entries),
                "bundle_sha256": bundle_sha256,
            },
        )

    return manifest


def verify_seal(run_dir: str | Path, strict_mtime: bool = False) -> dict[str, Any]:
    """Verify a sealed run directory against its seal_manifest.json."""
    rdir = Path(run_dir).resolve()
    manifest_path = rdir / SEAL_FILENAME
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
            "errors": [f"Missing {SEAL_FILENAME} in {rdir}"],
            "warnings": [],
        }

    manifest = load_json(manifest_path)
    recorded = {entry["path"]: entry for entry in manifest.get("files", [])}
    current_files = {p.relative_to(rdir).as_posix(): p for p in _iter_run_files(rdir)}

    # Check missing & modified files
    digest_lines: list[str] = []
    for rel in sorted(recorded.keys()):
        entry = recorded[rel]
        if rel not in current_files:
            errors.append(f"Deleted file: {rel}")
            continue
        fpath = current_files[rel]
        actual_hash = sha256_file(fpath)
        st = fpath.stat()
        if actual_hash != entry["sha256"]:
            errors.append(
                f"Tampered file (SHA-256 mismatch): {rel} "
                f"(expected {entry['sha256'][:12]}..., got {actual_hash[:12]}...)"
            )
        if st.st_size != entry["size_bytes"]:
            errors.append(
                f"Size mismatch: {rel} (expected {entry['size_bytes']}, got {st.st_size})"
            )
        if "mtime_ns" in entry and st.st_mtime_ns != entry["mtime_ns"]:
            msg = f"mtime changed on {rel}"
            if strict_mtime:
                errors.append(msg)
            else:
                warnings.append(msg)
        digest_lines.append(f"{actual_hash}  {rel}")

    # Check unexpected new files added after sealing
    for rel in sorted(current_files.keys()):
        if rel not in recorded:
            errors.append(f"Unexpected unsealed file added after sealing: {rel}")

    recomputed_bundle = sha256_text("\n".join(digest_lines) + ("\n" if digest_lines else ""))
    if not errors and recomputed_bundle != manifest.get("bundle_sha256"):
        errors.append(
            f"Bundle SHA-256 mismatch (expected {manifest.get('bundle_sha256')}, got {recomputed_bundle})"
        )

    return {
        "ok": len(errors) == 0,
        "run_id": manifest.get("run_id", rdir.name),
        "run_dir": str(rdir),
        "file_count": len(recorded),
        "bundle_sha256": manifest.get("bundle_sha256"),
        "errors": errors,
        "warnings": warnings,
    }


def _infer_workspace(run_dir: Path) -> Path | None:
    if run_dir.parent.name == "runs" and (run_dir.parent.parent / "state.json").exists():
        return run_dir.parent.parent
    return None


def _safe_rel(path: Path, base: Path) -> str:
    try:
        return path.relative_to(base).as_posix()
    except ValueError:
        return str(path)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Seal or verify immutable run archives.")
    sub = parser.add_subparsers(dest="action", required=True)

    p_create = sub.add_parser("create", help="Create an immutable SHA-256 seal for a run directory")
    p_create.add_argument("--run-dir", required=True, type=Path)
    p_create.add_argument("--workspace", type=Path, default=None)
    p_create.add_argument("--note", default="")

    p_verify = sub.add_parser("verify", help="Verify a sealed run directory for tampering")
    p_verify.add_argument("--run-dir", required=True, type=Path)
    p_verify.add_argument("--strict-mtime", action="store_true")

    args = parser.parse_args(argv)
    if args.action == "create":
        manifest = seal_run(args.run_dir, workspace=args.workspace, note=args.note)
        print(json.dumps(manifest, indent=2, ensure_ascii=False))
        return 0

    result = verify_seal(args.run_dir, strict_mtime=args.strict_mtime)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

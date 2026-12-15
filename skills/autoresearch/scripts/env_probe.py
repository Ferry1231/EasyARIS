#!/usr/bin/env python3
"""Probe local OS, hardware, TeX toolchain, CLI hosts, and optional Python packages.

Uses Python 3.10+ standard library only and never crashes on missing optional tools.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from _common import atomic_write_json, utc_now  # noqa: E402


def _run_quick(cmd: list[str], timeout: float = 4.0) -> tuple[bool, str]:
    try:
        proc = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )
        out = (proc.stdout or proc.stderr or "").strip()
        first_line = out.splitlines()[0].strip() if out else ""
        return proc.returncode == 0, first_line
    except (OSError, subprocess.TimeoutExpired):
        return False, ""


def _detect_ram_gb() -> float | str:
    meminfo = Path("/proc/meminfo")
    if meminfo.exists():
        try:
            for line in meminfo.read_text(encoding="utf-8").splitlines():
                if line.startswith("MemTotal:"):
                    parts = line.split()
                    kb = int(parts[1])
                    return round(kb / (1024 * 1024), 2)
        except (OSError, ValueError):
            pass
    if sys.platform == "darwin":
        ok, out = _run_quick(["sysctl", "-n", "hw.memsize"])
        if ok and out.isdigit():
            return round(int(out) / (1024**3), 2)
    return "unknown"


def _detect_gpu() -> dict[str, Any]:
    nvidia_smi = shutil.which("nvidia-smi")
    if nvidia_smi:
        ok, out = _run_quick(
            [nvidia_smi, "--query-gpu=name,memory.total", "--format=csv,noheader"]
        )
        if ok and out:
            return {
                "available": True,
                "backend": "cuda",
                "details": out,
            }
    if sys.platform == "darwin" and platform.machine().lower() in ("arm64", "aarch64"):
        return {
            "available": True,
            "backend": "apple_silicon_mps_possible",
            "details": "Apple Silicon detected; MPS depends on optional PyTorch install",
        }
    return {
        "available": False,
        "backend": "cpu_only",
        "details": "No NVIDIA GPU detected via nvidia-smi",
    }


def _probe_binary(name: str, version_flag: str = "--version") -> dict[str, Any]:
    path = shutil.which(name)
    if not path:
        return {"available": False, "path": None, "version": None}
    ok, ver = _run_quick([path, version_flag])
    return {
        "available": True,
        "path": path,
        "version": ver if ok else "detected",
    }


def _probe_python_package(pkg: str) -> dict[str, Any]:
    spec = importlib.util.find_spec(pkg)
    if spec is None:
        return {"available": False, "version": None}
    version = None
    try:
        from importlib import metadata

        version = metadata.version(pkg)
    except Exception:
        version = "installed"
    return {"available": True, "version": version}


def probe_environment() -> dict[str, Any]:
    """Collect a comprehensive deterministic environment capability report."""
    binaries = {
        "git": _probe_binary("git"),
        "pdflatex": _probe_binary("pdflatex"),
        "latexmk": _probe_binary("latexmk"),
        "pdftoppm": _probe_binary("pdftoppm", "-v"),
        "pdfinfo": _probe_binary("pdfinfo", "-v"),
        "pdftotext": _probe_binary("pdftotext", "-v"),
        "node": _probe_binary("node"),
        "npm": _probe_binary("npm"),
        "gh": _probe_binary("gh"),
    }
    host_clis = {
        "codex": _probe_binary("codex"),
        "claude": _probe_binary("claude"),
        "agy": _probe_binary("agy"),
        "dsh": _probe_binary("dsh"),
        "trae": _probe_binary("trae"),
        "workbuddy": _probe_binary("workbuddy"),
    }
    python_packages = {
        pkg: _probe_python_package(pkg)
        for pkg in ("numpy", "scipy", "matplotlib", "sympy", "pytest", "cvxpy", "z3")
    }
    solvers = {
        name: _probe_binary(name)
        for name in ("csdp", "sdpa", "glpsol", "cbc", "z3")
    }

    report: dict[str, Any] = {
        "schema_version": "1.0",
        "probed_at": utc_now(),
        "os": {
            "system": platform.system(),
            "release": platform.release(),
            "machine": platform.machine(),
            "platform": platform.platform(),
        },
        "python": {
            "version": platform.python_version(),
            "executable": sys.executable,
            "stdlib_only_ready": sys.version_info >= (3, 10),
        },
        "hardware": {
            "cpu_cores": os.cpu_count() or 1,
            "ram_gb": _detect_ram_gb(),
            "gpu": _detect_gpu(),
        },
        "binaries": binaries,
        "solvers": solvers,
        "host_clis": host_clis,
        "python_packages": python_packages,
        "capabilities_summary": {
            "can_compile_latex": binaries["pdflatex"]["available"],
            "can_render_figure_pngs": binaries["pdftoppm"]["available"],
            "can_inspect_pdf_metrics": binaries["pdfinfo"]["available"],
            "can_plot_matplotlib": python_packages["matplotlib"]["available"],
            "can_run_sympy": python_packages["sympy"]["available"],
            "can_run_pytest": python_packages["pytest"]["available"] or bool(shutil.which("pytest")),
            "has_gpu": _detect_gpu()["available"],
        },
    }
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Probe local environment capabilities for autoresearch-skill."
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=None,
        help="Optional output path for environment_capabilities.json",
    )
    parser.add_argument(
        "--quiet",
        action="store_true",
        help="Suppress JSON output to stdout when --out is specified",
    )
    args = parser.parse_args(argv)

    report = probe_environment()
    if args.out is not None:
        atomic_write_json(args.out, report)
    if not args.quiet or args.out is None:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

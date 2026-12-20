#!/usr/bin/env python3
"""Compile TikZ figures or run decoupled Matplotlib scripts and render 300 DPI QA PNGs."""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from _common import (  # noqa: E402
    LAYOUT_VERSION_STANDARD,
    atomic_write_json,
    detect_workspace_layout,
    has_workspace_state,
    utc_now,
    ws_path,
)

ORAL_VISUAL_RUBRIC = [
    {"id": "R01", "check": "Zero cross-panel overloaded '/' legends"},
    {"id": "R02", "check": "Zero text-on-curve or arrow-on-text collisions"},
    {"id": "R03", "check": "Minimum 4-5 pt inner padding inside every box/pill"},
    {"id": "R04", "check": "Zero clipped bottom or side legends at 300 DPI PNG borders"},
    {"id": "R05", "check": "Crisp readable log-axis ticks (no crowding or unlabelled voids)"},
    {"id": "R06", "check": "Mathematically accurate visual scope and proportions"},
    {"id": "R07", "check": "Harmonized print typography (>= 7.5-8.5 pt, charcoal #1E293B math)"},
    {"id": "R08", "check": "Aligned multi-panel headers (a),(b),(c) and outer edges"},
    {"id": "R09", "check": "Honest annotations (distinguish PGD lower bounds from certificates)"},
    {"id": "R10", "check": "Grayscale-safe contrast (distinct markers + linestyles)"},
]


def inspect_pdf_info(pdf_path: Path) -> dict[str, Any]:
    """Extract PDF page count and physical dimensions via pdfinfo when installed."""
    pdfinfo = shutil.which("pdfinfo")
    if not pdfinfo:
        return {"available": False, "pages": None, "width_pt": None, "height_pt": None}
    proc = subprocess.run(
        [pdfinfo, str(pdf_path)],
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode != 0:
        return {"available": True, "error": proc.stderr.strip(), "pages": None}

    pages = None
    width_pt = None
    height_pt = None
    for line in proc.stdout.splitlines():
        if line.startswith("Pages:"):
            try:
                pages = int(line.split(":", 1)[1].strip())
            except ValueError:
                pass
        elif line.startswith("Page size:"):
            m = re.search(r"([0-9.]+)\s*x\s*([0-9.]+)\s*pts", line)
            if m:
                width_pt = float(m.group(1))
                height_pt = float(m.group(2))
    return {
        "available": True,
        "pages": pages,
        "width_pt": width_pt,
        "height_pt": height_pt,
        "width_in": round(width_pt / 72.0, 3) if width_pt else None,
        "height_in": round(height_pt / 72.0, 3) if height_pt else None,
    }


def _discover_workspace_python(start_path: Path) -> str:
    """Prefer `<workspace>/.venv` Python when running inside an initialized workspace."""
    cur = start_path.resolve().parent
    for _ in range(6):
        venv_py = (
            cur / ".venv" / "Scripts" / "python.exe"
            if sys.platform == "win32"
            else cur / ".venv" / "bin" / "python"
        )
        if venv_py.exists():
            return str(venv_py)
        if cur.parent == cur:
            break
        cur = cur.parent
    return sys.executable


def _render_pdf_via_pypdfium2(pdf_path: Path, out_dir: Path, dpi: int, python_exe: str) -> dict[str, Any]:
    """Fallback 300 DPI PDF->PNG renderer using pypdfium2 inside workspace .venv or current Python."""
    out_dir.mkdir(parents=True, exist_ok=True)
    code = (
        "import json, sys; from pathlib import Path; "
        "import pypdfium2 as pdfium; "
        "pdf = pdfium.PdfDocument(sys.argv[1]); "
        "out_dir = Path(sys.argv[2]); stem = sys.argv[3]; dpi = int(sys.argv[4]); "
        "scale = dpi / 72.0; paths = []; "
        "for idx in range(len(pdf)): "
        "  img = pdf[idx].render(scale=scale).to_pil(); "
        "  p = out_dir / f'{stem}_dpi{dpi}-{idx+1}.png'; "
        "  img.save(p); paths.append(str(p)); "
        "print(json.dumps(paths))"
    )
    proc = subprocess.run(
        [python_exe, "-c", code, str(pdf_path), str(out_dir), pdf_path.stem, str(dpi)],
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode != 0 or not proc.stdout.strip():
        return {"available": False, "pngs": [], "message": "Neither pdftoppm nor pypdfium2 available"}
    try:
        pngs = sorted(json.loads(proc.stdout.strip()))
        return {"available": True, "backend": "pypdfium2", "dpi": dpi, "pngs": pngs}
    except json.JSONDecodeError:
        return {"available": False, "pngs": [], "message": "pypdfium2 output parse failed"}


def render_pdf_to_pngs(
    pdf_path: Path,
    out_dir: Path,
    dpi: int = 300,
    python_exe: str | None = None,
) -> dict[str, Any]:
    """Render a PDF into high-DPI PNG images using pdftoppm, or pypdfium2 fallback when available."""
    pdftoppm = shutil.which("pdftoppm")
    if pdftoppm:
        out_dir.mkdir(parents=True, exist_ok=True)
        prefix = out_dir / f"{pdf_path.stem}_dpi{dpi}"
        proc = subprocess.run(
            [pdftoppm, "-png", "-r", str(dpi), str(pdf_path), str(prefix)],
            capture_output=True,
            text=True,
            check=False,
        )
        if proc.returncode != 0:
            return {"available": True, "backend": "pdftoppm", "pngs": [], "error": proc.stderr.strip()}
        pngs = sorted(str(p) for p in out_dir.glob(f"{pdf_path.stem}_dpi{dpi}*.png"))
        return {"available": True, "backend": "pdftoppm", "dpi": dpi, "pngs": pngs}

    py = python_exe or _discover_workspace_python(pdf_path)
    return _render_pdf_via_pypdfium2(pdf_path, out_dir, dpi, py)


def _infer_workspace(start_path: Path) -> Path | None:
    cur = start_path.resolve().parent
    for _ in range(6):
        if has_workspace_state(cur):
            return cur
        if cur.parent == cur:
            break
        cur = cur.parent
    return None


def run_figure_qa(
    input_path: str | Path,
    out_dir: str | Path | None = None,
    dpi: int = 300,
    pass_index: int = 1,
    script_args: list[str] | None = None,
) -> dict[str, Any]:
    """Compile a TikZ .tex or execute a Matplotlib .py figure and produce a QA report."""
    src = Path(input_path).resolve()
    if not src.exists():
        raise FileNotFoundError(f"Figure source not found: {src}")

    if out_dir:
        target_dir = Path(out_dir).resolve()
    else:
        ws = _infer_workspace(src)
        if ws and detect_workspace_layout(ws) == LAYOUT_VERSION_STANDARD:
            target_dir = ws_path(ws, "scratch") / "figure_qa" / f"{src.stem}_pass{pass_index}"
        else:
            target_dir = src.parent / f"qa_pass{pass_index}"
    target_dir.mkdir(parents=True, exist_ok=True)
    python_exe = _discover_workspace_python(src)

    suffix = src.suffix.lower()
    report: dict[str, Any] = {
        "schema_version": "1.0",
        "timestamp": utc_now(),
        "source": str(src),
        "source_type": suffix.lstrip("."),
        "pass_index": pass_index,
        "min_passes_required": 2,
        "passes_minimum_iterations": pass_index >= 2,
        "out_dir": str(target_dir),
        "python_executable": python_exe,
        "compile_ok": False,
        "tool_missing": [],
        "pdf_path": None,
        "pdf_size_bytes": None,
        "pdf_info": None,
        "png_render": None,
        "errors": [],
        "warnings": [],
        "rubric": [dict(item, status="pending_visual_inspection") for item in ORAL_VISUAL_RUBRIC],
    }

    pdf_path: Path | None = None

    if suffix == ".tex":
        pdflatex = shutil.which("pdflatex")
        tectonic = shutil.which("tectonic")
        if not pdflatex and not tectonic:
            report["tool_missing"].append("pdflatex")
            report["warnings"].append(
                "Neither pdflatex nor tectonic installed in current environment; skipped TikZ compilation"
            )
        else:
            if pdflatex:
                tex_cmd = [
                    pdflatex,
                    "-interaction=nonstopmode",
                    "-halt-on-error",
                    f"-output-directory={target_dir}",
                    str(src),
                ]
                engine_name = "pdflatex"
            else:
                tex_cmd = [tectonic, "-o", str(target_dir), str(src)]
                engine_name = "tectonic"
            proc = subprocess.run(
                tex_cmd,
                cwd=str(src.parent),
                capture_output=True,
                text=True,
                check=False,
            )
            if proc.returncode != 0:
                report["errors"].append(
                    f"{engine_name} failed (exit {proc.returncode}): {(proc.stdout or proc.stderr)[-600:]}"
                )
            else:
                candidate = target_dir / f"{src.stem}.pdf"
                if candidate.exists():
                    pdf_path = candidate
                    report["compile_ok"] = True
                else:
                    report["errors"].append(f"Expected PDF not produced: {candidate}")

    elif suffix == ".py":
        env = os.environ.copy()
        env.update(
            {
                "OMP_NUM_THREADS": "1",
                "OPENBLAS_NUM_THREADS": "1",
                "MKL_NUM_THREADS": "1",
                "NUMEXPR_NUM_THREADS": "1",
                "MPLBACKEND": "Agg",
                "AUTORESEARCH_DTYPE": "float64",
                "AUTORESEARCH_OUT_DIR": str(target_dir),
            }
        )
        cmd = [python_exe, str(src)] + (script_args or [])
        proc = subprocess.run(
            cmd,
            cwd=str(src.parent),
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )
        if proc.returncode != 0:
            err_tail = (proc.stderr or proc.stdout or "").strip()[-600:]
            if "ModuleNotFoundError" in err_tail and "matplotlib" in err_tail:
                report["tool_missing"].append("matplotlib")
                report["warnings"].append("matplotlib not installed; skipped Python figure execution")
            else:
                report["errors"].append(f"Plot script failed (exit {proc.returncode}): {err_tail}")
        else:
            report["compile_ok"] = True
            # Locate produced PDF in out_dir or sibling directory
            pdfs = sorted(target_dir.glob("*.pdf"))
            if not pdfs:
                sibling_pdf = src.with_suffix(".pdf")
                if sibling_pdf.exists():
                    pdfs = [sibling_pdf]
            if pdfs:
                pdf_path = pdfs[0]

    elif suffix == ".pdf":
        pdf_path = src
        report["compile_ok"] = True
    else:
        report["errors"].append(f"Unsupported figure input type: {suffix!r} (expected .tex, .py, or .pdf)")

    if pdf_path and pdf_path.exists():
        report["pdf_path"] = str(pdf_path)
        report["pdf_size_bytes"] = pdf_path.stat().st_size
        info = inspect_pdf_info(pdf_path)
        report["pdf_info"] = info
        if info.get("available") and info.get("pages") is not None and info["pages"] != 1:
            report["errors"].append(
                f"Standalone figure PDF must be exactly 1 page, got {info['pages']} pages"
            )
        png_res = render_pdf_to_pngs(pdf_path, target_dir, dpi=dpi, python_exe=python_exe)
        report["png_render"] = png_res
        if not png_res.get("available"):
            report["tool_missing"].append("pdftoppm")
            report["warnings"].append("Neither pdftoppm nor pypdfium2 installed; skipped 300 DPI PNG rendering")
    elif report["compile_ok"] and suffix == ".py":
        existing_pngs = sorted(str(p) for p in target_dir.glob("*.png"))
        report["png_render"] = {"available": True, "dpi": dpi, "pngs": existing_pngs}

    if pass_index < 2:
        report["warnings"].append(
            f"QA pass {pass_index} completed; figure-studio.md requires >= 2 passes before approval"
        )

    qa_json_path = target_dir / f"{src.stem}_qa_pass{pass_index}.json"
    atomic_write_json(qa_json_path, report)
    report["qa_report_path"] = str(qa_json_path)
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Compile TikZ or execute Matplotlib figure script and run 300 DPI QA checks."
    )
    parser.add_argument("--input", required=True, type=Path, help="Input .tex, .py, or .pdf figure")
    parser.add_argument("--out-dir", type=Path, default=None)
    parser.add_argument("--dpi", type=int, default=300)
    parser.add_argument("--pass-index", type=int, default=1)
    parser.add_argument("--script-arg", action="append", default=[])
    args = parser.parse_args(argv)

    rep = run_figure_qa(
        input_path=args.input,
        out_dir=args.out_dir,
        dpi=args.dpi,
        pass_index=args.pass_index,
        script_args=args.script_arg,
    )
    print(json.dumps(rep, indent=2, ensure_ascii=False))
    return 1 if rep["errors"] else 0


if __name__ == "__main__":
    raise SystemExit(main())

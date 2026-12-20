#!/usr/bin/env python3
"""Decoupled Matplotlib scaling plot reading strictly from recorded plot_data/gap_scaling.json."""

from __future__ import annotations

import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TEMPLATES = ROOT.parents[1] / "skills" / "autoresearch" / "assets" / "templates"
sys.path.insert(0, str(TEMPLATES))

import matplotlib.pyplot as plt  # type: ignore[import-not-found]
from matplotlib_pub_style import PALETTE, apply_pub_style, load_plot_data, save_pub_fig


def main() -> int:
    data_path = ROOT / "runs" / "run_001_exact_rational" / "plot_data" / "gap_scaling.json"
    out_dir = Path(os.environ.get("AUTORESEARCH_OUT_DIR", str(Path(__file__).resolve().parent)))
    payload = load_plot_data(data_path)
    rows = payload["rows"]

    rs = [r["r"] for r in rows]
    bern_abs = [r["abs_bernstein_gap_float"] for r in rows]
    even_rs = [r["r"] for r in rows if r["parity"] == "even"]
    even_gaps = [r["abs_bernstein_gap_float"] for r in rows if r["parity"] == "even"]
    odd_rs = [r["r"] for r in rows if r["parity"] == "odd"]
    odd_gaps = [r["abs_bernstein_gap_float"] for r in rows if r["parity"] == "odd"]

    apply_pub_style(base_font_size=8.5)
    fig, ax = plt.subplots(figsize=(4.2, 2.7))
    ax.loglog(even_rs, even_gaps, color=PALETTE["vermilion"], linestyle="--", marker="o", markersize=3.5, label=r"Bernstein even $r$: $1/(r-1)$")
    ax.loglog(odd_rs, odd_gaps, color=PALETTE["blue"], linestyle="-.", marker="s", markersize=3.2, label=r"Bernstein odd $r$: $1/r$")
    ax.annotate(
        r"SOS ($r \ge 2$): exact gap $= 0$ (off log scale)",
        xy=(rs[0], bern_abs[-1]),
        xytext=(3.2, 0.03),
        fontsize=7.5,
        color=PALETTE["bluish_green"],
        bbox=dict(facecolor="white", alpha=0.88, edgecolor=PALETTE["bluish_green"], linewidth=0.6, pad=2.5),
    )
    ax.set_xlabel("Relaxation degree $r$")
    ax.set_ylabel(r"Absolute relaxation gap $|\gamma - f^*|$")
    ax.set_title(r"Bernstein Saturation vs. Exact SOS for $f(x)=x^2$")
    ax.grid(True, which="major", linestyle=":")
    ax.legend(frameon=True, facecolor="white", framealpha=0.9, loc="upper right")
    save_pub_fig(fig, out_dir / "fig2_gap_scaling", dpi=300)
    plt.close(fig)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

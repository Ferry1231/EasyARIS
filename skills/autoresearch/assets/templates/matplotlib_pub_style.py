"""Reusable publication-grade Matplotlib style and plot_data I/O helpers.

Designed for decoupled plotting workflows:
1. Experiment scripts write raw verified numeric outputs into `runs/<run-id>/plot_data/*.json`.
2. Plotting scripts import this helper, load `plot_data/*.json`, and render vector PDF + 300 DPI PNG
   without ever re-running solvers or hardcoding numbers.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

# Okabe-Ito colorblind-safe palette + neutral editorial ink/grid
PALETTE = {
    "blue": "#0072B2",
    "vermilion": "#D55E00",
    "bluish_green": "#009E73",
    "orange": "#E69F00",
    "sky_blue": "#56B4E9",
    "reddish_purple": "#CC79A7",
    "ink": "#1E293B",
    "muted": "#475569",
    "grid": "#CBD5E1",
}

SERIES_STYLES = [
    {"color": PALETTE["blue"], "linestyle": "-", "marker": "o"},
    {"color": PALETTE["vermilion"], "linestyle": "--", "marker": "s"},
    {"color": PALETTE["bluish_green"], "linestyle": "-.", "marker": "^"},
    {"color": PALETTE["reddish_purple"], "linestyle": ":", "marker": "D"},
    {"color": PALETTE["orange"], "linestyle": (0, (3, 1, 1, 1)), "marker": "v"},
]


def apply_pub_style(base_font_size: float = 8.5) -> None:
    """Apply crisp print typography and vector-safe PDF/PS settings."""
    import matplotlib as mpl

    mpl.rcParams.update(
        {
            "font.family": "serif",
            "font.serif": ["Nimbus Roman", "Times New Roman", "DejaVu Serif"],
            "mathtext.fontset": "stix",
            "font.size": base_font_size,
            "axes.titlesize": base_font_size + 0.5,
            "axes.labelsize": base_font_size,
            "xtick.labelsize": base_font_size - 0.5,
            "ytick.labelsize": base_font_size - 0.5,
            "legend.fontsize": base_font_size - 0.5,
            "axes.edgecolor": PALETTE["ink"],
            "axes.labelcolor": PALETTE["ink"],
            "xtick.color": PALETTE["ink"],
            "ytick.color": PALETTE["ink"],
            "text.color": PALETTE["ink"],
            "axes.linewidth": 0.75,
            "lines.linewidth": 1.4,
            "lines.markersize": 4.2,
            "grid.color": PALETTE["grid"],
            "grid.linewidth": 0.5,
            "grid.alpha": 0.75,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "pdf.fonttype": 42,
            "ps.fonttype": 42,
            "savefig.bbox": "tight",
            "savefig.pad_inches": 0.06,
        }
    )


def save_plot_data(path: str | Path, payload: dict[str, Any]) -> Path:
    """Persist structured numeric plot data atomically as UTF-8 JSON."""
    out_path = Path(path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = out_path.with_suffix(out_path.suffix + ".tmp")
    tmp_path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    tmp_path.replace(out_path)
    return out_path


def load_plot_data(path: str | Path) -> dict[str, Any]:
    """Load structured numeric plot data written by a recorded run."""
    return json.loads(Path(path).read_text(encoding="utf-8"))


def save_pub_fig(fig: Any, out_stem: str | Path, dpi: int = 300) -> tuple[Path, Path]:
    """Save vector PDF and 300 DPI PNG with generous tight padding to prevent clipped legends."""
    stem = Path(out_stem)
    stem.parent.mkdir(parents=True, exist_ok=True)
    pdf_path = stem.with_suffix(".pdf")
    png_path = stem.with_suffix(".png")
    fig.savefig(pdf_path, format="pdf", bbox_inches="tight", pad_inches=0.06)
    fig.savefig(png_path, format="png", dpi=dpi, bbox_inches="tight", pad_inches=0.06)
    return pdf_path, png_path

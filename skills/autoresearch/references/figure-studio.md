# Figure Studio: Publication-Grade Visual Design & 300 DPI QA Loop

Before drawing anything in `manuscript/figures/`, write the scientific question and the comparison or deduction the reader should be able to make. Keep a panel only if removing it would hide evidence or a necessary relationship. Reject decorative diagrams, redundant table plots and crowded panels that obscure the answer. Use a sentence for a single value that needs no visual comparison.

### Scientific content and captions

- **Quantitative figures.** State the answer in the caption with the metric, units, comparator, measured difference or bound, regime and material exception. Give sample size, independent unit and the meaning of bars or bands, including interval level and method. Distinguish seed variation from uncertainty in the estimated effect. If the result is inconclusive, say so.
- **Scales and selection.** Label axes and transformations. Start magnitude bars at zero, use common scales for directly comparable panels and disclose any axis breaks. Show the full planned range, failed cases and relevant baselines. Do not crop a reversal or hide a negative result behind an average.
- **Conceptual figures.** State the precise dependency or invariant the diagram explains in the caption. Label schematics explicitly and tie any displayed quantity to a proof or recorded measurement. Never invent a numerical takeaway for a schematic.

---

## Rule 1: Strict Tool Routing

Choose the right rendering engine for each figure type — never force one tool to do the other's job.

### A. Conceptual, Overview, Pipeline & Architecture Diagrams -> Native LaTeX TikZ
- Author every conceptual diagram, proof roadmap, operator decomposition, or system pipeline as a standalone LaTeX TikZ file (`\documentclass[tikz,border=4pt]{standalone}`) matching the exact manuscript typography (`newtxtext`/`newtxmath` or exact paper font preamble).
- Start from [assets/templates/tikz_teaser_starter.tex](../assets/templates/tikz_teaser_starter.tex).
- **Show mathematical/structural primitives, not text walls:** draw compact geometric curves, matrix/Gram grids, sparklines, U-Net/layer blocks, or stacked bound decompositions, and cut explanatory prose inside boxes by > 60%.
- **NEVER use Matplotlib `FancyBboxPatch` rounded-box text walls for method or architecture diagrams.**

### B. Quantitative & Empirical Plots -> Decoupled Publication Matplotlib
- Use [assets/templates/matplotlib_pub_style.py](../assets/templates/matplotlib_pub_style.py) (`apply_pub_style()`, `PALETTE`, `SERIES_STYLES`, `load_plot_data()`, `save_pub_fig()`).
- **Strict Decoupling:** Plotting scripts MUST read exclusively from recorded `experiments/runs/<run-id>/plot_data/*.json` or `.csv` files (or shared `experiments/plot_data/`). Never embed solver execution inside plotting scripts, never place `plot_data/` at the workspace root, and never hardcode numeric arrays in plot code.
- Enforce vector-safe fonts (`pdf.fonttype = 42`, `ps.fonttype = 42`), colorblind-safe Okabe–Ito / editorial palette, and **distinct markers + linestyles** on every series so curves remain unambiguous in grayscale print.

---

## Rule 2: Ten-Point Publication Visual Checklist

Every figure MUST pass all 10 criteria before inclusion in `manuscript/main.tex`:

1. **Zero Cross-Panel Overloaded `/` Legends:** Never cram unrelated curves from panel `(a)` and panel `(b)` into a single slash-separated legend entry like `"Oracle / Upper Bound"`. Give each panel with distinct semantics its own local legend or explicitly prefixed legend groups.
2. **Zero Text-on-Curve or Arrow-on-Text Collisions:** Offset callouts cleanly from plotted lines and arrows; where space is tight, apply a subtle semi-transparent or panel-matched white backing (`fill=panelbg, inner sep=1.5pt` in TikZ or `bbox=dict(facecolor='white', alpha=0.85, edgecolor='none', pad=1.2)` in Matplotlib).
3. **Zero Border Touching:** Every box, node pill, and panel frame MUST maintain at least **4–5 pt inner padding** (`inner xsep=5pt, inner ysep=4pt` in TikZ; generous `margins` / `pad` in Matplotlib).
4. **Zero Clipped Bottom or Side Legends:** Always export Matplotlib figures with `bbox_inches="tight", pad_inches=0.06` AND inspect all four borders of the rendered 300 DPI PNG to verify zero clipping of descenders, ticks, or legend borders.
5. **Crisp, Readable Log-Axis Ticks:** On logarithmic axes, avoid dense colliding minor tick labels (`4, 5, 6, 7` mashed together) AND avoid sparse unlabelled voids spanning decades (`10^{-1}` to `10^0` with no intermediate reference when needed). Explicitly configure `LogLocator` and `LogFormatterMathtext`.
6. **Mathematically Accurate Visual Scope:** Ensure braces, vertical gap arrows, shaded intervals, and stacked repair slivers span the exact mathematical terms they represent and are proportional to actual magnitudes (or explicitly annotated `"not to scale"` only in purely schematic conceptual panels).
7. **Harmonized Print Typography:** Target effective rendered font sizes of **7.5–8.5 pt** at final column width (~3.25 in) or full text width (~6.75 in). Use deep charcoal `#1E293B` for text and math instead of garish neon blue or pure harsh black.
8. **Aligned Multi-Panel Baselines:** Across multi-panel rows (`(a)`, `(b)`, `(c)`), panel headers, outer box top/bottom edges, and horizontal axis baselines MUST align strictly flush.
9. **Honest Visual Annotations:** Distinguish empirical PGD/grid lower bounds from analytical certificates and preserve non-zero residuals (never label `1.2e-5` as `"Exact 0.0"`). Show uncertainty bands or error bars **and** seed counts for stochastic comparisons. A single run supports only a labeled illustration. For exact deterministic values, identify the domain and any numerical tolerance.
10. **Grayscale-Safe Contrast:** Every curve, marker, bar hatch, and shaded region must remain distinguishable when printed in black-and-white (`linestyle` + `marker` + luminance separation).

---

## Rule 3: Mandatory 300 DPI Closed-Loop Inspection (>= 2 Passes)

Never declare a figure "done" after a single script run or LaTeX compile. Execute at least **2 full inspection-and-refinement passes**:

```bash
# Pass 1: Compile TikZ (.tex) or execute Matplotlib (.py), check PDF size, render 300 DPI PNG
# On Layout v2.0 workspaces, omitting --out-dir automatically keeps QA passes inside .autoresearch/scratch/figure_qa/
python3 <skill_dir>/scripts/ar_cli.py fig-render \
  --input ./research_workspace/manuscript/figures/fig1_teaser.tex \
  --pass-index 1
```

For each pass:
1. Inspect the generated `qa_report.json` (compile exit code, PDF page count == 1, physical width/height in inches, PNG resolution).
2. Visually inspect the rendered **300 DPI PNG** (using multimodal image viewing if available, or systematic geometric/bounding-box audit if headless) against all 10 items of Rule 2.
3. Record concrete visual fixes (e.g., *"shifted legend 6pt down, widened panel gap from 0.35cm to 0.45cm, thinned log minor ticks"*), edit the `.tex` or `.py` source, and run Pass 2 (`--pass-index 2`).
4. At final print width and without zooming, read every label and identify the result of each panel in grayscale. Recompute each caption number from the cited source and check that bars, bands and axes agree. Approve ONLY when Pass >= 2 clears the scientific question, caption and all 10 visual checks. Simplify, split or omit a figure that still fails.
5. Copy final approved vector PDFs (`*.pdf`) into `manuscript/figures/` and keep temporary QA passes inside `.autoresearch/scratch/figure_qa/` (never leave `qa_pass*` clutter inside `manuscript/figures/` or `release/paper/`).

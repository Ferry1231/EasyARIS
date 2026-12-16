# Publication-Grade Figure Aesthetics Guide (TikZ + Decoupled Matplotlib)

**English** | [Chinese](zh/figure-aesthetics-guide.md)

A standalone visual guide summarizing the `autoresearch-skill` Figure Studio workflow (canonical agent reference: [skills/autoresearch/references/figure-studio.md](../skills/autoresearch/references/figure-studio.md)).

---

## 1. Why Many AI-Generated Figures Look Amateur (and How We Prevent It)

Common failure modes in automated paper generation:
- Drawing architecture or pipeline diagrams in Matplotlib with overlapping `FancyBboxPatch` text blocks;
- Coupling solver loops directly into plotting scripts (so fixing a legend font forces re-running an hour-long experiment);
- Packing unrelated curves from panels `(a)` and `(b)` into an overloaded `/` legend;
- Clipped bottom legends, microscopic 5 pt tick labels, crowded `4,5,6,7` log ticks, and harsh default colors that turn muddy in grayscale print.

---

## 2. Dual-Engine Figure Workflow

```text
Conceptual / Overview / Pipeline / Proof Diagram --->  Native LaTeX TikZ (standalone .tex)
                                                        Template: tikz_teaser_starter.tex
                                                        Matches exact paper font (newtxtext/newtxmath)

Quantitative / Empirical / Scaling Plot          --->  Publication Matplotlib (.py)
                                                        Helper: matplotlib_pub_style.py
                                                        Reads ONLY checksum-locked runs/*/plot_data/*.json
```

---

## 3. Ten-Point Publication Visual Checklist

Before accepting any figure into `manuscript/main.tex`, inspect rendered **300 DPI PNGs** across at least **2 QA passes** using `ar_cli.py fig-render`:

1. **No cross-panel `/` legend overloading** — distinct panel semantics get separate local legends.
2. **No text-on-curve or arrow-on-text collisions** — use clean offsets and subtle panel-matched backing.
3. **>= 4–5 pt inner padding** inside every box, label pill, and panel frame.
4. **No clipped borders or legends** — `bbox_inches="tight", pad_inches=0.06` plus PNG edge inspection.
5. **Readable log-axis ticks** — neither dense colliding minor numbers nor sparse empty decades.
6. **Accurate mathematical scope** — braces, gap arrows, and stacked bars match exact terms and proportions.
7. **Consistent print typography** — 7.5–8.5 pt effective size at final column/page width; charcoal `#1E293B` ink.
8. **Aligned multi-panel baselines** — panel headers `(a), (b), (c)` and outer box edges sit flush.
9. **Honest annotations** — clearly distinguish numerical/grid lower bounds from analytical certificates and small non-zero residuals from exact zeros.
10. **Grayscale-safe contrast** — distinct markers and linestyles alongside the colorblind-safe Okabe–Ito palette.

---

## 4. Quick Rendering & Review Loop

```bash
# Pass 1: compile TikZ or execute Matplotlib script + render 300 DPI PNG + emit QA JSON
python3 skills/autoresearch/scripts/ar_cli.py fig-render \
  --input manuscript/figures/fig1_teaser.tex \
  --out-dir manuscript/figures/qa_pass1 \
  --pass-index 1

# Visually inspect qa_pass1/*_dpi300*.png -> fix spacing/ticks/labels -> run Pass 2
python3 skills/autoresearch/scripts/ar_cli.py fig-render \
  --input manuscript/figures/fig1_teaser.tex \
  --out-dir manuscript/figures/qa_pass2 \
  --pass-index 2
```

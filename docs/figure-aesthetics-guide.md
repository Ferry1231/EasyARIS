# Oral-Grade Figure Aesthetics Guide (TikZ + Decoupled Matplotlib)

**English** | [Chinese](zh/figure-aesthetics-guide.md)

A standalone visual handbook summarizing the `autoresearch-skill` Figure Studio workflow (canonical agent reference: [skills/autoresearch/references/figure-studio.md](../skills/autoresearch/references/figure-studio.md)).

---

## 1. Why Most AI-Generated Figures Look Amateur (and How We Prevent It)

Common failure modes in automated paper generation:
- Drawing architecture/pipeline diagrams in Matplotlib with overlapping `FancyBboxPatch` text walls;
- Coupling solver loops directly into plotting scripts (so fixing a legend font forces re-running an hour-long experiment);
- Packing unrelated curves from panels `(a)` and `(b)` into an overloaded `/` legend;
- Clipped bottom legends, microscopic 5 pt tick labels, cramped `4,5,6,7` log ticks, and garish neon-blue defaults that turn muddy in grayscale print.

---

## 2. Dual-Engine Routing Architecture

```text
Conceptual / Teaser / Pipeline / Proof Diagram  --->  Native LaTeX TikZ (standalone .tex)
                                                       Template: tikz_teaser_starter.tex
                                                       Matches exact paper font (newtxtext/newtxmath)

Quantitative / Empirical / Scaling Plot         --->  Publication Matplotlib (.py)
                                                       Helper: matplotlib_pub_style.py
                                                       Reads ONLY sealed runs/*/plot_data/*.json
```

---

## 3. The 10-Point Oral Visual Checklist

Before accepting any figure into `manuscript/main.tex`, inspect rendered **300 DPI PNGs** across at least **2 QA passes** using `ar_cli.py fig-render`:

1. **Zero cross-panel `/` legend overloading** — distinct panel semantics get separate local legends.
2. **Zero text-on-curve or arrow-on-text collisions** — use clean offsets + subtle panel-matched backing.
3. **>= 4–5 pt inner padding** inside every box, pill, and panel frame.
4. **Zero clipped borders/legends** — `bbox_inches="tight", pad_inches=0.06` + PNG edge verification.
5. **Readable log-axis ticks** — neither dense colliding minor numbers nor sparse empty decades.
6. **Honest mathematical scope** — braces, gap arrows, and stacked slivers match exact terms and proportions.
7. **Harmonized print typography** — 7.5–8.5 pt effective size at final column/page width; charcoal `#1E293B` ink.
8. **Strictly aligned multi-panel baselines** — panel headers `(a), (b), (c)` and outer box edges flush.
9. **Honest annotations** — clearly distinguish PGD/grid lower bounds from analytical certificates and non-zero residuals from exact zeros.
10. **Grayscale-safe contrast** — distinct markers + linestyles alongside the colorblind-safe Okabe–Ito palette.

---

## 4. Quick Command Loop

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

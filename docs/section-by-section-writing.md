# Section-by-Section -> Whole-Paper Modular Writing Guide

**English** | [Chinese](zh/section-by-section-writing.md)

A standalone guide to the two-tier manuscript optimization workflow enforced by `autoresearch-skill` (canonical agent reference: [skills/autoresearch/references/paper-pipeline.md](../skills/autoresearch/references/paper-pipeline.md)).

---

## 1. Core Principle: Bottom-Up Grounding Beats Monolithic Rewrites

Asking an AI agent to "write and polish the whole 9-page paper in one pass" predictably causes:
- Introduction claims that overshoot what the appendix actually proves;
- Hand-transcribed table numbers drifting away from sealed `metrics.json`;
- Symbol overloading across sections and sloppy page breaks.

Instead, we strictly separate **Tier 1 (Modular Unit Construction)** from **Tier 2 (Whole-Paper Typography & Page-Budget Polish)**.

---

## 2. Tier 1: Dependency-Ordered Units (`WRITE_MODULAR`)

1. **Unit 0 — Notation & Claim Ledger Lock:** Freeze `macros.tex` (zero overloaded symbols) and permitted claims from `claims/ledger.jsonl`.
2. **Unit 1 — Appendix Proofs First:** Complete and line-audit every proof BEFORE drafting main-text theorems.
3. **Unit 2 — Programmatic Tables & 300 DPI Figures:** Generate `.tex` tables directly from sealed `runs/*/plot_data/` (strictly `\caption` ABOVE `\begin{tabular}`, zero raw code identifiers like `cheb_l1_robust`), and run every figure through >= 2 passes of `ar_cli.py fig-render`.
4. **Unit 3 — Main Sections One Pass at a Time:**
   - Pass 3.1: *Problem Formulation & Method*
   - Pass 3.2: *Main Theoretical Results* (verbatim match to Unit 1 proofs)
   - Pass 3.3: *Experiments & Analysis* (verbatim match to Unit 2 sealed tables/figures; include negative results)
   - Pass 3.4: *Related Work* (2–3 crisp paragraphs citing ONLY verified `literature/ledger.jsonl` entries)
   - Pass 3.5: *Conclusion, Limitations & Open Problems*
   - Pass 3.6: *Introduction*
   - Pass 3.7: *Title & Abstract* (**written LAST** — balanced 2-line title, 170–195 word abstract grounded 100% in verified facts)

---

## 3. Tier 2: Whole-Paper Polish & Deterministic Audit (`POLISH_WHOLE`)

Once every unit is grounded, polish layout globally WITHOUT layout hacks:
- Enable `\usepackage{microtype}`, `\clubpenalty=10000`, `\widowpenalty=10000`, `\displaywidowpenalty=10000`, and inline `\tbinom`.
- Eliminate 1–2 word or split-word dangling tail lines via gentle 1–3 word prose tightenings or local `{\looseness=-1 ...}`.
- Fix awkward float splits (theorems split across `figure*`, tables floating above section headings, half-empty appendix pages).
- Hit exact venue page limits cleanly **without** shrinking fonts, altering margins, or adding negative `\vspace` hacks.
- Run deterministic linting and generate the final claim-evidence table:
  ```bash
  python3 skills/autoresearch/scripts/ar_cli.py paper-audit --workspace ./research_workspace
  python3 skills/autoresearch/scripts/ar_cli.py release --workspace ./research_workspace
  ```

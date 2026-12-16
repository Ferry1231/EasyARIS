# Section-by-Section -> Whole-Paper Modular Writing Guide

**English** | [Chinese](zh/section-by-section-writing.md)

A standalone guide to the two-stage manuscript writing workflow enforced by `autoresearch-skill` (canonical agent reference: [skills/autoresearch/references/paper-pipeline.md](../skills/autoresearch/references/paper-pipeline.md)).

---

## 1. Core Principle: Bottom-Up Grounding Beats One-Shot Rewrites

Asking an AI agent to "write and polish an entire 9-page paper in one pass" predictably leads to:
- Introduction claims that overstate what the appendix actually proves;
- Hand-copied table numbers drifting away from verified `metrics.json` results;
- Symbol conflicts across sections and awkward page breaks.

Instead, we strictly separate **Stage 1 (Dependency-Ordered Modular Drafting)** from **Stage 2 (Whole-Paper Typography & Page-Limit Polish)**.

---

## 2. Stage 1: Dependency-Ordered Units (`WRITE_MODULAR`)

1. **Unit 0 — Notation & Verified Claim Lock:** Freeze `macros.tex` (no overloaded symbols) and permitted manuscript claims from `claims/ledger.jsonl`.
2. **Unit 1 — Appendix Proofs First:** Complete and line-audit every proof BEFORE drafting main-text theorems.
3. **Unit 2 — Script-Generated Tables & 300 DPI Figures:** Generate `.tex` tables directly from checksum-locked `runs/*/plot_data/` (strictly `\caption` ABOVE `\begin{tabular}`, no raw code identifiers like `cheb_l1_robust`), and run every figure through >= 2 passes of `ar_cli.py fig-render`.
4. **Unit 3 — Main Sections One Pass at a Time:**
   - Pass 3.1: *Problem Formulation & Method*
   - Pass 3.2: *Main Theoretical Results* (exact match to Unit 1 proofs)
   - Pass 3.3: *Experiments & Analysis* (exact match to Unit 2 tables/figures; include negative results)
   - Pass 3.4: *Related Work* (2–3 crisp paragraphs citing ONLY verified `literature/ledger.jsonl` entries)
   - Pass 3.5: *Conclusion, Limitations & Open Problems*
   - Pass 3.6: *Introduction*
   - Pass 3.7: *Title & Abstract* (**written LAST** — balanced 2-line title, 170–195 word abstract grounded strictly in verified facts)

---

## 3. Stage 2: Whole-Paper Polish & Automated Audit (`POLISH_WHOLE`)

Once every unit is grounded in verified evidence, polish layout globally WITHOUT layout hacks:
- Enable `\usepackage{microtype}`, `\clubpenalty=10000`, `\widowpenalty=10000`, `\displaywidowpenalty=10000`, and inline `\tbinom`.
- Remove 1–2 word or split-word dangling tail lines via gentle 1–3 word phrasing adjustments or local `{\looseness=-1 ...}`.
- Fix awkward float splits (theorems split across `figure*`, tables floating above section headings, half-empty appendix pages).
- Meet exact venue page limits cleanly **without** shrinking fonts, altering margins, or adding negative `\vspace` hacks.
- Run automated LaTeX checks and generate the final claim-evidence traceability table:
  ```bash
  python3 skills/autoresearch/scripts/ar_cli.py paper-audit --workspace ./research_workspace
  python3 skills/autoresearch/scripts/ar_cli.py release --workspace ./research_workspace
  ```

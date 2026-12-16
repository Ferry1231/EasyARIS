# Section-by-Section -> Whole-Paper Modular Writing Pipeline

**NEVER draft or optimize an entire scientific paper in a single monolithic pass.** Monolithic drafting causes notation drift, unverified theorems slipping into the introduction, mismatched table numbers, and sloppy visual layout. Enforce this strict two-tier, bottom-up pipeline across `WRITE_MODULAR` (Units 0–3) and `POLISH_WHOLE` (Unit 4).

---

## Tier 1: Modular Construction & Per-Unit Optimization (`WRITE_MODULAR`)

### Unit 0: Notation Lock & Claim Ledger Freeze
1. Create `manuscript/macros.tex` locking every mathematical symbol, operator, set, and norm. Verify **zero symbol overloading** (e.g., do not reuse $r$ for both degree and radius, or $d$ for both dimension and metric).
2. Run `ar_cli.py validate --workspace <ws>` and freeze the set of claims permitted in the manuscript from `claims/ledger.jsonl`.
3. Map every permitted claim to its exact `allowed_in_manuscript_as` label (`theorem`, `proposition`, `conjecture`, `empirical_observation`, `negative_result`).

### Unit 1: Appendix Proofs First
Draft and line-audit **every proof in the appendix BEFORE writing main-text theorem statements**:
1. Check every quantifier, domain boundary, measurability/regularity hypothesis, and explicit constant.
2. Synchronize every assumption cited inside a proof with `ASM-*` in `claims/ledger.jsonl`.
3. Confirm zero forward references to unproved lemmas and zero hidden transitions from finite numerical tests to universal statements.

### Unit 2: Programmatic Tables & Publication-Grade Figures
1. Generate every `.tex` table **programmatically** from sealed `runs/<run-id>/metrics.json` or `plot_data/*.csv` files (never transcribe numbers by hand).
2. Enforce strict table formatting:
   - Place `\caption{...}` and `\label{...}` **STRICTLY ABOVE** `\begin{tabular}` (booktabs style: `\toprule`, `\midrule`, `\bottomrule`, no vertical rules).
   - **Zero raw code identifiers** in table rows, column headers, or captions (translate e.g. `cheb_l1_robust` -> `Chebyshev $L^1$-Robust`, and never print placeholder tokens like `r=0` or `run_001_exp`).
   - Display uncertainty/seeds, exact denominators for failure rates, and honest negative rows.
3. Build every figure following [figure-studio.md](figure-studio.md) (TikZ teasers + decoupled Matplotlib plots + >= 2 passes of 300 DPI QA via `ar_cli.py fig-render`).

### Unit 3: Main Body — One Section Per Focused Pass
Write and polish **exactly one section per pass** in strict dependency order so earlier verified commitments anchor later framing:

1. **Pass 3.1 — Problem Formulation & Method:**
   - Use only symbols locked in `macros.tex`.
   - Define the exact setting, baselines, and algorithmic/analytical construction unambiguously.
2. **Pass 3.2 — Main Theoretical Results:**
   - Copy theorem/proposition/lemma hypotheses and conclusions **verbatim** from audited Unit 1 proofs.
   - Distinguish proven results from conjectures explicitly in environment names and surrounding prose.
3. **Pass 3.3 — Experiments & Analysis:**
   - Synchronize every quoted number verbatim with sealed Unit 2 tables and figures.
   - Report negative results, non-zero residuals, compute budgets, and failure denominators transparently.
4. **Pass 3.4 — Related Work:**
   - Write 2–3 crisp thematic paragraphs citing **ONLY verified entries in `literature/ledger.jsonl`** (`verified_full_text` required for any theorem-level or quantitative comparison).
   - Contrast closest prior theorems/methods explicitly along exact definitions and assumptions.
5. **Pass 3.5 — Conclusion, Limitations & Open Problems:**
   - Summarize only verified findings; state concrete limitations, boundary regimes where the method fails or degrades, and sharpest open questions.
6. **Pass 3.6 — Introduction:**
   - Motivate the problem cleanly, state exact contributions mapped 1-to-1 to verified claims in Units 3.2–3.3, and link directly to the TikZ teaser figure.
7. **Pass 3.7 — Title & Abstract (Written LAST):**
   - Craft a concise, balanced **2-line title** with zero buzzword inflation.
   - Write a crisp **170–195 word abstract** grounded 100% in verified claims, naming exact regimes, verified bounds/metrics, and key limitation/scope qualifiers.

---

## Tier 2: Whole-Paper Holistic Polish & Micro-Typography (`POLISH_WHOLE`)

Only after all 7 passes of Unit 3 are complete, run a dedicated whole-paper polish pass:

### 1. Micro-Typography & Widow/Orphan Protection
Enable in the preamble of `manuscript/main.tex`:
```latex
\usepackage{microtype}
\clubpenalty=10000
\widowpenalty=10000
\displaywidowpenalty=10000
```
Use inline `\tbinom{n}{k}` instead of `\binom{n}{k}` inside running text to preserve uniform line spacing.

### 2. Dangling Tail-Line Elimination
Inspect every paragraph across main-body pages (using `ar_cli.py paper-audit` + compiled PDF text/PNGs) and eliminate **1–2 word or split-word dangling tail lines** via subtle 1–3 word phrasing tightenings or local `{\looseness=-1 ...}` (never global layout distortions).

### 3. Float & Page-Break Hygiene
Eliminate all of the following structural defects:
- Theorems or proofs split awkwardly across a wide `figure*` float;
- Column-bottom 2-line orphan section starts;
- Tables floating *above* the section heading that introduces them (use `\usepackage[section]{placeins}` or clean float placement);
- Appendix pages left > 50% empty due to unnecessary `\clearpage` calls.

### 4. Exact Venue Page-Budget Compliance (Zero Hacks)
- Fit the main body cleanly onto the exact target page limit (`page_limit` in `research.yaml`) so Impact Statement, AI Disclosure, and References begin cleanly on the following page.
- **FORBIDDEN HACKS:** Never shrink base font size, alter template margins, compress `\baselinestretch`, or inject negative `\vspace{-...}` hacks around headings or floats. Tighten prose instead.

### 5. Deterministic Final Audit & Claim–Evidence Table
1. Compile LaTeX (`pdflatex` / `latexmk`) with zero undefined references (`??`), zero missing citations, and zero overfull `\hbox` > 2 pt.
2. Run:
   ```bash
   python3 <skill_dir>/scripts/ar_cli.py paper-audit --workspace ./research_workspace
   ```
3. Render full manuscript pages at 150–300 DPI (`pdftoppm -png`) and visually inspect every page when `pdftoppm` is installed.
4. Generate and cross-check `manuscript/claim_evidence.md` mapping every theorem, figure, and table back to `claims/ledger.jsonl` and `runs/*/seal_manifest.json`.

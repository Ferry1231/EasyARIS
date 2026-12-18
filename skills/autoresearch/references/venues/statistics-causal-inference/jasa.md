# Venue Style Guide: Journal of the American Statistical Association (Theory & Methods) (`JASA`)

> **Venue ID:** `jasa` | **Domain:** [Statistics & Causal Inference (统计学与因果推断)](../../domains/statistics-causal-inference.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `JASA` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `JASA` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | 30 main-body pages |
| **Review Model** | `double-blind` |
| **Parent Domain** | `statistics-causal-inference` (Statistics & Causal Inference) |
| **Core Editorial Focus** | Methodological and theoretical statistics, causal inference, Bayesian/frequentist methodology, and high-impact real-data applications. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Principled new statistical method combining clean identification/asymptotic theory, thorough Monte Carlo coverage/power validation, and substantive applied insight.
- **Evidence & Verification Emphasis:** Practical finite-sample reliability (95% CI coverage, bias, robustness to misspecification), sensitivity analysis, and clear comparison to standard applied baselines.
- **Artifact & Reproducibility Expectations:** JASA Reproducibility Checklist: deterministic simulation seeds, R/Python code, and data provenance.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** Balanced methodological article: Applied Motivation -> Method & Identification -> Theoretical Properties -> Multi-DGP Simulations -> Empirical Illustration -> Discussion.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Simulations omit coverage/Type-I error calibration or test only favorable DGPs
- **Risk:** Missing sensitivity analysis for key untestable causal assumptions
- **Risk:** Method overly complex compared to standard AIPW/bootstrap baselines

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `statistics-causal-inference` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `JASA`).
- [ ] Evidence balance matches `JASA` standards (Practical finite-sample reliability (95% CI coverage, bias, robustness to misspecification), sensitivity analysis, and clear comparison to standard applied baselines.).
- [ ] Manuscript respects `JASA` length/structure conventions (30 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

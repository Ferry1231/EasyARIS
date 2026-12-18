# Venue Style Guide: SIAM Journal on Financial Mathematics (`SIFIN`)

> **Venue ID:** `siam-jfm` | **Domain:** [Computational Finance (计算金融)](../../domains/computational-finance.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `SIFIN` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `SIFIN` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | Flexible / Archival journal length |
| **Review Model** | `single-blind-refereed` |
| **Parent Domain** | `computational-finance` (Computational Finance) |
| **Core Editorial Focus** | Applied mathematical and computational finance: numerical PDE/Monte Carlo/deep-BSDE pricing, market microstructure, systemic risk, and risk management. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Principled mathematical-computational contribution combining sound theory (convergence/stability/arbitrage-free) with strong high-precision numerical benchmarks.
- **Evidence & Verification Emphasis:** Error/convergence rates for pricing/Greeks/control solvers, variance-reduction factors, and work-precision comparison against standard Monte Carlo/PDE baselines.
- **Artifact & Reproducibility Expectations:** Reproducible float64 scripts + recorded error/runtime tables.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** SIAM applied math structure: Financial Model -> Mathematical Formulation & Method -> Convergence/Error Analysis -> High-Precision Benchmarks.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Deep-learning/numerical solver lacks comparison against standard PDE/QMC/finite-difference baselines
- **Risk:** Missing standard errors or CPU timing parity
- **Risk:** Unchecked arbitrage violations in calibrated surfaces

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `computational-finance` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `SIFIN`).
- [ ] Evidence balance matches `SIFIN` standards (Error/convergence rates for pricing/Greeks/control solvers, variance-reduction factors, and work-precision comparison against standard Monte Carlo/PDE baselines.).
- [ ] Manuscript respects `SIFIN` length/structure conventions (Flexible / Archival journal length) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

# Venue Style Guide: SIAM Journal on Optimization (`SIOPT`)

> **Venue ID:** `siam-jopt` | **Domain:** [Operations Research & Optimization (运筹学与优化)](../../domains/operations-research.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `SIOPT` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `SIOPT` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | Flexible / Archival journal length |
| **Review Model** | `single-blind-refereed` |
| **Parent Domain** | `operations-research` (Operations Research & Optimization) |
| **Core Editorial Focus** | Continuous, variational, nonsmooth, conic, distributed, and stochastic optimization theory and algorithms. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Crisp mathematical analysis (convergence rates, optimality conditions, duality, stability) with transparent assumptions and clean numerical verification.
- **Evidence & Verification Emphasis:** Exact stationarity/subdifferential definitions, explicit Lipschitz/KL/metric-regularity constants, and clean separation of deterministic vs. stochastic rates.
- **Artifact & Reproducibility Expectations:** Reproducible scripts generating recorded convergence curves.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** Concise SIAM style: tight preliminaries, well-modularized lemmas, explicit theorem constants, clean work-precision numerical illustrations.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Implicit regularity assumptions (e.g., uniqueness or bounded level sets) omitted from theorems
- **Risk:** Rates not matched against known lower complexity bounds
- **Risk:** Overly verbose exposition

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `operations-research` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `SIOPT`).
- [ ] Evidence balance matches `SIOPT` standards (Exact stationarity/subdifferential definitions, explicit Lipschitz/KL/metric-regularity constants, and clean separation of deterministic vs. stochastic rates.).
- [ ] Manuscript respects `SIOPT` length/structure conventions (Flexible / Archival journal length) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

# Venue Style Guide: Management Science (`MS`)

> **Venue ID:** `management-science` | **Domain:** [Operations Research & Optimization (运筹学与优化)](../../domains/operations-research.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `MS` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `MS` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | 32 main-body pages |
| **Review Model** | `single-blind-refereed` |
| **Parent Domain** | `operations-research` (Operations Research & Optimization) |
| **Core Editorial Focus** | Quantitative management, data-driven decision making, platforms, pricing, analytics, operations, and stochastic optimization. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** High-impact quantitative insight blending clean theory or econometric/ML methodology with compelling counterfactual/empirical validation and clear practical takeaways.
- **Evidence & Verification Emphasis:** Policy/decision value over pure prediction accuracy, robustness checks across structural assumptions, and transparent counterfactual identification.
- **Artifact & Reproducibility Expectations:** INFORMS reproducibility package with reproducible synthetic/public validation data.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** Accessible opening for broad quantitative readers, clean formal model, explicit structural/managerial propositions, comprehensive robustness appendices.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Incremental optimization tweak lacking broader managerial or methodological insight
- **Risk:** Conflating predictive accuracy with causal decision lift
- **Risk:** Insufficient robustness to model misspecification

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `operations-research` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `MS`).
- [ ] Evidence balance matches `MS` standards (Policy/decision value over pure prediction accuracy, robustness checks across structural assumptions, and transparent counterfactual identification.).
- [ ] Manuscript respects `MS` length/structure conventions (32 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

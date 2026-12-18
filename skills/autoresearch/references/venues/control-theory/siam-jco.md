# Venue Style Guide: SIAM Journal on Control and Optimization (`SICON`)

> **Venue ID:** `siam-jco` | **Domain:** [Control Theory (控制理论)](../../domains/control-theory.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `SICON` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `SICON` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | Flexible / Archival journal length |
| **Review Model** | `single-blind-refereed` |
| **Parent Domain** | `control-theory` (Control Theory) |
| **Core Editorial Focus** | Mathematical control theory, optimal control, Hamilton-Jacobi-Bellman PDEs, mean-field games, stochastic control, and infinite-dimensional systems. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** High-caliber mathematical analysis (viscosity solutions, Pontryagin maximum principle, stochastic/PDE controllability) with complete proofs.
- **Evidence & Verification Emphasis:** Pure-math-grade functional analysis, measurability/existence/uniqueness of optimal controls, and exact boundary/regularity treatment.
- **Artifact & Reproducibility Expectations:** Complete deductive proofs; optional numerical sanity examples.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** SIAM mathematical monograph style; rigorous functional spaces, complete theorem-proof structure, optional concise illustrative examples.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Unproved existence of optimal control or viscosity-solution comparison principle
- **Risk:** Informal stochastic calculus or PDE boundary handling
- **Risk:** Weak novelty relative to standard HJB literature

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `control-theory` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `SICON`).
- [ ] Evidence balance matches `SICON` standards (Pure-math-grade functional analysis, measurability/existence/uniqueness of optimal controls, and exact boundary/regularity treatment.).
- [ ] Manuscript respects `SICON` length/structure conventions (Flexible / Archival journal length) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

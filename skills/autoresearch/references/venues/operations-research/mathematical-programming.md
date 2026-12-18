# Venue Style Guide: Mathematical Programming (`Math. Prog.`)

> **Venue ID:** `mathematical-programming` | **Domain:** [Operations Research & Optimization (运筹学与优化)](../../domains/operations-research.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `Math. Prog.` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `Math. Prog.` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | Flexible / Archival journal length |
| **Review Model** | `single-blind-refereed` |
| **Parent Domain** | `operations-research` (Operations Research & Optimization) |
| **Core Editorial Focus** | Foundational theory and computational algorithms for continuous, discrete, conic, polynomial/SOS, and stochastic optimization. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Deep polyhedral, convex/nonconvex, or complexity/convergence result (Series A/B) with airtight proofs and rigorous computational validation where algorithmic.
- **Evidence & Verification Emphasis:** Tightness of relaxations/extended formulations, exact worst-case iteration complexity, sharpness examples, and reproducible high-precision numerics.
- **Artifact & Reproducibility Expectations:** Deterministic float64 / exact rational verification code and benchmark tables.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** Classic mathematical rigor: crisp notation, complete self-contained proofs, exact tightness examples, and Dolan-More / gap-tolerance benchmark tables.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Convergence proof hides bounded-iterates or error-bound assumptions
- **Risk:** Computational tests omit residuals or use loose stopping criteria
- **Risk:** Incremental step-size tweak without complexity improvement

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `operations-research` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `Math. Prog.`).
- [ ] Evidence balance matches `Math. Prog.` standards (Tightness of relaxations/extended formulations, exact worst-case iteration complexity, sharpness examples, and reproducible high-precision numerics.).
- [ ] Manuscript respects `Math. Prog.` length/structure conventions (Flexible / Archival journal length) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

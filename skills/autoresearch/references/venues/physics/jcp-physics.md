# Venue Style Guide: Journal of Computational Physics (`JCP`)

> **Venue ID:** `jcp-physics` | **Domain:** [Theoretical & Computational Physics (理论与计算物理)](../../domains/physics.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `JCP` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `JCP` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | Flexible / Archival journal length |
| **Review Model** | `single-blind-refereed` |
| **Parent Domain** | `physics` (Theoretical & Computational Physics) |
| **Core Editorial Focus** | Novel numerical methods, structure-preserving discretizations, and high-accuracy solvers for physical PDEs and kinetic/quantum systems. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Provable or empirically verified stability, conservation, and order-of-accuracy convergence outperforming strong numerical baselines in accuracy-vs-cost.
- **Evidence & Verification Emphasis:** Order-of-accuracy refinement tables, conservation drift (energy/mass/momentum/div-free), CFL/stability bounds, and fair single-threaded/fixed-accuracy CPU timing.
- **Artifact & Reproducibility Expectations:** Deterministic float64 solver scripts with recorded benchmark plot_data and exact grid parameters.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** Mathematical discretization -> stability/conservation analysis -> canonical benchmark suite (1D/2D/3D) with log-log convergence slopes and work-precision plots.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Only qualitative plots without quantitative convergence-order tables
- **Risk:** Unfair timing comparison without matched accuracy or thread count
- **Risk:** Scheme violates conservation or exhibits undocumented instabilities

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `physics` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `JCP`).
- [ ] Evidence balance matches `JCP` standards (Order-of-accuracy refinement tables, conservation drift (energy/mass/momentum/div-free), CFL/stability bounds, and fair single-threaded/fixed-accuracy CPU timing.).
- [ ] Manuscript respects `JCP` length/structure conventions (Flexible / Archival journal length) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

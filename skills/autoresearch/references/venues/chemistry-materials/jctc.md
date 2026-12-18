# Venue Style Guide: Journal of Chemical Theory and Computation (`JCTC`)

> **Venue ID:** `jctc` | **Domain:** [Computational Chemistry & Materials Science (计算化学与材料科学)](../../domains/chemistry-materials.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `JCTC` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `JCTC` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | 15 main-body pages |
| **Review Model** | `single-blind-refereed` |
| **Parent Domain** | `chemistry-materials` (Computational Chemistry & Materials Science) |
| **Core Editorial Focus** | Quantum chemistry methods, DFT/wavefunction theory, molecular dynamics, enhanced sampling, and physically rigorous ML force fields. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Rigorous theoretical/algorithmic advance validated on standard chemical benchmarks with strict basis-set/grid/sampling convergence and clear accuracy-vs-cost advantage.
- **Evidence & Verification Emphasis:** Exact unit rigor (kcal/mol, meV/atom), energy conservation in MD, size-extensivity, and thorough comparison against gold-standard reference theory (CCSD(T)/DFT).
- **Artifact & Reproducibility Expectations:** Exact geometry/force-field parameter files, split indices, and reproducible evaluation scripts.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** ACS technical structure: Theory & Method -> Computational Details -> Benchmark Results & Error Distribution -> Timing/Scaling -> Conclusions.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Testing MLIP only on static force MAE without MD trajectory stability
- **Risk:** Random split leakage across temporally correlated MD frames
- **Risk:** Missing computational cost scaling vs. system size

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `chemistry-materials` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `JCTC`).
- [ ] Evidence balance matches `JCTC` standards (Exact unit rigor (kcal/mol, meV/atom), energy conservation in MD, size-extensivity, and thorough comparison against gold-standard reference theory (CCSD(T)/DFT).).
- [ ] Manuscript respects `JCTC` length/structure conventions (15 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

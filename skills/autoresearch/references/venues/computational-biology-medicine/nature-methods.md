# Venue Style Guide: Nature Methods (`Nat. Methods`)

> **Venue ID:** `nature-methods` | **Domain:** [Computational Biology & Medicine (计算生物学与医学)](../../domains/computational-biology-medicine.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `Nat. Methods` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `Nat. Methods` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | 10 main-body pages |
| **Review Model** | `single-blind-refereed` |
| **Parent Domain** | `computational-biology-medicine` (Computational Biology & Medicine) |
| **Core Editorial Focus** | Transformative computational and analytical methods for genomics, single-cell, structural biology, bioimaging, and quantitative biology. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Step-change methodological capability demonstrated across diverse realistic benchmarks, negative controls, scalability tests, and clean biological discoveries.
- **Evidence & Verification Emphasis:** Comprehensive multi-axis benchmarking against SOTA tools, strict homology/donor splits, runtime/memory scalability on large omics datasets, and usability.
- **Artifact & Reproducibility Expectations:** Nature Methods Reporting Summary + clean open-source package & reproducible notebooks.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** Nature-portfolio format: concise Abstract -> Introduction -> Results (multi-panel benchmark + biological validation) -> Discussion -> Online Methods.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Benchmarking only on small simulated data without real-world noise/batch effects
- **Risk:** Missing comparison against current leading domain tools
- **Risk:** Uncontrolled false discovery rate (FDR) or label leakage

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `computational-biology-medicine` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `Nat. Methods`).
- [ ] Evidence balance matches `Nat. Methods` standards (Comprehensive multi-axis benchmarking against SOTA tools, strict homology/donor splits, runtime/memory scalability on large omics datasets, and usability.).
- [ ] Manuscript respects `Nat. Methods` length/structure conventions (10 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

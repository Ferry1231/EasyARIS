# Venue Style Guide: ISMB / Bioinformatics (`ISMB`)

> **Venue ID:** `ismb-bioinformatics` | **Domain:** [Computational Biology & Medicine (计算生物学与医学)](../../domains/computational-biology-medicine.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `ISMB` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `ISMB` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 9 main-body pages |
| **Review Model** | `double-blind` |
| **Parent Domain** | `computational-biology-medicine` (Computational Biology & Medicine) |
| **Core Editorial Focus** | Flagship computational biology conference/journal: sequence analysis, structural biology, systems biology, phylogenetics, single-cell, and regulatory genomics. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Principled algorithmic/statistical bioinformatics method with clear mathematical formulation, fair homology/donor-isolated benchmarking, and fast scalable implementation.
- **Evidence & Verification Emphasis:** Exact algorithmic complexity, memory/runtime scalability, FDR/statistical rigor, and honest ablation against classic bioinformatics baselines.
- **Artifact & Reproducibility Expectations:** Mandatory reproducible software/script availability statement.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** Oxford Bioinformatics two-column format (~7–9 pages): Introduction -> Materials & Methods -> Results -> Discussion -> Availability.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Homology or duplicate-sequence leakage between train and test
- **Risk:** O(n^2) method fails to scale to realistic genome/cell counts
- **Risk:** Missing Availability/reproducibility artifacts

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `computational-biology-medicine` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `ISMB`).
- [ ] Evidence balance matches `ISMB` standards (Exact algorithmic complexity, memory/runtime scalability, FDR/statistical rigor, and honest ablation against classic bioinformatics baselines.).
- [ ] Manuscript respects `ISMB` length/structure conventions (9 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

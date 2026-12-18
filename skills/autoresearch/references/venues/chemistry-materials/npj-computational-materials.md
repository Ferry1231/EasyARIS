# Venue Style Guide: npj Computational Materials (`npj Comput. Mater.`)

> **Venue ID:** `npj-computational-materials` | **Domain:** [Computational Chemistry & Materials Science (计算化学与材料科学)](../../domains/chemistry-materials.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `npj Comput. Mater.` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `npj Comput. Mater.` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | 12 main-body pages |
| **Review Model** | `single-blind-refereed` |
| **Parent Domain** | `chemistry-materials` (Computational Chemistry & Materials Science) |
| **Core Editorial Focus** | Computational materials design, crystal/alloy modeling, ML interatomic potentials, phase stability, and high-throughput materials discovery. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** High-impact computational materials methodology or discovery backed by thermodynamic stability checks (energy above convex hull), OOD generalization, and open data/code.
- **Evidence & Verification Emphasis:** Convex-hull thermodynamic stability, phonon/dynamical stability where claimed, composition/polymorph OOD splits, and open FAIR data compliance.
- **Artifact & Reproducibility Expectations:** Mandatory Data Availability & Code Availability statements with reproducible scripts.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** Nature-portfolio structure: Abstract -> Introduction -> Results -> Discussion -> Methods (detailed computational protocols).
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Evaluates only in-distribution random splits on Materials Project
- **Risk:** Claims novel stable materials without convex-hull or dynamical-stability verification
- **Risk:** Missing Methods reproducibility details

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `chemistry-materials` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `npj Comput. Mater.`).
- [ ] Evidence balance matches `npj Comput. Mater.` standards (Convex-hull thermodynamic stability, phonon/dynamical stability where claimed, composition/polymorph OOD splits, and open FAIR data compliance.).
- [ ] Manuscript respects `npj Comput. Mater.` length/structure conventions (12 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

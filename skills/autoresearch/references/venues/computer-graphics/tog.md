# Venue Style Guide: ACM Transactions on Graphics (`ACM TOG`)

> **Venue ID:** `tog` | **Domain:** [Computer Graphics (计算机图形学)](../../domains/computer-graphics.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `ACM TOG` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `ACM TOG` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | 16 main-body pages |
| **Review Model** | `double-blind` |
| **Parent Domain** | `computer-graphics` (Computer Graphics) |
| **Core Editorial Focus** | Archival flagship graphics journal publishing thorough, enduring mathematical, algorithmic, and systems advances in computer graphics. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Deep, self-contained technical contribution with comprehensive mathematical analysis, stress tests across broad scene/mesh categories, and enduring archival rigor.
- **Evidence & Verification Emphasis:** Thoroughness of mathematical proofs/stability checks, broad multi-scene generality, and detailed ablation/sensitivity analysis.
- **Artifact & Reproducibility Expectations:** Graphics Replicability Stamp ready.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** Archival two-column TOG format (~12–16 pages) with complete derivations, algorithmic pseudocode, and exhaustive error/timing tables.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Overly fragile parameter tuning across scenes
- **Risk:** Missing convergence/stability proof or comparison to classic methods
- **Risk:** Incomplete reproducibility details

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `computer-graphics` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `ACM TOG`).
- [ ] Evidence balance matches `ACM TOG` standards (Thoroughness of mathematical proofs/stability checks, broad multi-scene generality, and detailed ablation/sensitivity analysis.).
- [ ] Manuscript respects `ACM TOG` length/structure conventions (16 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

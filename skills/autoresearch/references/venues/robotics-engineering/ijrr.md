# Venue Style Guide: The International Journal of Robotics Research (`IJRR`)

> **Venue ID:** `ijrr` | **Domain:** [Robotics & Engineering Simulation (机器人与工程仿真)](../../domains/robotics-engineering.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `IJRR` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `IJRR` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | 25 main-body pages |
| **Review Model** | `single-blind-refereed` |
| **Parent Domain** | `robotics-engineering` (Robotics & Engineering Simulation) |
| **Core Editorial Focus** | Premier archival robotics journal publishing deep, comprehensive theoretical and experimental robotics research. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Complete, enduring theoretical-algorithmic foundation (proofs of completeness/optimality/stability) paired with exhaustive multi-regime validation.
- **Evidence & Verification Emphasis:** Full mathematical proofs, thorough sensitivity/robustness sweeps, detailed failure analysis, and complete reproducibility documentation.
- **Artifact & Reproducibility Expectations:** Complete open-source benchmark suite & recorded experiment logs.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** Archival journal format (~18–25 pages): deep background, full derivations/proofs, comprehensive benchmark suite, thorough limitations.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Incremental conference paper without deeper theoretical or experimental substance
- **Risk:** Incomplete stability/completeness proofs
- **Risk:** Narrow stress-testing

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `robotics-engineering` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `IJRR`).
- [ ] Evidence balance matches `IJRR` standards (Full mathematical proofs, thorough sensitivity/robustness sweeps, detailed failure analysis, and complete reproducibility documentation.).
- [ ] Manuscript respects `IJRR` length/structure conventions (25 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

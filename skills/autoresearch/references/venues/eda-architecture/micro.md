# Venue Style Guide: IEEE/ACM MICRO (International Symposium on Microarchitecture) (`MICRO`)

> **Venue ID:** `micro` | **Domain:** [EDA & Computer Architecture (芯片设计与计算机体系结构)](../../domains/eda-architecture.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `MICRO` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `MICRO` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 12 main-body pages |
| **Review Model** | `double-blind` |
| **Parent Domain** | `eda-architecture` (EDA & Computer Architecture) |
| **Core Editorial Focus** | Microarchitecture, compiler-architecture co-design, caches/branch prediction, specialized accelerators, and hardware-level optimization. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Deep microarchitectural innovation with concrete hardware-cost accounting (storage bits, critical-path timing, power) and thorough cycle-level evaluation.
- **Evidence & Verification Emphasis:** Exact hardware overhead accounting (KB of metadata, logic complexity, pipeline impact), geomean speedups across standard benchmark suites, and detailed micro-event breakdown.
- **Artifact & Reproducibility Expectations:** MICRO Artifact Evaluation ready with exact simulator configs & traces.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** 12-page two-column IEEE/ACM format with crisp microarchitectural block diagrams and stacked cycle-breakdown figures.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Unaccounted metadata storage or critical-path cycle overhead
- **Risk:** Missing cycle-level bottleneck attribution
- **Risk:** Evaluating only arithmetic mean instead of geometric mean for normalized speedups

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `eda-architecture` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `MICRO`).
- [ ] Evidence balance matches `MICRO` standards (Exact hardware overhead accounting (KB of metadata, logic complexity, pipeline impact), geomean speedups across standard benchmark suites, and detailed micro-event breakdown.).
- [ ] Manuscript respects `MICRO` length/structure conventions (12 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

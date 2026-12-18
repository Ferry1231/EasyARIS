# Venue Style Guide: PVLDB / VLDB (`VLDB`)

> **Venue ID:** `vldb` | **Domain:** [Data Mining & Databases (数据挖掘与数据库)](../../domains/data-mining-databases.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `VLDB` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `VLDB` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 12 main-body pages |
| **Review Model** | `double-blind` |
| **Parent Domain** | `data-mining-databases` (Data Mining & Databases) |
| **Core Editorial Focus** | Scalable data management, analytical/vector/graph databases, streaming, data integration, and data-centric ML systems. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** High technical depth with strong scalability experiments, clear theoretical or cost-model grounding, and practical engineering viability.
- **Evidence & Verification Emphasis:** Memory-latency-accuracy Pareto frontiers, end-to-end integration into realistic query pipelines, and ablation of every optimization pass.
- **Artifact & Reproducibility Expectations:** PVLDB Reproducibility standards with deterministic workload scripts.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** 12-page two-column PVLDB format; clear running example early, formal definitions, structured evaluation answering explicit performance hypotheses.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Overly narrow heuristic without general cost-model justification
- **Risk:** Unfair comparison against unindexed or improperly configured baselines
- **Risk:** Insufficient scaling range to validate asymptotic claims

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `data-mining-databases` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `VLDB`).
- [ ] Evidence balance matches `VLDB` standards (Memory-latency-accuracy Pareto frontiers, end-to-end integration into realistic query pipelines, and ablation of every optimization pass.).
- [ ] Manuscript respects `VLDB` length/structure conventions (12 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

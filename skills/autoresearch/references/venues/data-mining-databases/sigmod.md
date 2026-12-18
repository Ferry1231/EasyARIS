# Venue Style Guide: ACM SIGMOD (`SIGMOD`)

> **Venue ID:** `sigmod` | **Domain:** [Data Mining & Databases (数据挖掘与数据库)](../../domains/data-mining-databases.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `SIGMOD` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `SIGMOD` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 12 main-body pages |
| **Review Model** | `double-blind` |
| **Parent Domain** | `data-mining-databases` (Data Mining & Databases) |
| **Core Editorial Focus** | Database systems, query processing, storage engines, indexing, transactions, learned databases, and data management theory. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Clean data-management abstraction or engine innovation with solid correctness guarantees and thorough multi-workload scalability evaluation.
- **Evidence & Verification Emphasis:** End-to-end query latency, index build/memory/update trade-offs, workload skew robustness, and crisp algorithmic complexity analysis.
- **Artifact & Reproducibility Expectations:** SIGMOD Availability & Reproducibility ready (exact data generators, seeds, and scripts).

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** 12-page two-column format: Motivation -> Problem & Cost Model -> Algorithms & Correctness -> System Evaluation across standard benchmarks (TPC-H/YCSB/real datasets).
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Ignores update/maintenance overhead or index build time
- **Risk:** Evaluates only on uniform synthetic data without skew
- **Risk:** Missing cache-state or thread-count disclosure

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `data-mining-databases` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `SIGMOD`).
- [ ] Evidence balance matches `SIGMOD` standards (End-to-end query latency, index build/memory/update trade-offs, workload skew robustness, and crisp algorithmic complexity analysis.).
- [ ] Manuscript respects `SIGMOD` length/structure conventions (12 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

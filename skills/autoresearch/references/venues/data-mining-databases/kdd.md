# Venue Style Guide: ACM SIGKDD (`KDD`)

> **Venue ID:** `kdd` | **Domain:** [Data Mining & Databases (数据挖掘与数据库)](../../domains/data-mining-databases.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `KDD` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `KDD` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 9 main-body pages |
| **Review Model** | `double-blind` |
| **Parent Domain** | `data-mining-databases` (Data Mining & Databases) |
| **Core Editorial Focus** | Data mining, knowledge discovery, graph/time-series/tabular modeling, recommender systems, anomaly detection, and scalable applied ML. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Novel, scalable mining algorithm backed by theoretical complexity/convergence analysis and thorough multi-dataset empirical validation + ablations.
- **Evidence & Verification Emphasis:** Leak-free temporal/user splits (critical for recommenders/time-series!), strong classic baselines (GBDT/LightGBM/BPR/matrix factorization), and runtime scalability.
- **Artifact & Reproducibility Expectations:** Complete split-generation code, seeds, and reproducible evaluation harness.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** 9-page two-column ACM format; problem formalization, complexity table, multi-dataset benchmark + hyperparameter sensitivity + case study.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Temporal or user-item data leakage in evaluation splits
- **Risk:** Failing to compare against strong GBDT/simple baselines
- **Risk:** No scalability or wall-clock runtime analysis

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `data-mining-databases` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `KDD`).
- [ ] Evidence balance matches `KDD` standards (Leak-free temporal/user splits (critical for recommenders/time-series!), strong classic baselines (GBDT/LightGBM/BPR/matrix factorization), and runtime scalability.).
- [ ] Manuscript respects `KDD` length/structure conventions (9 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

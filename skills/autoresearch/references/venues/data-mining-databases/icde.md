# Venue Style Guide: IEEE ICDE (International Conference on Data Engineering) (`ICDE`)

> **Venue ID:** `icde` | **Domain:** [Data Mining & Databases (数据挖掘与数据库)](../../domains/data-mining-databases.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `ICDE` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `ICDE` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 12 main-body pages |
| **Review Model** | `double-blind` |
| **Parent Domain** | `data-mining-databases` (Data Mining & Databases) |
| **Core Editorial Focus** | Data engineering, spatial/temporal/graph/vector query processing, streaming systems, and data quality. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Well-engineered algorithmic or system solution with proven complexity/correctness and comprehensive sensitivity analysis across query parameters.
- **Evidence & Verification Emphasis:** Parameter sensitivity sweeps (k, radius, selectivity, dimensionality, update rate), pruning effectiveness, and memory efficiency.
- **Artifact & Reproducibility Expectations:** Clean prototype code and synthetic/public dataset scripts.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** 12-page IEEE two-column format; formal query definition, exact algorithm pseudocode, pruning lemmas, and systematic sensitivity plots.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Algorithm pseudocode lacks complexity or termination proof
- **Risk:** Narrow experimental parameter sweeps
- **Risk:** Missing memory consumption comparison

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `data-mining-databases` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `ICDE`).
- [ ] Evidence balance matches `ICDE` standards (Parameter sensitivity sweeps (k, radius, selectivity, dimensionality, update rate), pruning effectiveness, and memory efficiency.).
- [ ] Manuscript respects `ICDE` length/structure conventions (12 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

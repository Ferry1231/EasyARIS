# Venue Style Guide: Operations Research (INFORMS) (`OR`)

> **Venue ID:** `operations-research` | **Domain:** [Operations Research & Optimization (运筹学与优化)](../../domains/operations-research.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `OR` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `OR` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | 32 main-body pages |
| **Review Model** | `single-blind-refereed` |
| **Parent Domain** | `operations-research` (Operations Research & Optimization) |
| **Core Editorial Focus** | Flagship INFORMS journal spanning optimization, stochastic models, revenue management, market design, supply chains, and decision analytics. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Rigorous mathematical modeling + sharp theoretical performance guarantees (e.g., fluid/regret/competitive bounds) + meaningful managerial/operational insights validated numerically.
- **Evidence & Verification Emphasis:** Clear operational motivation, exact model transparency, strong analytical benchmarks (fluid/prophet/certainty-equivalent), and practical policy interpretability.
- **Artifact & Reproducibility Expectations:** INFORMS Data & Code Disclosure ready: deterministic scripts and reproducible instance generators.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** Journal monograph structure (<= 32 pages standard); executive managerial insights in Intro, rigorous theorems in body, detailed proofs & extra numerics in e-companion.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Model disconnected from operational reality or trivialized by static fluid policy
- **Risk:** Weak numerical calibration lacking sensitivity across demand/cost regimes
- **Risk:** Unproved regularity assumptions in dynamic programming / Bellman equations

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `operations-research` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `OR`).
- [ ] Evidence balance matches `OR` standards (Clear operational motivation, exact model transparency, strong analytical benchmarks (fluid/prophet/certainty-equivalent), and practical policy interpretability.).
- [ ] Manuscript respects `OR` length/structure conventions (32 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

# Venue Style Guide: ICML (International Conference on Machine Learning) (`ICML`)

> **Venue ID:** `icml` | **Domain:** [Artificial Intelligence (人工智能)](../../domains/artificial-intelligence.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `ICML` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `ICML` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 8 main-body pages |
| **Review Model** | `double-blind` |
| **Parent Domain** | `artificial-intelligence` (Artificial Intelligence) |
| **Core Editorial Focus** | Principled machine learning algorithms, statistical/optimization theory, scalable training/inference, and rigorous empirical studies. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Mathematically grounded algorithm or sharp empirical discovery with clean theoretical assumptions, tight bounds or principled ablations, and Impact Statement.
- **Evidence & Verification Emphasis:** High rigor in theorem-proof synchronization, exact same-class comparisons, and clean empirical validation of theoretical predictions.
- **Artifact & Reproducibility Expectations:** Deterministic scripts, exact float64/seed logs, and clean Impact Statement on page 9.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** 8-page two-column main body + Impact Statement + References + Appendix; formal problem setup early, crisp theorem statements linked to complete appendix proofs.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Disconnect between theoretical assumptions and empirical implementation
- **Risk:** Unfair hyperparameter tuning budget favoring proposed method
- **Risk:** Cluttered two-column figures with illegible sub-7pt labels

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `artificial-intelligence` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `ICML`).
- [ ] Evidence balance matches `ICML` standards (High rigor in theorem-proof synchronization, exact same-class comparisons, and clean empirical validation of theoretical predictions.).
- [ ] Manuscript respects `ICML` length/structure conventions (8 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

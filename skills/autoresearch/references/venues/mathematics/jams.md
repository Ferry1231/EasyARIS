# Venue Style Guide: Journal of the American Mathematical Society (`JAMS`)

> **Venue ID:** `jams` | **Domain:** [Mathematics (数学)](../../domains/mathematics.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `JAMS` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `JAMS` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | Flexible / Archival journal length |
| **Review Model** | `single-blind-refereed` |
| **Parent Domain** | `mathematics` (Mathematics) |
| **Core Editorial Focus** | Top-tier breakthroughs across pure and applied mathematics demonstrating conceptual originality and lasting technical impact. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** High-impact original theorem with transparent proof architecture and verified novelty against all adjacent literature.
- **Evidence & Verification Emphasis:** Sharp, clean theorem statements, explicit necessity/sufficiency conditions, and illuminating examples showing sharpness of hypotheses.
- **Artifact & Reproducibility Expectations:** Exact symbolic/rational replay scripts when computational lemmas are invoked.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** Crisp overview of proof strategy in the introduction, clean modular decomposition into reusable propositions, explicit sharpness counterexamples.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Unmotivated technicality obscuring the main mechanism
- **Risk:** Missing sharpness examples showing why hypotheses are needed
- **Risk:** Unverified citations to subtle auxiliary results

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `mathematics` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `JAMS`).
- [ ] Evidence balance matches `JAMS` standards (Sharp, clean theorem statements, explicit necessity/sufficiency conditions, and illuminating examples showing sharpness of hypotheses.).
- [ ] Manuscript respects `JAMS` length/structure conventions (Flexible / Archival journal length) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

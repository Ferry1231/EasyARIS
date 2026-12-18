# Venue Style Guide: ACM SIGGRAPH (`SIGGRAPH`)

> **Venue ID:** `siggraph` | **Domain:** [Computer Graphics (计算机图形学)](../../domains/computer-graphics.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `SIGGRAPH` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `SIGGRAPH` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 12 main-body pages |
| **Review Model** | `double-blind` |
| **Parent Domain** | `computer-graphics` (Computer Graphics) |
| **Core Editorial Focus** | Premier computer graphics venue: rendering, geometry processing, physically based animation, neural 3D/4D, fabrication, and computational imaging. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Breakthrough visual/physical/geometric algorithm demonstrating unmistakable visual and quantitative superiority on diverse complex scenes with clean mathematical foundation.
- **Evidence & Verification Emphasis:** Equal-time/equal-sample fairness, physical plausibility/stability, zoom-in artifact inspection, ablation of every mathematical term, and honest Limitations.
- **Artifact & Reproducibility Expectations:** Replicability Stamp encouraged: deterministic scene scripts, seeds, and metric evaluators.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** ACM TOG/SIGGRAPH two-column (~10–12 pages): stunning Page-1 visual teaser, crystal-clear math derivation, rich visual + quantitative comparison gallery, explicit Limitations.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Unequal time/sample comparison favoring proposed method
- **Risk:** Only toy primitive scenes without stress-testing thin/complex geometry
- **Risk:** Missing stability or failure-case disclosure

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `computer-graphics` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `SIGGRAPH`).
- [ ] Evidence balance matches `SIGGRAPH` standards (Equal-time/equal-sample fairness, physical plausibility/stability, zoom-in artifact inspection, ablation of every mathematical term, and honest Limitations.).
- [ ] Manuscript respects `SIGGRAPH` length/structure conventions (12 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

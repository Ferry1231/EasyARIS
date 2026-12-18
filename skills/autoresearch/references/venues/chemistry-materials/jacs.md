# Venue Style Guide: Journal of the American Chemical Society (`JACS`)

> **Venue ID:** `jacs` | **Domain:** [Computational Chemistry & Materials Science (计算化学与材料科学)](../../domains/chemistry-materials.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `JACS` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `JACS` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | 12 main-body pages |
| **Review Model** | `single-blind-refereed` |
| **Parent Domain** | `chemistry-materials` (Computational Chemistry & Materials Science) |
| **Core Editorial Focus** | High-significance chemical principles, mechanistic theory, catalysis/reactivity modeling, and broadly impactful computational-chemical insights. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Broadly consequential chemical principle or mechanistic insight backed by bulletproof computational/theoretical rigor and clear falsifiable chemical predictions.
- **Evidence & Verification Emphasis:** Mechanistic clarity (transition states, reaction barriers, selectivity drivers), functional/basis sensitivity checks, and honest scope boundaries when purely computational.
- **Artifact & Reproducibility Expectations:** Complete Supporting Information with verified numerical tables and scripts.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** ACS flagship article: compelling chemical significance upfront, crisp mechanistic energy profiles, thorough Supporting Information with full coordinates & sensitivity checks.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Purely methodological benchmark lacking broad chemical insight
- **Risk:** Single DFT functional tested without sensitivity check on barrier heights
- **Risk:** Overclaiming experimental synthesis without empirical validation

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `chemistry-materials` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `JACS`).
- [ ] Evidence balance matches `JACS` standards (Mechanistic clarity (transition states, reaction barriers, selectivity drivers), functional/basis sensitivity checks, and honest scope boundaries when purely computational.).
- [ ] Manuscript respects `JACS` length/structure conventions (12 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

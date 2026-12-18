# Venue Style Guide: Inventiones Mathematicae (`Inventiones`)

> **Venue ID:** `inventiones` | **Domain:** [Mathematics (数学)](../../domains/mathematics.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `Inventiones` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `Inventiones` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | Flexible / Archival journal length |
| **Review Model** | `single-blind-refereed` |
| **Parent Domain** | `mathematics` (Mathematics) |
| **Core Editorial Focus** | Deep, inventive contributions bridging geometry, algebra, number theory, analysis, dynamics, and combinatorics. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Genuine conceptual invention introducing new invariants, dualities, or cross-area bridges with rigorous complete proofs.
- **Evidence & Verification Emphasis:** Highlighting new objects/invariants and verifying compatibility with classical special cases and boundary regimes.
- **Artifact & Reproducibility Expectations:** Optional exact verification code; must be cleanly separated from main deductive chain.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** Conceptual narrative linking the main theorem to classical precedents, explicit worked low-dimensional examples, self-contained appendices for auxiliary bounds.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Proof relies on unchecked limiting/regularity assumptions
- **Risk:** Insufficient contrast with closest prior theorems
- **Risk:** Notation overload across multi-stage constructions

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `mathematics` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `Inventiones`).
- [ ] Evidence balance matches `Inventiones` standards (Highlighting new objects/invariants and verifying compatibility with classical special cases and boundary regimes.).
- [ ] Manuscript respects `Inventiones` length/structure conventions (Flexible / Archival journal length) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

# Venue Style Guide: Advances in Mathematics (`Adv. Math.`)

> **Venue ID:** `advances-in-mathematics` | **Domain:** [Mathematics (数学)](../../domains/mathematics.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `Adv. Math.` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `Adv. Math.` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | Flexible / Archival journal length |
| **Review Model** | `single-blind-refereed` |
| **Parent Domain** | `mathematics` (Mathematics) |
| **Core Editorial Focus** | Substantial, self-contained theoretical advances across pure mathematics, combinatorics, algebraic structures, and mathematical physics. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Solid, non-trivial theoretical advance with complete proofs, sharp bounds or structural classifications, and thorough literature grounding.
- **Evidence & Verification Emphasis:** Clean, reproducible deductive exposition, explicit finite/small-case checks, and clear separation of proved theorems vs. open conjectures.
- **Artifact & Reproducibility Expectations:** Exact rational/symbolic verification scripts encouraged for combinatorial/extremal certificates.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** Direct technical introduction, well-organized preliminaries locking all macros and conventions, full proof details with zero skipped routine steps.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Routine generalization of known theorem without new obstructions overcome
- **Risk:** Mismatched definitions when citing prior bounds
- **Risk:** Incomplete proof of boundary cases

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `mathematics` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `Adv. Math.`).
- [ ] Evidence balance matches `Adv. Math.` standards (Clean, reproducible deductive exposition, explicit finite/small-case checks, and clear separation of proved theorems vs. open conjectures.).
- [ ] Manuscript respects `Adv. Math.` length/structure conventions (Flexible / Archival journal length) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

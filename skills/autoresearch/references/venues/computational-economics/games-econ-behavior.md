# Venue Style Guide: Games and Economic Behavior (`GEB`)

> **Venue ID:** `games-econ-behavior` | **Domain:** [Computational Economics & Game Theory (计算经济学与博弈论)](../../domains/computational-economics.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `GEB` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `GEB` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | Flexible / Archival journal length |
| **Review Model** | `single-blind-refereed` |
| **Parent Domain** | `computational-economics` (Computational Economics & Game Theory) |
| **Core Editorial Focus** | Game theory, strategic learning, evolutionary/repeated games, bargaining, matching, and algorithmic game theory. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Solid, original game-theoretic analysis with airtight equilibrium proofs, clean examples, and clear placement in game-theory literature.
- **Evidence & Verification Emphasis:** Exact equilibrium refinements, existence/uniqueness/convergence proofs, and counterexamples clarifying boundary conditions.
- **Artifact & Reproducibility Expectations:** Deductive proofs primary; optional numerical dynamics scripts.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** Clear formal game-theoretic exposition with worked payoff matrices and complete self-contained proofs.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Conflating distinct equilibrium notions
- **Risk:** Unchecked off-path belief consistency in extensive-form games
- **Risk:** Marginal variation on well-known folk theorem

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `computational-economics` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `GEB`).
- [ ] Evidence balance matches `GEB` standards (Exact equilibrium refinements, existence/uniqueness/convergence proofs, and counterexamples clarifying boundary conditions.).
- [ ] Manuscript respects `GEB` length/structure conventions (Flexible / Archival journal length) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

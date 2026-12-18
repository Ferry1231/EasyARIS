# Venue Style Guide: ACM STOC (Symposium on Theory of Computing) (`STOC`)

> **Venue ID:** `stoc` | **Domain:** [Algorithms & Learning Theory (算法与学习理论)](../../domains/algorithms-learning-theory.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `STOC` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `STOC` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 10 main-body pages |
| **Review Model** | `double-blind` |
| **Parent Domain** | `algorithms-learning-theory` (Algorithms & Learning Theory) |
| **Core Editorial Focus** | Foundational theoretical computer science: algorithms, complexity theory, approximation, streaming, sublinear, randomness, and fine-grained/SOS complexity. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Major conceptual breakthrough or sharp resolution of a fundamental complexity/algorithmic barrier with complete, airtight proofs.
- **Evidence & Verification Emphasis:** Novel algorithmic or lower-bound techniques (new reductions, rounding schemes, potentials, or SOS barriers) overcoming a clear technical obstacle.
- **Artifact & Reproducibility Expectations:** Purely deductive; optional exact rational scripts if verifying small-case gadgets.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** 10-page extended abstract + full proof appendix: crystal-clear Technical Overview explaining exact barrier & new ideas before formal proofs.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Routine adaptation of existing proof template without overcoming a genuine barrier
- **Risk:** Unclear Technical Overview failing to communicate the proof idea in first 10 pages
- **Risk:** Hidden assumption mismatch in reduction or rounding

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `algorithms-learning-theory` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `STOC`).
- [ ] Evidence balance matches `STOC` standards (Novel algorithmic or lower-bound techniques (new reductions, rounding schemes, potentials, or SOS barriers) overcoming a clear technical obstacle.).
- [ ] Manuscript respects `STOC` length/structure conventions (10 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

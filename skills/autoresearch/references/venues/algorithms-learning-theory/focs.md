# Venue Style Guide: IEEE FOCS (Symposium on Foundations of Computer Science) (`FOCS`)

> **Venue ID:** `focs` | **Domain:** [Algorithms & Learning Theory (算法与学习理论)](../../domains/algorithms-learning-theory.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `FOCS` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `FOCS` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 10 main-body pages |
| **Review Model** | `double-blind` |
| **Parent Domain** | `algorithms-learning-theory` (Algorithms & Learning Theory) |
| **Core Editorial Focus** | Foundational breakthroughs in algorithms, computational complexity, high-dimensional statistics/SOS, quantum computing, and discrete optimization. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Deep theoretical advance breaking a longstanding algorithmic or hardness barrier with rigorous complete proofs.
- **Evidence & Verification Emphasis:** Tightness of bounds, clear separation between computational vs. information-theoretic limits, and complete self-contained proof appendix.
- **Artifact & Reproducibility Expectations:** Complete deductive proofs; optional symbolic check scripts for gadget identities.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** 10-page front body (Intro + Main Results + Technical Overview) + complete rigorous appendix proofs.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Gaps in concentration/decoupling steps left as 'standard'
- **Risk:** Loose comparison against existing bounds with different parameter regimes
- **Risk:** Incremental log-factor shaving without new technique

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `algorithms-learning-theory` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `FOCS`).
- [ ] Evidence balance matches `FOCS` standards (Tightness of bounds, clear separation between computational vs. information-theoretic limits, and complete self-contained proof appendix.).
- [ ] Manuscript respects `FOCS` length/structure conventions (10 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

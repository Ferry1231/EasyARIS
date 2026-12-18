# Venue Style Guide: ACM-SIAM SODA (Symposium on Discrete Algorithms) (`SODA`)

> **Venue ID:** `soda` | **Domain:** [Algorithms & Learning Theory (算法与学习理论)](../../domains/algorithms-learning-theory.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `SODA` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `SODA` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 10 main-body pages |
| **Review Model** | `double-blind` |
| **Parent Domain** | `algorithms-learning-theory` (Algorithms & Learning Theory) |
| **Core Editorial Focus** | Discrete algorithms, data structures, graph/combinatorial optimization, online/streaming/dynamic algorithms, and fine-grained complexity. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Clean, clever, technically solid algorithm or data structure improving runtime, space, or competitive/approximation ratio with rigorous analysis.
- **Evidence & Verification Emphasis:** Exact runtime/space complexity, amortized/worst-case guarantees, clean pseudocode, and explicit matching or near-matching lower bounds.
- **Artifact & Reproducibility Expectations:** Proof-first; optional small-instance sanity scripts.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** 10-page extended abstract + full proofs; crisp problem definition, comparison table of known bounds, transparent proof of invariants.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Complex algorithm with fragile case analysis and unverified edge cases
- **Risk:** Marginal improvement under overly restrictive input assumptions
- **Risk:** Unclear data-structure invariant maintenance

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `algorithms-learning-theory` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `SODA`).
- [ ] Evidence balance matches `SODA` standards (Exact runtime/space complexity, amortized/worst-case guarantees, clean pseudocode, and explicit matching or near-matching lower bounds.).
- [ ] Manuscript respects `SODA` length/structure conventions (10 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

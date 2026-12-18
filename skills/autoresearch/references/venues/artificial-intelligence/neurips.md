# Venue Style Guide: NeurIPS (Conference on Neural Information Processing Systems) (`NeurIPS`)

> **Venue ID:** `neurips` | **Domain:** [Artificial Intelligence (人工智能)](../../domains/artificial-intelligence.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `NeurIPS` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `NeurIPS` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 9 main-body pages |
| **Review Model** | `double-blind` |
| **Parent Domain** | `artificial-intelligence` (Artificial Intelligence) |
| **Core Editorial Focus** | Foundational and empirical advances across machine learning, deep learning, foundation models, optimization, RL, and ML theory. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Clear conceptual novelty backed by either rigorous theory or convincing multi-benchmark empirical evidence + ablations + mandatory Limitations & Paper Checklist.
- **Evidence & Verification Emphasis:** Strong narrative clarity, clear mechanistic understanding (why it works, not just higher numbers), compute-matched baselines, and transparent Limitations section.
- **Artifact & Reproducibility Expectations:** Reproducible code + exact seeds/hyperparameters + mandatory NeurIPS reproducibility & broader-impact awareness.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** 9-page main body + unlimited References/Checklist/Appendix; strong Page-1 TikZ teaser, explicit numbered contributions in Intro, dedicated Limitations section.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Incremental engineering tweak lacking mechanistic insight
- **Risk:** Missing Limitations section or overstated claims beyond tested regimes
- **Risk:** Weak/outdated baselines or single-seed reporting

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `artificial-intelligence` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `NeurIPS`).
- [ ] Evidence balance matches `NeurIPS` standards (Strong narrative clarity, clear mechanistic understanding (why it works, not just higher numbers), compute-matched baselines, and transparent Limitations section.).
- [ ] Manuscript respects `NeurIPS` length/structure conventions (9 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

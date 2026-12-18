# Venue Style Guide: ACL (Annual Meeting of the Association for Computational Linguistics) (`ACL`)

> **Venue ID:** `acl` | **Domain:** [Artificial Intelligence (人工智能)](../../domains/artificial-intelligence.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `ACL` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `ACL` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 8 main-body pages |
| **Review Model** | `double-blind-arr` |
| **Parent Domain** | `artificial-intelligence` (Artificial Intelligence) |
| **Core Editorial Focus** | Computational linguistics, natural language processing, LLM reasoning/alignment/evaluation, multilingual NLP, and human-centered language technology. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Clear linguistic or NLP research question, rigorous evaluation across diverse datasets/languages, qualitative error analysis, and mandatory Limitations + Ethics sections.
- **Evidence & Verification Emphasis:** Statistical significance testing (paired bootstrap/permutation), prompt/template sensitivity checks, fine-grained error categorization, and LLM-as-judge bias controls.
- **Artifact & Reproducibility Expectations:** Prompt templates, exact split definitions, evaluation scripts, and clear data-licensing disclosure.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** 8-page main body + dedicated Limitations (mandatory, uncounted) + Ethics Statement + References; concrete input/output qualitative examples alongside quantitative tables.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Missing mandatory Limitations section
- **Risk:** Relying solely on uncalibrated LLM-as-a-judge without human/deterministic grounding
- **Risk:** Zero error analysis or dataset/linguistic generalization check

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `artificial-intelligence` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `ACL`).
- [ ] Evidence balance matches `ACL` standards (Statistical significance testing (paired bootstrap/permutation), prompt/template sensitivity checks, fine-grained error categorization, and LLM-as-judge bias controls.).
- [ ] Manuscript respects `ACL` length/structure conventions (8 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

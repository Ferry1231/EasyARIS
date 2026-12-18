# Venue Style Guide: PNAS (Proceedings of the National Academy of Sciences) (`PNAS`)

> **Venue ID:** `pnas` | **Domain:** [Computational Social Science & Humanities (计算社会科学与人文)](../../domains/computational-social-science.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `PNAS` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `PNAS` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | 6 main-body pages |
| **Review Model** | `single-blind-refereed` |
| **Parent Domain** | `computational-social-science` (Computational Social Science & Humanities) |
| **Core Editorial Focus** | High-impact interdisciplinary social, behavioral, network, and computational sciences of broad scientific interest. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Broadly consequential scientific insight backed by rigorous identification or mechanistic modeling, tight 6-page synthesis, crisp Significance Statement, and exhaustive SI Appendix.
- **Evidence & Verification Emphasis:** Broad interdisciplinary significance, ironclad robustness/placebo controls in SI Appendix, clear effect sizes, and transparent causal/correlational boundaries.
- **Artifact & Reproducibility Expectations:** PNAS Data & Code Availability compliance with anonymized/public replication scripts.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** 6-page PNAS two-column format + 120-word Significance Statement + comprehensive SI Appendix for full robustness, derivations, and validation.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Causal language applied to purely observational correlations
- **Risk:** Insufficient robustness checks or unvalidated text/LLM proxy measures
- **Risk:** Too narrow for broad multidisciplinary audience

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `computational-social-science` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `PNAS`).
- [ ] Evidence balance matches `PNAS` standards (Broad interdisciplinary significance, ironclad robustness/placebo controls in SI Appendix, clear effect sizes, and transparent causal/correlational boundaries.).
- [ ] Manuscript respects `PNAS` length/structure conventions (6 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

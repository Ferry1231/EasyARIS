# Venue Style Guide: AAAI ICWSM (International Conference on Web and Social Media) (`ICWSM`)

> **Venue ID:** `icwsm` | **Domain:** [Computational Social Science & Humanities (计算社会科学与人文)](../../domains/computational-social-science.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `ICWSM` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `ICWSM` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 11 main-body pages |
| **Review Model** | `double-blind` |
| **Parent Domain** | `computational-social-science` (Computational Social Science & Humanities) |
| **Core Editorial Focus** | Premier computational social science conference on online platforms, social networks, collective behavior, information diffusion, and sociotechnical AI. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Clear sociotechnical research questions answered via validated measurement pipelines, rigorous statistical/network analysis, strong null baselines, and mandatory Ethics Checklist.
- **Evidence & Verification Emphasis:** Measurement validity (human-checked precision/recall), platform/sampling bias reflection, configuration-model network nulls, and mandatory AAAI/ICWSM Ethics Checklist.
- **Artifact & Reproducibility Expectations:** Reproducible scripts, validation annotations/metrics, and privacy-preserving data statements.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** 11-page AAAI two-column format + References + mandatory Paper Checklist & Ethical Statement; explicit RQ1/RQ2/RQ3 framing.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Unvalidated classifier/LLM labels treated as ground truth
- **Risk:** Missing Ethical Statement or privacy/platform-bias reflection
- **Risk:** No statistical or network null baseline

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `computational-social-science` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `ICWSM`).
- [ ] Evidence balance matches `ICWSM` standards (Measurement validity (human-checked precision/recall), platform/sampling bias reflection, configuration-model network nulls, and mandatory AAAI/ICWSM Ethics Checklist.).
- [ ] Manuscript respects `ICWSM` length/structure conventions (11 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

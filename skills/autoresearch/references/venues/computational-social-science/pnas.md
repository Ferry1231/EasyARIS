# Venue Mode Guide: PNAS (Proceedings of the National Academy of Sciences) (`PNAS`)

> **Venue ID:** `pnas` | **Discipline:** [Computational Social Science & Humanities (计算社会科学与人文)](../../disciplines/computational-social-science.md) | **Origin:** Built-in Venue Mode

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | 6 main-body pages |
| **Review Model** | `single-blind-refereed` |
| **Parent Discipline** | `computational-social-science` (Computational Social Science & Humanities) |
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
- [ ] Evidence balance matches `PNAS` standards (Broad interdisciplinary significance, ironclad robustness/placebo controls in SI Appendix, clear effect sizes, and transparent causal/correlational boundaries.).
- [ ] Manuscript respects `PNAS` length/structure conventions (6 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a sealed `runs/<run-id>/seal_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

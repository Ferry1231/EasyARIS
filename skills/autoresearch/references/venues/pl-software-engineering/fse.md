# Venue Mode Guide: ACM FSE (Foundations of Software Engineering) (`FSE`)

> **Venue ID:** `fse` | **Discipline:** [Programming Languages & Software Engineering (程序语言与软件工程)](../../disciplines/pl-software-engineering.md) | **Origin:** Built-in Venue Mode

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 20 main-body pages |
| **Review Model** | `double-blind` |
| **Parent Discipline** | `pl-software-engineering` (Programming Languages & Software Engineering) |
| **Core Editorial Focus** | Foundations and practical innovations in software analysis, verification, testing, empirical studies, developer productivity, and intelligent SE. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Well-grounded technical or empirical SE contribution combining conceptual clarity, rigorous experimental methodology, and practical engineering value.
- **Evidence & Verification Emphasis:** Careful construct validity, ablation of tool stages, false-positive/human-effort analysis, and multi-project generalization.
- **Artifact & Reproducibility Expectations:** ACM Artifact badges (Available/Functional/Reproduced) encouraged.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** PACMSE single-column format (~18–20 pages): clear RQ structure, crisp qualitative examples, comprehensive Threats to Validity.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Only accuracy metric without practical developer-effort/false-positive analysis
- **Risk:** Insufficient baseline tuning or fairness
- **Risk:** Overclaiming generality from a single language/ecosystem

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `pl-software-engineering` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Evidence balance matches `FSE` standards (Careful construct validity, ablation of tool stages, false-positive/human-effort analysis, and multi-project generalization.).
- [ ] Manuscript respects `FSE` length/structure conventions (20 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a sealed `runs/<run-id>/seal_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

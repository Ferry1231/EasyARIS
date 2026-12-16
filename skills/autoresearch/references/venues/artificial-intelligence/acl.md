# Venue Mode Guide: ACL (Annual Meeting of the Association for Computational Linguistics) (`ACL`)

> **Venue ID:** `acl` | **Discipline:** [Artificial Intelligence (人工智能)](../../disciplines/artificial-intelligence.md) | **Origin:** Built-in Venue Mode

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 8 main-body pages |
| **Review Model** | `double-blind-arr` |
| **Parent Discipline** | `artificial-intelligence` (Artificial Intelligence) |
| **Core Editorial Focus** | Computational linguistics, natural language processing, LLM reasoning/alignment/evaluation, multilingual NLP, and human-centered language technology. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Clear linguistic or NLP research question, rigorous evaluation across diverse datasets/languages, qualitative error analysis, and mandatory Limitations + Ethics sections.
- **Evidence & Verification Emphasis:** Statistical significance testing (paired bootstrap/permutation), prompt/template sensitivity checks, fine-grained error categorization, and LLM-as-judge bias controls.
- **Artifact & Reproducibility Expectations:** Prompt templates, split hashes, exact evaluation scripts, and clear data-licensing disclosure.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** 8-page main body + dedicated Limitations (mandatory, uncounted) + Ethics Statement + References; concrete input/output qualitative examples alongside quantitative tables.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Missing mandatory Limitations section
- **Risk:** Relying solely on uncalibrated LLM-as-a-judge without human/deterministic grounding
- **Risk:** Zero error analysis or dataset/linguistic generalization check

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `artificial-intelligence` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Evidence balance matches `ACL` standards (Statistical significance testing (paired bootstrap/permutation), prompt/template sensitivity checks, fine-grained error categorization, and LLM-as-judge bias controls.).
- [ ] Manuscript respects `ACL` length/structure conventions (8 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a sealed `runs/<run-id>/seal_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

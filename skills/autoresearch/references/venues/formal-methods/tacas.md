# Venue Mode Guide: TACAS (Tools and Algorithms for the Construction and Analysis of Systems) (`TACAS`)

> **Venue ID:** `tacas` | **Discipline:** [Formal Methods & Automated Reasoning (形式化验证与自动推理)](../../disciplines/formal-methods.md) | **Origin:** Built-in Venue Mode

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 18 main-body pages |
| **Review Model** | `double-blind` |
| **Parent Discipline** | `formal-methods` (Formal Methods & Automated Reasoning) |
| **Core Editorial Focus** | Verification tools, model checking, static analysis, synthesis, reactive systems, and competition-grade automated reasoning. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Sound, well-engineered verification algorithm or tool with clean formal foundations and rigorous benchmark evaluation + mandatory artifact check.
- **Evidence & Verification Emphasis:** Reproducible benchmark tables, wall-clock/memory scatter plots, witness validation, and clear practical impact on hard verification instances.
- **Artifact & Reproducibility Expectations:** TACAS Artifact Evaluation (VM/container/deterministic scripts) is a central pillar.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** LNCS single-column; clean formalization, implementation details, comprehensive experimental evaluation.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Missing or broken artifact evaluation
- **Risk:** Weak baseline comparison against current SV-COMP/SMT-LIB leaders
- **Risk:** Incomplete soundness argument

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `formal-methods` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Evidence balance matches `TACAS` standards (Reproducible benchmark tables, wall-clock/memory scatter plots, witness validation, and clear practical impact on hard verification instances.).
- [ ] Manuscript respects `TACAS` length/structure conventions (18 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a sealed `runs/<run-id>/seal_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

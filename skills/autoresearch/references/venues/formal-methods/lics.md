# Venue Mode Guide: ACM/IEEE LICS (Symposium on Logic in Computer Science) (`LICS`)

> **Venue ID:** `lics` | **Discipline:** [Formal Methods & Automated Reasoning (形式化验证与自动推理)](../../disciplines/formal-methods.md) | **Origin:** Built-in Venue Mode

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 12 main-body pages |
| **Review Model** | `double-blind` |
| **Parent Discipline** | `formal-methods` (Formal Methods & Automated Reasoning) |
| **Core Editorial Focus** | Theoretical foundations of logic in computer science: automata, decidability/complexity, type theory, category theory, verification logics, and semantics. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Deep, rigorous mathematical logic theorem (decidability, exact complexity class completeness, expressiveness, or categorical semantics) with complete proofs.
- **Evidence & Verification Emphasis:** Tight complexity characterizations (PSPACE/EXPTIME/2EXPTIME matching upper and lower bounds), clean reductions, and full proof appendix.
- **Artifact & Reproducibility Expectations:** Purely deductive; optional mechanized proofs.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** 12-page IEEE two-column body + full proof appendix; crystal-clear definitions, exact logic syntax/semantics, clean reductions.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Gaps in automata/game-theoretic reduction proofs
- **Risk:** Upper and lower complexity bounds do not match without strong justification
- **Risk:** Unclear relation to classical logical fragments

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `formal-methods` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Evidence balance matches `LICS` standards (Tight complexity characterizations (PSPACE/EXPTIME/2EXPTIME matching upper and lower bounds), clean reductions, and full proof appendix.).
- [ ] Manuscript respects `LICS` length/structure conventions (12 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a sealed `runs/<run-id>/seal_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

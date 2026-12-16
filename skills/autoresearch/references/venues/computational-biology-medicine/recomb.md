# Venue Mode Guide: RECOMB (Research in Computational Molecular Biology) (`RECOMB`)

> **Venue ID:** `recomb` | **Discipline:** [Computational Biology & Medicine (计算生物学与医学)](../../disciplines/computational-biology-medicine.md) | **Origin:** Built-in Venue Mode

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 15 main-body pages |
| **Review Model** | `double-blind` |
| **Parent Discipline** | `computational-biology-medicine` (Computational Biology & Medicine) |
| **Core Editorial Focus** | Algorithmic, combinatorial, and statistical foundations of computational molecular biology. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Deep algorithmic or mathematical contribution (exact complexity, identifiability, probabilistic bounds, or combinatorial algorithm) validated on biological benchmarks.
- **Evidence & Verification Emphasis:** Mathematical rigor (proofs of complexity, approximation, identifiability, or statistical consistency) paired with clean biological simulation/benchmark validation.
- **Artifact & Reproducibility Expectations:** Complete proofs + deterministic benchmark code.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** LNBI/LNCS single-column (~12–15 pages) + proof appendix: Formal Biological Problem -> Algorithm & Theoretical Analysis -> Empirical Validation.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Pure heuristic lacking algorithmic or statistical guarantees
- **Risk:** Theoretical model ignores core biological noise/error processes
- **Risk:** Incomplete proofs or missing baseline comparison

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `computational-biology-medicine` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Evidence balance matches `RECOMB` standards (Mathematical rigor (proofs of complexity, approximation, identifiability, or statistical consistency) paired with clean biological simulation/benchmark validation.).
- [ ] Manuscript respects `RECOMB` length/structure conventions (15 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a sealed `runs/<run-id>/seal_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

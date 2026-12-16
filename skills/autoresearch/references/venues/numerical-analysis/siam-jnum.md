# Venue Mode Guide: SIAM Journal on Numerical Analysis (`SINUM`)

> **Venue ID:** `siam-jnum` | **Discipline:** [Computational Mathematics & Numerical Analysis (计算数学与数值分析)](../../disciplines/numerical-analysis.md) | **Origin:** Built-in Venue Mode

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | Flexible / Archival journal length |
| **Review Model** | `single-blind-refereed` |
| **Parent Discipline** | `numerical-analysis` (Computational Mathematics & Numerical Analysis) |
| **Core Editorial Focus** | Foundational mathematical analysis of numerical algorithms, PDE discretizations, error estimation, and stability theory. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Rigorous a priori/a posteriori convergence or stability proof with sharp rates, explicit constants/regularity, and clean numerical confirmation of theoretical orders.
- **Evidence & Verification Emphasis:** Complete functional-analytic proofs (Sobolev/Banach spaces, discrete inf-sup, energy estimates) corroborated by exact mesh-refinement rate tables.
- **Artifact & Reproducibility Expectations:** Deterministic float64 convergence scripts and sealed refinement tables.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** Formal SIAM numerical analysis structure: Continuous Problem -> Discretization -> Stability & Error Analysis -> Order-Verification Numerics.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Missing regularity or mesh-quasi-uniformity hypotheses in error bounds
- **Risk:** Numerical tests do not verify the exact claimed convergence rate
- **Risk:** Incremental extension of known discretization without new analytical difficulty

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `numerical-analysis` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Evidence balance matches `SINUM` standards (Complete functional-analytic proofs (Sobolev/Banach spaces, discrete inf-sup, energy estimates) corroborated by exact mesh-refinement rate tables.).
- [ ] Manuscript respects `SINUM` length/structure conventions (Flexible / Archival journal length) without layout hacks.
- [ ] Every number, table, and plot traces to a sealed `runs/<run-id>/seal_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

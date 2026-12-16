# Venue Mode Guide: Mathematics of Computation (`Math. Comp.`)

> **Venue ID:** `math-comp` | **Discipline:** [Computational Mathematics & Numerical Analysis (计算数学与数值分析)](../../disciplines/numerical-analysis.md) | **Origin:** Built-in Venue Mode

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | Flexible / Archival journal length |
| **Review Model** | `single-blind-refereed` |
| **Parent Discipline** | `numerical-analysis` (Computational Mathematics & Numerical Analysis) |
| **Core Editorial Focus** | Deep mathematical foundations of numerical analysis, computational number theory, algebraic computation, and exact/certified algorithms. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** High mathematical depth with complete, airtight proofs of error bounds, complexity, or exact computational certificates.
- **Evidence & Verification Emphasis:** Pure-math-grade proof rigor combined with exact or high-precision computational verification.
- **Artifact & Reproducibility Expectations:** Exact rational/integer verification code when computational certificates are included.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** AMS mathematical style: rigorous preliminaries, tight theorem-proof exposition, crisp computational verification tables.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Heuristic numerical arguments masquerading as theorems
- **Risk:** Loose or non-sharp error estimates
- **Risk:** Unverified edge cases in exact/finite-field computations

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `numerical-analysis` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Evidence balance matches `Math. Comp.` standards (Pure-math-grade proof rigor combined with exact or high-precision computational verification.).
- [ ] Manuscript respects `Math. Comp.` length/structure conventions (Flexible / Archival journal length) without layout hacks.
- [ ] Every number, table, and plot traces to a sealed `runs/<run-id>/seal_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

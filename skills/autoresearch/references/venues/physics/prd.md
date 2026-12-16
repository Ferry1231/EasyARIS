# Venue Mode Guide: Physical Review D (`PRD`)

> **Venue ID:** `prd` | **Discipline:** [Theoretical & Computational Physics (理论与计算物理)](../../disciplines/physics.md) | **Origin:** Built-in Venue Mode

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | Flexible / Archival journal length |
| **Review Model** | `single-blind-refereed` |
| **Parent Discipline** | `physics` (Theoretical & Computational Physics) |
| **Core Editorial Focus** | Particles, fields, gravitation, cosmology, lattice QCD, and computational theoretical physics. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Solid, reproducible analytical or computational physics study with complete error budgets, systematic uncertainty quantification, and thorough comparison to prior models.
- **Evidence & Verification Emphasis:** Full systematic error bars, discretization/cutoff extrapolation, parameter-space sensitivity, and careful physical interpretation.
- **Artifact & Reproducibility Expectations:** Reproducible code + sealed parameter tables and convergence logs.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** Structured APS article with detailed methodology, explicit numerical convergence plots, and balanced discussion of theoretical uncertainties.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Missing systematic error quantification or grid-refinement check
- **Risk:** Inconsistent unit conversions between model and observational bounds
- **Risk:** Insufficient comparison against baseline physical models

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `physics` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Evidence balance matches `PRD` standards (Full systematic error bars, discretization/cutoff extrapolation, parameter-space sensitivity, and careful physical interpretation.).
- [ ] Manuscript respects `PRD` length/structure conventions (Flexible / Archival journal length) without layout hacks.
- [ ] Every number, table, and plot traces to a sealed `runs/<run-id>/seal_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

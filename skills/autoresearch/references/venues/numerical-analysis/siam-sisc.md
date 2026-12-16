# Venue Mode Guide: SIAM Journal on Scientific Computing (`SISC`)

> **Venue ID:** `siam-sisc` | **Discipline:** [Computational Mathematics & Numerical Analysis (计算数学与数值分析)](../../disciplines/numerical-analysis.md) | **Origin:** Built-in Venue Mode

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | Flexible / Archival journal length |
| **Review Model** | `single-blind-refereed` |
| **Parent Discipline** | `numerical-analysis` (Computational Mathematics & Numerical Analysis) |
| **Core Editorial Focus** | Scalable numerical algorithms, preconditioners, randomized NLA, tensor/fast-multipole methods, and high-performance scientific solvers. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Practically fast, theoretically principled algorithm demonstrating clear work-precision or memory-scaling superiority over strong SOTA scientific solvers.
- **Evidence & Verification Emphasis:** Fair work-precision benchmarks, condition-number scaling, memory footprint, and robustness across diverse ill-conditioned test matrices/PDEs.
- **Artifact & Reproducibility Expectations:** Reproducible benchmark suite with fixed seeds, single-threaded BLAS logs, and exact stopping tolerances.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** Algorithm-and-benchmark driven: Motivation -> Algorithm & Complexity -> Theoretical Justification -> Extensive Multi-Problem Benchmarks.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Timing comparisons ignore setup/preconditioner build cost
- **Risk:** Only small toy 1D/well-conditioned matrices tested
- **Risk:** Missing accuracy-matched comparison against standard solvers

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `numerical-analysis` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Evidence balance matches `SISC` standards (Fair work-precision benchmarks, condition-number scaling, memory footprint, and robustness across diverse ill-conditioned test matrices/PDEs.).
- [ ] Manuscript respects `SISC` length/structure conventions (Flexible / Archival journal length) without layout hacks.
- [ ] Every number, table, and plot traces to a sealed `runs/<run-id>/seal_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

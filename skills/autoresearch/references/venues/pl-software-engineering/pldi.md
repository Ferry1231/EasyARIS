# Venue Mode Guide: ACM PLDI (Programming Language Design and Implementation) (`PLDI`)

> **Venue ID:** `pldi` | **Discipline:** [Programming Languages & Software Engineering (程序语言与软件工程)](../../disciplines/pl-software-engineering.md) | **Origin:** Built-in Venue Mode

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 20 main-body pages |
| **Review Model** | `double-blind` |
| **Parent Discipline** | `pl-software-engineering` (Programming Languages & Software Engineering) |
| **Core Editorial Focus** | Language design, compilers, program synthesis, program analysis, DSLs, runtime systems, and performance optimization. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Clean language/compiler abstraction validated by a real implementation achieving compelling end-to-end speedups, precision, or synthesis power on realistic benchmarks.
- **Evidence & Verification Emphasis:** End-to-end compile-time + runtime trade-offs, zero miscompilations, realistic benchmark suites (SPEC/LLVM/real-world repos), and crisp technical insight.
- **Artifact & Reproducibility Expectations:** ACM Artifact Evaluation strongly expected (reproducible scripts & benchmark harnesses).

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** PACMPL single-column: Motivating Example -> Core Abstraction & Formalization -> Implementation -> Empirical Evaluation (RQ-driven).
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Only microbenchmarks without realistic programs
- **Risk:** Compile-time overhead or memory cost hidden
- **Risk:** Soundness/correctness of transformation not justified

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `pl-software-engineering` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Evidence balance matches `PLDI` standards (End-to-end compile-time + runtime trade-offs, zero miscompilations, realistic benchmark suites (SPEC/LLVM/real-world repos), and crisp technical insight.).
- [ ] Manuscript respects `PLDI` length/structure conventions (20 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a sealed `runs/<run-id>/seal_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

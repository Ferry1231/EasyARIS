# Venue Mode Guide: ACM ASPLOS (`ASPLOS`)

> **Venue ID:** `asplos` | **Discipline:** [EDA & Computer Architecture (芯片设计与计算机体系结构)](../../disciplines/eda-architecture.md) | **Origin:** Built-in Venue Mode

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 12 main-body pages |
| **Review Model** | `double-blind` |
| **Parent Discipline** | `eda-architecture` (EDA & Computer Architecture) |
| **Core Editorial Focus** | Cross-layer co-design spanning architecture, programming languages, compilers, and operating systems. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Genuine cross-stack insight where hardware + compiler/OS co-design beats single-layer solutions, validated end-to-end with clean ablations of each stack layer.
- **Evidence & Verification Emphasis:** Cross-layer interface cleanliness, per-layer ablation (showing both hardware and software contributions), and end-to-end real-workload evaluation.
- **Artifact & Reproducibility Expectations:** ASPLOS Artifact Evaluation strongly valued.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** 12-page two-column ACM format: Cross-Stack Motivation -> Abstraction & Co-Design -> Compiler/OS + Hardware Implementation -> Layered Evaluation.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Only one layer actually contributes while the other is cosmetic
- **Risk:** Missing ablation isolating hardware vs. software gains
- **Risk:** Unrealistic cross-layer assumption

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `eda-architecture` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Evidence balance matches `ASPLOS` standards (Cross-layer interface cleanliness, per-layer ablation (showing both hardware and software contributions), and end-to-end real-workload evaluation.).
- [ ] Manuscript respects `ASPLOS` length/structure conventions (12 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a sealed `runs/<run-id>/seal_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

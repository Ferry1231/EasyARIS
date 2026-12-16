# Venue Mode Guide: ACM SOSP (Symposium on Operating Systems Principles) (`SOSP`)

> **Venue ID:** `sosp` | **Discipline:** [Computer Systems & Networking (网络与计算机系统)](../../disciplines/computer-systems.md) | **Origin:** Built-in Venue Mode

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 12 main-body pages |
| **Review Model** | `double-blind` |
| **Parent Discipline** | `computer-systems` (Computer Systems & Networking) |
| **Core Editorial Focus** | Foundational principles in operating systems, distributed consensus, storage, hardware-software co-design, and large-scale systems. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Enduring systems principle or clean architectural rethink backed by rigorous correctness reasoning and thorough empirical evaluation.
- **Evidence & Verification Emphasis:** Clean separation of mechanism vs. policy, safety/liveness reasoning, real-workload sensitivity, and deep discussion of design trade-offs.
- **Artifact & Reproducibility Expectations:** Artifact Evaluation ready (Available/Functional/Reproduced standards).

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** Principle-driven systems exposition with crisp invariant statements, detailed design rationale, and multi-axis evaluation plots.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Engineering patchwork lacking a reusable systems principle
- **Risk:** Unverified concurrency/crash-consistency corner cases
- **Risk:** Unfair comparison against untuned baseline configurations

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `computer-systems` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Evidence balance matches `SOSP` standards (Clean separation of mechanism vs. policy, safety/liveness reasoning, real-workload sensitivity, and deep discussion of design trade-offs.).
- [ ] Manuscript respects `SOSP` length/structure conventions (12 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a sealed `runs/<run-id>/seal_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

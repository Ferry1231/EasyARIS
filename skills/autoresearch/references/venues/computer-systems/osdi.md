# Venue Mode Guide: USENIX OSDI (Operating Systems Design and Implementation) (`OSDI`)

> **Venue ID:** `osdi` | **Discipline:** [Computer Systems & Networking (网络与计算机系统)](../../disciplines/computer-systems.md) | **Origin:** Built-in Venue Mode

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 12 main-body pages |
| **Review Model** | `double-blind` |
| **Parent Discipline** | `computer-systems` (Computer Systems & Networking) |
| **Core Editorial Focus** | End-to-end operating systems, distributed systems, ML systems, storage, cloud infrastructure, and fault tolerance. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Clean, general systems abstraction solving a real bottleneck, validated by a real prototype, end-to-end workloads, microbenchmarks, and honest overhead/failure evaluation.
- **Evidence & Verification Emphasis:** Design principles and lessons learned, end-to-end latency/throughput/cost gains, scalability curves, and explicit fault-tolerance/correctness invariants.
- **Artifact & Reproducibility Expectations:** USENIX Artifact Evaluation mindset: automated benchmark scripts, exact workload configs, and deterministic measurement logs.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** 12-page two-column systems narrative: Motivation + Workload Characterization -> Key Insight & Design -> Implementation -> Comprehensive Evaluation answering explicit research questions.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Toy simulator with no real prototype or unrealistic simplifying assumptions
- **Risk:** Missing tail-latency, memory overhead, or failure-recovery evaluation
- **Risk:** Design overly tailored to one synthetic microbenchmark

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `computer-systems` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Evidence balance matches `OSDI` standards (Design principles and lessons learned, end-to-end latency/throughput/cost gains, scalability curves, and explicit fault-tolerance/correctness invariants.).
- [ ] Manuscript respects `OSDI` length/structure conventions (12 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a sealed `runs/<run-id>/seal_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

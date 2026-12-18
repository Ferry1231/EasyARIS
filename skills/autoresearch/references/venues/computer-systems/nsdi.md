# Venue Style Guide: USENIX NSDI (Networked Systems Design and Implementation) (`NSDI`)

> **Venue ID:** `nsdi` | **Domain:** [Computer Systems & Networking (网络与计算机系统)](../../domains/computer-systems.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `NSDI` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `NSDI` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 12 main-body pages |
| **Review Model** | `double-blind` |
| **Parent Domain** | `computer-systems` (Computer Systems & Networking) |
| **Core Editorial Focus** | Practical design, implementation, and operational experience of networked and distributed systems. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Practical, deployable networked system solving a concrete operational problem with strong prototype evaluation and clear deployment constraints.
- **Evidence & Verification Emphasis:** Operational realism, control-plane/data-plane overhead, incremental deployability, and stress tests under real or trace-replayed conditions.
- **Artifact & Reproducibility Expectations:** Reproducible prototype scripts and trace-replay harnesses.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** Operational motivation -> Architecture & Implementation -> End-to-End + Sensitivity Evaluation -> Deployment/Limitations discussion.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Requires unrealistic clean-slate network overhaul without deployment path
- **Risk:** Insufficient ablation of system overheads
- **Risk:** Unclear comparison against simpler operational heuristics

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `computer-systems` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `NSDI`).
- [ ] Evidence balance matches `NSDI` standards (Operational realism, control-plane/data-plane overhead, incremental deployability, and stress tests under real or trace-replayed conditions.).
- [ ] Manuscript respects `NSDI` length/structure conventions (12 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

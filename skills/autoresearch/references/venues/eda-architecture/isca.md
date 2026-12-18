# Venue Style Guide: ISCA (International Symposium on Computer Architecture) (`ISCA`)

> **Venue ID:** `isca` | **Domain:** [EDA & Computer Architecture (芯片设计与计算机体系结构)](../../domains/eda-architecture.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `ISCA` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `ISCA` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 12 main-body pages |
| **Review Model** | `double-blind` |
| **Parent Domain** | `eda-architecture` (EDA & Computer Architecture) |
| **Core Editorial Focus** | Premier computer architecture conference: processors, memory systems, ML/AI accelerators, interconnects, quantum/emerging architectures, and hardware security. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Clean, general architectural abstraction backed by motivating workload characterization, iso-area/iso-power PPA evaluation, and deep sensitivity analysis.
- **Evidence & Verification Emphasis:** End-to-end speedup + energy + area overhead, roofline/bottleneck characterization, memory-bandwidth realism, and clear architectural trade-offs.
- **Artifact & Reproducibility Expectations:** ISCA Artifact Evaluation (Available/Functional/Reproduced) encouraged.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** 12-page two-column format: Characterization -> Architecture Design -> Methodology Table -> Normalized Speedup / Energy / Area Breakdown -> Sensitivity.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Ignores area/power/on-chip SRAM or off-chip memory-bandwidth bottlenecks
- **Risk:** Unfair non-iso-area comparison against baseline
- **Risk:** Over-specialized to one narrow workload without sensitivity checks

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `eda-architecture` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `ISCA`).
- [ ] Evidence balance matches `ISCA` standards (End-to-end speedup + energy + area overhead, roofline/bottleneck characterization, memory-bandwidth realism, and clear architectural trade-offs.).
- [ ] Manuscript respects `ISCA` length/structure conventions (12 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

# Venue Style Guide: IEEE Transactions on Robotics (`IEEE T-RO`)

> **Venue ID:** `ieee-tro` | **Domain:** [Robotics & Engineering Simulation (机器人与工程仿真)](../../domains/robotics-engineering.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `IEEE T-RO` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `IEEE T-RO` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | 16 main-body pages |
| **Review Model** | `single-blind-refereed` |
| **Parent Domain** | `robotics-engineering` (Robotics & Engineering Simulation) |
| **Core Editorial Focus** | Flagship IEEE archival journal for robotics theory, algorithms, SLAM, control, manipulation, and autonomous systems. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Mathematically rigorous, practically robust robotics framework with thorough quantitative comparisons, ablation studies, and clean engineering exposition.
- **Evidence & Verification Emphasis:** End-to-end reliability, explicit failure cases, uncertainty/noise robustness, and strong theoretical-experimental coherence.
- **Artifact & Reproducibility Expectations:** Reproducible simulation & evaluation code with fixed seeds.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** IEEE two-column archival paper (~14–16 pages) with clean nomenclature table, rigorous methodology, and thorough statistical evaluation.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Unfair baseline tuning or missing classical control/planning comparisons
- **Risk:** Incomplete derivation of Jacobians/observability/stability
- **Risk:** Missing computational overhead breakdown

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `robotics-engineering` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `IEEE T-RO`).
- [ ] Evidence balance matches `IEEE T-RO` standards (End-to-end reliability, explicit failure cases, uncertainty/noise robustness, and strong theoretical-experimental coherence.).
- [ ] Manuscript respects `IEEE T-RO` length/structure conventions (16 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

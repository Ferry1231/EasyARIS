# Venue Style Guide: IEEE ICRA (International Conference on Robotics and Automation) (`ICRA`)

> **Venue ID:** `icra` | **Domain:** [Robotics & Engineering Simulation (机器人与工程仿真)](../../domains/robotics-engineering.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `ICRA` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `ICRA` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 6 main-body pages |
| **Review Model** | `single-blind-refereed` |
| **Parent Domain** | `robotics-engineering` (Robotics & Engineering Simulation) |
| **Core Editorial Focus** | Broadest flagship robotics conference covering manipulation, navigation, SLAM, field/aerial/legged robotics, planning, and control. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Solid, well-engineered robotics method with clear formulation, quantitative benchmark comparisons (success rate, accuracy, compute time), and crisp 6-page presentation.
- **Evidence & Verification Emphasis:** Quantitative clarity (ATE/RPE for SLAM, success/path-length/time for planning), real-time runtime reporting, and direct comparison to standard ROS/robotics baselines.
- **Artifact & Reproducibility Expectations:** Deterministic simulation scripts and exact metric denominators.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** Tight 6-page IEEE two-column format (+ 2 pages references); direct problem statement, crisp equations, compact high-clarity result tables & trajectory plots.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Missing compute time / Hz verification
- **Risk:** Insufficient trials or missing variance across random environments
- **Risk:** Crowded figures with unreadable trajectory labels

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `robotics-engineering` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `ICRA`).
- [ ] Evidence balance matches `ICRA` standards (Quantitative clarity (ATE/RPE for SLAM, success/path-length/time for planning), real-time runtime reporting, and direct comparison to standard ROS/robotics baselines.).
- [ ] Manuscript respects `ICRA` length/structure conventions (6 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

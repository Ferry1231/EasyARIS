# Venue Style Guide: RSS (Robotics: Science and Systems) (`RSS`)

> **Venue ID:** `rss` | **Domain:** [Robotics & Engineering Simulation (机器人与工程仿真)](../../domains/robotics-engineering.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `RSS` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `RSS` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 8 main-body pages |
| **Review Model** | `double-blind` |
| **Parent Domain** | `robotics-engineering` (Robotics & Engineering Simulation) |
| **Core Editorial Focus** | Top-tier foundational robotics conference spanning planning, control, perception, manipulation, locomotion, and robot learning. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Deep, principled algorithmic or theoretical advance in robotics with clean mathematical insight, rigorous multi-scenario evaluation, and honest Limitations.
- **Evidence & Verification Emphasis:** Strong conceptual foundations, exact safety/real-time analysis, thorough ablations & perturbation tests, and clear honest disclosure of sim-only scope when applicable.
- **Artifact & Reproducibility Expectations:** Reproducible simulation harness, physics config table, and failure breakdown.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** 8-page two-column format + References + Limitations: Problem & Core Insight -> Method -> Comprehensive Evaluation -> Explicit Limitations.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Overclaiming real-world transfer from unperturbed toy simulations
- **Risk:** Missing real-time compute latency or safety/collision metrics
- **Risk:** Weak classical planning/control baseline

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `robotics-engineering` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `RSS`).
- [ ] Evidence balance matches `RSS` standards (Strong conceptual foundations, exact safety/real-time analysis, thorough ablations & perturbation tests, and clear honest disclosure of sim-only scope when applicable.).
- [ ] Manuscript respects `RSS` length/structure conventions (8 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

# Venue Style Guide: Journal of Advances in Modeling Earth Systems (`JAMES`)

> **Venue ID:** `james` | **Domain:** [Computational Earth & Space Sciences (计算地球与空间科学)](../../domains/earth-space-sciences.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `JAMES` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `JAMES` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | 25 main-body pages |
| **Review Model** | `single-blind-refereed` |
| **Parent Domain** | `earth-space-sciences` (Computational Earth & Space Sciences) |
| **Core Editorial Focus** | Premier AGU journal for Earth system modeling, climate/weather physics, parameterizations, data assimilation, and hybrid physics-ML climate models. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Physically sound modeling/parameterization/emulator advance validated for multi-year/long-rollout stability, conservation budgets, and out-of-regime climate generalization.
- **Evidence & Verification Emphasis:** Conservation budgets, energy spectra, climate-change generalization (e.g., +4K SST / unseen forcing), and Plain Language Summary + Open Research statement.
- **Artifact & Reproducibility Expectations:** AGU Open Research / FAIR compliance (code, configs, exact diagnostic scripts).

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** AGU journal format: Abstract + Key Points (3 bullets) + Plain Language Summary -> Physical Formulation -> Experiments -> Conservation & Skill Diagnostics -> Open Research.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** ML parameterization tested only offline (1-step) without online coupled rollout stability
- **Risk:** Violates mass/energy conservation or fails under warmer-climate extrapolation
- **Risk:** Missing Key Points or Open Research reproducibility section

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `earth-space-sciences` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `JAMES`).
- [ ] Evidence balance matches `JAMES` standards (Conservation budgets, energy spectra, climate-change generalization (e.g., +4K SST / unseen forcing), and Plain Language Summary + Open Research statement.).
- [ ] Manuscript respects `JAMES` length/structure conventions (25 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

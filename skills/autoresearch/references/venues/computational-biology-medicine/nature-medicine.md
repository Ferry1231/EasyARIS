# Venue Style Guide: Nature Medicine (`Nat. Med.`)

> **Venue ID:** `nature-medicine` | **Domain:** [Computational Biology & Medicine (计算生物学与医学)](../../domains/computational-biology-medicine.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `Nat. Med.` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `Nat. Med.` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | 10 main-body pages |
| **Review Model** | `single-blind-refereed` |
| **Parent Domain** | `computational-biology-medicine` (Computational Biology & Medicine) |
| **Core Editorial Focus** | Translational medicine, clinical AI, precision health, digital biomarkers, and multi-cohort clinical modeling. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** High clinical significance backed by rigorous external-site validation, calibration, subgroup/equity analysis, decision-curve clinical utility, and transparent limitations.
- **Evidence & Verification Emphasis:** Strict patient-level external validation, probability calibration (not just AUROC!), subgroup parity checks, and honest scope boundary (computational study vs. clinical trial).
- **Artifact & Reproducibility Expectations:** TRIPOD-AI style transparent reporting + zero PHI/private data leakage.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** Clinical-translational Nature format adhering to TRIPOD-AI / CLAIM reporting discipline: Cohort Design -> Validation -> Calibration & Subgroups -> Limitations.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Single-center random split with patient/scanner confounding
- **Risk:** Missing calibration, decision-curve analysis, or subgroup error audit
- **Risk:** Overclaiming clinical efficacy from retrospective/synthetic data

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `computational-biology-medicine` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `Nat. Med.`).
- [ ] Evidence balance matches `Nat. Med.` standards (Strict patient-level external validation, probability calibration (not just AUROC!), subgroup parity checks, and honest scope boundary (computational study vs. clinical trial).).
- [ ] Manuscript respects `Nat. Med.` length/structure conventions (10 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

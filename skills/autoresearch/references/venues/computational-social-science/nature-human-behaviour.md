# Venue Style Guide: Nature Human Behaviour (`Nat. Hum. Behav.`)

> **Venue ID:** `nature-human-behaviour` | **Domain:** [Computational Social Science & Humanities (计算社会科学与人文)](../../domains/computational-social-science.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `Nat. Hum. Behav.` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `Nat. Hum. Behav.` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | 10 main-body pages |
| **Review Model** | `single-blind-refereed` |
| **Parent Domain** | `computational-social-science` (Computational Social Science & Humanities) |
| **Core Editorial Focus** | Rigorous behavioral, social, cognitive, and computational social science with gold-standard statistical and open-science methodology. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Theoretically grounded behavioral/social claim supported by high-power statistical/causal design, preregistration-grade robustness checks, and transparent constraints on generality.
- **Evidence & Verification Emphasis:** Exact effect sizes + CIs, multiple-testing corrections, measurement validation, specification-curve / multiverse robustness, and explicit Constraints on Generality.
- **Artifact & Reproducibility Expectations:** Nature Portfolio Reporting Summary + full open analysis scripts.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** Nature-portfolio structure: Abstract -> Introduction -> Results (explicit confirmatory vs. exploratory separation!) -> Discussion -> Methods.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Conflating exploratory findings with confirmatory tests
- **Risk:** Missing measurement-error validation or null-model controls
- **Risk:** Overgeneralizing beyond sampled population/platform

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `computational-social-science` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `Nat. Hum. Behav.`).
- [ ] Evidence balance matches `Nat. Hum. Behav.` standards (Exact effect sizes + CIs, multiple-testing corrections, measurement validation, specification-curve / multiverse robustness, and explicit Constraints on Generality.).
- [ ] Manuscript respects `Nat. Hum. Behav.` length/structure conventions (10 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

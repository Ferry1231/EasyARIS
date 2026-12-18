# Venue Style Guide: Econometrica (`Econometrica`)

> **Venue ID:** `econometrica` | **Domain:** [Computational Economics & Game Theory (计算经济学与博弈论)](../../domains/computational-economics.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `Econometrica` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `Econometrica` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | 40 main-body pages |
| **Review Model** | `single-blind-refereed` |
| **Parent Domain** | `computational-economics` (Computational Economics & Game Theory) |
| **Core Editorial Focus** | Top-tier foundational economic theory, mechanism & information design, game theory, and econometrics. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Landmark economic theory or econometric framework with complete, general, airtight mathematical proofs and deep economic interpretation.
- **Evidence & Verification Emphasis:** Generality of environments (continuous types, general spaces, minimal regularity), sharp necessity/sufficiency characterizations, and deep comparative statics.
- **Artifact & Reproducibility Expectations:** Econometrica replication package for empirical/econometric studies; full proofs for theory.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** Economic monograph style: rich motivating economic narrative -> General Model -> Characterization Theorems & Economic Intuition -> Complete Proof Appendix.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Overly narrow parametric example without general characterization
- **Risk:** Unverified measurability/compactness/existence of equilibria
- **Risk:** Weak economic interpretation of mathematical conditions

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `computational-economics` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `Econometrica`).
- [ ] Evidence balance matches `Econometrica` standards (Generality of environments (continuous types, general spaces, minimal regularity), sharp necessity/sufficiency characterizations, and deep comparative statics.).
- [ ] Manuscript respects `Econometrica` length/structure conventions (40 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

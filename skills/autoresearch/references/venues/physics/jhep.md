# Venue Style Guide: Journal of High Energy Physics (`JHEP`)

> **Venue ID:** `jhep` | **Domain:** [Theoretical & Computational Physics (理论与计算物理)](../../domains/physics.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `JHEP` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `JHEP` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | Flexible / Archival journal length |
| **Review Model** | `single-blind-refereed` |
| **Parent Domain** | `physics` (Theoretical & Computational Physics) |
| **Core Editorial Focus** | High-energy theory, QFT, scattering amplitudes, EFT, AdS/CFT, bootstrap, lattice gauge theory, and mathematical physics. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Rigorous, technically thorough derivation with explicit operator bases, loop/asymptotic consistency checks, and full conventions.
- **Evidence & Verification Emphasis:** Complete analytical expressions, Ward/gauge/crossing checks, UV/IR and soft/collinear limits, and exact comparison to known lower-loop/tree-level benchmarks.
- **Artifact & Reproducibility Expectations:** Symbolic verification notebooks/scripts (SymPy or stdlib rational kinematics) strongly encouraged.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** Comprehensive multi-section monograph style with explicit conventions section, clean appendices for integrals/identities, and exact cross-check tables.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Unchecked sign/factor discrepancy against known limiting cases
- **Risk:** Gauge-dependent intermediate claims presented as physical observables
- **Risk:** Incomplete specification of renormalization scheme

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `physics` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `JHEP`).
- [ ] Evidence balance matches `JHEP` standards (Complete analytical expressions, Ward/gauge/crossing checks, UV/IR and soft/collinear limits, and exact comparison to known lower-loop/tree-level benchmarks.).
- [ ] Manuscript respects `JHEP` length/structure conventions (Flexible / Archival journal length) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

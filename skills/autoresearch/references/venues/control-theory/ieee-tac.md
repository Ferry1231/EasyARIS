# Venue Style Guide: IEEE Transactions on Automatic Control (`IEEE TAC`)

> **Venue ID:** `ieee-tac` | **Domain:** [Control Theory (控制理论)](../../domains/control-theory.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `IEEE TAC` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `IEEE TAC` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | 16 main-body pages |
| **Review Model** | `single-blind-refereed` |
| **Parent Domain** | `control-theory` (Control Theory) |
| **Core Editorial Focus** | Premier archival journal for foundational systems and control theory, stability, robust/adaptive/networked/learning-based control. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Deep, mathematically airtight stability, optimality, or controllability theorem with minimal assumptions and clean illustrative simulations.
- **Evidence & Verification Emphasis:** Exact Lyapunov/ISS/Riccati/dissipativity rigor, explicit verification of all regularity and persistence-of-excitation assumptions, and sharpness examples.
- **Artifact & Reproducibility Expectations:** Deterministic ODE/LMI verification scripts and exact parameter specs.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** IEEE two-column archival style: Problem Formulation -> Standing Assumptions -> Main Stability/Optimality Theorems -> Illustrative Numerical Example.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Missing recursive-feasibility or boundedness proof before taking limits
- **Risk:** Unverified persistence-of-excitation or controllability conditions
- **Risk:** Numeric simulation substituted for Lyapunov proof

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `control-theory` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `IEEE TAC`).
- [ ] Evidence balance matches `IEEE TAC` standards (Exact Lyapunov/ISS/Riccati/dissipativity rigor, explicit verification of all regularity and persistence-of-excitation assumptions, and sharpness examples.).
- [ ] Manuscript respects `IEEE TAC` length/structure conventions (16 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

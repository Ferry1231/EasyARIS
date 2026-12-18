# Venue Style Guide: Numerische Mathematik (`Numer. Math.`)

> **Venue ID:** `numerische-mathematik` | **Domain:** [Computational Mathematics & Numerical Analysis (计算数学与数值分析)](../../domains/numerical-analysis.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `Numer. Math.` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `Numer. Math.` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | Flexible / Archival journal length |
| **Review Model** | `single-blind-refereed` |
| **Parent Domain** | `numerical-analysis` (Computational Mathematics & Numerical Analysis) |
| **Core Editorial Focus** | Classic flagship numerical analysis: finite elements, geometric integrators, eigenvalue/matrix computations, inverse problems, and uncertainty quantification. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Elegant, deep numerical analysis resolving a core stability, optimality, or structure-preservation question with full proofs.
- **Evidence & Verification Emphasis:** Sharp error bounds, parameter-robustness (e.g., locking-free, viscosity-independent), and clean verification experiments.
- **Artifact & Reproducibility Expectations:** Reproducible float64 numerical verification scripts.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** Polished mathematical analysis with clear geometric/operator intuition and compact confirming experiments.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Constants blow up in stiff/singular parameter limits without disclosure
- **Risk:** Incomplete proof of discrete coercivity/stability
- **Risk:** Weak contrast with established literature

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `numerical-analysis` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `Numer. Math.`).
- [ ] Evidence balance matches `Numer. Math.` standards (Sharp error bounds, parameter-robustness (e.g., locking-free, viscosity-independent), and clean verification experiments.).
- [ ] Manuscript respects `Numer. Math.` length/structure conventions (Flexible / Archival journal length) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

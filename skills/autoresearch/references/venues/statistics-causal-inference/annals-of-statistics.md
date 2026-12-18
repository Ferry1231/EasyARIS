# Venue Style Guide: The Annals of Statistics (`AoS`)

> **Venue ID:** `annals-of-statistics` | **Domain:** [Statistics & Causal Inference (统计学与因果推断)](../../domains/statistics-causal-inference.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `AoS` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `AoS` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | 30 main-body pages |
| **Review Model** | `single-blind-refereed` |
| **Parent Domain** | `statistics-causal-inference` (Statistics & Causal Inference) |
| **Core Editorial Focus** | Deep mathematical statistics, minimax optimality, high-dimensional inference, nonparametric & semiparametric efficiency, and theoretical causal inference. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Fundamental statistical theory with matching upper/lower bounds or sharp distributional limits under clean, minimal assumptions and airtight proofs.
- **Evidence & Verification Emphasis:** Exact minimax/efficiency optimality, non-asymptotic concentration, clean handling of high-dimensional scaling (p >> n), and complete technical supplements.
- **Artifact & Reproducibility Expectations:** Simulation scripts + Supplementary Material with complete line-by-line proofs.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** Formal mathematical statistics exposition: Model & Estimand -> Main Theoretical Guarantees -> Minimax Lower Bounds -> Brief illustrative simulations -> Supplement with full proofs.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Upper and lower bounds assume mismatched smoothness/sparsity/tail classes
- **Risk:** Suboptimal rate or unverified nuisance-estimation remainder terms
- **Risk:** Overly strong conditions that rule out realistic regimes

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `statistics-causal-inference` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `AoS`).
- [ ] Evidence balance matches `AoS` standards (Exact minimax/efficiency optimality, non-asymptotic concentration, clean handling of high-dimensional scaling (p >> n), and complete technical supplements.).
- [ ] Manuscript respects `AoS` length/structure conventions (30 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

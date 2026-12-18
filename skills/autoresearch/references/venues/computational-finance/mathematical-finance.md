# Venue Style Guide: Mathematical Finance (`Math. Finance`)

> **Venue ID:** `mathematical-finance` | **Domain:** [Computational Finance (计算金融)](../../domains/computational-finance.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `Math. Finance` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `Math. Finance` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | 30 main-body pages |
| **Review Model** | `single-blind-refereed` |
| **Parent Domain** | `computational-finance` (Computational Finance) |
| **Core Editorial Focus** | Foundational quantitative finance: stochastic volatility, rough volatility, optimal execution, systemic risk, martingale optimal transport, and portfolio theory. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Rigorous stochastic/analytic financial theory with airtight proofs, clear economic meaning, and high-precision numerical illustration.
- **Evidence & Verification Emphasis:** No-arbitrage soundness, exact integrability/Novikov/transversality conditions, clean closed-form or convergent numerical schemes.
- **Artifact & Reproducibility Expectations:** Deterministic float64 pricing/Monte Carlo scripts with fixed seeds.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** Rigorous archival quantitative finance paper: Market Model -> Main Pricing/Control Theorems -> Numerical Calibration/Illustration -> Proofs.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Missing integrability/martingale verification (local vs. true martingale!)
- **Risk:** Numerical pricing scheme lacks convergence/bias error bars
- **Risk:** Weak economic relevance or unrealistic frictionless claim

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `computational-finance` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `Math. Finance`).
- [ ] Evidence balance matches `Math. Finance` standards (No-arbitrage soundness, exact integrability/Novikov/transversality conditions, clean closed-form or convergent numerical schemes.).
- [ ] Manuscript respects `Math. Finance` length/structure conventions (30 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

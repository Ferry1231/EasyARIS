# Venue Style Guide: IEEE Transactions on Communications (`IEEE TCOM`)

> **Venue ID:** `ieee-tcom` | **Domain:** [Information Theory & Communications (信息论与通信理论)](../../domains/information-theory-communications.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `IEEE TCOM` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `IEEE TCOM` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | 14 main-body pages |
| **Review Model** | `single-blind-refereed` |
| **Parent Domain** | `information-theory-communications` (Information Theory & Communications) |
| **Core Editorial Focus** | Communication theory, modulation, channel coding/decoding, receiver design, and wireless/optical transmission systems. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Solid analytical performance characterization (outage/BER/capacity) validated closely by Monte Carlo simulations with clear complexity-performance trade-offs.
- **Evidence & Verification Emphasis:** Tight analytical-vs-simulation agreement across low/mid/high SNR, explicit decoder complexity (FLOPs/iterations), and standard code benchmarks.
- **Artifact & Reproducibility Expectations:** Reproducible simulation scripts with fixed seeds and frame-error denominators.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** Structured IEEE two-column article with exact signal model, analytical derivations, and overlaid analytical/Monte Carlo SNR plots.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Analytical approximation diverges from Monte Carlo without explanation
- **Risk:** Insufficient frame-error counts in high-SNR waterfall region
- **Risk:** Ignores receiver complexity

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `information-theory-communications` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `IEEE TCOM`).
- [ ] Evidence balance matches `IEEE TCOM` standards (Tight analytical-vs-simulation agreement across low/mid/high SNR, explicit decoder complexity (FLOPs/iterations), and standard code benchmarks.).
- [ ] Manuscript respects `IEEE TCOM` length/structure conventions (14 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

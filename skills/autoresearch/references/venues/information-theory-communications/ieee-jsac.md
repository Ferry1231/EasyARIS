# Venue Style Guide: IEEE Journal on Selected Areas in Communications (`IEEE JSAC`)

> **Venue ID:** `ieee-jsac` | **Domain:** [Information Theory & Communications (信息论与通信理论)](../../domains/information-theory-communications.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `IEEE JSAC` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `IEEE JSAC` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | 14 main-body pages |
| **Review Model** | `single-blind-refereed` |
| **Parent Domain** | `information-theory-communications` (Information Theory & Communications) |
| **Core Editorial Focus** | High-impact wireless, semantic/ML communications, MIMO/RIS, integrated sensing & communications, and networked communication theory. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Strong theoretical modeling + closed-form/asymptotic performance analysis + realistic physical-layer/system simulations outperforming strong baselines.
- **Evidence & Verification Emphasis:** Spectral/energy efficiency trade-offs, imperfect CSI robustness, complexity analysis, and realistic channel models (3GPP/Rayleigh/Rician).
- **Artifact & Reproducibility Expectations:** Deterministic channel simulation scripts and recorded SNR sweep plot_data.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** IEEE two-column journal style: System & Channel Model -> Theoretical Analysis & Algorithm -> Comprehensive Simulation Evaluation.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Assumes unrealistic perfect CSI or zero overhead without sensitivity test
- **Risk:** Missing computational complexity comparison
- **Risk:** Weak baseline comparison

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `information-theory-communications` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `IEEE JSAC`).
- [ ] Evidence balance matches `IEEE JSAC` standards (Spectral/energy efficiency trade-offs, imperfect CSI robustness, complexity analysis, and realistic channel models (3GPP/Rayleigh/Rician).).
- [ ] Manuscript respects `IEEE JSAC` length/structure conventions (14 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

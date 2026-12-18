# Venue Style Guide: ICLR (International Conference on Learning Representations) (`ICLR`)

> **Venue ID:** `iclr` | **Domain:** [Artificial Intelligence (人工智能)](../../domains/artificial-intelligence.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `ICLR` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `ICLR` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 10 main-body pages |
| **Review Model** | `double-blind-openreview` |
| **Parent Domain** | `artificial-intelligence` (Artificial Intelligence) |
| **Core Editorial Focus** | Representation learning, foundation models, reasoning, scaling laws, interpretability, and deep learning science. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Clean, reproducible empirical or conceptual insight that withstands public OpenReview scrutiny, with strong scaling/diagnostic experiments and clear ablations.
- **Evidence & Verification Emphasis:** Diagnostic experiments probing representations/mechanisms, scaling curves across model/data sizes, and transparent Reproducibility & Ethics statements.
- **Artifact & Reproducibility Expectations:** Public-ready reproducibility statement, exact prompts/seeds, and recorded evaluation outputs.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** 10-page single-column main body; clean narrative flow, rich diagnostic plots (scaling laws, representation probes, failure taxonomy), explicit Reproducibility Statement.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Claims unsupported by controlled diagnostic ablations
- **Risk:** Benchmark contamination or prompt leakage concerns
- **Risk:** Missing compute/latency breakdown alongside accuracy gains

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `artificial-intelligence` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `ICLR`).
- [ ] Evidence balance matches `ICLR` standards (Diagnostic experiments probing representations/mechanisms, scaling curves across model/data sizes, and transparent Reproducibility & Ethics statements.).
- [ ] Manuscript respects `ICLR` length/structure conventions (10 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

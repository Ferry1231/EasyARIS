# Venue Style Guide: ACM EC (Conference on Economics and Computation) (`ACM EC`)

> **Venue ID:** `acm-ec` | **Domain:** [Computational Economics & Game Theory (计算经济学与博弈论)](../../domains/computational-economics.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `ACM EC` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `ACM EC` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 18 main-body pages |
| **Review Model** | `double-blind` |
| **Parent Domain** | `computational-economics` (Computational Economics & Game Theory) |
| **Core Editorial Focus** | Flagship intersection of CS and economics: mechanism design, market/platform design, auctions, fair division, learning in games, and empirical market analysis. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Elegant theoretical theorem (tight approximation/IC/equilibrium result) or sharp empirical/computational market study bridging economic insight and algorithmic rigor.
- **Evidence & Verification Emphasis:** Economic relevance + mathematical sharpness, simple vs. optimal mechanism comparisons, and clean worked intuition.
- **Artifact & Reproducibility Expectations:** Complete proofs required; simulation scripts for empirical/computational tracks.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** 18-page single-column main body + appendix; accessible economic motivation, exact model, clear main theorems with tight examples.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Mathematically involved result lacking economic/strategic motivation
- **Risk:** Missing comparison against simple posted-price or VCG/Myerson baselines
- **Risk:** Broken IC/IR check on boundary valuation profiles

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `computational-economics` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `ACM EC`).
- [ ] Evidence balance matches `ACM EC` standards (Economic relevance + mathematical sharpness, simple vs. optimal mechanism comparisons, and clean worked intuition.).
- [ ] Manuscript respects `ACM EC` length/structure conventions (18 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

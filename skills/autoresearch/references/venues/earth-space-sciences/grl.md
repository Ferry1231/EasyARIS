# Venue Style Guide: Geophysical Research Letters (`GRL`)

> **Venue ID:** `grl` | **Domain:** [Computational Earth & Space Sciences (计算地球与空间科学)](../../domains/earth-space-sciences.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `GRL` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `GRL` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | 12 main-body pages |
| **Review Model** | `single-blind-refereed` |
| **Parent Domain** | `earth-space-sciences` (Computational Earth & Space Sciences) |
| **Core Editorial Focus** | High-impact, concise, timely advances across all geophysical, atmospheric, oceanic, cryospheric, and space sciences. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Crisp, broadly significant geophysical discovery or modeling advance cleanly delivered within AGU's 12 publication-unit limit with robust physical & statistical checks.
- **Evidence & Verification Emphasis:** Immediate physical clarity, sharp statistical significance accounting for temporal/spatial autocorrelation (effective DOF!), and 3-4 publication-grade figures.
- **Artifact & Reproducibility Expectations:** AGU Open Research data/code citation required.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** Compact letter format (<= 12 publication units): 3 Key Points + Plain Language Summary + concise tightly reasoned prose + Supporting Information.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Exceeds 12-unit concise scope or lacks broad geophysical significance
- **Risk:** Ignores spatial/temporal autocorrelation in significance tests
- **Risk:** Unclear physical mechanism behind statistical correlation

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `earth-space-sciences` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `GRL`).
- [ ] Evidence balance matches `GRL` standards (Immediate physical clarity, sharp statistical significance accounting for temporal/spatial autocorrelation (effective DOF!), and 3-4 publication-grade figures.).
- [ ] Manuscript respects `GRL` length/structure conventions (12 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

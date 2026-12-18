# Venue Style Guide: Nature Neuroscience (`Nat. Neurosci.`)

> **Venue ID:** `nature-neuroscience` | **Domain:** [Computational Neuroscience (计算神经科学)](../../domains/computational-neuroscience.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `Nat. Neurosci.` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `Nat. Neurosci.` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | 10 main-body pages |
| **Review Model** | `single-blind-refereed` |
| **Parent Domain** | `computational-neuroscience` (Computational Neuroscience) |
| **Core Editorial Focus** | High-impact mechanistic and computational discoveries advancing fundamental understanding of brain circuits, behavior, and neural computation. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Major conceptual/mechanistic insight generating crisp, falsifiable biological predictions supported by rigorous quantitative modeling and strong control analyses.
- **Evidence & Verification Emphasis:** Biological plausibility, competing-hypothesis falsification, strong null controls, and transparent separation of computational inference vs. experimental validation.
- **Artifact & Reproducibility Expectations:** Complete reproducible modeling code and public dataset provenance.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** Nature-portfolio style: high-level biological question -> Results with clean multi-panel mechanistic figures -> Discussion of testable predictions -> Methods.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Model fits data well only via high capacity without distinguishing competing biological mechanisms
- **Risk:** Temporal autocorrelation leakage in decoding/encoding splits
- **Risk:** Missing biological constraints or null controls

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `computational-neuroscience` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `Nat. Neurosci.`).
- [ ] Evidence balance matches `Nat. Neurosci.` standards (Biological plausibility, competing-hypothesis falsification, strong null controls, and transparent separation of computational inference vs. experimental validation.).
- [ ] Manuscript respects `Nat. Neurosci.` length/structure conventions (10 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

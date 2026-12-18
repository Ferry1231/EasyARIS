# Venue Style Guide: Physical Review Letters (`PRL`)

> **Venue ID:** `prl` | **Domain:** [Theoretical & Computational Physics (理论与计算物理)](../../domains/physics.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `PRL` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `PRL` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | 5 main-body pages |
| **Review Model** | `single-blind-refereed` |
| **Parent Domain** | `physics` (Theoretical & Computational Physics) |
| **Core Editorial Focus** | Concise, high-impact conceptual or methodological physics breakthroughs of broad cross-subfield interest. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Broadly significant physical insight or crisp analytical/numerical discovery communicated tightly within ~3,750 words (~4-5 pages) plus Supplemental Material.
- **Evidence & Verification Emphasis:** Sharp physical mechanism, universal scaling or symmetry prediction, unmistakable numerical/analytical confirmation, and broad relevance beyond a narrow niche.
- **Artifact & Reproducibility Expectations:** Supplemental Material with full derivations plus reproducible simulation/symbolic verification scripts.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** Tight letter format (no bloated preliminaries): lead immediately with physical question and key result, move heavy derivations and convergence checks cleanly to Supplemental Material.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Too specialized or incremental for general physics readership
- **Risk:** Exceeds word/length budget or hides key assumptions
- **Risk:** Missing finite-size/convergence checks in Supplemental Material

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `physics` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `PRL`).
- [ ] Evidence balance matches `PRL` standards (Sharp physical mechanism, universal scaling or symmetry prediction, unmistakable numerical/analytical confirmation, and broad relevance beyond a narrow niche.).
- [ ] Manuscript respects `PRL` length/structure conventions (5 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

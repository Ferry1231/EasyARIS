# Venue Style Guide: The Journal of Neuroscience (`J. Neurosci.`)

> **Venue ID:** `journal-of-neuroscience` | **Domain:** [Computational Neuroscience (计算神经科学)](../../domains/computational-neuroscience.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `J. Neurosci.` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `J. Neurosci.` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | 15 main-body pages |
| **Review Model** | `single-blind-refereed` |
| **Parent Domain** | `computational-neuroscience` (Computational Neuroscience) |
| **Core Editorial Focus** | Broad systems, behavioral, cellular, and computational neuroscience with strong statistical and physiological grounding. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Clear neuroscientific question answered with rigorous statistical design, physiologically grounded modeling, and explicit Significance Statement.
- **Evidence & Verification Emphasis:** Exact statistical tests (effect sizes, degrees of freedom, multiple-comparison corrections), biophysical realism, and falsifiable circuit predictions.
- **Artifact & Reproducibility Expectations:** Reproducible code, statistical logs, and exact model equations.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** SfN format: Abstract + Significance Statement -> Introduction -> Materials & Methods -> Results -> Discussion.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Statistical pseudoreplication across correlated trials/neurons
- **Risk:** Missing biophysical plausibility checks
- **Risk:** Unclear neuroscientific significance

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `computational-neuroscience` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `J. Neurosci.`).
- [ ] Evidence balance matches `J. Neurosci.` standards (Exact statistical tests (effect sizes, degrees of freedom, multiple-comparison corrections), biophysical realism, and falsifiable circuit predictions.).
- [ ] Manuscript respects `J. Neurosci.` length/structure conventions (15 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

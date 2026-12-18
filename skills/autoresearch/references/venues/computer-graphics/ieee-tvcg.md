# Venue Style Guide: IEEE Transactions on Visualization and Computer Graphics (`IEEE TVCG`)

> **Venue ID:** `ieee-tvcg` | **Domain:** [Computer Graphics (计算机图形学)](../../domains/computer-graphics.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `IEEE TVCG` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `IEEE TVCG` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | 14 main-body pages |
| **Review Model** | `single-blind-refereed` |
| **Parent Domain** | `computer-graphics` (Computer Graphics) |
| **Core Editorial Focus** | Scientific/information visualization, visual analytics, virtual/augmented reality, rendering, and geometric computing. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Principled graphics or visualization method validated through quantitative accuracy/latency metrics, perceptual/task clarity, and structured case studies.
- **Evidence & Verification Emphasis:** Task/domain grounding, perceptual readability, scalability to large datasets/meshes, and honest evaluation of trade-offs.
- **Artifact & Reproducibility Expectations:** Open-source implementation and reproducible dataset/scene pipeline.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** IEEE two-column archival style; clear design requirements -> technical algorithm -> quantitative + qualitative evaluation -> Limitations.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Visual design choices unjustified by perceptual or quantitative criteria
- **Risk:** Missing scalability or frame-rate evaluation
- **Risk:** Weak baseline comparison

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `computer-graphics` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `IEEE TVCG`).
- [ ] Evidence balance matches `IEEE TVCG` standards (Task/domain grounding, perceptual readability, scalability to large datasets/meshes, and honest evaluation of trade-offs.).
- [ ] Manuscript respects `IEEE TVCG` length/structure conventions (14 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

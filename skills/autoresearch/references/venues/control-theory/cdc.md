# Venue Style Guide: IEEE CDC (Conference on Decision and Control) (`CDC`)

> **Venue ID:** `cdc` | **Domain:** [Control Theory (控制理论)](../../domains/control-theory.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `CDC` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `CDC` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 6 main-body pages |
| **Review Model** | `single-blind-refereed` |
| **Parent Domain** | `control-theory` (Control Theory) |
| **Core Editorial Focus** | Flagship annual conference of the IEEE Control Systems Society covering theory, learning for control, multi-agent systems, and optimization. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Clear, technically sound control result with complete proofs (or clean self-contained proof sketches backed by full proof files) in 6 two-column pages.
- **Evidence & Verification Emphasis:** Crisp theorem statement, clean numerical validation on canonical control benchmarks (inverted pendulum, quadrotor/linearized plant, networked consensus).
- **Artifact & Reproducibility Expectations:** Full proofs archived in proofs/ + reproducible simulation script.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** Tight 6-page IEEE two-column conference paper; direct setup, crisp theorem + proof, 1–2 high-clarity trajectory figures.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Incomplete proof with critical steps deferred to nonexistent 'extended version'
- **Risk:** Overcrowded 6-page layout with unreadable figures
- **Risk:** Missing comparison to LQR/MPC baseline

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `control-theory` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `CDC`).
- [ ] Evidence balance matches `CDC` standards (Crisp theorem statement, clean numerical validation on canonical control benchmarks (inverted pendulum, quadrotor/linearized plant, networked consensus).).
- [ ] Manuscript respects `CDC` length/structure conventions (6 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

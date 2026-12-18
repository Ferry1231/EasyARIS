# Venue Style Guide: ITP (Interactive Theorem Proving) (`ITP`)

> **Venue ID:** `itp` | **Domain:** [Formal Methods & Automated Reasoning (形式化验证与自动推理)](../../domains/formal-methods.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `ITP` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `ITP` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 18 main-body pages |
| **Review Model** | `double-blind` |
| **Parent Domain** | `formal-methods` (Formal Methods & Automated Reasoning) |
| **Core Editorial Focus** | Mechanized mathematics, proof assistants (Lean, Coq, Isabelle/HOL, Agda, HOL4), tactics, automation, and formal library engineering. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Non-trivial formalization or proof-automation technique checked completely with zero axioms/sorry holes (or explicitly audited trusted kernel).
- **Evidence & Verification Emphasis:** Zero `sorry`/`admit`, clean reusable library abstractions, proof-size/checking-time metrics, and genuine engineering lessons learned.
- **Artifact & Reproducibility Expectations:** Complete reproducible proof-assistant artifact with pinned toolchain versions.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** LIPIcs single-column (~15–18 pages): Motivation -> Formalization Design Choices -> Key Lemmas & Automation -> Quantitative Formalization Metrics.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Hidden unproven axioms or incomplete `sorry` stubs
- **Risk:** Mechanical translation of textbook proof with no formalization insights
- **Risk:** Unreproducible build environment

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `formal-methods` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `ITP`).
- [ ] Evidence balance matches `ITP` standards (Zero `sorry`/`admit`, clean reusable library abstractions, proof-size/checking-time metrics, and genuine engineering lessons learned.).
- [ ] Manuscript respects `ITP` length/structure conventions (18 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

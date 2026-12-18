# Venue Style Guide: ACM POPL (Principles of Programming Languages) (`POPL`)

> **Venue ID:** `popl` | **Domain:** [Programming Languages & Software Engineering (程序语言与软件工程)](../../domains/pl-software-engineering.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `POPL` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `POPL` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 25 main-body pages |
| **Review Model** | `double-blind` |
| **Parent Domain** | `pl-software-engineering` (Programming Languages & Software Engineering) |
| **Core Editorial Focus** | Foundational PL principles: type systems, program logics, semantics, verification foundations, probabilistic/quantum PL, and mechanized metatheory. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Deep, clean formal foundation with rigorous metatheory (often mechanized in Coq/Lean/Agda or complete paper proofs) and illuminating motivating examples.
- **Evidence & Verification Emphasis:** Type soundness, parametricity, abstraction/adequacy theorems, clean core calculus without unnecessary syntactic bloat.
- **Artifact & Reproducibility Expectations:** ACM Artifact Evaluation (Functional/Reusable); mechanized proofs strongly prized.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** PACMPL single-column (~20–25 pages): Overview with Motivating Example -> Core Calculus & Rules -> Metatheory -> Optional Prototype -> Related Work.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Informal hand-waving in substitution/preservation lemmas
- **Risk:** Calculus too bloated to isolate the core idea
- **Risk:** Weak differentiation from existing type-system/logic literature

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `pl-software-engineering` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `POPL`).
- [ ] Evidence balance matches `POPL` standards (Type soundness, parametricity, abstraction/adequacy theorems, clean core calculus without unnecessary syntactic bloat.).
- [ ] Manuscript respects `POPL` length/structure conventions (25 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

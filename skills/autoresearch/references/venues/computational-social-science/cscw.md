# Venue Style Guide: ACM CSCW (Computer-Supported Cooperative Work and Social Computing) (`CSCW`)

> **Venue ID:** `cscw` | **Domain:** [Computational Social Science & Humanities (计算社会科学与人文)](../../domains/computational-social-science.md) | **Origin:** Built-in Venue Mode

> **Literature Search Scope (Non-Negotiable):** This guide calibrates **evaluation rigor, baseline standards, and manuscript formatting for `CSCW` ONLY** — it MUST NEVER restrict literature retrieval or prior-art comparisons to past `CSCW` papers. Always search across **all relevant conferences, peer-reviewed journals, workshops, monographs, and preprints** (`arXiv`, `OpenReview`, `bioRxiv`, `medRxiv`, `chemRxiv`, `SSRN`, `IACR ePrint`, `HAL`, etc.) across the internet unless the user explicitly asks to limit to a single venue.

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 24 main-body pages |
| **Review Model** | `double-blind` |
| **Parent Domain** | `computational-social-science` (Computational Social Science & Humanities) |
| **Core Editorial Focus** | Sociotechnical systems, collaborative computing, human-AI interaction, online communities, governance, and mixed-methods social computing. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Rich sociotechnical insight combining rigorous quantitative/computational or design methodology with nuanced contextual interpretation and concrete design/governance implications.
- **Evidence & Verification Emphasis:** Construct validity, contextual nuance, ethical reflexivity (positionality, harms, power/bias), and concrete actionable implications for sociotechnical design.
- **Artifact & Reproducibility Expectations:** Transparent codebooks, anonymized evaluation scripts, and clear ethical-review disclosure.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** PACMHCI single-column (~18–24 pages): Sociotechnical Motivation -> Literature Framing -> Methods & Ethics -> Findings -> Design/Theoretical Implications -> Limitations.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Purely metric-driven optimization detached from human/social context
- **Risk:** Thin engagement with sociotechnical literature or ethical harms
- **Risk:** Overclaiming behavioral causality from platform traces

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `computational-social-science` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Literature search and `literature/ledger.jsonl` are venue-agnostic (cover all relevant conferences, journals, and preprints — not restricted to `CSCW`).
- [ ] Evidence balance matches `CSCW` standards (Construct validity, contextual nuance, ethical reflexivity (positionality, harms, power/bias), and concrete actionable implications for sociotechnical design.).
- [ ] Manuscript respects `CSCW` length/structure conventions (24 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a recorded `runs/<run-id>/run_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

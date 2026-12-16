# Venue Mode Guide: Annals of Mathematics (`Annals`)

> **Venue ID:** `annals-of-mathematics` | **Discipline:** [Mathematics (数学)](../../disciplines/mathematics.md) | **Origin:** Built-in Venue Mode

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | Flexible / Archival journal length |
| **Review Model** | `single-blind-refereed` |
| **Parent Discipline** | `mathematics` (Mathematics) |
| **Core Editorial Focus** | Landmark, field-shaping solutions to major open mathematical problems and deep structural theorems of broad significance. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Resolves a major open conjecture or introduces a fundamental new structural framework with complete, self-contained, airtight proofs.
- **Evidence & Verification Emphasis:** Depth and structural generality over incremental constant shaving; exhaustive checking of every foundational dependency and edge case.
- **Artifact & Reproducibility Expectations:** If computer-assisted, ship zero-dependency exact rational/formal verification scripts with deterministic SHA-256 certificate manifests.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** Extended introduction framing historical context, exact statement of main theorems in Section 1, clear proof roadmap/architecture diagram before technical lemmas, immaculate prose.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Incremental improvement of existing technique without new conceptual mechanism
- **Risk:** Gaps in technical lemmas or reliance on unproved folklore
- **Risk:** Overclaiming generality beyond proved hypotheses

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `mathematics` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Evidence balance matches `Annals` standards (Depth and structural generality over incremental constant shaving; exhaustive checking of every foundational dependency and edge case.).
- [ ] Manuscript respects `Annals` length/structure conventions (Flexible / Archival journal length) without layout hacks.
- [ ] Every number, table, and plot traces to a sealed `runs/<run-id>/seal_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

# Venue Mode Guide: IEEE Transactions on Information Theory (`IEEE TIT`)

> **Venue ID:** `ieee-tit` | **Discipline:** [Information Theory & Communications (信息论与通信理论)](../../disciplines/information-theory-communications.md) | **Origin:** Built-in Venue Mode

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | Flexible / Archival journal length |
| **Review Model** | `single-blind-refereed` |
| **Parent Discipline** | `information-theory-communications` (Information Theory & Communications) |
| **Core Editorial Focus** | Foundational Shannon theory, finite-blocklength analysis, coding theory, quantum IT, statistical/information-theoretic limits, and compression. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Rigorous achievability and/or converse theorems with complete self-contained proofs, exact definitions, and tight specialization to canonical channels.
- **Evidence & Verification Emphasis:** Tightness of inner/outer bounds, exact typicality/Fano/strong-data-processing proofs, and unambiguous bit/nat unit consistency.
- **Artifact & Reproducibility Expectations:** Exact numeric bound evaluators or symbolic verification scripts for inner/outer bound plots.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** Classic IEEE TIT monograph structure: System Model -> Main Results & Discussion -> Comparisons & Special Cases -> Proofs (body + appendices).
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Broken Markov chain or hidden cardinality-bound omission in converse
- **Risk:** Mismatched power/CSI assumptions between inner and outer bounds
- **Risk:** Loose bounds that fail to recover known special cases

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `information-theory-communications` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Evidence balance matches `IEEE TIT` standards (Tightness of inner/outer bounds, exact typicality/Fano/strong-data-processing proofs, and unambiguous bit/nat unit consistency.).
- [ ] Manuscript respects `IEEE TIT` length/structure conventions (Flexible / Archival journal length) without layout hacks.
- [ ] Every number, table, and plot traces to a sealed `runs/<run-id>/seal_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

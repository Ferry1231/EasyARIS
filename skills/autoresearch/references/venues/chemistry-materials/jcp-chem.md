# Venue Mode Guide: The Journal of Chemical Physics (`J. Chem. Phys.`)

> **Venue ID:** `jcp-chem` | **Discipline:** [Computational Chemistry & Materials Science (计算化学与材料科学)](../../disciplines/chemistry-materials.md) | **Origin:** Built-in Venue Mode

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | 15 main-body pages |
| **Review Model** | `single-blind-refereed` |
| **Parent Discipline** | `chemistry-materials` (Computational Chemistry & Materials Science) |
| **Core Editorial Focus** | Fundamental physical chemistry, statistical mechanics, quantum dynamics, spectroscopy theory, and molecular simulation algorithms. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Deep physical/statistical-mechanical insight or methodological breakthrough with clean analytical derivation and thorough numerical convergence verification.
- **Evidence & Verification Emphasis:** Exact statistical-mechanical consistency (detailed balance, ergodicity, fluctuation-dissipation), analytical limiting checks, and controlled benchmark systems.
- **Artifact & Reproducibility Expectations:** Deterministic simulation scripts, seeds, and sealed convergence logs.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** AIP archival format: concise physical framing, exact theoretical derivation, quantitative error-bar plots, clear physical interpretation.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Sampler violates detailed balance or lacks autocorrelation/ergodicity checks
- **Risk:** Missing comparison against standard analytical/statistical-mechanics limits
- **Risk:** Unclear physical insight behind empirical fit

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `chemistry-materials` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Evidence balance matches `J. Chem. Phys.` standards (Exact statistical-mechanical consistency (detailed balance, ergodicity, fluctuation-dissipation), analytical limiting checks, and controlled benchmark systems.).
- [ ] Manuscript respects `J. Chem. Phys.` length/structure conventions (15 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a sealed `runs/<run-id>/seal_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

# Venue Mode Guide: Journal of the Royal Statistical Society: Series B (`JRSS-B`)

> **Venue ID:** `jrssb` | **Discipline:** [Statistics & Causal Inference (统计学与因果推断)](../../disciplines/statistics-causal-inference.md) | **Origin:** Built-in Venue Mode

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | 25 main-body pages |
| **Review Model** | `single-blind-refereed` |
| **Parent Discipline** | `statistics-causal-inference` (Statistics & Causal Inference) |
| **Core Editorial Focus** | Original statistical methodology, foundational inference principles, causal/graphical models, and elegant theoretical-methodological synthesis. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Conceptually elegant statistical idea with crisp theory, clean geometry/probabilistic insight, and convincing validation.
- **Evidence & Verification Emphasis:** Conceptual novelty and statistical elegance over brute-force complexity; sharp finite-sample or asymptotic properties.
- **Artifact & Reproducibility Expectations:** Reproducible code & sealed Monte Carlo summary tables.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** Crisp, clear British/international statistical prose; minimal notation clutter, strong conceptual motivation, clean Supplementary Material.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Incremental tweak of existing estimator without new statistical principle
- **Risk:** Unclear finite-sample tuning parameter selection
- **Risk:** Unverified uniform convergence claims

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `statistics-causal-inference` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Evidence balance matches `JRSS-B` standards (Conceptual novelty and statistical elegance over brute-force complexity; sharp finite-sample or asymptotic properties.).
- [ ] Manuscript respects `JRSS-B` length/structure conventions (25 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a sealed `runs/<run-id>/seal_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

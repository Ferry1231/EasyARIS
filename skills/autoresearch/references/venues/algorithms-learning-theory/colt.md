# Venue Mode Guide: COLT (Conference on Learning Theory) (`COLT`)

> **Venue ID:** `colt` | **Discipline:** [Algorithms & Learning Theory (算法与学习理论)](../../disciplines/algorithms-learning-theory.md) | **Origin:** Built-in Venue Mode

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 12 main-body pages |
| **Review Model** | `double-blind` |
| **Parent Discipline** | `algorithms-learning-theory` (Algorithms & Learning Theory) |
| **Core Editorial Focus** | Statistical learning theory, online learning, bandits, RL theory, optimization theory, high-dimensional statistics, and optimal transport theory. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Sharp sample/regret/optimization rate (ideally matching upper and lower bounds on the exact same class) or resolution of an open learning-theory question.
- **Evidence & Verification Emphasis:** Same-class minimax tightness, clean handling of heavy tails/misspecification/adaptivity, and transparent proof sketches.
- **Artifact & Reproducibility Expectations:** Complete proofs required; small synthetic checks optional and clearly labeled empirical.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** 12-page main body + unlimited proof appendix; clear summary table comparing assumptions, rates, and oracle complexity against closest prior theorems.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Upper and lower bounds proved on mismatched function/noise classes
- **Risk:** Strong unrealistic assumptions (e.g., exact knowledge of unknown constants)
- **Risk:** Trivial static/analytical baseline already matches claimed rate

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `algorithms-learning-theory` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Evidence balance matches `COLT` standards (Same-class minimax tightness, clean handling of heavy tails/misspecification/adaptivity, and transparent proof sketches.).
- [ ] Manuscript respects `COLT` length/structure conventions (12 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a sealed `runs/<run-id>/seal_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

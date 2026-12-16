# Venue Mode Guide: Biometrika (`Biometrika`)

> **Venue ID:** `biometrika` | **Discipline:** [Statistics & Causal Inference (统计学与因果推断)](../../disciplines/statistics-causal-inference.md) | **Origin:** Built-in Venue Mode

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | 16 main-body pages |
| **Review Model** | `double-blind` |
| **Parent Discipline** | `statistics-causal-inference` (Statistics & Causal Inference) |
| **Core Editorial Focus** | Concise, high-precision statistical theory and methodology, survival/longitudinal/causal analysis, and exact/asymptotic inference. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Compact, crystal-clear methodological or theoretical contribution with exact derivations, tight assumptions, and crisp numerical evidence.
- **Evidence & Verification Emphasis:** Brevity, mathematical precision, clean regularity conditions, and sharp empirical calibration tables.
- **Artifact & Reproducibility Expectations:** Clean reproducible scripts and concise simulation summary tables.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** Compact (~12–16 pages) tightly edited prose; zero redundancy, all heavy technical proofs moved to Supplementary Material.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Verbose exposition exceeding compact style
- **Risk:** Sloppy regularity conditions or unproved remainder bounds
- **Risk:** Missing comparison against classical likelihood/semiparametric baselines

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `statistics-causal-inference` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Evidence balance matches `Biometrika` standards (Brevity, mathematical precision, clean regularity conditions, and sharp empirical calibration tables.).
- [ ] Manuscript respects `Biometrika` length/structure conventions (16 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a sealed `runs/<run-id>/seal_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

# Venue Mode Guide: The Astrophysical Journal (`ApJ`)

> **Venue ID:** `apj` | **Discipline:** [Computational Earth & Space Sciences (计算地球与空间科学)](../../disciplines/earth-space-sciences.md) | **Origin:** Built-in Venue Mode

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | 20 main-body pages |
| **Review Model** | `single-blind-refereed` |
| **Parent Discipline** | `earth-space-sciences` (Computational Earth & Space Sciences) |
| **Core Editorial Focus** | Theoretical, computational, and observational astrophysics, cosmology, fluid/MHD/N-body simulations, radiative transfer, and astrostatistics. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Rigorous astrophysical theory or simulation with explicit physical scaling, resolution/convergence tests, and full uncertainty/posterior propagation.
- **Evidence & Verification Emphasis:** Exact CGS/astrophysical unit consistency, numerical resolution convergence, Bayesian/MCMC convergence diagnostics (R-hat/ESS), and comparison to physical scaling laws.
- **Artifact & Reproducibility Expectations:** AAS Software citation & reproducible analysis scripts.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** AAS ApJ format: Introduction -> Physical Model & Numerical Setup -> Results -> Astrophysical Implications & Caveats -> Software acknowledgements.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Missing numerical resolution or timestep convergence test
- **Risk:** Unchecked posterior/MCMC convergence or underestimated systematic uncertainties
- **Risk:** Unclear comparison to canonical astrophysical models

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `earth-space-sciences` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Evidence balance matches `ApJ` standards (Exact CGS/astrophysical unit consistency, numerical resolution convergence, Bayesian/MCMC convergence diagnostics (R-hat/ESS), and comparison to physical scaling laws.).
- [ ] Manuscript respects `ApJ` length/structure conventions (20 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a sealed `runs/<run-id>/seal_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

# Venue Mode Guide: Neural Computation (`Neural Comput.`)

> **Venue ID:** `neural-computation` | **Discipline:** [Computational Neuroscience (计算神经科学)](../../disciplines/computational-neuroscience.md) | **Origin:** Built-in Venue Mode

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | 30 main-body pages |
| **Review Model** | `single-blind-refereed` |
| **Parent Discipline** | `computational-neuroscience` (Computational Neuroscience) |
| **Core Editorial Focus** | Mathematical foundations of neural networks, mean-field dynamics, synaptic plasticity, information coding, and theoretical neuroscience. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Deep, self-contained mathematical analysis (mean-field, Fokker-Planck, Lyapunov/attractor, information-theoretic coding) verified by high-precision numerical simulations.
- **Evidence & Verification Emphasis:** Exact analytical derivations, finite-size scaling comparing mean-field theory to finite-N network simulations, and clean mathematical clarity.
- **Artifact & Reproducibility Expectations:** Deterministic float64 simulation scripts matching analytical curves.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** MIT Press archival mathematical style: Model Equations -> Analytical Theory -> Finite-N Simulation Verification -> Discussion.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Mean-field approximation diverges from finite-N simulations without analysis
- **Risk:** Missing stability/bifurcation analysis
- **Risk:** Informal stochastic/Fokker-Planck steps

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `computational-neuroscience` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Evidence balance matches `Neural Comput.` standards (Exact analytical derivations, finite-size scaling comparing mean-field theory to finite-N network simulations, and clean mathematical clarity.).
- [ ] Manuscript respects `Neural Comput.` length/structure conventions (30 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a sealed `runs/<run-id>/seal_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

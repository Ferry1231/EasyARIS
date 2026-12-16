# Venue Mode Guide: PLOS Computational Biology (`PLOS Comp. Biol.`)

> **Venue ID:** `plos-comp-bio` | **Discipline:** [Computational Neuroscience (计算神经科学)](../../disciplines/computational-neuroscience.md) | **Origin:** Built-in Venue Mode

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | Flexible / Archival journal length |
| **Review Model** | `single-blind-refereed` |
| **Parent Discipline** | `computational-neuroscience` (Computational Neuroscience) |
| **Core Editorial Focus** | Open-access flagship journal for mechanistic neural modeling, computational biology, plasticity, decision-making, and latent neural dynamics. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Technically sound, thoroughly validated computational model with explicit parameter sensitivity, biological grounding, and complete open-science reproducibility.
- **Evidence & Verification Emphasis:** Parameter sensitivity sweeps, timestep/numerical convergence, comparison against simpler baseline models, and clear Author Summary for broad readers.
- **Artifact & Reproducibility Expectations:** Strict PLOS Data & Code Availability (deterministic scripts, exact ODE parameters).

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** PLOS format: Abstract + accessible Author Summary -> Introduction -> Results -> Discussion -> Models & Methods.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Fragile parameter fine-tuning without robustness sweep
- **Risk:** Missing comparison against linear/GLM or classic circuit baseline
- **Risk:** Incomplete Methods equations preventing independent replication

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `computational-neuroscience` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Evidence balance matches `PLOS Comp. Biol.` standards (Parameter sensitivity sweeps, timestep/numerical convergence, comparison against simpler baseline models, and clear Author Summary for broad readers.).
- [ ] Manuscript respects `PLOS Comp. Biol.` length/structure conventions (Flexible / Archival journal length) without layout hacks.
- [ ] Every number, table, and plot traces to a sealed `runs/<run-id>/seal_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

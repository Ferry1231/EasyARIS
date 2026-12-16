# Venue Mode Guide: Finance and Stochastics (`Fin. Stoch.`)

> **Venue ID:** `finance-and-stochastics` | **Discipline:** [Computational Finance (计算金融)](../../disciplines/computational-finance.md) | **Origin:** Built-in Venue Mode

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | Flexible / Archival journal length |
| **Review Model** | `single-blind-refereed` |
| **Parent Discipline** | `computational-finance` (Computational Finance) |
| **Core Editorial Focus** | High-rigor stochastic analysis applied to finance: BSDEs, martingale OT, transaction costs, stochastic control, and limit theorems. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Pure-probability-grade rigor resolving a deep mathematical problem in finance with complete, self-contained proofs.
- **Evidence & Verification Emphasis:** Exact filtration/measurability/semimartingale machinery, duality theorems, and sharp counterexamples where regularity fails.
- **Artifact & Reproducibility Expectations:** Complete deductive proofs primary.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** Mathematical probability monograph style; complete formal proofs, optional compact numerical remark.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Informal stochastic integration or unverified transversality conditions
- **Risk:** Missing regularity assumptions for HJB/duality
- **Risk:** Routine extension of known Black-Scholes/diffusion case

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `computational-finance` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Evidence balance matches `Fin. Stoch.` standards (Exact filtration/measurability/semimartingale machinery, duality theorems, and sharp counterexamples where regularity fails.).
- [ ] Manuscript respects `Fin. Stoch.` length/structure conventions (Flexible / Archival journal length) without layout hacks.
- [ ] Every number, table, and plot traces to a sealed `runs/<run-id>/seal_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

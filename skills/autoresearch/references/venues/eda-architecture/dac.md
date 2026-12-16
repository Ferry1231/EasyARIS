# Venue Mode Guide: ACM/IEEE DAC (Design Automation Conference) (`DAC`)

> **Venue ID:** `dac` | **Discipline:** [EDA & Computer Architecture (芯片设计与计算机体系结构)](../../disciplines/eda-architecture.md) | **Origin:** Built-in Venue Mode

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 6 main-body pages |
| **Review Model** | `double-blind` |
| **Parent Discipline** | `eda-architecture` (EDA & Computer Architecture) |
| **Core Editorial Focus** | Premier EDA and chip design conference: physical design (placement/routing/timing), logic synthesis, HLS, hardware verification, and AI-for-EDA / EDA-for-AI. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Sharp EDA algorithm or accelerator methodology showing clear PPA/QoR (HPWL, WNS, TNS, power, area) and runtime improvements in 6 crisp two-column pages.
- **Evidence & Verification Emphasis:** Standard EDA benchmark suites (ISPD/EPFL/IWLS/OpenROAD), exact QoR + runtime trade-off tables, and zero legality/DRC violations.
- **Artifact & Reproducibility Expectations:** Reproducible scripts, exact benchmark specs, and QoR metric tables.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** Tight 6-page IEEE two-column format: Problem & Formulation -> Core EDA Algorithm -> Benchmark QoR & Runtime Tables + Ablation.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Placement/routing gains obtained while worsening DRC/congestion or timing (WNS/TNS)
- **Risk:** Missing solver runtime comparison
- **Risk:** Crowded illegible 6-page layout

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `eda-architecture` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Evidence balance matches `DAC` standards (Standard EDA benchmark suites (ISPD/EPFL/IWLS/OpenROAD), exact QoR + runtime trade-off tables, and zero legality/DRC violations.).
- [ ] Manuscript respects `DAC` length/structure conventions (6 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a sealed `runs/<run-id>/seal_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

# Venue Mode Guide: Nature Methods (`Nat. Methods`)

> **Venue ID:** `nature-methods` | **Discipline:** [Computational Biology & Medicine (计算生物学与医学)](../../disciplines/computational-biology-medicine.md) | **Origin:** Built-in Venue Mode

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | 10 main-body pages |
| **Review Model** | `single-blind-refereed` |
| **Parent Discipline** | `computational-biology-medicine` (Computational Biology & Medicine) |
| **Core Editorial Focus** | Transformative computational and analytical methods for genomics, single-cell, structural biology, bioimaging, and quantitative biology. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Step-change methodological capability demonstrated across diverse realistic benchmarks, negative controls, scalability tests, and clean biological discoveries.
- **Evidence & Verification Emphasis:** Comprehensive multi-axis benchmarking against SOTA tools, strict homology/donor splits, runtime/memory scalability on large omics datasets, and usability.
- **Artifact & Reproducibility Expectations:** Nature Methods Reporting Summary + clean open-source package & reproducible notebooks.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** Nature-portfolio format: concise Abstract -> Introduction -> Results (multi-panel benchmark + biological validation) -> Discussion -> Online Methods.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Benchmarking only on small simulated data without real-world noise/batch effects
- **Risk:** Missing comparison against current leading domain tools
- **Risk:** Uncontrolled false discovery rate (FDR) or label leakage

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `computational-biology-medicine` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Evidence balance matches `Nat. Methods` standards (Comprehensive multi-axis benchmarking against SOTA tools, strict homology/donor splits, runtime/memory scalability on large omics datasets, and usability.).
- [ ] Manuscript respects `Nat. Methods` length/structure conventions (10 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a sealed `runs/<run-id>/seal_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

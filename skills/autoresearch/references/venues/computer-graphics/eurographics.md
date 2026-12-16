# Venue Mode Guide: Eurographics (Computer Graphics Forum) (`Eurographics`)

> **Venue ID:** `eurographics` | **Discipline:** [Computer Graphics (计算机图形学)](../../disciplines/computer-graphics.md) | **Origin:** Built-in Venue Mode

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 12 main-body pages |
| **Review Model** | `double-blind` |
| **Parent Discipline** | `computer-graphics` (Computer Graphics) |
| **Core Editorial Focus** | Rendering, geometry processing, shape analysis, simulation, visualization, and interactive graphics. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Clean, original graphics algorithm with rigorous formulation, quantitative evaluation, and clear improvement over strong existing techniques.
- **Evidence & Verification Emphasis:** Algorithmic clarity, geometric/numerical robustness, equal-cost comparison, and explicit runtime/memory analysis.
- **Artifact & Reproducibility Expectations:** Reproducible scripts and benchmark mesh/scene specifications.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** CGF two-column format (~10–12 pages): concise motivation, clear mathematical method, well-organized visual and numerical evaluation.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Insufficient quantitative comparison against closest prior graphics method
- **Risk:** Hidden preprocessing overhead omitted from timings
- **Risk:** Visual artifacts visible in close-up crops

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `computer-graphics` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Evidence balance matches `Eurographics` standards (Algorithmic clarity, geometric/numerical robustness, equal-cost comparison, and explicit runtime/memory analysis.).
- [ ] Manuscript respects `Eurographics` length/structure conventions (12 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a sealed `runs/<run-id>/seal_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

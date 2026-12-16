# Venue Mode Guide: Automatica (`Automatica`)

> **Venue ID:** `automatica` | **Discipline:** [Control Theory (控制理论)](../../disciplines/control-theory.md) | **Origin:** Built-in Venue Mode

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | 14 main-body pages |
| **Review Model** | `single-blind-refereed` |
| **Parent Discipline** | `control-theory` (Control Theory) |
| **Core Editorial Focus** | Archival IFAC journal spanning control theory, system identification, MPC, fault detection, multi-agent control, and control engineering methodology. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Principled theoretical or methodological advance with crisp proofs and realistic benchmark validation showing tangible practical benefit.
- **Evidence & Verification Emphasis:** Clean interplay between rigorous guarantees (stability, robustness, identification error) and realistic constrained plant benchmarks.
- **Artifact & Reproducibility Expectations:** Reproducible simulation code and closed-loop constraint-satisfaction logs.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** Two-column archival journal style; explicit assumptions, well-paced proofs, benchmark comparison against tube MPC/LQR/standard estimators.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Conservatism of LMI/robust conditions not evaluated against standard methods
- **Risk:** Online computation time omitted for MPC/optimization-based controllers
- **Risk:** Overly idealized noiseless simulations

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `control-theory` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Evidence balance matches `Automatica` standards (Clean interplay between rigorous guarantees (stability, robustness, identification error) and realistic constrained plant benchmarks.).
- [ ] Manuscript respects `Automatica` length/structure conventions (14 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a sealed `runs/<run-id>/seal_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

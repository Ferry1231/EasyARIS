# Venue Mode Guide: IEEE/ACM ICSE (International Conference on Software Engineering) (`ICSE`)

> **Venue ID:** `icse` | **Discipline:** [Programming Languages & Software Engineering (程序语言与软件工程)](../../disciplines/pl-software-engineering.md) | **Origin:** Built-in Venue Mode

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 10 main-body pages |
| **Review Model** | `double-blind` |
| **Parent Discipline** | `pl-software-engineering` (Programming Languages & Software Engineering) |
| **Core Editorial Focus** | Software engineering, automated testing/debugging/repair, code generation/LLM4SE, empirical SE, security, and maintainability. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Significant SE problem solved with clear methodology, rigorous multi-project/multi-seed empirical evaluation, statistical testing, and honest Threats to Validity.
- **Evidence & Verification Emphasis:** Real-world repository evaluation, leak-free temporal splits (for LLM4SE/defect prediction!), strong tool baselines, and manual qualitative inspection of outputs.
- **Artifact & Reproducibility Expectations:** Open-science replication package with exact dataset commits, prompts, and scripts.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** 10-page two-column IEEE/ACM format: Intro -> Motivating Example -> Approach -> Experimental Setup (RQs) -> Results -> Threats to Validity.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Data leakage / benchmark contamination in LLM4SE
- **Risk:** Missing statistical significance tests across runs/projects
- **Risk:** Weak or missing Threats to Validity section

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `pl-software-engineering` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Evidence balance matches `ICSE` standards (Real-world repository evaluation, leak-free temporal splits (for LLM4SE/defect prediction!), strong tool baselines, and manual qualitative inspection of outputs.).
- [ ] Manuscript respects `ICSE` length/structure conventions (10 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a sealed `runs/<run-id>/seal_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

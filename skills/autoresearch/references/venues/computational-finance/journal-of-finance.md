# Venue Mode Guide: The Journal of Finance (`JF`)

> **Venue ID:** `journal-of-finance` | **Discipline:** [Computational Finance (计算金融)](../../disciplines/computational-finance.md) | **Origin:** Built-in Venue Mode

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `journal` |
| **Typical Main Page Budget** | 45 main-body pages |
| **Review Model** | `single-blind-refereed` |
| **Parent Discipline** | `computational-finance` (Computational Finance) |
| **Core Editorial Focus** | Premier empirical and theoretical financial economics: asset pricing, corporate finance, market microstructure, and empirical ML in asset pricing. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Major economic insight backed by ironclad identification/out-of-sample discipline, multiple-testing corrections, economic significance (net of costs), and exhaustive robustness checks.
- **Evidence & Verification Emphasis:** Strict chronological out-of-sample discipline, economic mechanism (not pure data-mining), transaction-cost survival, and Fama-French/standard factor controls.
- **Artifact & Reproducibility Expectations:** JF Code & Data Replication Policy compliant (zero fabricated market data).

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** Financial economics style: Economic Question & Hypotheses -> Institutional/Theoretical Framework -> Data & Identification -> Main Results -> Robustness & Mechanism Tests.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Data snooping / look-ahead bias / missing multiple-testing control
- **Risk:** Statistically significant alpha disappears net of realistic trading costs or outside microcaps
- **Risk:** Pure black-box prediction lacking economic mechanism

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `computational-finance` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Evidence balance matches `JF` standards (Strict chronological out-of-sample discipline, economic mechanism (not pure data-mining), transaction-cost survival, and Fama-French/standard factor controls.).
- [ ] Manuscript respects `JF` length/structure conventions (45 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a sealed `runs/<run-id>/seal_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

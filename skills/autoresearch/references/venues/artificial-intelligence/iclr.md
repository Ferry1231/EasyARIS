# Venue Mode Guide: ICLR (International Conference on Learning Representations) (`ICLR`)

> **Venue ID:** `iclr` | **Discipline:** [Artificial Intelligence (人工智能)](../../disciplines/artificial-intelligence.md) | **Origin:** Built-in Venue Mode

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 10 main-body pages |
| **Review Model** | `double-blind-openreview` |
| **Parent Discipline** | `artificial-intelligence` (Artificial Intelligence) |
| **Core Editorial Focus** | Representation learning, foundation models, reasoning, scaling laws, interpretability, and deep learning science. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Clean, reproducible empirical or conceptual insight that withstands public OpenReview scrutiny, with strong scaling/diagnostic experiments and clear ablations.
- **Evidence & Verification Emphasis:** Diagnostic experiments probing representations/mechanisms, scaling curves across model/data sizes, and transparent Reproducibility & Ethics statements.
- **Artifact & Reproducibility Expectations:** Public-ready reproducibility statement, exact prompts/seeds, and sealed evaluation outputs.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** 10-page single-column main body; clean narrative flow, rich diagnostic plots (scaling laws, representation probes, failure taxonomy), explicit Reproducibility Statement.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Claims unsupported by controlled diagnostic ablations
- **Risk:** Benchmark contamination or prompt leakage concerns
- **Risk:** Missing compute/latency breakdown alongside accuracy gains

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `artificial-intelligence` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Evidence balance matches `ICLR` standards (Diagnostic experiments probing representations/mechanisms, scaling curves across model/data sizes, and transparent Reproducibility & Ethics statements.).
- [ ] Manuscript respects `ICLR` length/structure conventions (10 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a sealed `runs/<run-id>/seal_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

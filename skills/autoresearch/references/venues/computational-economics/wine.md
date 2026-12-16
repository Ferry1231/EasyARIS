# Venue Mode Guide: WINE (Conference on Web and Internet Economics) (`WINE`)

> **Venue ID:** `wine` | **Discipline:** [Computational Economics & Game Theory (计算经济学与博弈论)](../../disciplines/computational-economics.md) | **Origin:** Built-in Venue Mode

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 18 main-body pages |
| **Review Model** | `double-blind` |
| **Parent Discipline** | `computational-economics` (Computational Economics & Game Theory) |
| **Core Editorial Focus** | Algorithmic game theory, online/platform markets, equilibrium computation, fair division, ad auctions, and decentralized/blockchain incentives. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Crisp algorithmic or game-theoretic contribution with tight bounds, clean proofs, and clear relevance to digital/platform economies.
- **Evidence & Verification Emphasis:** Tight PoA/competitive ratios, polynomial-time vs. PPAD/NP-hardness boundaries, and clean constructions.
- **Artifact & Reproducibility Expectations:** Complete proofs; optional simulation code.

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** LNCS single-column (~16–18 pages) + appendix; formal definitions, comparison table of known bounds, clean proofs.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Large unexplained gap between upper and lower bounds
- **Risk:** Unverified boundary cases in fair-division/auction proofs
- **Risk:** Unclear improvement over prior AGT work

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `computational-economics` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Evidence balance matches `WINE` standards (Tight PoA/competitive ratios, polynomial-time vs. PPAD/NP-hardness boundaries, and clean constructions.).
- [ ] Manuscript respects `WINE` length/structure conventions (18 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a sealed `runs/<run-id>/seal_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

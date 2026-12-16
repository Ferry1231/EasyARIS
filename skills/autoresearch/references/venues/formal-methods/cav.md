# Venue Mode Guide: CAV (International Conference on Computer Aided Verification) (`CAV`)

> **Venue ID:** `cav` | **Discipline:** [Formal Methods & Automated Reasoning (形式化验证与自动推理)](../../disciplines/formal-methods.md) | **Origin:** Built-in Venue Mode

---

## 1. Venue Profile

| Dimension | Specification |
| :--- | :--- |
| **Venue Type** | `conference` |
| **Typical Main Page Budget** | 18 main-body pages |
| **Review Model** | `double-blind` |
| **Parent Discipline** | `formal-methods` (Formal Methods & Automated Reasoning) |
| **Core Editorial Focus** | Flagship venue for automated verification, SAT/SMT, model checking, neural-network/cyber-physical verification, synthesis, and proof-producing tools. |

---

## 2. Research Design & Acceptance Bar
- **What Wins Acceptance:** Sound, novel verification algorithm or theory validated by an artifact-evaluated tool solving strictly more benchmarks or faster PAR-2 over strong SOTA tools.
- **Evidence & Verification Emphasis:** Ironclad soundness, cactus & scatter plots on standard suites (SMT-LIB/VNN-COMP/SV-COMP), proof/witness generation, and clear algorithmic novelty.
- **Artifact & Reproducibility Expectations:** CAV Artifact Evaluation standard (mandatory for tool papers; strongly expected for algorithmic papers).

## 3. Writing & Presentation Playbook (`WRITE_MODULAR` -> `POLISH_WHOLE`)
- **Manuscript Structure & Pacing:** LNCS single-column (~16–18 pages): Motivation -> Formal Setting -> Algorithm & Soundness/Completeness Proofs -> Experimental Evaluation.
- **Non-Negotiable Formatting Discipline:** Follow `references/paper-pipeline.md` (Unit 0 notation lock -> Unit 1 appendix proofs -> Unit 2 programmatic tables with captions strictly ABOVE tabular + Figure Studio 300 DPI QA -> Unit 3 section-by-section drafting with Title & Abstract LAST -> Unit 4 micro-typography with zero font/margin/negative-`\vspace` hacks).

## 4. Common Rejection Modes to Pre-Empt in `RED_TEAM` & `VERIFY`
- **Risk:** Any uninvestigated wrong-answer / soundness bug
- **Risk:** Benchmark evaluation omits timeouts/PAR-2 or uses tiny handpicked instances
- **Risk:** Missing artifact reproducibility

## 5. Venue-Specific Pre-Release Gate Checklist
- [ ] All mandatory gates of `formal-methods` verified with zero open `blocker` review issues and zero `stale` claims.
- [ ] Evidence balance matches `CAV` standards (Ironclad soundness, cactus & scatter plots on standard suites (SMT-LIB/VNN-COMP/SV-COMP), proof/witness generation, and clear algorithmic novelty.).
- [ ] Manuscript respects `CAV` length/structure conventions (18 main-body pages) without layout hacks.
- [ ] Every number, table, and plot traces to a sealed `runs/<run-id>/seal_manifest.json` or audited proof in `proofs/`.
- [ ] Negative findings, scope boundaries, and AI assistance disclosure are preserved in `release/limitations.md` and `release/disclosure.md`.

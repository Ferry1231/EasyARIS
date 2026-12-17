# Domain Research & Style Guide: Programming Languages & Software Engineering (程序语言与软件工程)

> **#12 · `pl-software-engineering`** | **Origin:** Built-in First-Level Domain

**Role of This Guide:** The agent itself drives scientific discovery, direction scouting, hypothesis formulation, and technical execution. Use this guide strictly to calibrate the **research style, progression discipline, verification rigor, baseline standards, and presentation norms** characteristic of this domain, paired with the selected venue guide below.

---

## 1. Research Style & Typical Artifacts
- **Research & Progression Style:** Operational semantics & type-soundness proofs (Progress/Preservation), compiler optimization/program analysis prototypes, automated testing/fuzzing/repair, and empirical SE evaluations.
- **Illustrative Sub-Directions (`direction-driven` examples):** `类型系统`, `编译器优化`, `静态程序分析`, `模糊测试`, `自动程序修复`, `LLM4SE`, `type systems`, `compiler optimization`, `static analysis`, `fuzzing`
- **Expected Verification Artifacts:**
  - Formal syntax, typing rules & operational semantics (inference rules)
  - Soundness/completeness proofs or mechanized Lean/Coq scripts
  - Real benchmark evaluation (precision/recall, bug count, speedup, false-positive rate)
  - Threats to Validity section & Artifact Evaluation bundle

## 2. Mandatory Domain Verification Gates (Non-Negotiable)
1. For PL/type systems: explicitly state syntax, typing judgments, reduction semantics, and prove soundness (or clearly document unsoundness boundaries).
2. For static analysis / bug finding / repair: report BOTH precision (false positive rate) AND recall/true positives, plus analysis runtime and memory.
3. For fuzzing / testing: run >= 5–10 independent seeds over matched time budgets and apply Mann-Whitney U / Vargha-Delaney A12 tests.
4. Include an explicit Threats to Validity section (internal, external, construct validity).

## 3. Trivial-Baseline & Falsification Protocol (`SCOUT` / `RED_TEAM`)
- Inspect actual false positives and missed bugs qualitatively; never report only aggregate alert counts.
- For compiler optimizations: verify semantic equivalence/zero test-suite miscompilations before reporting speedup.

## 4. Writing & Figure Conventions
- Clean inference-rule figures (mathpartir/TikZ) for PL; clean Motivating Code Example in Section 2.
- Structured RQ1/RQ2/RQ3 evaluation format with explicit Threats to Validity.

## 5. Explicit Scope Boundaries
- Language semantics, compiler/analysis prototypes, and reproducible benchmark suites; never claim zero-day exploits without responsible disclosure.

---

## 6. Supported Target Venue Modes (Conferences & Journals)

Select any venue below (or register a custom venue via `ar_cli.py catalog add-venue`) to calibrate research depth, evidence balance, and manuscript structure. **Literature search is always venue-agnostic:** never restrict retrieval to the chosen target venue — always survey all relevant conferences, peer-reviewed journals, workshops, and preprints (`arXiv`, `OpenReview`, `bioRxiv`, `SSRN`, `IACR ePrint`, etc.) across the internet:

| Venue ID | Conference / Journal | Type | Typical Main Pages | Review Style | Mode Guide |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `fse` | ACM FSE (Foundations of Software Engineering) | `conference` | 20 | `double-blind` | [FSE Guide](../venues/pl-software-engineering/fse.md) |
| `icse` | IEEE/ACM ICSE (International Conference on Software Engineering) | `conference` | 10 | `double-blind` | [ICSE Guide](../venues/pl-software-engineering/icse.md) |
| `pldi` | ACM PLDI (Programming Language Design and Implementation) *(default)* | `conference` | 20 | `double-blind` | [PLDI Guide](../venues/pl-software-engineering/pldi.md) |
| `popl` | ACM POPL (Principles of Programming Languages) | `conference` | 25 | `double-blind` | [POPL Guide](../venues/pl-software-engineering/popl.md) |

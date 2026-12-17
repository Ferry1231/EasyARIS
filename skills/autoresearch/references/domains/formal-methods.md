# Domain Research & Style Guide: Formal Methods & Automated Reasoning (形式化验证与自动推理)

> **#13 · `formal-methods`** | **Origin:** Built-in First-Level Domain

**Role of This Guide:** The agent itself drives scientific discovery, direction scouting, hypothesis formulation, and technical execution. Use this guide strictly to calibrate the **research style, progression discipline, verification rigor, baseline standards, and presentation norms** characteristic of this domain, paired with the selected venue guide below.

---

## 1. Research Style & Typical Artifacts
- **Research & Progression Style:** Decision procedures (SAT/SMT/CHCs), model checking, abstract interpretation, interactive theorem proving, proof-producing solvers, and sound/complete verification algorithms.
- **Illustrative Sub-Directions (`direction-driven` examples):** `SMT求解`, `SAT求解`, `模型检测`, `交互式定理证明`, `神经网络验证`, `smt solving`, `model checking`, `interactive theorem proving`, `neural network verification`
- **Expected Verification Artifacts:**
  - Soundness/completeness/termination proofs (proofs/*.md)
  - Proof-producing solver certificates (DRAT/LRAT/Alethe/Lean)
  - Cactus/quantile & scatter plots over standard benchmark suites (SMT-LIB/SV-COMP)
  - Strict timeout/memory-capped benchmark harness

## 2. Mandatory Domain Verification Gates (Non-Negotiable)
1. Explicitly prove soundness (zero false 'UNSAT'/'SAFE' verdicts!) and clarify completeness/termination boundaries (decidable vs. semi-decision).
2. NEVER ignore a single soundness discrepancy ('wrong answer' / disagreement against reference solver) — treat any soundness bug as a fatal blocker.
3. Benchmark with strict per-instance CPU time & memory caps, reporting solved count, PAR-2 score, timeouts, and memouts cleanly.
4. Independently verify proof certificates whenever claiming UNSAT/safe verification.

## 3. Trivial-Baseline & Falsification Protocol (`SCOUT` / `RED_TEAM`)
- Run differential/fuzz testing on small random formulas/automata against brute-force or reference solvers to catch soundness bugs early.
- Compare against standard flagship engines (Z3, cvc5, CaDiCaL, CPAchecker, etc.) under identical hardware and timeout budgets.

## 4. Writing & Figure Conventions
- Formal transition-system/logic notation, exact algorithm rules/calculi, and standard cactus plots + log-log scatter plots (ours vs. baseline).
- Clear separation of decision-procedure theory from heuristic implementation.

## 5. Explicit Scope Boundaries
- Automated reasoning, formal verification algorithms, proof checking, and benchmark suites runnable locally.

---

## 6. Supported Target Venue Modes (Conferences & Journals)

Select any venue below (or register a custom venue via `ar_cli.py catalog add-venue`) to calibrate research depth, evidence balance, and manuscript structure. **Literature search is always venue-agnostic:** never restrict retrieval to the chosen target venue — always survey all relevant conferences, peer-reviewed journals, workshops, and preprints (`arXiv`, `OpenReview`, `bioRxiv`, `SSRN`, `IACR ePrint`, etc.) across the internet:

| Venue ID | Conference / Journal | Type | Typical Main Pages | Review Style | Mode Guide |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `cav` | CAV (International Conference on Computer Aided Verification) *(default)* | `conference` | 18 | `double-blind` | [CAV Guide](../venues/formal-methods/cav.md) |
| `itp` | ITP (Interactive Theorem Proving) | `conference` | 18 | `double-blind` | [ITP Guide](../venues/formal-methods/itp.md) |
| `lics` | ACM/IEEE LICS (Symposium on Logic in Computer Science) | `conference` | 12 | `double-blind` | [LICS Guide](../venues/formal-methods/lics.md) |
| `tacas` | TACAS (Tools and Algorithms for the Construction and Analysis of Systems) | `conference` | 18 | `double-blind` | [TACAS Guide](../venues/formal-methods/tacas.md) |

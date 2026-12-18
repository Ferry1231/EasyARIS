# Domain Research & Style Guide: Operations Research & Optimization (运筹学与优化)

> **#7 · `operations-research`** | **Origin:** Built-in First-Level Domain

**Role of This Guide:** The agent itself drives scientific discovery, direction scouting, hypothesis formulation, and technical execution. Use this guide strictly to calibrate the **research style, progression discipline, verification rigor, baseline standards, and presentation norms** characteristic of this domain, paired with the selected venue guide below.

---

## 1. Research Style & Typical Artifacts
- **Research & Progression Style:** Mathematical programming formulations (LP/MILP/SDP/conic/DRO), duality & polyhedral/convergence theory, decomposition algorithms, and fixed-accuracy solver benchmarks.
- **Illustrative Sub-Directions (`direction-driven` examples):** `最优传输`, `整数规划`, `分布鲁棒优化`, `随机优化`, `收益管理`, `供应链优化`, `多项式优化`, `optimal transport`, `integer programming`, `distributionally robust optimization`
- **Expected Verification Artifacts:**
  - Exact optimization formulation & duality proofs
  - Strong formulation/cutting-plane/decomposition theory
  - Fixed-accuracy & single-threaded BLAS runtime benchmarks (float64)
  - Reproducible primal/dual gap & wall-clock plot_data

## 2. Mandatory Domain Verification Gates (Non-Negotiable)
1. Verify feasibility, boundedness, and Slater/polyhedral conditions before invoking strong duality.
2. Report primal residual, dual residual, and optimality gap explicitly (never label 1e-5 gap as 'Exact 0.0').
3. Separate structural problem/formulation size from fixed-accuracy wall-clock time (single-threaded BLAS, float64).
4. Benchmark against strong standard formulations/baselines (e.g., standard Big-M/perspective/Benders/ADMM/first-order baselines).

## 3. Trivial-Baseline & Falsification Protocol (`SCOUT` / `RED_TEAM`)
- Check trivial/static policies (myopic, deterministic fluid relaxation, certainty equivalent) in stochastic/dynamic OR problems.
- Test ill-conditioned, degenerate, and boundary instances.

## 4. Writing & Figure Conventions
- Clean aligned mathematical program blocks with explicit index sets and dual variables.
- Performance profiles (Dolan-More) and gap-vs-time / gap-vs-iteration Matplotlib curves with matched tolerances.

## 5. Explicit Scope Boundaries
- Formulation theory, convergence/complexity proofs, and reproducible computational optimization benchmarks within probed local solvers/Python.

---

## 6. Supported Target Venue Modes (Conferences & Journals)

Select any venue below (or register a custom venue via `ar_cli.py catalog add-venue`) to calibrate research depth, evidence balance, and manuscript structure. **Literature search is always venue-agnostic:** never restrict retrieval to the chosen target venue — always survey all relevant conferences, peer-reviewed journals, workshops, and preprints (`arXiv`, `OpenReview`, `bioRxiv`, `SSRN`, `IACR ePrint`, etc.) across the internet:

| Venue ID | Conference / Journal | Type | Typical Main Pages | Review Style | Mode Guide |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `management-science` | Management Science | `journal` | 32 | `single-blind-refereed` | [MS Guide](../venues/operations-research/management-science.md) |
| `mathematical-programming` | Mathematical Programming *(default)* | `journal` | Flexible / Archival | `single-blind-refereed` | [Math. Prog. Guide](../venues/operations-research/mathematical-programming.md) |
| `operations-research` | Operations Research (INFORMS) | `journal` | 32 | `single-blind-refereed` | [OR Guide](../venues/operations-research/operations-research.md) |
| `siam-jopt` | SIAM Journal on Optimization | `journal` | Flexible / Archival | `single-blind-refereed` | [SIOPT Guide](../venues/operations-research/siam-jopt.md) |

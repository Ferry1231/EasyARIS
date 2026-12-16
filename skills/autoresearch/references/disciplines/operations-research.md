# Discipline Mode Guide: Operations Research & Optimization (运筹学与优化)

> **#7 · `operations-research`** | **Origin:** Built-in First-Level Discipline | **Base Integrity Profile:** `ml-theory-ot`

Load this playbook when operating in this discipline. Pair it with the selected target venue guide below for venue-calibrated research design, page budget, and writing tone.

---

## 1. Research Paradigm & Primary Artifacts
- **Core Paradigm:** Mathematical programming formulations (LP/MILP/SDP/conic/DRO), duality & polyhedral/convergence theory, decomposition algorithms, and fixed-accuracy solver benchmarks.
- **Expected Verification Artifacts:**
  - Exact optimization formulation & duality proofs
  - Strong formulation/cutting-plane/decomposition theory
  - Fixed-accuracy & single-threaded BLAS runtime benchmarks (float64)
  - Sealed primal/dual gap & wall-clock plot_data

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

Select any venue below (or register a custom venue via `ar_cli.py catalog add-venue`) to calibrate research depth, proof/experiment balance, and manuscript structure:

| Venue ID | Conference / Journal | Type | Typical Main Pages | Review Style | Mode Guide |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `management-science` | Management Science | `journal` | 32 | `single-blind-refereed` | [MS Guide](../venues/operations-research/management-science.md) |
| `mathematical-programming` | Mathematical Programming *(default)* | `journal` | Flexible / Archival | `single-blind-refereed` | [Math. Prog. Guide](../venues/operations-research/mathematical-programming.md) |
| `operations-research` | Operations Research (INFORMS) | `journal` | 32 | `single-blind-refereed` | [OR Guide](../venues/operations-research/operations-research.md) |
| `siam-jopt` | SIAM Journal on Optimization | `journal` | Flexible / Archival | `single-blind-refereed` | [SIOPT Guide](../venues/operations-research/siam-jopt.md) |

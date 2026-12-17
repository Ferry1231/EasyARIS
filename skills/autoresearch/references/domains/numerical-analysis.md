# Domain Research & Style Guide: Computational Mathematics & Numerical Analysis (计算数学与数值分析)

> **#9 · `numerical-analysis`** | **Origin:** Built-in First-Level Domain

**Role of This Guide:** The agent itself drives scientific discovery, direction scouting, hypothesis formulation, and technical execution. Use this guide strictly to calibrate the **research style, progression discipline, verification rigor, baseline standards, and presentation norms** characteristic of this domain, paired with the selected venue guide below.

---

## 1. Research Style & Typical Artifacts
- **Research & Progression Style:** Discretization schemes (FEM/DG/spectral/FVM), numerical linear algebra & randomized/preconditioned solvers, a priori/a posteriori error bounds, stability analysis, and high-precision convergence benchmarks.
- **Illustrative Sub-Directions (`direction-driven` examples):** `数值偏微分方程`, `数值线性代数`, `随机数值线性代数`, `结构保持积分`, `有限元方法`, `numerical pdes`, `numerical linear algebra`, `randomized nla`, `finite element methods`, `spectral methods`
- **Expected Verification Artifacts:**
  - Stability & convergence-order proofs (Lax-Richtmyer/inf-sup/energy)
  - Mesh/step-size refinement convergence tables (float64)
  - Condition-number & iteration-count scaling benchmarks
  - Work-precision Matplotlib curves (accuracy vs. single-threaded CPU time)

## 2. Mandatory Domain Verification Gates (Non-Negotiable)
1. Enforce IEEE-754 float64 precision (or explicitly analyzed mixed-precision rounding error bounds) and single-threaded BLAS for fair CPU timings.
2. Verify empirical convergence orders across at least 4–5 successive mesh/step refinements (h -> h/2 -> h/4 -> h/8 -> h/16) against theoretical O(h^p) slopes.
3. Check stability conditions (CFL, LBB/inf-sup, coercivity, spectral radius) and conservation/structure-preserving invariants explicitly.
4. Report residual norms, condition numbers, and memory usage alongside wall-clock time.

## 3. Trivial-Baseline & Falsification Protocol (`SCOUT` / `RED_TEAM`)
- Test stiff, high-Peclet, singular, or ill-conditioned benchmark problems where naive schemes oscillate or lose convergence order.
- Compare against strong classical solvers (CG/GMRES+AMG, RK4/BDF, standard Galerkin/DG) at matched target accuracy.

## 4. Writing & Figure Conventions
- Log-log error vs. h (or DOFs) with exact reference slope triangles and work-precision plots.
- Refinement tables showing h, DOFs, L2/H1 error, observed rate, and runtime with captions strictly ABOVE tables.

## 5. Explicit Scope Boundaries
- Mathematical error/stability analysis and reproducible numerical computing benchmarks in local Python/C/Fortran environments.

---

## 6. Supported Target Venue Modes (Conferences & Journals)

Select any venue below (or register a custom venue via `ar_cli.py catalog add-venue`) to calibrate research depth, evidence balance, and manuscript structure. **Literature search is always venue-agnostic:** never restrict retrieval to the chosen target venue — always survey all relevant conferences, peer-reviewed journals, workshops, and preprints (`arXiv`, `OpenReview`, `bioRxiv`, `SSRN`, `IACR ePrint`, etc.) across the internet:

| Venue ID | Conference / Journal | Type | Typical Main Pages | Review Style | Mode Guide |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `math-comp` | Mathematics of Computation | `journal` | Flexible / Archival | `single-blind-refereed` | [Math. Comp. Guide](../venues/numerical-analysis/math-comp.md) |
| `numerische-mathematik` | Numerische Mathematik | `journal` | Flexible / Archival | `single-blind-refereed` | [Numer. Math. Guide](../venues/numerical-analysis/numerische-mathematik.md) |
| `siam-jnum` | SIAM Journal on Numerical Analysis *(default)* | `journal` | Flexible / Archival | `single-blind-refereed` | [SINUM Guide](../venues/numerical-analysis/siam-jnum.md) |
| `siam-sisc` | SIAM Journal on Scientific Computing | `journal` | Flexible / Archival | `single-blind-refereed` | [SISC Guide](../venues/numerical-analysis/siam-sisc.md) |

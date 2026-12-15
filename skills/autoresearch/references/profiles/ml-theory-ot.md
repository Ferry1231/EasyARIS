# Domain Profile: ML Theory, Optimal Transport & Convex/SOS Optimization (`ml-theory-ot`)

Use this profile for statistical learning theory, minimax estimation rates, optimal transport / Wasserstein geometry, polynomial approximation, sum-of-squares (SOS) / semidefinite (SDP) / linear (LP) relaxations, and optimization complexity.

---

## 1. Domain-Specific Guardrails

1. **Same-Class Upper & Lower Bound Enforcement:**
   - Upper bounds (algorithmic or dual certificates) and minimax lower bounds (Le Cam, Assouad, Fano, two-point / fuzzy-hypothesis constructions) MUST operate on the **exact same function class, moment/tail class, support radius, and noise model**.
   - Never compare an upper bound assuming bounded compact support `[-1, 1]` against a lower bound constructed on unbounded sub-Gaussian tails, or vice versa.
2. **Strong Static & Analytical Baseline Check (Mandatory in `SCOUT` and `RED_TEAM`):**
   - Immediately evaluate trivial/static analytical baselines: Jensen's inequality, constant caps, linear/Bernstein/Chebyshev plug-in estimators, empirical risk minimization without fancy regularizers, or simple 1D moment bounds.
   - Any proposed relaxation or estimator must demonstrably improve upon static baselines in the exact stated metric and regime.
3. **Decoupling, Concentration & Regularity Audit:**
   - Explicitly verify independence/decoupling steps, tail conditions (sub-Gaussian vs. sub-exponential vs. finite $p$-th moment), compactness for minimax/Sion duality (`sup inf = inf sup`), and Slater's condition before invoking strong SDP/LP duality.
   - Probe **2-atom / degenerate discrete distributions** and boundary parameters (`r = 2`, `d = 1`, `epsilon -> 0`) in `RED_TEAM` to catch hidden rank or interiority failures.
4. **Strict Separation of Structural Storage vs. Fixed-Accuracy Wall Time:**
   - When comparing polynomial/SOS/LP/Sinkhorn/dual solvers, report **structural representation size** (number of constraints, Gram matrix dimension, support atoms, bit complexity) separately from **fixed-accuracy wall-clock time** (`float64`, single-threaded BLAS `OMP/OPENBLAS/MKL=1`, matched target primal-dual gap `epsilon`).
5. **PGD / Grid Search Is NOT a Global Certificate:**
   - Projected gradient descent, random restarts, or dense grid checks yield at best an **empirical lower bound** on a supremum (or upper bound on an infimum). Label them explicitly as `empirical_observation` (`supported_finite`), never as global optimality proofs.

---

## 2. Mandatory Verification Gates

| Check | Requirement |
| :--- | :--- |
| **Same-Class Audit** | `RED_TEAM` confirms identical class definitions across all upper/lower theorems and baselines. |
| **Duality / Slater Check** | Every invocation of strong duality explicitly verifies strict feasibility (Slater point) or finite-dimensional polyhedrality. |
| **Exact Symbolic / Rational Small-Degree Check** | Check low-degree cases (`r = 2, 3, 4`) with exact `Fraction` or `sympy` arithmetic before generalizing to arbitrary `r`. |
| **Solver Residual Transparency** | Log primal residual, dual residual, and complementarity gap in `metrics.json`; never mask `1e-5` residual as `"Exact 0.0"`. |

---

## 3. Recommended Artifacts & Figures
- **Teaser Figure (TikZ):** 3-panel aligned layout showing (a) geometric gap or dual barrier, (b) Gram/SOS/LP operator decomposition, (c) sharp rate scaling contrast.
- **Quantitative Plots (Matplotlib):** Log-log error vs. degree/sample-size plots with reference slope lines, paired with fixed-accuracy runtime plots reading strictly from sealed `runs/*/plot_data/*.json`.

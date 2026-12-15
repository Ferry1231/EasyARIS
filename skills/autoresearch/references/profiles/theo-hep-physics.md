# Domain Profile: Theoretical & High-Energy Physics (`theo-hep-physics`)

Use this profile for effective field theory (EFT), scattering amplitudes, renormalization group (RG) flow, conformal/integrable/toy field-theoretic models, bootstrap/positivity bounds, and lightweight computational physics (toy lattice, exact diagonalization, or Monte Carlo benchmarks).

---

## 1. Explicit Scope Boundaries

- **In Scope:** Analytical derivations, symbolic algebra (`sympy` or exact rational/polynomial Python scripts), positivity/SDP/LP bootstrap bounds, RG beta-function analysis, numerical PDE/ODE/toy-lattice/Monte Carlo simulations runnable within local CPU/GPU budgets.
- **Explicitly Out of Scope:** Wet-lab experiments, collider/detector hardware control, proprietary experimental raw data access, or unverified claims of new physical discoveries beyond the defined theoretical model.

---

## 2. Mandatory Physics Sanity Gates (Non-Negotiable)

Every analytical formula, amplitude, Lagrangian operator, or numerical simulation MUST pass all applicable sanity gates before clearing `VERIFY`:

1. **Dimensional Analysis & Natural Units Consistency:**
   - Declare unit conventions explicitly (`\hbar = c = 1`, metric signature `(+,-,-,-)` vs. `(-,+,+,+)`, Fourier transform `2\pi` factors, coupling normalizations) in `manuscript/macros.tex` and `plans/PLAN-*.json`.
   - Verify mass dimension of every term in every equation and every coefficient in every expansion.
2. **Symmetry & Invariance Checks:**
   - Check Lorentz / Poincaré invariance (or Galilean / rotational invariance in non-relativistic settings), gauge invariance / BRST invariance, global internal symmetries, and discrete symmetries (`C`, `P`, `T`, crossing symmetry, Bose/Fermi exchange).
3. **Ward Identities, Conservation Laws & Unitarity / Positivity:**
   - Verify on-shell Ward / Slavnov-Taylor identities, current conservation ($\partial_\mu J^\mu = 0$), energy-momentum conservation, optical theorem / partial-wave unitarity, and positivity bounds where applicable.
4. **Known Analytical Limiting Cases:**
   - Explicitly test and verify at least two limiting regimes:
     - Weak-coupling / tree-level / free-field limit (`g -> 0`);
     - Classical limit (`\hbar -> 0`) or non-relativistic limit (`v/c -> 0`);
     - Large-`N`, soft/collinear, high-energy (`s -> \infty`), or low-energy decoupling (`M -> \infty`) limits matching verified literature entries in `literature/ledger.jsonl`.
5. **Independent Symbolic & Numerical Cross-Verification:**
   - Cross-check analytical expressions at multiple non-degenerate kinematic points (using exact rational kinematics or `float64` / arbitrary-precision arithmetic) to catch sign errors, symmetry-factor mistakes (`1/2!`, `1/n!`), and missing `i` or `2\pi` factors.
   - For Monte Carlo / lattice runs: report autocorrelation times, thermalization burn-in, jackknife/bootstrap error bars, and finite-size scaling honestly.

---

## 3. Recommended Artifacts & Figures
- `proofs/conventions.md`: Locked metric signature, normalization factors, Feynman rules, and mass-dimension audit table.
- `src/check_limits_and_symmetries.py`: Deterministic script checking dimensional consistency, symmetry invariance, Ward identities, and numerical evaluation at random rational kinematic points (sealed in `runs/<run-id>/`).
- **Figures:** Clean native TikZ Feynman/duality/RG-flow diagrams (minimal labels, harmonized charcoal math) + decoupled Matplotlib phase-diagram / positivity-region / finite-size scaling plots.

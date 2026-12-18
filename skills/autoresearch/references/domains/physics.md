# Domain Research & Style Guide: Theoretical & Computational Physics (理论与计算物理)

> **#2 · `physics`** | **Origin:** Built-in First-Level Domain

**Role of This Guide:** The agent itself drives scientific discovery, direction scouting, hypothesis formulation, and technical execution. Use this guide strictly to calibrate the **research style, progression discipline, verification rigor, baseline standards, and presentation norms** characteristic of this domain, paired with the selected venue guide below.

---

## 1. Research Style & Typical Artifacts
- **Research & Progression Style:** Analytical/symbolic derivations (EFT, scattering amplitudes, RG flow, many-body/statistical mechanics) paired with symmetry-preserving numerical/toy-lattice/Monte Carlo simulations.
- **Illustrative Sub-Directions (`direction-driven` examples):** `量子信息`, `高能物理`, `凝聚态物理`, `量子多体`, `有效场论`, `散射振幅`, `quantum information`, `high energy physics`, `condensed matter`, `effective field theory`
- **Expected Verification Artifacts:**
  - Locked conventions & unit-dimension audit (proofs/conventions.md)
  - Symbolic/exact-kinematics symmetry & limit checkers
  - Reproducible float64/Monte Carlo simulation data (runs/*/plot_data/)
  - TikZ Feynman/RG/phase diagrams + decoupled Matplotlib scaling plots

## 2. Mandatory Domain Verification Gates (Non-Negotiable)
1. Dimensional analysis & natural unit conventions (hbar=c=1, metric signature, 2pi Fourier factors) locked and verified on every equation.
2. Symmetry invariance checks (Lorentz/Poincare, gauge/BRST, global/discrete C/P/T/crossing) verified analytically or at rational kinematic points.
3. Conservation laws, Ward identities, unitarity/positivity bounds verified.
4. At least two known analytical limits checked (weak-coupling g->0, classical hbar->0, large-N, low-energy decoupling, or exact small-L diagonalization).

## 3. Trivial-Baseline & Falsification Protocol (`SCOUT` / `RED_TEAM`)
- Cross-check all analytical formulas numerically at non-degenerate kinematic points to expose sign, factor-of-2, or symmetry-factor errors.
- For Monte Carlo / lattice / PDE runs: report burn-in, autocorrelation time, jackknife/bootstrap errors, and finite-size/grid convergence.

## 4. Writing & Figure Conventions
- State conventions upfront in Section I/II and never mix metric signatures or normalization factors.
- Clean TikZ Feynman/duality/RG diagrams and publication Matplotlib phase diagrams / finite-size scaling plots with error bars.

## 5. Explicit Scope Boundaries
- Theoretical derivations, symbolic algebra, positivity/bootstrap bounds, and local computational simulations; explicitly excludes wet-lab/collider hardware operation or unverified discovery claims.

---

## 6. Supported Target Venue Modes (Conferences & Journals)

Select any venue below (or register a custom venue via `ar_cli.py catalog add-venue`) to calibrate research depth, evidence balance, and manuscript structure. **Literature search is always venue-agnostic:** never restrict retrieval to the chosen target venue — always survey all relevant conferences, peer-reviewed journals, workshops, and preprints (`arXiv`, `OpenReview`, `bioRxiv`, `SSRN`, `IACR ePrint`, etc.) across the internet:

| Venue ID | Conference / Journal | Type | Typical Main Pages | Review Style | Mode Guide |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `jcp-physics` | Journal of Computational Physics | `journal` | Flexible / Archival | `single-blind-refereed` | [JCP Guide](../venues/physics/jcp-physics.md) |
| `jhep` | Journal of High Energy Physics | `journal` | Flexible / Archival | `single-blind-refereed` | [JHEP Guide](../venues/physics/jhep.md) |
| `prd` | Physical Review D | `journal` | Flexible / Archival | `single-blind-refereed` | [PRD Guide](../venues/physics/prd.md) |
| `prl` | Physical Review Letters *(default)* | `journal` | 5 | `single-blind-refereed` | [PRL Guide](../venues/physics/prl.md) |

# Domain Research & Style Guide: Computational Earth & Space Sciences (计算地球与空间科学)

> **#23 · `earth-space-sciences`** | **Origin:** Built-in First-Level Domain

**Role of This Guide:** The agent itself drives scientific discovery, direction scouting, hypothesis formulation, and technical execution. Use this guide strictly to calibrate the **research style, progression discipline, verification rigor, baseline standards, and presentation norms** characteristic of this domain, paired with the selected venue guide below.

---

## 1. Research Style & Typical Artifacts
- **Research & Progression Style:** Geophysical fluid dynamics / climate / radiative-transfer / N-body / MHD numerical modeling, data assimilation, physics-informed/ML emulators, and multi-scale physical conservation & out-of-sample skill verification.
- **Illustrative Sub-Directions (`direction-driven` examples):** `气候建模`, `气象数值预报`, `地球物理反演`, `天体流体模拟`, `系外行星建模`, `climate modeling`, `weather forecasting`, `astrophysical simulation`, `data assimilation`
- **Expected Verification Artifacts:**
  - Physical conservation & dimensional audit (mass, energy, momentum, enstrophy/PV)
  - Strict temporal / spatial / regime-extrapolation splits (e.g., future-warming / unseen-epoch OOD)
  - Skill-score tables (RMSE, ACC, CRPS, spectral power fidelity) vs. climatology & physics baselines
  - Spatial/spectral/long-rollout stability plot_data

## 2. Mandatory Domain Verification Gates (Non-Negotiable)
1. Verify physical conservation laws (mass, energy, angular momentum, divergence-free fields, positivity of concentrations/densities) and exact SI/CGS/astrophysical unit consistency.
2. NEVER use random temporal splits on weather/climate/astronomical time series — enforce strict chronological / out-of-epoch / out-of-climate-regime splits!
3. For ML emulators / forecasts: test LONG-ROLLOUT stability and high-wavenumber energy spectra (preventing spectral blurring/blow-up), not just 1-step RMSE.
4. Compare against persistence, climatology, and established physics-based numerical solvers (GCM/NWP/MHD/N-body baselines).

## 3. Trivial-Baseline & Falsification Protocol (`SCOUT` / `RED_TEAM`)
- Check physical realism of extremes (tail quantiles, storm intensity, energy spectrum k^-3 / k^-5/3) — low mean RMSE with blurred extremes is a failure!
- Verify grid/resolution sensitivity and ensemble spread-skill calibration (CRPS / spread-error ratio).

## 4. Writing & Figure Conventions
- Explicit Physical Equations, Coordinate System, Units & Grid Resolution table.
- Colorblind-safe diverging/sequential colormaps (NO rainbow/jet!), power-spectra log-log plots, and lead-time skill curves.

## 5. Explicit Scope Boundaries
- Theoretical/computational modeling, idealized geophysical/astrophysical PDEs, and public reanalysis/catalog benchmarks; never fabricate observational data.

---

## 6. Supported Target Venue Modes (Conferences & Journals)

Select any venue below (or register a custom venue via `ar_cli.py catalog add-venue`) to calibrate research depth, evidence balance, and manuscript structure. **Literature search is always venue-agnostic:** never restrict retrieval to the chosen target venue — always survey all relevant conferences, peer-reviewed journals, workshops, and preprints (`arXiv`, `OpenReview`, `bioRxiv`, `SSRN`, `IACR ePrint`, etc.) across the internet:

| Venue ID | Conference / Journal | Type | Typical Main Pages | Review Style | Mode Guide |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `apj` | The Astrophysical Journal | `journal` | 20 | `single-blind-refereed` | [ApJ Guide](../venues/earth-space-sciences/apj.md) |
| `gmd` | Geoscientific Model Development | `journal` | 25 | `open-interactive-review` | [GMD Guide](../venues/earth-space-sciences/gmd.md) |
| `grl` | Geophysical Research Letters | `journal` | 12 | `single-blind-refereed` | [GRL Guide](../venues/earth-space-sciences/grl.md) |
| `james` | Journal of Advances in Modeling Earth Systems *(default)* | `journal` | 25 | `single-blind-refereed` | [JAMES Guide](../venues/earth-space-sciences/james.md) |

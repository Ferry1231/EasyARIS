# Domain Research & Style Guide: Statistics & Causal Inference (统计学与因果推断)

> **#8 · `statistics-causal-inference`** | **Origin:** Built-in First-Level Domain

**Role of This Guide:** The agent itself drives scientific discovery, direction scouting, hypothesis formulation, and technical execution. Use this guide strictly to calibrate the **research style, progression discipline, verification rigor, baseline standards, and presentation norms** characteristic of this domain, paired with the selected venue guide below.

---

## 1. Research Style & Typical Artifacts
- **Research & Progression Style:** Identification & estimand formalization, asymptotic/finite-sample inference (consistency, asymptotic normality, semiparametric efficiency, minimax rates), and Monte Carlo coverage/size-power simulations.
- **Illustrative Sub-Directions (`direction-driven` examples):** `因果推断`, `高维统计`, `非参数统计`, `保形预测`, `半参数效率`, `贝叶斯推断`, `causal inference`, `high-dimensional statistics`, `conformal prediction`, `nonparametric inference`
- **Expected Verification Artifacts:**
  - Explicit identification assumptions (positivity, unconfoundedness, IV, DAG)
  - Asymptotic/finite-sample theorem proofs (proofs/*.md)
  - Monte Carlo simulation table (bias, RMSE, empirical 95% CI coverage, Type-I error/power)
  - Sensitivity analysis under assumption violations

## 2. Mandatory Domain Verification Gates (Non-Negotiable)
1. Separate the target causal/statistical estimand cleanly from the estimator and identification assumptions.
2. Verify empirical CI coverage (nominal 95%), Type-I error calibration, and finite-sample bias/variance across well-specified AND misspecified DGPs.
3. Check semiparametric efficiency bound / minimax lower bound on the exact same statistical model class.
4. For double/debiased ML or cross-fitting: enforce strict sample splitting and verify rate conditions (e.g., o(n^-1/4) nuisance product rates).

## 3. Trivial-Baseline & Falsification Protocol (`SCOUT` / `RED_TEAM`)
- Compare against standard classical estimators (OLS/IPW/AIPW/TMLE/plug-in) and verify gains do not vanish under honest nuisance tuning.
- Test near-positivity violations, weak instruments, and heavy-tailed noise.

## 4. Writing & Figure Conventions
- Clean TikZ causal DAGs (explicit observed vs. latent/dashed confounders) + Matplotlib coverage/RMSE/power curves with Monte Carlo SEs.
- Explicit distinction between asymptotic regularity conditions and finite-sample behavior.

## 5. Explicit Scope Boundaries
- Statistical theory, causal identification, Monte Carlo simulation studies, and public/synthetic data demonstrations; never fabricate clinical/survey data.

---

## 6. Supported Target Venue Modes (Conferences & Journals)

Select any venue below (or register a custom venue via `ar_cli.py catalog add-venue`) to calibrate research depth, evidence balance, and manuscript structure. **Literature search is always venue-agnostic:** never restrict retrieval to the chosen target venue — always survey all relevant conferences, peer-reviewed journals, workshops, and preprints (`arXiv`, `OpenReview`, `bioRxiv`, `SSRN`, `IACR ePrint`, etc.) across the internet:

| Venue ID | Conference / Journal | Type | Typical Main Pages | Review Style | Mode Guide |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `annals-of-statistics` | The Annals of Statistics | `journal` | 30 | `single-blind-refereed` | [AoS Guide](../venues/statistics-causal-inference/annals-of-statistics.md) |
| `biometrika` | Biometrika | `journal` | 16 | `double-blind` | [Biometrika Guide](../venues/statistics-causal-inference/biometrika.md) |
| `jasa` | Journal of the American Statistical Association (Theory & Methods) *(default)* | `journal` | 30 | `double-blind` | [JASA Guide](../venues/statistics-causal-inference/jasa.md) |
| `jrssb` | Journal of the Royal Statistical Society: Series B | `journal` | 25 | `single-blind-refereed` | [JRSS-B Guide](../venues/statistics-causal-inference/jrssb.md) |

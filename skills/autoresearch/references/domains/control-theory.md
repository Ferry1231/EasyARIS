# Domain Research & Style Guide: Control Theory (控制理论)

> **#11 · `control-theory`** | **Origin:** Built-in First-Level Domain

**Role of This Guide:** The agent itself drives scientific discovery, direction scouting, hypothesis formulation, and technical execution. Use this guide strictly to calibrate the **research style, progression discipline, verification rigor, baseline standards, and presentation norms** characteristic of this domain, paired with the selected venue guide below.

---

## 1. Research Style & Typical Artifacts
- **Research & Progression Style:** Dynamical system stability (Lyapunov/ISS/small-gain), robust/optimal/stochastic control (LQR/H-infinity/MPC/CBF), non-asymptotic system identification & learning-based control, and continuous/discrete-time ODE simulations.
- **Illustrative Sub-Directions (`direction-driven` examples):** `模型预测控制`, `鲁棒控制`, `安全关键控制`, `学习控制`, `多智能体控制`, `model predictive control`, `robust control`, `control barrier functions`, `learning-based control`
- **Expected Verification Artifacts:**
  - Lyapunov / recursive-feasibility / stability proofs (proofs/*.md)
  - LMI/SDP feasibility or Riccati verification scripts
  - Closed-loop state/input/constraint/disturbance trajectory plot_data
  - TikZ feedback block diagrams + Matplotlib phase/time-series plots

## 2. Mandatory Domain Verification Gates (Non-Negotiable)
1. State exact system dynamics (continuous vs. discrete time, linear vs. nonlinear, state/input constraints, bounded disturbance set).
2. Verify stability (asymptotic/exponential/ISS), recursive feasibility (for MPC), and forward invariance (for CBF) analytically — finite trajectories never prove stability.
3. Check controllability/stabilizability/observability/detectability hypotheses explicitly.
4. Test closed-loop controllers under worst-case disturbances, parameter mismatch, and saturation limits.

## 3. Trivial-Baseline & Falsification Protocol (`SCOUT` / `RED_TEAM`)
- Compare against classical strong controllers (LQR/LQG, tube MPC, standard H-infinity, PID) under identical disturbance and actuator limits.
- Probe unstable open-loop plants and boundary initial conditions near constraint edges.

## 4. Writing & Figure Conventions
- Clean TikZ closed-loop control block diagrams + Matplotlib state/input plots showing explicit constraint bounds (dashed lines) and Lyapunov decay.
- Clear separation of offline synthesis cost vs. online real-time control computation cost.

## 5. Explicit Scope Boundaries
- Control-theoretic proofs, LMI/MPC synthesis, and ODE/discrete-time simulations; excludes physical plant/actuator deployment without human safety sign-off.

---

## 6. Supported Target Venue Modes (Conferences & Journals)

Select any venue below (or register a custom venue via `ar_cli.py catalog add-venue`) to calibrate research depth, evidence balance, and manuscript structure. **Literature search is always venue-agnostic:** never restrict retrieval to the chosen target venue — always survey all relevant conferences, peer-reviewed journals, workshops, and preprints (`arXiv`, `OpenReview`, `bioRxiv`, `SSRN`, `IACR ePrint`, etc.) across the internet:

| Venue ID | Conference / Journal | Type | Typical Main Pages | Review Style | Mode Guide |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `automatica` | Automatica | `journal` | 14 | `single-blind-refereed` | [Automatica Guide](../venues/control-theory/automatica.md) |
| `cdc` | IEEE CDC (Conference on Decision and Control) | `conference` | 6 | `single-blind-refereed` | [CDC Guide](../venues/control-theory/cdc.md) |
| `ieee-tac` | IEEE Transactions on Automatic Control *(default)* | `journal` | 16 | `single-blind-refereed` | [IEEE TAC Guide](../venues/control-theory/ieee-tac.md) |
| `siam-jco` | SIAM Journal on Control and Optimization | `journal` | Flexible / Archival | `single-blind-refereed` | [SICON Guide](../venues/control-theory/siam-jco.md) |

# Discipline Mode Guide: Control Theory (控制理论)

> **#11 · `control-theory`** | **Origin:** Built-in First-Level Discipline | **Base Integrity Profile:** `ml-theory-ot`

Load this playbook when operating in this discipline. Pair it with the selected target venue guide below for venue-calibrated research design, page budget, and writing tone.

---

## 1. Research Paradigm & Primary Artifacts
- **Core Paradigm:** Dynamical system stability (Lyapunov/ISS/small-gain), robust/optimal/stochastic control (LQR/H-infinity/MPC/CBF), non-asymptotic system identification & learning-based control, and continuous/discrete-time ODE simulations.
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

Select any venue below (or register a custom venue via `ar_cli.py catalog add-venue`) to calibrate research depth, proof/experiment balance, and manuscript structure:

| Venue ID | Conference / Journal | Type | Typical Main Pages | Review Style | Mode Guide |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `automatica` | Automatica | `journal` | 14 | `single-blind-refereed` | [Automatica Guide](../venues/control-theory/automatica.md) |
| `cdc` | IEEE CDC (Conference on Decision and Control) | `conference` | 6 | `single-blind-refereed` | [CDC Guide](../venues/control-theory/cdc.md) |
| `ieee-tac` | IEEE Transactions on Automatic Control *(default)* | `journal` | 16 | `single-blind-refereed` | [IEEE TAC Guide](../venues/control-theory/ieee-tac.md) |
| `siam-jco` | SIAM Journal on Control and Optimization | `journal` | Flexible / Archival | `single-blind-refereed` | [SICON Guide](../venues/control-theory/siam-jco.md) |

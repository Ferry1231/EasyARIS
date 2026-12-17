# Domain Research & Style Guide: Robotics & Engineering Simulation (机器人与工程仿真)

> **#22 · `robotics-engineering`** | **Origin:** Built-in First-Level Domain

**Role of This Guide:** The agent itself drives scientific discovery, direction scouting, hypothesis formulation, and technical execution. Use this guide strictly to calibrate the **research style, progression discipline, verification rigor, baseline standards, and presentation norms** characteristic of this domain, paired with the selected venue guide below.

---

## 1. Research Style & Typical Artifacts
- **Research & Progression Style:** Motion/trajectory planning, SLAM/state estimation, robot control & reinforcement/imitation learning, contact-rich dynamics simulation, and safety/real-time feasibility verification.
- **Illustrative Sub-Directions (`direction-driven` examples):** `运动规划`, `SLAM定位建图`, `灵巧操作`, `足式运动控制`, `自动驾驶规划`, `motion planning`, `slam`, `dexterous manipulation`, `legged locomotion`
- **Expected Verification Artifacts:**
  - Kinematics/dynamics/collision-safety formalization
  - Multi-seed physics-simulation benchmark suite with success rate & control frequency
  - Sim-to-real gap / domain-randomization & perturbation robustness tests
  - Clear separation of simulation vs. physical hardware claims

## 2. Mandatory Domain Verification Gates (Non-Negotiable)
1. Report exact success rate denominators (e.g., 47/50 trials), collision/safety violation counts, path/tracking error, and online control loop latency (Hz / ms).
2. NEVER claim physical real-robot validation unless real physical hardware experiments were actually performed by the user; label local sandbox runs strictly as simulation.
3. Test out-of-distribution disturbances (mass/friction perturbations, sensor noise, unseen obstacle layouts) across multiple fixed seeds.
4. Compare against strong classical robotics baselines (RRT*/BIT*, MPC/iLQR, EKF/factor-graph SLAM, Diffusion Policy/PPO) under identical sensing & compute.

## 3. Trivial-Baseline & Falsification Protocol (`SCOUT` / `RED_TEAM`)
- Verify real-time feasibility: check whether planning/inference latency fits the claimed control frequency (e.g., <= 10–50 ms).
- Include explicit failure-mode breakdown (timeout, collision, kinematic singularity, slip/drop).

## 4. Writing & Figure Conventions
- Clean TikZ kinematic/planning/control pipeline diagram + Matplotlib trajectory/safety-margin/success-rate plots with error bars.
- Explicit Table of Simulation Physics Parameters (timestep, friction, sensor noise, control rate).

## 5. Explicit Scope Boundaries
- Robotics algorithms, planning, estimation, control theory, and physics simulations; explicitly excludes direct unauthorized physical robot actuation.

---

## 6. Supported Target Venue Modes (Conferences & Journals)

Select any venue below (or register a custom venue via `ar_cli.py catalog add-venue`) to calibrate research depth, evidence balance, and manuscript structure. **Literature search is always venue-agnostic:** never restrict retrieval to the chosen target venue — always survey all relevant conferences, peer-reviewed journals, workshops, and preprints (`arXiv`, `OpenReview`, `bioRxiv`, `SSRN`, `IACR ePrint`, etc.) across the internet:

| Venue ID | Conference / Journal | Type | Typical Main Pages | Review Style | Mode Guide |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `icra` | IEEE ICRA (International Conference on Robotics and Automation) | `conference` | 6 | `single-blind-refereed` | [ICRA Guide](../venues/robotics-engineering/icra.md) |
| `ieee-tro` | IEEE Transactions on Robotics | `journal` | 16 | `single-blind-refereed` | [IEEE T-RO Guide](../venues/robotics-engineering/ieee-tro.md) |
| `ijrr` | The International Journal of Robotics Research | `journal` | 25 | `single-blind-refereed` | [IJRR Guide](../venues/robotics-engineering/ijrr.md) |
| `rss` | RSS (Robotics: Science and Systems) *(default)* | `conference` | 8 | `double-blind` | [RSS Guide](../venues/robotics-engineering/rss.md) |

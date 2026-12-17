# Domain Research & Style Guide: Computational Economics & Game Theory (计算经济学与博弈论)

> **#15 · `computational-economics`** | **Origin:** Built-in First-Level Domain

**Role of This Guide:** The agent itself drives scientific discovery, direction scouting, hypothesis formulation, and technical execution. Use this guide strictly to calibrate the **research style, progression discipline, verification rigor, baseline standards, and presentation norms** characteristic of this domain, paired with the selected venue guide below.

---

## 1. Research Style & Typical Artifacts
- **Research & Progression Style:** Mechanism design (IC/IR/budget-balance), equilibrium computation & complexity (Nash/CCE/PPAD), price of anarchy, fair division, online matching/pricing, and no-regret learning in games.
- **Illustrative Sub-Directions (`direction-driven` examples):** `机制设计`, `拍卖理论`, `算法博弈论`, `公平分配`, `匹配市场`, `mechanism design`, `auction theory`, `algorithmic game theory`, `fair division`, `matching markets`
- **Expected Verification Artifacts:**
  - Exact IC/IR/equilibrium/PoA/approximation proofs (proofs/*.md)
  - Tightness examples (worst-case game instances matching bounds)
  - Equilibrium / mechanism simulation plot_data
  - Clean TikZ payoff/game/market diagrams

## 2. Mandatory Domain Verification Gates (Non-Negotiable)
1. Verify Incentive Compatibility (DSIC vs. BIC), Individual Rationality (ex-post vs. interim), and feasibility/budget balance explicitly for every mechanism.
2. Distinguish equilibrium concepts strictly (pure Nash, mixed Nash, correlated, coarse correlated, Bayes-Nash, Stackelberg).
3. Check simple/static mechanisms (posted price, Myerson/VCG, uniform random, greedy matching) as mandatory baselines.
4. Provide concrete tightness/lower-bound instances matching upper bounds on the exact same valuation/information class.

## 3. Trivial-Baseline & Falsification Protocol (`SCOUT` / `RED_TEAM`)
- Test 2-agent / 2-item / 2-type discrete instances in RED_TEAM to catch hidden IC deviations or non-monotonic allocation rules.
- Verify whether revenue/welfare gains rely on hidden prior knowledge denied to prior-free baselines.

## 4. Writing & Figure Conventions
- Explicit Model & Solution Concept table; crisp worked 2-player examples illuminating the mechanism or lower bound.
- Clear separation of strategic/incentive guarantees from computational complexity.

## 5. Explicit Scope Boundaries
- Economic theory, algorithmic game theory, mechanism design, and computational market simulations.

---

## 6. Supported Target Venue Modes (Conferences & Journals)

Select any venue below (or register a custom venue via `ar_cli.py catalog add-venue`) to calibrate research depth, evidence balance, and manuscript structure. **Literature search is always venue-agnostic:** never restrict retrieval to the chosen target venue — always survey all relevant conferences, peer-reviewed journals, workshops, and preprints (`arXiv`, `OpenReview`, `bioRxiv`, `SSRN`, `IACR ePrint`, etc.) across the internet:

| Venue ID | Conference / Journal | Type | Typical Main Pages | Review Style | Mode Guide |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `acm-ec` | ACM EC (Conference on Economics and Computation) *(default)* | `conference` | 18 | `double-blind` | [ACM EC Guide](../venues/computational-economics/acm-ec.md) |
| `econometrica` | Econometrica | `journal` | 40 | `single-blind-refereed` | [Econometrica Guide](../venues/computational-economics/econometrica.md) |
| `games-econ-behavior` | Games and Economic Behavior | `journal` | Flexible / Archival | `single-blind-refereed` | [GEB Guide](../venues/computational-economics/games-econ-behavior.md) |
| `wine` | WINE (Conference on Web and Internet Economics) | `conference` | 18 | `double-blind` | [WINE Guide](../venues/computational-economics/wine.md) |

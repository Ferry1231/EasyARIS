# Domain Research & Style Guide: Algorithms & Learning Theory (算法与学习理论)

> **#6 · `algorithms-learning-theory`** | **Origin:** Built-in First-Level Domain

**Role of This Guide:** The agent itself drives scientific discovery, direction scouting, hypothesis formulation, and technical execution. Use this guide strictly to calibrate the **research style, progression discipline, verification rigor, baseline standards, and presentation norms** characteristic of this domain, paired with the selected venue guide below.

---

## 1. Research Style & Typical Artifacts
- **Research & Progression Style:** Tight upper and matching minimax/hardness lower bounds, algorithmic complexity, sample/regret complexity, concentration, and SOS/SDP/LP relaxations.
- **Illustrative Sub-Directions (`direction-driven` examples):** `在线学习`, `统计学习理论`, `近似算法`, `流式算法`, `高维统计理论`, `多臂老虎机`, `online learning`, `statistical learning theory`, `approximation algorithms`, `streaming algorithms`
- **Expected Verification Artifacts:**
  - Complete proofs of upper & lower bounds (proofs/*.md)
  - Exact small-instance / symbolic constant checks
  - Same-class comparison table against prior bounds
  - Clean TikZ reduction/hierarchy diagrams

## 2. Mandatory Domain Verification Gates (Non-Negotiable)
1. Upper bounds and lower bounds MUST apply to the exact same model class, regularity class, oracle model, and noise/support assumptions.
2. Every concentration, decoupling, martingale, or strong-duality (Slater/Sion) step explicitly verified.
3. Check trivial/static analytical baselines (Jensen, empirical plug-in, uniform exploration, greedy) before claiming optimality.
4. Explicitly track logarithmic factors, dimension dependence, and constant regimes.

## 3. Trivial-Baseline & Falsification Protocol (`SCOUT` / `RED_TEAM`)
- Probe 2-atom / 2-point Le Cam constructions and boundary parameters (d=1, r=2, eps->0) in RED_TEAM to expose loose or broken bounds.
- Never substitute numerical grid/PGD checks for a universal theorem.

## 4. Writing & Figure Conventions
- Comparison Table in Section 1 explicitly contrasting Prior Work vs. Ours on Assumptions, Upper Bound, Lower Bound, and Runtime.
- Proof overview / technical intuition section preceding full proofs (main text or appendix).

## 5. Explicit Scope Boundaries
- Theoretical algorithm design, complexity, and learning-theoretic bounds; optional small numerical checks serve only as sanity illustrations.

---

## 6. Supported Target Venue Modes (Conferences & Journals)

Select any venue below (or register a custom venue via `ar_cli.py catalog add-venue`) to calibrate research depth, evidence balance, and manuscript structure. **Literature search is always venue-agnostic:** never restrict retrieval to the chosen target venue — always survey all relevant conferences, peer-reviewed journals, workshops, and preprints (`arXiv`, `OpenReview`, `bioRxiv`, `SSRN`, `IACR ePrint`, etc.) across the internet:

| Venue ID | Conference / Journal | Type | Typical Main Pages | Review Style | Mode Guide |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `colt` | COLT (Conference on Learning Theory) *(default)* | `conference` | 12 | `double-blind` | [COLT Guide](../venues/algorithms-learning-theory/colt.md) |
| `focs` | IEEE FOCS (Symposium on Foundations of Computer Science) | `conference` | 10 | `double-blind` | [FOCS Guide](../venues/algorithms-learning-theory/focs.md) |
| `soda` | ACM-SIAM SODA (Symposium on Discrete Algorithms) | `conference` | 10 | `double-blind` | [SODA Guide](../venues/algorithms-learning-theory/soda.md) |
| `stoc` | ACM STOC (Symposium on Theory of Computing) | `conference` | 10 | `double-blind` | [STOC Guide](../venues/algorithms-learning-theory/stoc.md) |

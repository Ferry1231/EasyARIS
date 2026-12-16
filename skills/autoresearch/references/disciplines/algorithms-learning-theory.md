# Discipline Mode Guide: Algorithms & Learning Theory (算法与学习理论)

> **#6 · `algorithms-learning-theory`** | **Origin:** Built-in First-Level Discipline | **Base Integrity Profile:** `ml-theory-ot`

Load this playbook when operating in this discipline. Pair it with the selected target venue guide below for venue-calibrated research design, page budget, and writing tone.

---

## 1. Research Paradigm & Primary Artifacts
- **Core Paradigm:** Tight upper and matching minimax/hardness lower bounds, algorithmic complexity, sample/regret complexity, concentration, and SOS/SDP/LP relaxations.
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

Select any venue below (or register a custom venue via `ar_cli.py catalog add-venue`) to calibrate research depth, proof/experiment balance, and manuscript structure:

| Venue ID | Conference / Journal | Type | Typical Main Pages | Review Style | Mode Guide |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `colt` | COLT (Conference on Learning Theory) *(default)* | `conference` | 12 | `double-blind` | [COLT Guide](../venues/algorithms-learning-theory/colt.md) |
| `focs` | IEEE FOCS (Symposium on Foundations of Computer Science) | `conference` | 10 | `double-blind` | [FOCS Guide](../venues/algorithms-learning-theory/focs.md) |
| `soda` | ACM-SIAM SODA (Symposium on Discrete Algorithms) | `conference` | 10 | `double-blind` | [SODA Guide](../venues/algorithms-learning-theory/soda.md) |
| `stoc` | ACM STOC (Symposium on Theory of Computing) | `conference` | 10 | `double-blind` | [STOC Guide](../venues/algorithms-learning-theory/stoc.md) |

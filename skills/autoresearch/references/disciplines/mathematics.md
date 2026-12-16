# Discipline Mode Guide: Mathematics (数学)

> **#1 · `mathematics`** | **Origin:** Built-in First-Level Discipline | **Base Integrity Profile:** `math-combinatorics`

Load this playbook when operating in this discipline. Pair it with the selected target venue guide below for venue-calibrated research design, page budget, and writing tone.

---

## 1. Research Paradigm & Primary Artifacts
- **Core Paradigm:** Deductive theorem proving, exact structural classification, sharp extremal bounds, and computer-assisted exact rational/formal certificates.
- **Expected Verification Artifacts:**
  - Line-by-line complete proofs (proofs/*.md)
  - Zero-solver exact rational/integer certificate replay (python3 -S)
  - Lean/Coq/Isabelle formal proof scripts (optional)
  - Small-n exhaustive counterexample search

## 2. Mandatory Domain Verification Gates (Non-Negotiable)
1. Every theorem/proposition/lemma MUST have complete line-by-line proof audit with explicit quantifiers, ambient space, and edge cases (n=1,2, boundary cases).
2. Floating-point solver outputs (SDP/LP) NEVER qualify as deductive proofs; convert to exact rational/integer certificates or keep as conjectured/supported_finite.
3. Compare against verified_full_text prior theorems using identical definitions, normalizations, and asymptotic regimes.
4. Test every claimed extremal bound against known tight constructions (blow-ups, Cayley/Paley graphs, boundary polynomials).

## 3. Trivial-Baseline & Falsification Protocol (`SCOUT` / `RED_TEAM`)
- Attempt to construct smallest concrete counterexamples (small n, degenerate dimensions, boundary parameters) before investing in full proof.
- Check classical trivial bounds (Cauchy-Schwarz, Jensen, union bound, Pigeonhole) to verify strict improvement.

## 4. Writing & Figure Conventions
- Theorem-Lemma-Proof architecture with zero informal hand-waving ('clearly', 'trivial to verify' forbidden without explicit justification).
- Self-contained notation table and explicit statement of all hypotheses inside every theorem block.
- Figures restricted to clean native TikZ geometric/combinatorial constructions or commutative diagrams matching manuscript typography.

## 5. Explicit Scope Boundaries
- Purely deductive and exact computational mathematics; numerical evidence supports conjectures only and never upgrades a conjecture to a theorem.

---

## 6. Supported Target Venue Modes (Conferences & Journals)

Select any venue below (or register a custom venue via `ar_cli.py catalog add-venue`) to calibrate research depth, proof/experiment balance, and manuscript structure:

| Venue ID | Conference / Journal | Type | Typical Main Pages | Review Style | Mode Guide |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `advances-in-mathematics` | Advances in Mathematics *(default)* | `journal` | Flexible / Archival | `single-blind-refereed` | [Adv. Math. Guide](../venues/mathematics/advances-in-mathematics.md) |
| `annals-of-mathematics` | Annals of Mathematics | `journal` | Flexible / Archival | `single-blind-refereed` | [Annals Guide](../venues/mathematics/annals-of-mathematics.md) |
| `inventiones` | Inventiones Mathematicae | `journal` | Flexible / Archival | `single-blind-refereed` | [Inventiones Guide](../venues/mathematics/inventiones.md) |
| `jams` | Journal of the American Mathematical Society | `journal` | Flexible / Archival | `single-blind-refereed` | [JAMS Guide](../venues/mathematics/jams.md) |

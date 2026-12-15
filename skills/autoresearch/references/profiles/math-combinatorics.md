# Domain Profile: Mathematics & Extremal Combinatorics (`math-combinatorics`)

Use this profile for extremal graph/hypergraph theory, Turán density bounds, Ramsey/Sidorenko/flag-algebra problems, discrete geometry, and exact algebraic/combinatorial certificates.

---

## 1. Domain-Specific Guardrails

1. **Exact Definition Alignment Against Literature Records:**
   - Before claiming any improvement over a published bound, verify exact normalizations (`\binom{n}{k}` vs. `n^k`, induced vs. non-induced subgraph densities, labeled vs. unlabeled counts, asymptotic vs. exact finite-`n` thresholds) against `verified_full_text` entries in `literature/ledger.jsonl`.
2. **Floating-Point SDP Outputs Are NEVER Proofs:**
   - Numerical SDP/LP solutions (e.g., flag-algebra Gram matrices from CSDP/SDPA/Clarabel/SCS) have floating-point error and primal/dual feasibility tolerances. A floating-point solver output confers at most `experimental_status: "supported_finite"`, NEVER `theory_status: "formally_checked"`.
3. **Zero-Solver Exact Rational / Integer Certificate Replay:**
   - Convert floating-point Gram matrices or dual multipliers into **exact rational (`fractions.Fraction`) or exact integer certificates** (via rational rounding + exact PSD Cholesky/LDL^T or Sylvester minor verification in $\mathbb{Q}$, plus exact slack positivity checks).
   - Ship a standalone, zero-dependency Python verifier script runnable under `python3 -S` (stdlib only, no solver required) that replays the certificate and verifies exact inequalities bit-for-bit.
4. **Symmetry & Isomorphism Reduction Audit:**
   - Whenever exploiting automorphism groups, invariant subspaces, or canonical labeling to compress flag tables or linear programs, independently test the unreduced small-`n` brute-force table against the symmetry-reduced multiplication table (`n` small enough for exhaustive check).

---

## 2. Mandatory Verification Gates

| Check | Requirement |
| :--- | :--- |
| **Small-`n` Exact Exhaustive Sanity** | Test every extremal conjecture and formula on exact small instances (`n = 2, 3, 4, 5, ...`) before attempting asymptotic proofs. |
| **Tightness / Construction Match** | Check whether known extremal constructions (blow-ups, iterated blow-ups, Cayley/Paley graphs, finite projective planes) match the upper bound or expose a gap. |
| **Exact Rational Certificate Replay** | `python3 -S src/verify_certificate.py` exits `0`, prints exact rational bound `p/q`, verifies exact PSD decomposition (`M = L D L^T` with all `D_ii >= 0` in `Fraction`), and matches sealed `metrics.json`. |
| **Asymptotic Error Terms** | Track explicit `O(1/n)` or finite-`n` blow-up error terms; never drop lower-order terms silently when stating exact finite-`n` theorems. |

---

## 3. Recommended Artifacts & Figures
- `proofs/certificate_spec.md`: Exact flag basis, multiplication table conventions, and rational rounding proof.
- `runs/<run-id>/certificate.json`: Exact numerator/denominator rational matrices (sealed with SHA-256).
- **Figures:** Native TikZ extremal graph/hypergraph construction diagrams (minimal clean vertices/edges, clear bipartition shading) + decoupled Matplotlib convergence/slack spectra if comparing hierarchy levels.

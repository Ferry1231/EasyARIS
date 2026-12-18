# Handoff Packet: `independent_verifier` (Round 2)

- **Project:** `smoke-bernstein-vs-sos` | **Domain:** `ml-theory-ot` | **Venue:** `generic-preprint` | **State:** `STOP`
- **Packet ID:** `r02_independent_verifier` | **Blind Review Isolation:** `True`
- **Literature Search Scope:** `all_venues_and_preprints` (target venue sets rigor & formatting ONLY; always cover all relevant conferences, journals, and preprints)
- **Active Mode Guides:** _none_

## Mandate
Act strictly as an adversarial, counterexample-first technical referee. Do NOT issue simulated acceptance scores or venue-tier predictions. Audit ONLY the claims, definitions, proof artifacts, literature coverage (must be venue-agnostic across conferences, journals, and preprints), and raw experiment metrics below.

## Claims Ledger Snapshot
- **ASM-001** (`assumption`, v1, theory=`not_applicable`, exp=`not_applicable`, promo=`assumption`, stale=`False`): Domain is [-1, 1] with t = (x + 1)/2 in [0, 1], target polynomial f(x) = x^2 = (2t - 1)^2, and integer relaxation degree r >= 2.
- **CLM-001** (`theorem`, v1, theory=`formally_checked`, exp=`supported_finite`, promo=`theorem`, stale=`False`): Under ASM-001, the exact degree-r Bernstein lower bound for f(x)=x^2 on [-1,1] satisfies gamma_Bern(r) = -1/(r-1) for even r >= 2 and gamma_Bern(r) = -1/r for odd r >= 3.
- **CLM-002** (`theorem`, v1, theory=`formally_checked`, exp=`supported_finite`, promo=`theorem`, stale=`False`): Under ASM-001, the degree-2 SOS relaxation attains exact zero gap gamma_SOS(2) - f* = 0 via rank-1 PSD Gram matrix Q = [[0, 0], [0, 1]] >= 0.

## Experiment Runs & Raw Metrics
- **`run_001_exact_rational`** (status=`completed` | cmd=`python3 -S src/verify_bernstein_vs_sos.py --r-max 50 --out-dir runs/run_001_exact_rational`) | metrics=`{"all_polynomial_identities_exact": true, "degrees_checked": 49, "even_r10_gap_exact": "-1/9", "even_r2_gap_exact": "-1", "even_r4_gap_exact": "-1/3", "even_r50_gap_exact": "-1/49", "odd_r3_gap_exact": "-1/3", "r_max": 50, "r_min": 2, "sos_r2_gap_exact": "0", "sos_r2_identity_exact": true, "sos_r2_psd_verified": true}`

## Literature Ledger Snapshot
- `lorentz1986bernstein` (1986) [Chelsea Publishing]: Bernstein Polynomials [status=`verified_metadata_only`]
- `lasserre2001global` (2001) [SIAM Journal on Optimization]: Global Optimization with Polynomials and the Problem of Moments [status=`verified_metadata_only`]

## Referenced Artifacts
- `proofs/clm_001_bernstein_gap.md` | exists=`True` | size_bytes=`3060`
- `proofs/clm_002_sos_exact.md` | exists=`True` | size_bytes=`1886`
- `runs/run_001_exact_rational/run_manifest.json` | exists=`True` | size_bytes=`758`

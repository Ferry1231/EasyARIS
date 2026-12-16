# Handoff Packet: `independent_verifier` (Round 2)

- **Project:** `smoke-bernstein-vs-sos` | **Profile:** `ml-theory-ot` | **State:** `VERIFY`
- **Blind Review Isolation:** `True`

## Mandate
Act strictly as an adversarial, counterexample-first technical referee. Do NOT issue simulated acceptance scores or venue-tier predictions. Audit ONLY the claims, definitions, proof artifacts, and raw sealed metrics below.

## Claims Ledger Snapshot
- **ASM-001** (`assumption`, v1, theory=`not_applicable`, exp=`not_applicable`, promo=`assumption`, stale=`False`): Domain is [-1, 1] with t = (x + 1)/2 in [0, 1], target polynomial f(x) = x^2 = (2t - 1)^2, and integer relaxation degree r >= 2.
- **CLM-001** (`theorem`, v1, theory=`formally_checked`, exp=`supported_finite`, promo=`theorem`, stale=`False`): Under ASM-001, the exact degree-r Bernstein lower bound for f(x)=x^2 on [-1,1] satisfies gamma_Bern(r) = -1/(r-1) for even r >= 2 and gamma_Bern(r) = -1/r for odd r >= 3.
- **CLM-002** (`theorem`, v1, theory=`formally_checked`, exp=`supported_finite`, promo=`theorem`, stale=`False`): Under ASM-001, the degree-2 SOS relaxation attains exact zero gap gamma_SOS(2) - f* = 0 via rank-1 PSD Gram matrix Q = [[0, 0], [0, 1]] >= 0.

## Sealed Runs & Raw Verified Metrics
- **`run_001_exact_rational`** | `bundle_sha256=e6f14e3934e1e5b9dd9c7559cbca95a80f53a3db1ccaaf59087e3df7bd8db824` | metrics=`{"all_polynomial_identities_exact": true, "degrees_checked": 49, "even_r10_gap_exact": "-1/9", "even_r2_gap_exact": "-1", "even_r4_gap_exact": "-1/3", "even_r50_gap_exact": "-1/49", "odd_r3_gap_exact": "-1/3", "r_max": 50, "r_min": 2, "sos_r2_gap_exact": "0", "sos_r2_identity_exact": true, "sos_r2_psd_verified": true}`

## Literature Ledger Snapshot
- `lorentz1986bernstein` (1986): Bernstein Polynomials [status=`verified_metadata_only`]
- `lasserre2001global` (2001): Global Optimization with Polynomials and the Problem of Moments [status=`verified_metadata_only`]

## Artifact SHA-256 Digests
- `proofs/clm_001_bernstein_gap.md` | exists=`True` | sha256=`32f4ee524cdd8fbcaa2cdf5f8b472136927b5227e7b7767b7c6b5acc51cfa368`
- `proofs/clm_002_sos_exact.md` | exists=`True` | sha256=`865ec2d33d1573e4a91c6e03aaf395b4b4a775311be539f97b70067f8c129c7b`
- `runs/run_001_exact_rational/seal_manifest.json` | exists=`True` | sha256=`7b927adbf8f06e32cb2a3c22adee1bfcbb8672c230a634bb88db96d5af4848e0`

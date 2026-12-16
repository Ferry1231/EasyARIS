# Offline Replay Fixture: Negative Gate & Honest Claim Downgrade

This fixture simulates a realistic research pivot where an ambitious second-order rate claim (`CLM-002`) fails empirical and counterexample checks, while a review artifact contains an open `blocker` issue alongside a prohibited `"simulated_score": "Strong Accept / Oral"` hype field.

## What This Fixture Demonstrates
1. `state_manager.py` **hard-blocks** transitioning from `DECIDE` -> `WRITE_MODULAR` while `ISS-001` is open and `CLM-002` is promoted as a `theorem` without a verified proof (ignoring the simulated `"Oral"` score completely).
2. Only after `CLM-002` is honestly downgraded to `theory_status: "refuted"`, `allowed_in_manuscript_as: "negative_result"`, and `ISS-001` is closed as `wontfix_downgraded` does the gate clear — while preserving the negative result in `release/limitations.md` and `release/claim_evidence.md`.

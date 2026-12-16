# Research Integrity, Human Oversight & AI Disclosure Policy

**English** | [Chinese](zh/research-integrity.md)

Automated research tools are useful only if they **raise** rather than lower scientific rigor. This document specifies the non-negotiable integrity boundaries built into both the skill prompts and the deterministic Python toolkit (`skills/autoresearch/scripts/`).

---

## 1. Six Unbreakable Scientific Integrity Laws

1. **Zero Fabrication:** Never invent citations, arXiv IDs, solver runs, proofs, runtime measurements, or token costs. Every citation used in `manuscript/` must be registered in `literature/ledger.jsonl` (`verified_full_text` required for theorem-level comparisons). Missing token/cost telemetry must be recorded as `"unknown"`, never faked as `0`.
2. **Simulated Scores Cannot Override Hard Gates:** LLM-generated ratings (`"Strong Accept"`, `"Oral"`, `"8.5/10"`) are stripped by `handoff_builder.py` and strictly ignored by `state_manager.py`. Transitions into `WRITE_MODULAR` and `PACKAGE` are gated solely on deterministic checks: zero open `blocker` issues, zero `stale` claims, verified `theory_status` + `proof_artifacts` for deductive claims, and intact SHA-256 run seals.
3. **Immutable Experimental Archives:** Every completed run under `runs/<run-id>/` is sealed via `ar_cli.py seal create` into a `seal_manifest.json` storing SHA-256 hashes, file sizes, and modification timestamps. `archive_sealer.py` refuses to overwrite existing seals and fails with a non-zero exit code upon any file tampering, deletion, or unexpected insertion.
4. **Honest Negative Results & Stale Propagation:** Refuted conjectures, failed baseline comparisons, and narrowed assumptions are never buried. Updating an upstream assumption version or marking a claim `refuted`/`failed` triggers automatic transitive staleness propagation across the claim dependency DAG (`ar_cli.py validate --propagate-stale`). Honest negative-result bundles (`bundle_status: "negative_result"`) and budget-exhaustion bundles (`bundle_status: "incomplete_budget_stop"`) are first-class release outputs.
5. **No Unauthorized Submission or Data Leakage:** The skill NEVER submits manuscripts to conferences, journals, or arXiv, never uploads private datasets, and never pushes external changes without explicit human authorization.
6. **Honest Compatibility Claims:** Third-party host support is labeled verified only after live local testing (see [compatibility.md](compatibility.md)).

---

## 2. Three Human Oversight Modes

| Mode | Human Checkpoints | Best For |
| :--- | :--- | :--- |
| `guided` | Pauses for human approval after `SELECT`, before major pivots, and before `PACKAGE`. | High-stakes theory/papers where the researcher actively co-steers direction. |
| `review-on-demand` *(default)* | Runs autonomously while writing concise `checkpoints/CP_*.md` summaries after `SELECT`, `SPECIFY`, `VERIFY`, and `PACKAGE`. | Everyday research: interrupt or steer at any milestone without micro-managing. |
| `autonomous` | Runs end-to-end inside strict `max_rounds`, `max_wall_seconds`, and `max_execution_runs` budgets; stops gracefully on exhaustion or blockers. | Overnight exploration (e.g., Antigravity `/goal`) bounded by deterministic guardrails. |

---

## 3. Mandatory AI Disclosure Artifact

Every `ar_cli.py release` run automatically generates `release/disclosure.md` documenting:
- Host/model used and oversight mode;
- Deterministic safeguards enforced (ledger audit, archive seals, blind review isolation);
- Full claim-to-evidence traceability (`release/claim_evidence.md`);
- Explicit confirmation that human authors bear final responsibility before any external publication.

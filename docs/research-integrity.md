# Research Integrity, Human Oversight & AI Disclosure Policy

**English** | [Chinese](zh/research-integrity.md)

Automated research tools are useful only if they **raise** rather than lower scientific rigor. This document specifies the core integrity safeguards built into both the skill instructions and the local Python verification toolkit (`skills/autoresearch/scripts/`).

---

## 1. Six Core Scientific Integrity Principles

1. **No Fabrication & Venue-Blind Global Literature Coverage:** Never invent citations, arXiv IDs, solver runs, proofs, runtime measurements, or usage costs. Every citation used in `manuscript/` must be recorded in `literature/ledger.jsonl` (`verified_full_text` required for theorem-level comparisons, audited along three axes: metadata existence, full-text access, and exact claim support). EasyARIS physically separates venue-free `Research Context` (`literature/context/research_context.json`) from quarantined `Venue Context` (`literature/context/venue_context.json`), generates a leakage-checked standalone retrieval prompt (`literature/search/retrieval_brief.md` via `easyaris lit brief`), and defers loading target venue guides until Stage-2 alignment. Both `literature_engine.py` (`easyaris lit audit`), `ledger_validator.py`, and `review_revision_engine.py` compute quantitative Venue Bias indices (`R_target`, `R_largest`, `H_venue`, and query venue-name leak rate) plus versioned novelty staleness (`easyaris lit update-spec`) so retrieval stays cross-disciplinary and continuously updated. Unavailable usage or cost telemetry must be recorded as `"unknown"`, never faked as `0`.
2. **Simulated Scores Cannot Override Verification Gates:** LLM-generated ratings (`"Strong Accept"`, `"Oral"`, `"8.5/10"`) are stripped by `handoff_builder.py` and strictly ignored by `state_manager.py`. Transitions into `WRITE_MODULAR` and `PACKAGE` are gated solely on deterministic checks: zero open `blocker` issues, zero `stale` claims, verified `theory_status` + `proof_artifacts` for deductive claims, and complete recorded experiment runs.
3. **Reproducible Experiment Run Records:** Every completed run under `runs/<run-id>/` is logged via `ar_cli.py run record` into a `run_manifest.json` storing the exact command, script path, random seeds, exit status, and output inventory (`metrics.json` and `plot_data/`). `run_recorder.py` prevents accidental overwriting of existing manifests and exits non-zero if recorded outputs are missing or contain malformed JSON.
4. **Honest Negative Results & Stale Propagation:** Refuted conjectures, failed baseline comparisons, and narrowed assumptions are never hidden. Updating an upstream assumption version or marking a claim `refuted`/`failed` triggers automatic transitive staleness propagation across the claim dependency DAG (`ar_cli.py validate --propagate-stale`). Honest negative-result bundles (`bundle_status: "negative_result"`) and budget-stop bundles (`bundle_status: "incomplete_budget_stop"`) are treated as first-class research outputs alongside verified drafts.
5. **No Unauthorized Submission or Data Leakage:** The skill NEVER submits manuscripts to conferences, journals, or arXiv, never uploads private datasets, and never pushes external changes without explicit human authorization.
6. **Honest Compatibility Labeling:** Third-party software compatibility is marked live-verified only after actual local testing (see [compatibility.md](compatibility.md)).

---

## 2. Three Human Oversight Modes

| Mode | Human Checkpoints | Best For |
| :--- | :--- | :--- |
| `guided` | Pauses for human approval after `SELECT`, before major pivots, and before `PACKAGE`. | High-stakes theory or papers where the researcher actively steers direction. |
| `review-on-demand` *(default)* | Runs autonomously while writing concise `process/checkpoints/CP_*.md` summaries after `SELECT`, `SPECIFY`, `VERIFY`, and `PACKAGE`. | Everyday research: inspect or intervene at any milestone without constant manual input. |
| `autonomous` | Runs end-to-end inside strict `max_rounds`, `max_wall_seconds`, and `max_execution_runs` budgets; stops cleanly on exhaustion or blockers. | Overnight exploration (e.g., Antigravity `/goal`) bounded by automated verification checks. |

---

## 3. Mandatory AI Disclosure File

Every `easyaris pack` / `ar_cli.py release` run automatically generates `release/reports/disclosure.md` documenting:
- AI software and model used, plus the active oversight mode;
- Automated safeguards enforced (citation/claim verification, reproducible run records, blind review isolation, workspace hygiene);
- Full claim-to-evidence traceability (`release/reports/claim_evidence.md`);
- Explicit confirmation that human authors bear final scientific responsibility before any external publication.

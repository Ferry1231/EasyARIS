---
name: autoresearch
description: Run an automated or semi-automated scientific research workflow from one sentence across 24 domains and 97 venues — auto-inferring entry, oversight, and progression modes, auto-customizing unlisted domains or venues, and enforcing proof auditing, reproducible runs, blind review, TikZ/Matplotlib figures, and modular LaTeX writing.
---

# AutoResearch: Subscription-Based Auditable Research Workflow

Run an end-to-end, deterministic, and scientifically honest research workflow from a **single sentence** — guided by **24 first-level domain style guides**, **97 conference/journal guides**, and **automatic custom domain/venue setup** — all the way to verified artifacts or an honest negative/budget-stop report, without extra API bills or fabricated review scores.

The **agent drives inquiry, ideation, and execution**. **Quarantine `Venue Context` (`references/venues/*`) until Stage-2 `SELECT`** — during `SCOUT`, run venue-blind retrieval strictly from `process/literature/search/retrieval_brief.md` (`easyaris lit brief`) across all disciplines, venues, and preprints. Load only active-phase references.

---

## 1. One-Sentence Entry & Three Mode Dimensions

**Never force the user to fill out a configuration form.** One natural sentence (EN or ZH) is enough:
> *"Help me conduct research in artificial intelligence targeting NeurIPS."* / *"Work in the LLM inference systems direction targeting OSDI."* / *"Use sparse sum-of-squares certificates to improve extremal hypergraph Turan density bounds targeting JAMS."*

Run `ar_cli.py infer --prompt "..."` (or `ar_cli.py init --workspace <dir> --prompt "..."`) to auto-infer all three mode dimensions plus domain and target venue, report the setup in 2–3 lines, and start immediately:

1. **Research Starting Point (`entry_mode`) — Four Levels (`Domain -> Direction -> Topic -> Idea`):**
   - `domain-driven`: Broad first-level domain -> explore Directions & Topics via venue-blind search across all communities & preprints.
   - `direction-driven`: Specific sub-field / direction -> map 3–6 well-scoped open Topics inside that direction.
   - `topic-driven`: Concrete research problem -> formulate and test 2–4 competing Ideas solving that exact topic.
   - `idea-driven`: Concrete proposed method/proof -> run venue-blind novelty & simple-baseline checks directly on the user's idea, then move to `SPECIFY` -> `RED_TEAM`.
2. **Human Oversight Mode (`mode`, default: `review-on-demand`):**
   - `guided`: Pause for approval after `SELECT`, before major pivots/pruning, and prior to `PACKAGE`.
   - `review-on-demand`: Run autonomously while writing concise `process/checkpoints/CP_*.md` milestones after `SELECT`, `SPECIFY`, `VERIFY`, and `PACKAGE`.
   - `autonomous`: Run end-to-end inside preset budgets (`max_rounds`, `max_wall_seconds`, `max_execution_runs`); stop cleanly on budget exhaustion, missing permissions, or external blockers.
3. **Idea Progression Strategy (`progression_mode`):**
   - `focused` *(default for `idea-driven`)*: Lock 1 research branch and investigate it in depth end-to-end.
   - `multi-candidate` *(default for `topic-driven`)*: Explore multiple branches (`ar_cli.py track ...`) and prune weaker/refuted ones by early objective evidence.
   - `adaptive` *(default for `domain-driven` / `direction-driven`)*: Explore multiple candidates early, score objectively, then concentrate budget onto the winner (`track focus`).
   - `portfolio`: Maintain multiple independent projects under `process/planning/tracks/<track-id>/` with isolated ledgers, run records, and release bundles (`track init-subproject`).

### Automatic Setup for Unlisted Domains & Venues

If the prompt specifies a domain outside the 24 built-in domains (e.g., *Precision Agriculture*, *Astrobiology*) or a venue outside the 97 built-in venues (e.g., *AAAI*, *CoRL*), `ar_cli.py init --prompt "..."` detects `domain_in_catalog: false` / `venue_in_catalog: false`, generates tailored JSON specs plus `.md` guides in `<workspace>/.autoresearch/custom_registry/`, and links them in `.autoresearch/state.json`. Before leaving `INIT`, enrich any auto-created custom domain guide (defer custom venue guide refinement until Stage-2 `SELECT` so `SCOUT` stays venue-blind).

---

## 2. Immediate Bootstrap: Infer, Clean Layout v2.0, `.venv` & Template

Run `<skill_dir>/scripts/ar_cli.py` (or `easyaris`) immediately during `INIT`:

```bash
# 1. One-sentence init: clean Layout v2.0, split Research/Venue contexts, retrieval_brief.md & .venv
python3 <skill_dir>/scripts/ar_cli.py init \
  --workspace ./research_workspace \
  --prompt "Research KV cache compression targeting ICML using ./icml2026.zip template" \
  --auto-setup-venv

# 2. Standalone .venv setup, template binding, or venue-blind retrieval brief
python3 <skill_dir>/scripts/ar_cli.py setup-env --workspace ./research_workspace
python3 <skill_dir>/scripts/ar_cli.py template apply --workspace ./research_workspace --source ./icml2026.zip
python3 <skill_dir>/scripts/ar_cli.py lit brief --workspace ./research_workspace --role standalone_retrieval
```

**Zero-Friction Permission & Fallback Policy:**
- **Semantic routing fallback:** Override explicitly via `--domain` / `--venue` / `--template` if needed.
- **Tier 1 (Automatic):** Missing Python packages (`numpy`, `scipy`, `matplotlib`, `pytest`, domain solvers, `pypdfium2`) auto-install **only inside `<workspace>/.venv`** without touching global Python. Prefer `<workspace>/.venv/bin/python`.
- **Tier 2 (Ask Once):** Never run `sudo`, `apt`, `brew`, `winget`, TeX Live/Tectonic installs, or remote template URL downloads (`--allow-network`) silently. Present the plan once; if declined or offline, continue with graceful fallback.

**Standardized Layout v2.0 Hygiene:** Every workspace exposes only **6 clean top-level folders** (`manuscript/`, `src/`, `experiments/`, `proofs/`, `process/`, `release/`) plus `README.md`, `research.yaml`, and hidden `.autoresearch/` (`state.json`, `events.jsonl`, `environment.json`, `scratch/`). **NEVER create `tmp/`, `plot_data/`, loose logs/scripts, or flat legacy folders at the workspace root** (put scratch under `.autoresearch/scratch/` and plot data under `experiments/runs/<id>/plot_data/`). Legacy v1.0 workspaces remain supported and migrate safely via `easyaris tidy`.

---

## 3. Eleven-Stage Research Routing Table

Advance strictly through valid transitions enforced by `scripts/state_manager.py`. Read [references/workflow-state-machine.md](references/workflow-state-machine.md) for backtracking and checkpoints.

| # | State | Core Objective | Required Artifacts & CLI Actions | Next / Backtrack Targets |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `INIT` | Infer modes, probe tools, split `Research`/`Venue` contexts, build Layout v2.0 & `retrieval_brief.md`. | `.autoresearch/{state,environment}.json`, `research_context.json`, `retrieval_brief.md` | `SCOUT`, `STOP` |
| 2 | `SCOUT` | **Venue-blind** 12D retrieval & cross-domain novelty audit from `retrieval_brief.md` (**do NOT load venue guides**). | `process/literature/{search,ledger.jsonl}`, `easyaris lit audit`, `process/planning/topics/` | `SELECT`, `STOP` |
| 3 | `SELECT` | Stage-1 pure scientific ranking; **Stage-2 loads quarantined `Venue Context`** (`Venue Analyst`) for alignment & pruning. | `easyaris track score/prune/focus`, `process/verification/decisions/`, `process/checkpoints/` | `SPECIFY`, `SCOUT`, `STOP` |
| 4 | `SPECIFY` | Lock exact definitions, quantifiers, assumptions, baselines, falsification plan; refresh lit if spec shifts. | `process/planning/plans/PLAN-*.json`, `process/verification/claims/ledger.jsonl`, `easyaris lit update-spec` | `RED_TEAM`, `SELECT`, `SCOUT`, `STOP` |
| 5 | `RED_TEAM` | Run parallel multi-persona blind critique (`standard`=3, `deep`=4) on plan & definitions. | `easyaris handoff panel`, `handoff aggregate`, `REV-*.json` | `EXECUTE`, `SPECIFY`, `SCOUT`, `DECIDE`, `STOP` |
| 6 | `EXECUTE` | Develop proofs and run reproducible experiments with decoupled `plot_data/` inside `experiments/runs/`. | `proofs/*`, `src/*`, `experiments/runs/<run-id>/*`, `easyaris run record`, `easyaris tidy --check` | `VERIFY`, `DECIDE`, `STOP` |
| 7 | `VERIFY` | Independent proof/code/metric verification, 3-way citation check, parallel panel audit. | `easyaris check`, `run check`, `handoff panel`, `REV-*.json` | `DECIDE`, `EXECUTE`, `STOP` |
| 8 | `DECIDE` | Evaluate gates `G0`–`G6`; proceed, revise, narrow scope, pivot, or stop honestly. | `process/verification/decisions/DEC-*.json`, `ar_cli.py state transition` | `WRITE_MODULAR`, `EXECUTE`, `SPECIFY`, `SCOUT`, `PACKAGE`, `STOP` |
| 9 | `WRITE_MODULAR` | Draft & audit proofs first, tables/figures next, main sections one by one. | `manuscript/*`, `easyaris fig-render` (QA in `.autoresearch/scratch/`), 300 DPI inspection | `POLISH_WHOLE`, `VERIFY`, `DECIDE`, `STOP` |
| 10 | `POLISH_WHOLE` | Whole-paper typography, venue page-budget fit, LaTeX lint, claim-evidence sync. | `easyaris audit`, `manuscript/claim_evidence.md`, `easyaris tidy --clean-build` | `PACKAGE`, `WRITE_MODULAR`, `DECIDE`, `STOP` |
| 11 | `PACKAGE` / `STOP` | Tidy workspace & assemble standardized `release/{paper,code,proofs,results,reports}` + portable ZIP. | `easyaris pack --tidy`, `release/manifest.json`, final checkpoint | Terminal (`STOP`) |

### Strict Verification Gates Enforced in Code

`scripts/state_manager.py` blocks transitions into `WRITE_MODULAR` or `PACKAGE` whenever:
- Any review issue in `process/review/reviews/*.json` has `severity == "blocker"` and `status == "open"`.
- Any claim in `process/verification/claims/ledger.jsonl` is marked `stale: true` (or out of sync with upstream assumptions).
- Any claim promoted as `theorem`/`proposition`/`lemma`/`corollary` lacks verified `theory_status` (`argument_reviewed` or `formally_checked`) or lacks `proof_artifacts`.
- Any recorded experiment run fails `run check` completeness or JSON metric validation.

---

## 4. On-Demand Reference Map

Load **only** the file for the active phase plus the active domain guide (`references/domains/<domain_id>.md`). **NEVER load `references/venues/<domain_id>/<venue_id>.md` during `INIT` or `SCOUT`** — defer it until Stage-2 `SELECT`.

| Entering Phase / Need | Read ONLY This File |
| :--- | :--- |
| 4 research starting points, 3-axis mode matrix, 24-domain index, custom mode setup | [references/usage-modes.md](references/usage-modes.md) |
| Standardized Layout v2.0 tree, placement contract, hygiene prohibitions & one-click `tidy`/`pack` | [references/workspace-organization.md](references/workspace-organization.md) |
| Venue-blind retrieval protocol, 12D research space, isolation tiers (`L0`–`L3`), bias metrics & refresh | [references/literature/search-protocol.md](references/literature/search-protocol.md) |
| 8 modular literature & novelty role briefs (`Search Planner` -> `Venue Analyst`) | [references/literature/role-briefs.md](references/literature/role-briefs.md) |
| Active domain style guide (starter compass, not a literature whitelist) | `references/domains/<domain_id>.md` |
| Active target venue guide (**Stage-2 `SELECT` / `SPECIFY` / `WRITE` ONLY**) | `references/venues/<domain_id>/<venue_id>.md` |
| State transitions, backtracking, checkpoints, budget wrap-up | [references/workflow-state-machine.md](references/workflow-state-machine.md) |
| Structured handoff schemas, parallel persona panels & blind-review isolation | [references/handoff-protocol.md](references/handoff-protocol.md) |
| Gate definitions `G0`–`G7` & theory vs. experimental claim statuses | [references/quality-gates.md](references/quality-gates.md) |
| Core workflow roles & parallel multi-persona reviewer temperaments | [references/role-prompts.md](references/role-prompts.md) |
| TikZ diagrams, Matplotlib decoupled plotting, 300 DPI QA loop | [references/figure-studio.md](references/figure-studio.md) |
| Section-by-section drafting, proof-first order, micro-typography | [references/paper-pipeline.md](references/paper-pipeline.md) |
| Parallel peer-review panels, 3-mode whole-project revision & 5-round loop | [references/review-revision-loop.md](references/review-revision-loop.md) |

Starter templates live under `assets/templates/` and `assets/templates/literature/`.

---

## 5. Six Core Scientific Integrity Principles

1. **Challenge every claim & separate novelty from venue.** Never invent citations, arXiv IDs, theorems, proofs, runs or timings. Cite verified `process/literature/ledger.jsonl` entries only (`verified_full_text` for theorem/quantitative comparisons). Answer *What has been done?* venue-blind before Stage-2 venue alignment.
2. **Try to falsify first.** Precommit failure criteria. Probe edge cases and test the strongest recent baselines under matched budgets. Simulated scores never count as evidence or override `G0`–`G7`.
3. **Reproducible Experiment Run Logs & Clean Workspace:** Record every run under `experiments/runs/<run-id>/` via `easyaris run record` (command, script, seeds, exit code, raw `metrics.json` / `plot_data/`). Keep prior runs intact, keep scratch inside `.autoresearch/scratch/`, and run `easyaris tidy --check` before delivery.
4. **Parallel Multi-Persona Blind Review:** Before `RED_TEAM`, `VERIFY`, `peer-review`, or novelty checks, build parallel stripped persona packets (`handoff panel` / `peer-review` / `lit brief --role novelty_reviewer`). Run distinct dispositions concurrently in L2/L3 isolation (disclose L0 honestly), preserve unique blockers without averaging, and never let deterministic pre-audit alone certify `pass` or converge a loop early.
5. **Report failures & propagate staleness honestly.** Preserve counterexamples, failed baselines, and pruned branches. When assumptions/methods change, run `easyaris check --propagate-stale` and `easyaris lit update-spec` to mark stale claims and novelty verdicts.
6. **Explicit Human Authorization for External Actions:** Never auto-submit manuscripts, leak private data/credentials, or claim unverified third-party software tests.

---

## 6. Concise CLI (`easyaris` or `<skill_dir>/scripts/ar_cli.py`)

Inside a workspace (`.autoresearch/state.json` or legacy `state.json` auto-detected), `-w <dir>` is optional:

```bash
# Venue-blind literature retrieval brief, bias audit & incremental spec refresh
easyaris lit brief --role standalone_retrieval --mode scout
easyaris lit brief --role novelty_reviewer --mode adversarial
easyaris lit audit && easyaris lit update-spec --trigger assumption_change --summary "Relaxed boundedness"

# Parameters, inner/outer parallel persona reviews & 5-round loop
easyaris config --review-rounds 5 --review-panel standard --max-rounds 15 --mode guided
easyaris handoff panel --role critical_reviewer --round 1 && easyaris handoff aggregate --files ...
easyaris report && easyaris peer-review --panel deep
easyaris revise --mode internal           # or external-prompt / external --file rev.md
easyaris review-loop start --rounds 5     # record panel via `review-loop record-panel`, then `continue` or `stop`

# Validate, record runs, organize messy folders, and package deliverables
easyaris check && easyaris tracks
easyaris run record --run-dir ./experiments/runs/run_001 --command "python3 src/eval.py --seed 42" --seed 42
easyaris tidy --check && easyaris tidy --clean-build
easyaris pack --tidy
```

Answer global novelty venue-blind first; calibrate baselines, rigor, and writing to the target venue second.

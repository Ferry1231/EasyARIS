---
name: autoresearch
description: Run an automated or semi-automated scientific research workflow from one sentence across 24 domains and 97 venues — auto-inferring entry, oversight, and progression modes, auto-customizing unlisted domains or venues, and enforcing proof auditing, reproducible runs, blind review, TikZ/Matplotlib figures, and modular LaTeX writing.
---

# AutoResearch: Subscription-Based Auditable Research Workflow

Run an end-to-end, deterministic, and scientifically honest research workflow from a **single sentence** — guided by **24 first-level domain style guides**, **97 conference/journal guides**, and **automatic custom domain/venue setup** — all the way to verified artifacts or an honest negative/budget-stop report, without extra API bills or fabricated review scores.

The **agent drives inquiry, ideation, and execution**. **Quarantine `Venue Context` (`references/venues/*`) until Stage-2 `SELECT`** — during `SCOUT`, run venue-blind retrieval strictly from `literature/search/retrieval_brief.md` (`easyaris lit brief`) across all disciplines, venues, and preprints. Load only active-phase references.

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
   - `review-on-demand`: Run autonomously while writing concise `checkpoints/CP_*.md` milestones after `SELECT`, `SPECIFY`, `VERIFY`, and `PACKAGE`.
   - `autonomous`: Run end-to-end inside preset budgets (`max_rounds`, `max_wall_seconds`, `max_execution_runs`); stop cleanly on budget exhaustion, missing permissions, or external blockers.
3. **Idea Progression Strategy (`progression_mode`):**
   - `focused` *(default for `idea-driven`)*: Lock 1 research branch and investigate it in depth end-to-end.
   - `multi-candidate` *(default for `topic-driven`)*: Explore multiple branches (`ar_cli.py track ...`) and prune weaker/refuted ones by early objective evidence.
   - `adaptive` *(default for `domain-driven` / `direction-driven`)*: Explore multiple candidates early, score objectively, then concentrate budget onto the winner (`track focus`).
   - `portfolio`: Maintain multiple independent projects under `tracks/<track-id>/` with isolated ledgers, run records, and release bundles (`track init-subproject`).

### Automatic Setup for Unlisted Domains & Venues

If the prompt specifies a domain outside the 24 built-in domains (e.g., *Precision Agriculture*, *Astrobiology*) or a venue outside the 97 built-in venues (e.g., *AAAI*, *CoRL*), `ar_cli.py init --prompt "..."` detects `domain_in_catalog: false` / `venue_in_catalog: false`, generates tailored JSON specs plus `.md` guides in `<workspace>/.autoresearch/custom_registry/`, and links them in `state.json["mode_guides"]`. Before leaving `INIT`, enrich any auto-created custom domain guide (defer custom venue guide refinement until Stage-2 `SELECT` so `SCOUT` stays venue-blind).

---

## 2. Immediate Bootstrap: Infer, Context Split, `.venv` & Template

Run `<skill_dir>/scripts/ar_cli.py` (or `easyaris`) immediately during `INIT`:

```bash
# 1. One-sentence init: infer modes, split Research/Venue contexts, build retrieval_brief.md, probe & setup .venv
python3 <skill_dir>/scripts/ar_cli.py init \
  --workspace ./research_workspace \
  --prompt "Research KV cache compression targeting ICML using ./icml2026.zip template" \
  --auto-setup-venv

# 2. Standalone workspace .venv setup, template binding, or venue-blind retrieval brief
python3 <skill_dir>/scripts/ar_cli.py setup-env --workspace ./research_workspace
python3 <skill_dir>/scripts/ar_cli.py template apply --workspace ./research_workspace --source ./icml2026.zip
python3 <skill_dir>/scripts/ar_cli.py lit brief --workspace ./research_workspace --role standalone_retrieval
```

**Zero-Friction Permission & Fallback Policy:**
- **Semantic routing fallback:** Override explicitly via `--domain` / `--venue` / `--template` if needed.
- **Tier 1 (Automatic):** Missing Python packages (`numpy`, `scipy`, `matplotlib`, `pytest`, domain solvers, `pypdfium2`) auto-install **only inside `<workspace>/.venv`** without touching global Python. Prefer `<workspace>/.venv/bin/python`.
- **Tier 2 (Ask Once):** Never run `sudo`, `apt`, `brew`, `winget`, TeX Live/Tectonic installs, or remote template URL downloads (`--allow-network`) silently. Present the plan once; if declined or offline, continue with graceful fallback.

Every workspace persists state in `state.json`, branches in `tracks/tracks.json`, logs in `events.jsonl`, venue-free `literature/context/research_context.json`, and quarantined `literature/context/venue_context.json`.

---

## 3. Eleven-Stage Research Routing Table

Advance strictly through valid transitions enforced by `scripts/state_manager.py`. Read [references/workflow-state-machine.md](references/workflow-state-machine.md) for backtracking and checkpoints.

| # | State | Core Objective | Required Artifacts & CLI Actions | Next / Backtrack Targets |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `INIT` | Infer modes, probe tools, split `Research`/`Venue` contexts, generate `retrieval_brief.md`, lock budgets. | `environment_capabilities.json`, `research_context.json`, `retrieval_brief.md`, `state.json` | `SCOUT`, `STOP` |
| 2 | `SCOUT` | **Venue-blind** 12D retrieval & cross-domain novelty audit from `retrieval_brief.md` (**do NOT load venue guides**). | `research_space.json`, `literature/ledger.jsonl`, `easyaris lit audit`, `topics/candidates.json` | `SELECT`, `STOP` |
| 3 | `SELECT` | Stage-1 pure scientific ranking; **Stage-2 loads quarantined `Venue Context`** (`Venue Analyst`) for alignment & pruning. | `ar_cli.py track score/prune/focus`, `decisions/DEC_*.json`, `checkpoints/CP_*.md` | `SPECIFY`, `SCOUT`, `STOP` |
| 4 | `SPECIFY` | Lock exact definitions, quantifiers, assumptions, baselines, falsification plan; refresh lit if spec shifts. | `plans/PLAN-*.json`, `claims/ledger.jsonl`, `easyaris lit update-spec` | `RED_TEAM`, `SELECT`, `SCOUT`, `STOP` |
| 5 | `RED_TEAM` | Run context-isolated blind critique on plan & definitions before heavy work. | `ar_cli.py handoff build`, `reviews/REV-*.json` | `EXECUTE`, `SPECIFY`, `SCOUT`, `DECIDE`, `STOP` |
| 6 | `EXECUTE` | Develop proofs and run reproducible code experiments with decoupled `plot_data/`. | `proofs/*`, `src/*`, `runs/<run-id>/*`, `ar_cli.py run record` | `VERIFY`, `DECIDE`, `STOP` |
| 7 | `VERIFY` | Independent proof/code/metric verification, 3-way citation check, blind review. | `ar_cli.py validate`, `ar_cli.py run check`, `reviews/REV-*.json` | `DECIDE`, `EXECUTE`, `STOP` |
| 8 | `DECIDE` | Evaluate gates `G0`–`G6`; proceed, revise, narrow scope, pivot, or stop honestly. | `decisions/DEC_*.json`, `ar_cli.py state transition` | `WRITE_MODULAR`, `EXECUTE`, `SPECIFY`, `SCOUT`, `PACKAGE`, `STOP` |
| 9 | `WRITE_MODULAR` | Draft & audit proofs first, tables/figures next, main sections one by one. | `manuscript/*`, `ar_cli.py fig-render`, 300 DPI inspection | `POLISH_WHOLE`, `VERIFY`, `DECIDE`, `STOP` |
| 10 | `POLISH_WHOLE` | Whole-paper typography, venue page-budget fit, LaTeX lint, claim-evidence sync. | `ar_cli.py paper-audit`, `manuscript/claim_evidence.md` | `PACKAGE`, `WRITE_MODULAR`, `DECIDE`, `STOP` |
| 11 | `PACKAGE` / `STOP` | Assemble reproducible release bundle (`verified_draft`, `negative_result`, or `incomplete_budget_stop`). | `ar_cli.py release`, `release/manifest.json`, final checkpoint | Terminal (`STOP`) |

### Strict Verification Gates Enforced in Code

`scripts/state_manager.py` blocks transitions into `WRITE_MODULAR` or `PACKAGE` whenever:
- Any review issue in `reviews/*.json` has `severity == "blocker"` and `status == "open"`.
- Any claim in `claims/ledger.jsonl` is marked `stale: true` (or out of sync with upstream assumption versions).
- Any claim promoted as `theorem`/`proposition`/`lemma`/`corollary` lacks verified `theory_status` (`argument_reviewed` or `formally_checked`) or lacks `proof_artifacts`.
- Any recorded experiment run fails `run check` completeness or JSON metric validation.

---

## 4. On-Demand Reference Map

Load **only** the file for the active phase plus the active domain guide (`references/domains/<domain_id>.md`). **NEVER load `references/venues/<domain_id>/<venue_id>.md` during `INIT` or `SCOUT`** — defer it until Stage-2 `SELECT`.

| Entering Phase / Need | Read ONLY This File |
| :--- | :--- |
| 4 research starting points, 3-axis mode matrix, 24-domain index, custom mode setup | [references/usage-modes.md](references/usage-modes.md) |
| Venue-blind retrieval protocol, 12D research space, isolation tiers (`L0`–`L3`), bias metrics (`R_target`, `H_venue`) & incremental refresh | [references/literature/search-protocol.md](references/literature/search-protocol.md) |
| 8 modular literature & novelty role briefs (`Search Planner` -> `Venue Analyst`) | [references/literature/role-briefs.md](references/literature/role-briefs.md) |
| Active domain style guide (starter compass, not a literature whitelist) | `references/domains/<domain_id>.md` |
| Active target venue guide (**Stage-2 `SELECT` / `SPECIFY` / `WRITE` ONLY**) | `references/venues/<domain_id>/<venue_id>.md` |
| State transitions, backtracking, checkpoints, budget wrap-up | [references/workflow-state-machine.md](references/workflow-state-machine.md) |
| Structured handoff schemas & blind-review isolation protocol | [references/handoff-protocol.md](references/handoff-protocol.md) |
| Gate definitions `G0`–`G7` & theory vs. experimental claim statuses | [references/quality-gates.md](references/quality-gates.md) |
| Core workflow role specifications | [references/role-prompts.md](references/role-prompts.md) |
| TikZ diagrams, Matplotlib decoupled plotting, 300 DPI QA loop | [references/figure-studio.md](references/figure-studio.md) |
| Section-by-section drafting, proof-first order, micro-typography | [references/paper-pipeline.md](references/paper-pipeline.md) |
| Independent domain-routed paper review, 3-mode whole-project revision & 5-round loop | [references/review-revision-loop.md](references/review-revision-loop.md) |

Starter templates live under `assets/templates/` and `assets/templates/literature/`.

---

## 5. Six Core Scientific Integrity Principles

1. **Challenge every claim & separate novelty from venue.** Never invent citations, arXiv IDs, theorems, proofs, runs or timings. Cite verified `literature/ledger.jsonl` entries only (`verified_full_text` for theorem/quantitative comparisons). Answer *What has been done?* in a venue-blind context before Stage-2 venue alignment.
2. **Try to falsify first.** Precommit failure criteria. Probe edge cases and test the strongest recent baselines under matched budgets. Simulated scores never count as evidence or override `G0`–`G7`.
3. **Reproducible Experiment Run Logs:** Record every completed run via `ar_cli.py run record` (command, script, seeds, exit code, and raw `metrics.json` / `plot_data/`). Keep prior runs intact by creating new run IDs for follow-ups; verify completeness via `ar_cli.py run check`.
4. **Blind-Review Isolation:** Before `RED_TEAM`, `VERIFY`, or adversarial novelty review, generate stripped briefs (`easyaris lit brief --role novelty_reviewer` / `ar_cli.py handoff build --role critical_reviewer`). Use L2/L3 isolated subagents or fresh CLI sessions when available; disclose L0 honestly as role simulation.
5. **Report failures & propagate staleness honestly.** Preserve counterexamples, failed baselines, and pruned branches. When assumptions/methods change, run `ar_cli.py validate --propagate-stale` and `easyaris lit update-spec` to mark stale claims and novelty verdicts.
6. **Explicit Human Authorization for External Actions:** Never auto-submit manuscripts, leak private data/credentials, or claim unverified third-party software tests.

---

## 6. Concise CLI (`easyaris` or `<skill_dir>/scripts/ar_cli.py`)

Inside a workspace (`state.json` auto-detected), `-w <dir>` is optional:

```bash
# Venue-blind literature retrieval brief, query/paper logging, bias audit & incremental spec refresh
easyaris lit brief --role standalone_retrieval --mode scout
easyaris lit brief --role cross_domain_scout --mode deep
easyaris lit brief --role novelty_reviewer --mode adversarial
easyaris lit audit && easyaris lit update-spec --trigger assumption_change --summary "Relaxed boundedness"

# Tune parameters, inspect progress, record human review, run independent peer-review & 5-round loop
easyaris config --review-rounds 3 --max-rounds 15 --mode guided
easyaris report && easyaris peer-review
easyaris revise --mode internal           # or external-prompt / external --file rev.md
easyaris review-loop start --rounds 5     # per-round report; user can `continue` or `stop`

# Validate ledgers/runs, check tracks, record runs, QA figures, audit & release
easyaris check && easyaris tracks
easyaris run record --run-dir ./runs/run_001 --command "python3 src/eval.py --seed 42" --seed 42
easyaris fig-render --input ./manuscript/figures/fig1.tex && easyaris audit && easyaris release
```

Answer global novelty venue-blind first; calibrate baselines, rigor, and writing to the target venue second.

---
name: autoresearch
description: Run an automated or semi-automated scientific research workflow from one sentence across 24 domains and 97 venues — auto-inferring entry, oversight, and progression modes, auto-customizing unlisted domains or venues, and enforcing proof auditing, sealed runs, blind review, TikZ/Matplotlib figures, and modular LaTeX writing.
---

# AutoResearch: Subscription-Based Auditable Research Workflow

Run an end-to-end, deterministic, and scientifically honest research workflow from a **single sentence** — guided by **24 first-level domain style guides**, **97 conference/journal guides**, and **automatic custom domain/venue setup** — all the way to verified artifacts or an honest negative/budget-stop report, without extra API bills or fabricated review scores.

The **agent itself drives scientific inquiry, hypothesis generation, and problem solving**. Domain and venue guides calibrate **research and progression style, verification checks, baseline standards, and writing structure** — never load all guides upfront; load only the single active domain guide, the single active venue guide, and the reference file needed for your current state.

---

## 1. One-Sentence Entry & Three Mode Dimensions

**Never force the user to fill out a configuration form.** One natural sentence at any clarity level (in English or Chinese) is enough:
> *"Help me conduct research in artificial intelligence targeting NeurIPS."* / *"Help me work in the LLM inference systems direction of computer systems targeting OSDI."* / *"Use sparse sum-of-squares certificates to improve extremal hypergraph Turan density bounds targeting JAMS."*

Run `ar_cli.py infer --prompt "..."` (or `ar_cli.py init --workspace <dir> --prompt "..."`) to auto-infer all three independent mode dimensions plus domain and target venue, report the inferred setup in 2–3 lines, and start immediately:

1. **Research Starting Point (`entry_mode`) — Four Starting Levels (`Domain -> Direction -> Topic -> Idea`):**
   - `domain-driven`: Broad first-level domain (e.g., *Artificial Intelligence*, *Mathematics*) -> explore promising Directions & Topics calibrated to the target venue.
   - `direction-driven`: Specific sub-field / direction (e.g., *Multimodal LLMs*, *LLM Inference Systems*, *Optimal Transport*, *Quantum Information*) -> skip broad discipline exploration; map 3–6 well-scoped open Topics within that direction.
   - `topic-driven`: Concrete research problem (e.g., *Visual Hallucination*, *KV Cache Management*, *Extremal Hypergraph Theory*) -> formulate and test 2–4 competing Ideas solving that exact topic.
   - `idea-driven`: Concrete proposed method/proof (e.g., *Access-pattern-predictive dynamic KV cache scheduling*) -> audit novelty and simple baselines directly on the user's idea, then move directly to `SPECIFY` -> `RED_TEAM`.
2. **Human Oversight Mode (`mode`, default: `review-on-demand`):**
   - `guided`: Pause for human approval after `SELECT`, before major pivots/pruning, and prior to `PACKAGE`.
   - `review-on-demand`: Run autonomously while writing concise `checkpoints/CP_*.md` milestones after `SELECT`, `SPECIFY`, `VERIFY`, and `PACKAGE`.
   - `autonomous`: Run end-to-end inside preset budgets (`max_rounds`, `max_wall_seconds`, `max_execution_runs`); stop only on budget exhaustion, missing permissions, or external blockers.
3. **Idea Progression Strategy (`progression_mode`):**
   - `focused` *(default for `idea-driven`)*: Lock 1 research branch and investigate it in depth end-to-end.
   - `multi-candidate` *(default for `topic-driven`)*: Explore multiple candidate branches (`ar_cli.py track ...`) and prune weaker/refuted directions by early objective evidence.
   - `adaptive` *(default for `domain-driven` / `direction-driven`)*: Explore multiple candidates early, score objectively, then concentrate remaining budget onto the single winning branch (`track focus`).
   - `portfolio`: Maintain multiple independent research projects under `tracks/<track-id>/` with isolated records, checksum archives, and release bundles (`track init-subproject`).

### Automatic Setup for Unlisted Domains & Venues

If the user's prompt specifies a domain outside the 24 built-in domains (e.g., *Precision Agriculture*, *Astrobiology*, *Computational Archaeology*) or a conference/journal outside the 97 built-in venues (e.g., *Computers and Electronics in Agriculture*, *AAAI*, *CoRL*), `ar_cli.py init --prompt "..."` **automatically detects** `domain_in_catalog: false` and/or `venue_in_catalog: false` instead of falling back to a default domain, generates a tailored JSON specification plus `.md` style guide inside `<workspace>/.autoresearch/custom_registry/`, and wires those guides directly into `state.json["mode_guides"]`.

Whenever `custom_domain_auto_created` or `custom_venue_auto_created` is `true`, **before leaving `INIT` for `SCOUT`**, open the auto-generated `.md` guide(s), enrich their domain-specific baselines, evaluation metrics, verification checks, and real venue conventions (using `ar_cli.py catalog add-domain --overwrite` or direct editing without inventing citations), and summarize the custom mode briefly to the user.

---

## 2. Immediate Bootstrap: Infer, Auto-Setup `.venv` & Bind Template

Run the stdlib-only CLI (`<skill_dir>/scripts/ar_cli.py`, or `autoresearch-kit`) immediately during `INIT`:

```bash
# 1. One-sentence init: infer modes/domain/venue/template, probe tools & auto-setup <ws>/.venv
python3 <skill_dir>/scripts/ar_cli.py init \
  --workspace ./research_workspace \
  --prompt "Research KV cache compression targeting ICML using ./icml2026.zip template" \
  --auto-setup-venv

# 2. Standalone workspace .venv setup or conference LaTeX template binding
python3 <skill_dir>/scripts/ar_cli.py setup-env --workspace ./research_workspace
python3 <skill_dir>/scripts/ar_cli.py template apply --workspace ./research_workspace --source ./icml2026.zip

# 3. Browse/register 24 domains & 97 venues, or resume an interrupted session from disk
python3 <skill_dir>/scripts/ar_cli.py catalog list-domains
python3 <skill_dir>/scripts/ar_cli.py state resume --workspace ./research_workspace
```

**Zero-Friction Permission & Fallback Policy:**
- **Semantic routing fallback:** If a colloquial or cross-disciplinary prompt falls back to a default domain, override explicitly via `--domain` / `--venue` / `--template`.
- **Tier 1 (Automatic):** Missing Python packages (`numpy`, `scipy`, `matplotlib`, `pytest`, domain solvers, and `pypdfium2` when `pdftoppm` is absent) are auto-installed **only inside `<workspace>/.venv`** without touching global Python. Prefer `<workspace>/.venv/bin/python` for experiments and plots.
- **Tier 2 (Ask Once):** Never run `sudo`, `apt`, `brew`, `winget`, TeX Live/Tectonic installs, or remote template URL downloads (`template apply --allow-network`) silently. Present the exact plan from `environment_plan` / `template` once for user approval; if declined or offline, continue smoothly with graceful fallback (stdlib scripts + layout-matched LaTeX/Markdown).

Every workspace persists canonical state in `state.json`, branches in `tracks/tracks.json`, and an append-only log in `events.jsonl`.

---

## 3. Eleven-Stage Research Routing Table

Advance strictly through valid transitions enforced by `scripts/state_manager.py`. Read [references/workflow-state-machine.md](references/workflow-state-machine.md) for backtracking loops and checkpoint rules.

| # | State | Core Objective | Required Artifacts & CLI Actions | Next / Backtrack Targets |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `INIT` | Infer modes, probe tools, init workspace, lock budgets, enrich any auto-created custom guides. | `environment_capabilities.json`, `research.yaml`, `state.json` | `SCOUT`, `STOP` |
| 2 | `SCOUT` | Explore directions/topics/ideas (calibrated to `entry_mode`), verify prior work & baselines. | `topics/candidates.json`, `tracks/tracks.json`, `literature/ledger.jsonl` | `SELECT`, `STOP` |
| 3 | `SELECT` | Rank/prune branches by objective early evidence; pick focus or launch portfolio. | `ar_cli.py track score/prune/focus`, `decisions/DEC_*.json`, `checkpoints/CP_*.md` | `SPECIFY`, `SCOUT`, `STOP` |
| 4 | `SPECIFY` | Lock exact definitions, quantifiers, assumptions, baselines, falsification plan. | `plans/PLAN-*.json`, `claims/ledger.jsonl`, `checkpoints/CP_*.md` | `RED_TEAM`, `SELECT`, `SCOUT`, `STOP` |
| 5 | `RED_TEAM` | Run context-isolated blind critique on plan & definitions before heavy work. | `ar_cli.py handoff build`, `reviews/REV-*.json` | `EXECUTE`, `SPECIFY`, `SCOUT`, `DECIDE`, `STOP` |
| 6 | `EXECUTE` | Develop proofs and run reproducible code experiments with decoupled `plot_data/`. | `proofs/*`, `src/*`, `runs/<run-id>/*`, `ar_cli.py seal create` | `VERIFY`, `DECIDE`, `STOP` |
| 7 | `VERIFY` | Independent proof/code/checksum verification, claim-record validation, blind review. | `ar_cli.py validate`, `ar_cli.py seal verify`, `reviews/REV-*.json` | `DECIDE`, `EXECUTE`, `STOP` |
| 8 | `DECIDE` | Evaluate gates `G0`–`G6`; proceed, revise, narrow scope, pivot, or stop honestly. | `decisions/DEC_*.json`, `ar_cli.py state transition` | `WRITE_MODULAR`, `EXECUTE`, `SPECIFY`, `SCOUT`, `PACKAGE`, `STOP` |
| 9 | `WRITE_MODULAR` | Draft & audit proofs first, tables/figures next, main sections one by one. | `manuscript/*`, `ar_cli.py fig-render`, 300 DPI inspection | `POLISH_WHOLE`, `VERIFY`, `DECIDE`, `STOP` |
| 10 | `POLISH_WHOLE` | Whole-paper typography, venue page-budget fit, LaTeX lint, claim-evidence sync. | `ar_cli.py paper-audit`, `manuscript/claim_evidence.md` | `PACKAGE`, `WRITE_MODULAR`, `DECIDE`, `STOP` |
| 11 | `PACKAGE` / `STOP` | Assemble hashed release bundle (`verified_draft`, `negative_result`, or `incomplete_budget_stop`). | `ar_cli.py release`, `release/manifest.json`, final checkpoint | Terminal (`STOP`) |

### Strict Verification Gates Enforced in Code

`scripts/state_manager.py` blocks transitions into `WRITE_MODULAR` or `PACKAGE` whenever:
- Any review issue in `reviews/*.json` has `severity == "blocker"` and `status == "open"`.
- Any claim in `claims/ledger.jsonl` is marked `stale: true` (or out of sync with upstream assumption versions).
- Any claim marked `allowed_in_manuscript_as` in `{theorem, proposition, lemma, corollary}` lacks verified `theory_status` (`argument_reviewed` or `formally_checked`) or lacks `proof_artifacts`.
- Any checksum-locked run fails `seal verify` tamper inspection.

---

## 4. On-Demand Reference Map

Load **only** the file listed for the active phase, plus the single active domain style guide and single active venue style guide recorded in `state.json["mode_guides"]`.

| Entering Phase / Need | Read ONLY This File |
| :--- | :--- |
| 4 research starting points, 3-axis mode matrix, 24-domain index, custom & auto-custom mode setup | [references/usage-modes.md](references/usage-modes.md) |
| Active domain research & progression style guide (built-in or auto-customized) | `references/domains/<domain_id>.md` |
| Active target conference/journal style guide (built-in or auto-customized) | `references/venues/<domain_id>/<venue_id>.md` |
| State transitions, backtracking, checkpoints, budget wrap-up | [references/workflow-state-machine.md](references/workflow-state-machine.md) |
| Structured handoff schemas & blind-review isolation protocol | [references/handoff-protocol.md](references/handoff-protocol.md) |
| Gate definitions `G0`–`G7` & theory vs. experimental claim statuses | [references/quality-gates.md](references/quality-gates.md) |
| Role-specific instructions (8 modular research roles) | [references/role-prompts.md](references/role-prompts.md) |
| TikZ diagram design, Matplotlib decoupled plotting, 300 DPI QA loop | [references/figure-studio.md](references/figure-studio.md) |
| Section-by-section drafting, proof-first order, whole-paper micro-typography | [references/paper-pipeline.md](references/paper-pipeline.md) |
| Independent domain-routed paper review, 3-mode project-wide revision, & multi-round loop (default 5 rounds) | [references/review-revision-loop.md](references/review-revision-loop.md) |

Starter templates (`custom_domain_spec.json` and `custom_venue_spec.json`) live under `assets/templates/`.

---

## 5. Six Core Scientific Integrity Principles

1. **No Fabrication:** Never invent citations, arXiv IDs, theorem numbers, solver runs, timings, or proofs. Cite only verified entries in `literature/ledger.jsonl` (`verified_full_text` required for theorem-level comparisons). Record unavailable usage/cost telemetry as `"unknown"`.
2. **No Simulated-Score Gate Bypass:** Never treat LLM self-scores or promotional ratings (`"Strong Accept"`, `"Oral"`, `"Spotlight"`) as verification evidence or use them to waive gates `G0`–`G7` or branch pruning.
3. **Immutable Checksum-Locked Runs:** Lock every completed run via `ar_cli.py seal create` (SHA-256 + mtime snapshot). Never edit locked `runs/<run-id>/` directories; verify integrity with `ar_cli.py seal verify`.
4. **Blind-Review Isolation:** Generate stripped packets via `ar_cli.py handoff build --role critical_reviewer` before every `RED_TEAM` or `VERIFY` review. Execute the critic in an isolated subagent or fresh non-interactive CLI session whenever supported; otherwise run a Counterexample-First Adversarial Reset.
5. **Honest Negative Results & Stale Propagation:** Never hide failed experiments, counterexamples, or pruned branches. When an assumption narrows or fails, update `claims/ledger.jsonl`, run `ar_cli.py validate --propagate-stale`, and either re-prove or package an honest `negative_result` bundle.
6. **Explicit Human Authorization for External Actions:** Never auto-submit manuscripts to conferences/journals/arXiv, never leak private data or credentials, and never claim third-party software compatibility verified without running a live local test.

---

## 6. Concise CLI Commands (Short `easyaris` or `<skill_dir>/scripts/ar_cli.py`)

Inside a workspace (`state.json` auto-detected), `-w <dir>` can be omitted:

```bash
# Inspect stage progress & deliverables, or record human approval / revision / backtrack
easyaris report
easyaris review "Tighten Theorem 2 assumptions before drafting" -a revise --claim CLM-002

# Domain/venue-routed independent paper review, 3-mode project revision & 5-round loop
easyaris peer-review
easyaris revise --mode internal           # (a) internal review; or external-prompt (b) / external --file rev.md (c)
easyaris review-loop start --rounds 5     # emits per-round Review Report; user can `continue` or `stop`

# Validate ledgers/citations/seals, inspect tracks, seal runs, and build stripped review packets
easyaris check
easyaris tracks
easyaris seal create --run-dir ./runs/run_001
easyaris handoff build --workspace . --role critical_reviewer --round 1

# Run 300 DPI Figure QA, LaTeX paper audit, and hashed release packaging
easyaris fig-render --input ./manuscript/figures/fig1.tex
easyaris audit
easyaris release
```

Let the agent drive genuine scientific discovery while calibrating rigor, baselines, and writing strictly to the active domain and venue guides.

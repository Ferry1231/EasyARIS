---
name: autoresearch
description: Run an automated or semi-automated scientific research workflow from one sentence across 24 domains and 97 venues — auto-inferring entry, oversight, and progression modes, auto-customizing unlisted domains or venues, and enforcing proof auditing, sealed runs, blind review, TikZ/Matplotlib figures, and modular LaTeX writing.
---

# AutoResearch: Subscription-First Auditable Research Workflow

Run an end-to-end, deterministic, and scientifically honest research pipeline from a **single sentence** — guided by **24 first-level domain style playbooks**, **97 conference/journal playbooks**, and **automatic custom domain/venue onboarding** — all the way to verified artifacts or an honest negative/budget-stop report, without costly API bills or fabricated review scores.

The **agent itself drives scientific discovery, hypothesis generation, and problem solving**. Domain and venue guides calibrate **research & progression style, rigor gates, baseline norms, and writing rhythm** — never load all guides upfront; load only the single active domain guide, the single active venue guide, and the reference file needed for your current state.

---

## 1. Zero-Friction One-Sentence Contract & Three Mode Axes

**Never force the user to fill out a configuration form.** One natural sentence at any clarity level (in English or Chinese) is enough:
> *"Help me conduct research in artificial intelligence targeting NeurIPS."* / *"Help me work in the LLM inference systems direction of computer systems targeting OSDI."* / *"Use sparse sum-of-squares certificates to improve extremal hypergraph Turan density bounds targeting JAMS."*

Run `ar_cli.py infer --prompt "..."` (or `ar_cli.py init --workspace <dir> --prompt "..."`) to auto-infer all three orthogonal mode axes plus domain and target venue, report the inferred setup in 2–3 lines, and start immediately:

1. **Entry Mode (`entry_mode`) — Four-Level Granularity (`Domain -> Direction -> Topic -> Idea`):**
   - `domain-driven`: Broad first-level domain (e.g., *Artificial Intelligence*, *Mathematics*) -> scout promising Directions & Topics calibrated to the target venue.
   - `direction-driven`: Specific sub-field / direction (e.g., *Multimodal LLMs*, *LLM Inference Systems*, *Optimal Transport*, *Quantum Information*) -> skip broad discipline scouting; map 3–6 sharp open Topics within that direction.
   - `topic-driven`: Concrete research problem (e.g., *Visual Hallucination*, *KV Cache Management*, *Extremal Hypergraph Theory*) -> formulate and stress-test 2–4 competing Ideas solving that exact topic.
   - `idea-driven`: Concrete proposed method/proof (e.g., *Access-pattern-predictive dynamic KV cache scheduling*) -> audit novelty and trivial baselines directly on the user's idea, then fast-track to `SPECIFY` -> `RED_TEAM`.
2. **Human Oversight Mode (`mode`, default: `review-on-demand`):**
   - `guided`: Pause for human approval after `SELECT`, before major pivots/pruning, and prior to `PACKAGE`.
   - `review-on-demand`: Run autonomously while writing crisp `checkpoints/CP_*.md` milestones after `SELECT`, `SPECIFY`, `VERIFY`, and `PACKAGE`.
   - `autonomous`: Run end-to-end inside hard budgets (`max_rounds`, `max_wall_seconds`, `max_execution_runs`); stop only on budget exhaustion, missing permissions, or external blockers.
3. **Idea Progression Strategy (`progression_mode`):**
   - `focused` *(default for `idea-driven`)*: Lock 1 idea track and drill deep end-to-end.
   - `multi-candidate` *(default for `topic-driven`)*: Explore multiple candidate tracks (`ar_cli.py track ...`) and prune weaker/refuted directions by early objective evidence.
   - `adaptive` *(default for `domain-driven` / `direction-driven`)*: Explore multiple candidates early, score objectively, then concentrate remaining budget onto the single winning track (`track focus`).
   - `portfolio`: Maintain multiple independent research projects under `tracks/<track-id>/` with isolated ledgers, seals, and release bundles (`track init-subproject`).

### Automatic Out-of-Catalog Domain & Venue Onboarding

If the user's prompt specifies a domain outside the 24 built-in domains (e.g., *Precision Agriculture*, *Astrobiology*, *Computational Archaeology*) or a conference/journal outside the 97 built-in venues (e.g., *Computers and Electronics in Agriculture*, *AAAI*, *CoRL*), `ar_cli.py init --prompt "..."` **automatically detects** `domain_in_catalog: false` and/or `venue_in_catalog: false` instead of misrouting into a default domain, scaffolds a tailored JSON specification plus `.md` style guide inside `<workspace>/.autoresearch/custom_registry/`, and wires those guides directly into `state.json["mode_guides"]`.

Whenever `custom_domain_auto_created` or `custom_venue_auto_created` is `true`, **before leaving `INIT` for `SCOUT`**, open the auto-generated `.md` guide(s), enrich their domain-specific baselines, evaluation metrics, verification gates, and real venue conventions (using `ar_cli.py catalog add-domain --overwrite` or direct editing without inventing citations), and summarize the custom mode briefly to the user.

---

## 2. Immediate Bootstrap: Infer, Probe & Initialize

Never assume optional binaries (`pdflatex`, `pdftoppm`, `nvidia-smi`, `matplotlib`, `sympy`, `pytest`) exist. Run the deterministic stdlib-only CLI (`<skill_dir>/scripts/ar_cli.py`, or `autoresearch-kit` if installed):

```bash
# 1. One-sentence zero-friction initialization (auto-probes env, infers modes, auto-customizes unlisted domains/venues)
python3 <skill_dir>/scripts/ar_cli.py init \
  --workspace ./research_workspace \
  --prompt "Help me work in the LLM inference systems direction of computer systems targeting OSDI"

# 2. Browse 24 domains & 97 venues, or explicitly register reusable custom modes
python3 <skill_dir>/scripts/ar_cli.py catalog list-domains
python3 <skill_dir>/scripts/ar_cli.py catalog list-venues --domain computer-systems
python3 <skill_dir>/scripts/ar_cli.py catalog add-domain --id <slug> --name-en "<Name>"
python3 <skill_dir>/scripts/ar_cli.py catalog add-venue --id <slug> --domain <dom> --name "<Venue>"

# 3. Inspect or resume an interrupted session from disk (never guess from chat memory)
python3 <skill_dir>/scripts/ar_cli.py state resume --workspace ./research_workspace
```

Every workspace persists canonical state atomically in `state.json` (including resolved `mode_guides` and `custom_registry_dir`), multi-idea tracks in `tracks/tracks.json`, and an append-only audit trail in `events.jsonl`.

---

## 3. Eleven-State Research Routing Table

Advance strictly through valid transitions enforced by `scripts/state_manager.py`. Read [references/workflow-state-machine.md](references/workflow-state-machine.md) for backtracking loops and checkpoint rules.

| # | State | Core Objective | Required Artifacts & CLI Actions | Next / Backtrack Targets |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `INIT` | Infer modes, probe tools, init workspace, lock budgets, enrich any auto-created custom guides. | `environment_capabilities.json`, `research.yaml`, `state.json` | `SCOUT`, `STOP` |
| 2 | `SCOUT` | Scout directions/topics/ideas (calibrated to `entry_mode`), verify prior work & baselines. | `topics/candidates.json`, `tracks/tracks.json`, `literature/ledger.jsonl` | `SELECT`, `STOP` |
| 3 | `SELECT` | Rank/prune tracks by objective early evidence; pick focus or launch portfolio. | `ar_cli.py track score/prune/focus`, `decisions/DEC_*.json`, `checkpoints/CP_*.md` | `SPECIFY`, `SCOUT`, `STOP` |
| 4 | `SPECIFY` | Lock exact definitions, quantifiers, assumptions, baselines, falsification plan. | `plans/PLAN-*.json`, `claims/ledger.jsonl`, `checkpoints/CP_*.md` | `RED_TEAM`, `SELECT`, `SCOUT`, `STOP` |
| 5 | `RED_TEAM` | Run context-isolated blind critique on plan & definitions before heavy work. | `ar_cli.py handoff build`, `reviews/REV-*.json` | `EXECUTE`, `SPECIFY`, `SCOUT`, `DECIDE`, `STOP` |
| 6 | `EXECUTE` | Develop proofs and run deterministic code experiments with decoupled `plot_data/`. | `proofs/*`, `src/*`, `runs/<run-id>/*`, `ar_cli.py seal create` | `VERIFY`, `DECIDE`, `STOP` |
| 7 | `VERIFY` | Independent proof/code/seal verification, ledger validation, blind audit. | `ar_cli.py validate`, `ar_cli.py seal verify`, `reviews/REV-*.json` | `DECIDE`, `EXECUTE`, `STOP` |
| 8 | `DECIDE` | Evaluate gates `G0`–`G6`; proceed, revise, narrow scope, pivot, or stop honestly. | `decisions/DEC_*.json`, `ar_cli.py state transition` | `WRITE_MODULAR`, `EXECUTE`, `SPECIFY`, `SCOUT`, `PACKAGE`, `STOP` |
| 9 | `WRITE_MODULAR` | Draft & audit proofs first, tables/figures next, main sections one by one. | `manuscript/*`, `ar_cli.py fig-render`, 300 DPI inspection | `POLISH_WHOLE`, `VERIFY`, `DECIDE`, `STOP` |
| 10 | `POLISH_WHOLE` | Whole-paper typography, venue page-budget fit, LaTeX lint, claim-evidence sync. | `ar_cli.py paper-audit`, `manuscript/claim_evidence.md` | `PACKAGE`, `WRITE_MODULAR`, `DECIDE`, `STOP` |
| 11 | `PACKAGE` / `STOP` | Assemble hashed release bundle (`verified_draft`, `negative_result`, or `incomplete_budget_stop`). | `ar_cli.py release`, `release/manifest.json`, final checkpoint | Terminal (`STOP`) |

### Hard-Gate Transitions Enforced in Code

`scripts/state_manager.py` blocks transitions into `WRITE_MODULAR` or `PACKAGE` whenever:
- Any review issue in `reviews/*.json` has `severity == "blocker"` and `status == "open"`.
- Any claim in `claims/ledger.jsonl` is marked `stale: true` (or out of sync with upstream assumption versions).
- Any claim marked `allowed_in_manuscript_as` in `{theorem, proposition, lemma, corollary}` lacks verified `theory_status` (`argument_reviewed` or `formally_checked`) or lacks `proof_artifacts`.
- Any sealed run fails `seal verify` tamper inspection.

---

## 4. Progressive-Disclosure Reference Map

Load **only** the file listed for the active phase, plus the single active domain style guide and single active venue style guide recorded in `state.json["mode_guides"]`.

| Entering Phase / Need | Read ONLY This File |
| :--- | :--- |
| 4-level entry hierarchy, 3-axis mode matrix, 24-domain index, custom & auto-custom mode setup | [references/usage-modes.md](references/usage-modes.md) |
| Active domain research & progression style guide (built-in or auto-customized) | `references/domains/<domain_id>.md` |
| Active target conference/journal style guide (built-in or auto-customized) | `references/venues/<domain_id>/<venue_id>.md` |
| State transitions, backtracking, checkpoints, budget wrap-up | [references/workflow-state-machine.md](references/workflow-state-machine.md) |
| Structured handoff schemas & blind-review isolation protocol | [references/handoff-protocol.md](references/handoff-protocol.md) |
| Gate definitions `G0`–`G7` & theory vs. experimental claim statuses | [references/quality-gates.md](references/quality-gates.md) |
| Role-specific instructions (8 modular research roles) | [references/role-prompts.md](references/role-prompts.md) |
| TikZ teaser design, Matplotlib decoupled plotting, 300 DPI QA loop | [references/figure-studio.md](references/figure-studio.md) |
| Section-by-section drafting, proof-first order, whole-paper micro-typography | [references/paper-pipeline.md](references/paper-pipeline.md) |

Starter templates (`custom_domain_spec.json` and `custom_venue_spec.json`) live under `assets/templates/`.

---

## 5. Six Unbreakable Scientific Integrity Laws

1. **Zero Fabrication:** Never invent citations, arXiv IDs, theorem numbers, solver runs, timings, or proofs. Cite only verified entries in `literature/ledger.jsonl` (`verified_full_text` required for theorem-level comparisons). Record unavailable token/cost telemetry as `"unknown"`.
2. **No Simulated-Score Gate Bypass:** Never treat LLM self-scores or venue hype (`"Strong Accept"`, `"Oral"`, `"Spotlight"`) as verification evidence or use them to waive gates `G0`–`G7` or track pruning.
3. **Immutable Sealed Runs:** Seal every completed run via `ar_cli.py seal create` (SHA-256 + mtime snapshot). Never edit sealed `runs/<run-id>/` directories; verify seals with `ar_cli.py seal verify`.
4. **Blind-Review Isolation:** Generate stripped packets via `ar_cli.py handoff build --role critical_reviewer` before every `RED_TEAM` or `VERIFY` review. Execute the critic in an isolated subagent or fresh headless session whenever supported; otherwise run a Counterexample-First Adversarial Reset.
5. **Honest Negative Results & Stale Propagation:** Never bury failed experiments, counterexamples, or pruned tracks. When an assumption narrows or fails, update `claims/ledger.jsonl`, run `ar_cli.py validate --propagate-stale`, and either re-prove or package an honest `negative_result` bundle.
6. **Explicit Human Authorization for External Actions:** Never auto-submit manuscripts to conferences/journals/arXiv, never leak private data or credentials, and never claim third-party host compatibility verified without running a live local test.

---

## 6. Essential Verification CLI Commands

```bash
# Validate ledgers, schemas, citations, seals, and propagate claim staleness
python3 <skill_dir>/scripts/ar_cli.py validate --workspace ./research_workspace --propagate-stale

# Manage multi-candidate / adaptive / portfolio idea tracks
python3 <skill_dir>/scripts/ar_cli.py track status --workspace ./research_workspace

# Seal completed run, verify integrity, and build stripped blind-review packet
python3 <skill_dir>/scripts/ar_cli.py seal create --run-dir ./research_workspace/runs/run_001
python3 <skill_dir>/scripts/ar_cli.py handoff build --workspace ./research_workspace --role critical_reviewer --round 1

# Run 300 DPI Figure QA, LaTeX paper audit, and hashed release packaging
python3 <skill_dir>/scripts/ar_cli.py fig-render --input ./research_workspace/manuscript/figures/fig1.tex
python3 <skill_dir>/scripts/ar_cli.py paper-audit --workspace ./research_workspace
python3 <skill_dir>/scripts/ar_cli.py release --workspace ./research_workspace
```

Let the agent drive genuine scientific discovery while calibrating rigor, baselines, and writing strictly to the active domain and venue guides.

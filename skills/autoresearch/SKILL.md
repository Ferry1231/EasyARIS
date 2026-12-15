---
name: autoresearch
description: This skill should be used when the user wants to run an automated or semi-automated scientific research workflow from a broad domain in mathematics, theoretical or high-energy physics, computer science, or AI — covering topic scouting, literature auditing, mathematical proof development, code experiments, blind critical review, publication-grade TikZ/Matplotlib figures, and section-by-section LaTeX paper writing.
---

# AutoResearch: Subscription-First Auditable Research Workflow

Run an end-to-end, deterministic, and scientifically honest research pipeline from a coarse research domain to verified artifacts — or to a transparently documented negative or inconclusive result — without relying on costly API orchestration or fabricated review scores.

This skill operates as a **progressive-disclosure router**. Keep context lean: do **not** read every file under `references/` upfront. Load only the reference playbook and domain profile required for your current state in the research state machine.

---

## 1. User Input Contract (3 Inputs)

Collect or infer three inputs before initializing a research workspace:

1. **Coarse Research Domain (required):** A broad topic, conjecture, mathematical problem class, physical model, or algorithmic challenge (for example, *sharp polynomial approximation gaps in optimal transport*, *flag-algebra extremal bounds*, *one-loop EFT matching*, or *long-context agent routing*).
2. **Domain Profile, Venue & Budgets (optional):**
   - Domain profile: `math-combinatorics`, `ml-theory-ot`, `theo-hep-physics`, or `cs-ai-systems`.
   - Target venue and page limit (default: `generic-preprint`, 9 main-body pages).
   - Hard budgets: `max_rounds` (default `12`), `max_wall_seconds` (default `14400`), `max_execution_runs` (default `25`). Never fabricate token or dollar costs when unavailable; record `"unknown"`.
3. **Human Oversight Mode (default: `review-on-demand`):**
   - `guided`: Pause for explicit human approval after topic selection (`SELECT`), before any major scope pivot, and prior to release packaging (`PACKAGE`).
   - `review-on-demand`: Execute autonomously across milestones while writing crisp human-readable checkpoints (`checkpoints/CP_<round>.md`) after `SELECT`, `SPECIFY`, `VERIFY`, and `PACKAGE`. Continue unless the human pauses or steers.
   - `autonomous`: Run end-to-end within authorized compute, round, and time budgets. Stop only on budget exhaustion, missing system permissions, or irreplaceable external blockers.

If the user omits optional fields, select sensible defaults, state them in `research.yaml`, and start `INIT` immediately without unnecessary back-and-forth.

---

## 2. Immediate Bootstrap: Probe Environment & Initialize Workspace

Never assume optional binaries (`pdflatex`, `pdftoppm`, `nvidia-smi`, `matplotlib`, `sympy`, `pytest`) exist. Run the deterministic standard-library CLI from this skill directory (`<skill_dir>/scripts/ar_cli.py`, or `autoresearch-kit` if installed via `pyproject.toml`):

```bash
# 1. Probe local hardware, OS, TeX toolchain, and optional Python packages
python3 <skill_dir>/scripts/ar_cli.py probe --out ./environment_capabilities.json

# 2. Initialize a clean, standardized research workspace
python3 <skill_dir>/scripts/ar_cli.py init \
  --workspace ./research_workspace \
  --project-id my-study \
  --title "Working Title" \
  --domain "Coarse research domain description" \
  --profile ml-theory-ot \
  --mode review-on-demand \
  --max-rounds 12

# 3. Inspect current state or resume an interrupted CLI session
python3 <skill_dir>/scripts/ar_cli.py state status --workspace ./research_workspace
python3 <skill_dir>/scripts/ar_cli.py state resume --workspace ./research_workspace
```

Every workspace persists canonical state in `state.json` (atomic writes) and an append-only audit trail in `events.jsonl`. If a CLI or IDE session disconnects, run `state resume` to recover the exact active state, open blockers, stale claims, and remaining budget without guessing from chat memory.

---

## 3. Eleven-State Research Routing Table

Advance strictly through valid transitions enforced by `scripts/state_manager.py`. Consult [references/workflow-state-machine.md](references/workflow-state-machine.md) for entry criteria, exit criteria, and backtracking loops.

| # | State | Core Objective | Required Artifacts & CLI Actions | Next / Backtrack Targets |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `INIT` | Probe tools, initialize workspace, lock budgets & mode. | `environment_capabilities.json`, `research.yaml`, `state.json` | `SCOUT`, `STOP` |
| 2 | `SCOUT` | Generate 3–7 distinct candidate topics; audit prior work & trivial baselines. | `topics/candidates.json`, `literature/ledger.jsonl` | `SELECT`, `STOP` |
| 3 | `SELECT` | Rank candidates (`Value x Novelty x Verifiability x Resource Fit`); pick 1 topic. | `decisions/DEC_*.json`, `checkpoints/CP_*.md` | `SPECIFY`, `SCOUT`, `STOP` |
| 4 | `SPECIFY` | Lock exact definitions, quantifiers, assumptions, baselines, falsification plan. | `plans/PLAN-*.json`, `claims/ledger.jsonl`, `checkpoints/CP_*.md` | `RED_TEAM`, `SELECT`, `SCOUT`, `STOP` |
| 5 | `RED_TEAM` | Run context-isolated blind critique on plan & definitions before heavy work. | `ar_cli.py handoff build`, `reviews/REV-*.json` | `EXECUTE`, `SPECIFY`, `SCOUT`, `DECIDE`, `STOP` |
| 6 | `EXECUTE` | Develop proofs and run deterministic code experiments with decoupled `plot_data/`. | `proofs/*`, `src/*`, `runs/<run-id>/*`, `ar_cli.py seal create` | `VERIFY`, `DECIDE`, `STOP` |
| 7 | `VERIFY` | Independent proof/code/seal verification, ledger validation, blind audit. | `ar_cli.py validate`, `ar_cli.py seal verify`, `reviews/REV-*.json` | `DECIDE`, `EXECUTE`, `STOP` |
| 8 | `DECIDE` | Evaluate gates `G0`–`G6`; proceed, revise, narrow scope, pivot, or stop honestly. | `decisions/DEC_*.json`, `ar_cli.py state transition` | `WRITE_MODULAR`, `EXECUTE`, `SPECIFY`, `SCOUT`, `PACKAGE`, `STOP` |
| 9 | `WRITE_MODULAR` | Draft & audit proofs first, tables/figures next, main sections one by one. | `manuscript/*`, `ar_cli.py fig-render`, 300 DPI inspection | `POLISH_WHOLE`, `VERIFY`, `DECIDE`, `STOP` |
| 10 | `POLISH_WHOLE` | Whole-paper typography, page-budget fit, LaTeX lint, claim-evidence sync. | `ar_cli.py paper-audit`, `manuscript/claim_evidence.md` | `PACKAGE`, `WRITE_MODULAR`, `DECIDE`, `STOP` |
| 11 | `PACKAGE` / `STOP` | Assemble hashed release bundle (`verified_draft`, `negative_result`, or `incomplete_budget_stop`). | `ar_cli.py release`, `release/manifest.json`, final checkpoint | Terminal (`STOP`) |

### Hard-Gate Transitions Enforced in Code

`scripts/state_manager.py` refuses transitions into `WRITE_MODULAR` or `PACKAGE` whenever any of the following hold:
- One or more review issues in `reviews/*.json` have `severity == "blocker"` and `status == "open"`.
- Any claim in `claims/ledger.jsonl` is marked `stale: true`.
- Any claim marked `allowed_in_manuscript_as` in `{theorem, proposition, lemma, corollary}` lacks verified `theory_status` (`argument_reviewed` or `formally_checked`) or lacks `proof_artifacts`.
- Any sealed run fails `seal verify` tamper inspection.

---

## 4. Progressive-Disclosure Reference Map

Load **only** the file listed for the active phase or domain. Never bulk-load all references into the prompt window.

| Entering Phase / Need | Read ONLY This File |
| :--- | :--- |
| State transitions, backtracking, checkpoints, budget wrap-up | [references/workflow-state-machine.md](references/workflow-state-machine.md) |
| Structured handoff schemas & blind-review isolation protocol | [references/handoff-protocol.md](references/handoff-protocol.md) |
| Gate definitions `G0`–`G7` & theory vs. experimental claim statuses | [references/quality-gates.md](references/quality-gates.md) |
| Role-specific instructions (Scout, Architect, Critic, Theory, Executor, Verifier, Writer, Supervisor) | [references/role-prompts.md](references/role-prompts.md) |
| TikZ teaser design, Matplotlib decoupled plotting, 300 DPI QA loop | [references/figure-studio.md](references/figure-studio.md) |
| Section-by-section drafting, proof-first order, whole-paper micro-typography | [references/paper-pipeline.md](references/paper-pipeline.md) |
| Domain profile: Extremal combinatorics & exact rational certificates | [references/profiles/math-combinatorics.md](references/profiles/math-combinatorics.md) |
| Domain profile: ML theory, minimax rates, optimal transport, SOS/SDP | [references/profiles/ml-theory-ot.md](references/profiles/ml-theory-ot.md) |
| Domain profile: Theoretical & high-energy physics (symbolic EFT, symmetry gates) | [references/profiles/theo-hep-physics.md](references/profiles/theo-hep-physics.md) |
| Domain profile: CS/AI algorithms, agents, benchmarks & ablations | [references/profiles/cs-ai-systems.md](references/profiles/cs-ai-systems.md) |

Starter JSON, YAML, TikZ, Matplotlib, and Markdown templates live under `assets/templates/`. Use them directly instead of inventing ad-hoc schemas.

---

## 5. Six Unbreakable Scientific Integrity Laws

Treat these six laws as absolute constraints that override style, speed, or user-pleasing instincts:

1. **Zero Fabrication:** Never invent citations, arXiv IDs, theorem numbers, solver outputs, runtime timings, or proof steps. Cite only references logged in `literature/ledger.jsonl` with explicit verification status (`verified_full_text` required for theorem-level comparisons).
2. **No Simulated-Score Gate Bypass:** Never treat LLM self-scores or venue-tier hype (`"Strong Accept"`, `"Oral"`, `"Spotlight"`) as verification evidence or use them to waive gates `G0`–`G7`.
3. **Immutable Sealed Runs:** Seal every completed experimental run with `ar_cli.py seal create` (SHA-256 + mtime snapshot). Never edit files inside a sealed `runs/<run-id>/` directory; create a new run ID instead and verify prior seals with `ar_cli.py seal verify`.
4. **Blind-Review Isolation:** Before every `RED_TEAM` or `VERIFY` review, build a stripped review packet via `ar_cli.py handoff build --role critical_reviewer` (which removes author self-praise and venue speculation). Run the critic in an isolated subagent or fresh headless session whenever the host supports it; otherwise run an explicit counterexample-first adversarial reset.
5. **Honest Negative Results & Stale Propagation:** Never conceal failed experiments, counterexamples, or broken proof steps. When a core assumption narrows or a claim fails, update `claims/ledger.jsonl`, run `ar_cli.py validate --propagate-stale` so every downstream theorem/experiment becomes `stale: true`, and either re-prove under the narrower hypothesis or package an honest `negative_result` report.
6. **Explicit Human Authorization for External Actions:** Never auto-submit manuscripts to conferences, journals, or arXiv, never push credentials or private datasets externally, and never declare third-party tool compatibility verified without executing a live local check.

---

## 6. Essential CLI Command Reference

All deterministic checks run with Python 3.10+ standard library only:

```bash
# Validate ledgers, schemas, literature citations, and propagate claim staleness
python3 <skill_dir>/scripts/ar_cli.py validate --workspace ./research_workspace --propagate-stale

# Seal a completed run and verify tamper integrity later
python3 <skill_dir>/scripts/ar_cli.py seal create --run-dir ./research_workspace/runs/run_001
python3 <skill_dir>/scripts/ar_cli.py seal verify --run-dir ./research_workspace/runs/run_001

# Build a context-isolated blind review handoff packet
python3 <skill_dir>/scripts/ar_cli.py handoff build \
  --workspace ./research_workspace --role critical_reviewer --round 1

# Compile TikZ or run a Matplotlib plot script and render 300 DPI QA PNGs
python3 <skill_dir>/scripts/ar_cli.py fig-render --input ./research_workspace/manuscript/figures/fig1.tex

# Lint LaTeX sources, logs, citations, captions, code-name leaks, and page bounds
python3 <skill_dir>/scripts/ar_cli.py paper-audit --workspace ./research_workspace

# Build the final SHA-256 release bundle with honest outcome classification
python3 <skill_dir>/scripts/ar_cli.py release --workspace ./research_workspace
```

Follow the state machine, enforce every deterministic gate, and prefer an airtight modest theorem or sharp negative finding over an overstated claim.

# EasyARIS CLI Guide

**English** | [Chinese](zh/cli-guide.md)

The EasyARIS local CLI is a **Python 3.10+ standard-library-only** toolkit that handles one-sentence routing, workspace initialization, LaTeX template binding, isolated `.venv` setup, stage progress inspection, human review recording, verification gates, reproducible run logging, and final release packaging.

---

## 1. Three Ways to Run the CLI (Pick the Shortest)

| Method | Command Style | Best For |
| :--- | :--- | :--- |
| **1. Global short command (recommended)** | `easyaris ...` or `ar ...` | Run `pip install -e .` once inside the cloned repository (or `pipx install .` / `uv tool install .`) to put `easyaris` and `ar` on `PATH`. |
| **2. Repo-root launcher (zero install)** | `./easyaris ...` (macOS/Linux) or `easyaris.cmd ...` (Windows) | Cloned repository with no `pip install` step needed. |
| **3. Direct script path (installed skill)** | `python3 <skill_dir>/scripts/ar_cli.py ...` | Inside an AI coding software skill directory when only `skills/autoresearch/` is installed. |

### Automatic Workspace Discovery (No Need to Repeat `-w`)

All everyday workspace commands (`lit`, `config`, `report`, `peer-review`, `revise`, `review-loop`, `review`, `status`, `pause`, `resume`, `check`, `validate`, `env`, `template`, `tracks`, `audit`, `tidy`, `pack`, `release`) resolve the target workspace automatically in this order (advanced low-level controllers `state`, `track`, and `handoff` take explicit `--workspace <dir>`):
1. Explicit positional path or `-w <dir>` / `--workspace <dir>`
2. Environment variable `EASYARIS_WORKSPACE`
3. Current working directory `.` or the nearest parent directory containing `.autoresearch/state.json` (or legacy `state.json`)

Once you `cd ./research_workspace`, commands shorten to `easyaris lit brief`, `easyaris config`, `easyaris report`, `easyaris peer-review`, `easyaris check`, `easyaris tidy --check`, `easyaris pack --tidy`, `easyaris pause`, and `easyaris review "..."`.

---

## 2. Everyday Commands Cheatsheet

| Goal | Concise Command | What It Does |
| :--- | :--- | :--- |
| **Preview routing** | `easyaris infer "Find a topic in optimal transport targeting ICML."` | Auto-infers research starting point, oversight mode, progression strategy, domain, venue, and template (add `--brief` for a 1-line summary). |
| **Start in one line** | `easyaris start "Research KV cache compression targeting ICML using ./icml.zip template"` | Initializes `./research_workspace` (or `-w <dir>`) in clean **Layout v2.0** (6 visible top-level folders + `.autoresearch/`), splits venue-free `Research Context` from quarantined `Venue Context`, generates `process/literature/search/retrieval_brief.md`, binds the template, and sets up `<ws>/.venv`. |
| **Venue-blind literature retrieval** | `easyaris lit brief` / `easyaris lit audit` | Generates a standalone, target-venue-stripped retrieval prompt (`retrieval_brief.md` or 8 role briefs: `search_planner`, `literature_scout`, `cross_domain_scout`, `paper_reader`, `novelty_reviewer`, `citation_verifier`, `research_strategist`, `venue_analyst`), deduplicates papers (`lit add-paper`/`lit dedup`), audits venue bias (`R_target`, `R_largest`, `H_venue`, query bias) & saturation, and refreshes stale novelty verdicts (`lit update-spec`). |
| **View / set parameters** | `easyaris config --review-rounds 5 --review-panel standard --mode guided` | Views or updates workspace parameters (`--review-rounds`, `--review-panel standard\|deep\|single`, `--max-rounds`, `--max-runs`, `--max-hours` / `--max-wall-seconds`, `--mode`, `--entry-mode`, `--progression`, `--domain`, `--venue`, `--page-limit`) and syncs `.autoresearch/state.json`, `tracks.json`, `loop_state.json`, and `research.yaml`. |
| **Inspect progress & outputs** | `easyaris report` | Prints a human-readable Markdown dashboard of stage progress, Layout v2.0 hygiene status, budgets, gates `G0`–`G7`, branches, literature, claims, proofs, runs, reviews, revisions, active review loop, and blockers (add `--save` or `--json`). |
| **Independent parallel peer review** | `easyaris peer-review` | Auto-routes to your domain & target venue rubric, audits full project deliverables, generates **parallel multi-persona blind packets** (`standard`: 3 dispositions, `deep`: 4 dispositions), records panel critiques with zero-averaging synthesis, and writes a Review Report (`process/review/reviews/PEER_REV-*.md`). |
| **Project-wide revision (3 modes)** | `easyaris revise --mode internal` | Revises the **entire project** (scope, literature, proofs, baselines/experiments, code/runs, manuscript): `(a) internal`, `(b) external-prompt`, `(c) external --file <rev.md>` (structure-aware Markdown/table parser). |
| **Multi-round review/revision loop** | `easyaris review-loop start` | Runs configurable parallel-panel review/revision rounds (**default 5**, customizable via `easyaris config --review-rounds <N>`), never converges prematurely from deterministic pre-audit alone, and emits a Review Report each round so you can `record-panel`, `continue`, or `stop`. |
| **Record human review** | `easyaris review "Tighten Theorem 2 assumptions" -a revise` | Persists structured human feedback in `process/review/reviews/HUMAN_REV-*.json` and a checkpoint; supports `-a note`, `approve`, `revise`, `pause`, or `backtrack --to <STATE>`. |
| **Check quick status** | `easyaris status` | Prints concise JSON resume summary (`current_state`, budget, blockers, `allowed_next_states`). |
| **Pause / resume** | `easyaris pause "Reviewing proofs"` / `easyaris resume` | Suspends or resumes workflow execution cleanly on disk. |
| **Validate & propagate stale** | `easyaris check` | Runs `validate --propagate-stale` across claims, literature, reviews, decisions, recorded experiment runs, and workspace hygiene. |
| **Auto-setup workspace `.venv`** | `easyaris env` | Creates `<ws>/.venv` and installs missing Tier-1 Python packages; use `easyaris env --plan` to inspect without changing disk. |
| **Bind / inspect LaTeX template** | `easyaris template apply ./icml.zip` / `easyaris template inspect` | Applies a local `.zip`/folder/`.tex` or venue layout starter into `manuscript/`; remote URLs require `--allow-network`. |
| **View candidate branches** | `easyaris tracks` | Lists active, promoted, and pruned research branches and objective scores. |
| **Audit LaTeX manuscript** | `easyaris audit` | Checks table captions above tabulars, code-identifier leaks, citations, logs, dangling tail lines (ignoring standalone PDF page footers), and PDF page limits. |
| **Organize & clean workspace** | `easyaris tidy --check` / `easyaris tidy --clean-build` | Audits workspace cleanliness (`--strict`), previews (`--dry-run`) or executes safe v1 -> v2 migration, relocates stray `tmp/` & `plot_data/`, cleans build junk, and refreshes workspace `README.md` (alias: `organize`). |
| **One-click package deliverables** | `easyaris pack --tidy` | Cleans clutter, assembles categorized `release/{paper,code,proofs,results,reports,README.md,manifest.json}`, and exports a portable `release/<project_id>_deliverables.zip` (add `--include-process` to bundle `process/`; alias: `package`). |
| **Build release folder only** | `easyaris release` | Rebuilds categorized `release/` (`paper/`, `code/`, `proofs/`, `results/`, `reports/`, `README.md`, `manifest.json`) without creating a ZIP archive (pass `--zip` to also zip). |
| **Check & update skill** | `easyaris update --check` / `easyaris update --all-installed` | Compares local skill version/commit against GitHub (`main` or `--ref`), atomically refreshes installed skill copies across all 23 software paths (or from offline `--source`), and optionally builds a fresh `--export-zip` archive. |

---

## 3. Mid-Stage Progress Inspection & Human Review Workflow

At any point during an automated run, inspect the workspace and steer it without relying on chat memory:

```bash
# 1. Inspect the 12-stage progress bar, deliverables, gates, and blockers
easyaris report

# Save a timestamped Markdown snapshot to checkpoints/REPORT_latest.md
easyaris report --save

# 2. Approve the current stage (also clears any pause flag)
easyaris review "Candidate selection and baseline plan look solid." -a approve

# 3. Request a revision (add --severity blocker to block WRITE_MODULAR until resolved)
easyaris review "Add a non-trivial strong baseline on real traces." -a revise --severity blocker --claim CLM-002

# 4. Pause immediately for deeper human inspection
easyaris review "Hold execution while I verify Lemma 1." -a pause

# 5. Backtrack explicitly to an earlier allowed stage (logs decision + review + checkpoint)
easyaris review "Narrow Theorem 1 scope to Lipschitz kernels." -a backtrack --to SPECIFY
```

Every `easyaris review` call writes a schema-validated `reviews/HUMAN_REV-*.json` record (`reviewer_role: "human_researcher"`, `simulated_score_disallowed: true`), appends an event to `events.jsonl`, and updates `checkpoints/`, so future agent sessions and `easyaris report` always preserve your instructions.

---

## 4. Independent Parallel Paper Review, 3-Mode Project-Wide Revision & Multi-Round Loop

### 4.1 Domain- & Venue-Routed Parallel Multi-Persona Review (`peer-review` & Inner `handoff panel`)

Audit both **inner stages** (`RED_TEAM` / `VERIFY` via `easyaris handoff panel` + `handoff aggregate`) and **complete project deliverables** (`easyaris peer-review`) using parallel reviewers who share the exact same full-scope audit duty while bringing **distinct reviewing dispositions**:
- `adversarial_skeptic` — counterexample-first formalist hunting edge cases, hidden hypotheses, and constant slips
- `empirical_pragmatist` — methodological stress-tester attacking baselines, compute fairness, leakage, seeds, and ablations
- `novelty_positioning_referee` — cross-community referee checking adjacent disciplines, preprints, and single-venue tunnel vision
- `constructive_strategist` *(added in `--panel deep`)* — rigorous Area Chair perspective isolating minimal decisive repairs and notation/scope alignment

Zero-averaging synthesis preserves every concrete `blocker` or `major` raised by even a single persona and surfaces disagreements explicitly. Deterministic pre-audit alone emits `pending_panel_review` and never certifies `pass`.

```bash
# Inner workflow (RED_TEAM / VERIFY): generate parallel blind packets & aggregate verdicts
easyaris handoff panel --role critical_reviewer --round 1 --preset standard
easyaris handoff aggregate --round 1 --files process/review/reviews/REV-r01-adversarial_skeptic.json,process/review/reviews/REV-r01-empirical_pragmatist.json,process/review/reviews/REV-r01-novelty_positioning_referee.json

# Outer peer review: auto-routed domain/venue rubric + parallel persona panel packets
easyaris peer-review                                      # default: standard 3-persona panel
easyaris peer-review run --panel deep --venue osdi        # 4-persona deep panel
easyaris peer-review rubric                               # inspect routed domain/venue criteria

# Record per-persona or batch panel critiques & regenerate Panel Disagreement Synthesis report
easyaris peer-review record --review-id PEER_REV-001 --persona adversarial_skeptic --issues-file ./skeptic.json
easyaris peer-review record --review-id PEER_REV-001 --panel-file ./panel_results.json
```

Outputs saved automatically:
- Bias-stripped blind packet & parallel persona packets: `process/review/reviews/packets/PEER_REV-001_packet.md` + `PEER_REV-001_panel/<persona>.md` + `panel_manifest.json`
- Schema-valid review record: `process/review/reviews/PEER_REV-001.json`
- Scholarly Markdown Review Report (with Panel Synthesis & Disagreements): `process/review/reviews/PEER_REV-001_report.md`

### 4.2 Project-Wide Revision (`revise`) — Three Choices

Revision covers the **entire research project** in upstream-to-downstream order (`problem_scope` -> `literature` -> `theory_proofs` -> `experiments_baselines` -> `code_runs` -> `manuscript_figures`), not just manuscript wording:

```bash
# Choice (a): Revise the whole project from the internal independent review (Feature 1)
easyaris revise --mode internal --review-id PEER_REV-001 --apply-backtrack

# Choice (b) Step 1: Export a self-contained prompt to paste into any external model
easyaris revise --mode external-prompt
# -> saves process/review/reviews/external_prompts/EXT_PROMPT-001.md

# Choice (b) Step 2 & Choice (c): Directly feed an external model's review (JSON or structured Markdown/tables)
easyaris revise --mode external --file ./external_model_review.md --model "External-Frontier-Model" --apply-backtrack
# Or pass inline text directly:
easyaris revise --mode external --text "Blocker: Theorem 2 misses compactness assumption; Major: add multi-seed baseline on ImageNet-C"

# After applying project-wide fixes (proofs/code/runs/manuscript), mark completed & re-validate:
easyaris revise complete --revision-id REVISION-001 --summary "Fixed Lemma 2, recorded run_004, synced paper" --resolve-all
```

### 4.3 Configurable Multi-Round Review / Revision Loop (`review-loop`)

Default is **5 rounds** with the **`standard` 3-persona parallel panel** (fully customizable via `easyaris config --review-rounds <N> --review-panel standard|deep|single`). Deterministic pre-audit alone can **never** trigger premature Round-1 `"converged"` termination; even with `--stop-on-pass`, early convergence requires recorded qualitative panel critiques, `min_rounds` reached (default `2` when `--stop-on-pass` and `rounds >= 2`), and zero open blockers, majors, and minors:

```bash
# Optional: customize workspace default rounds & review panel preset
easyaris review-loop config --default-rounds 5 --panel deep

# Start a loop (uses workspace default, or override with --rounds N / --panel standard|deep|single)
easyaris review-loop start --rounds 5

# Record Round k parallel panel critiques directly into the active loop round
easyaris review-loop record-panel --panel-file ./round1_panel.json

# Inspect current round, remaining rounds, panel status, and round reports anytime
easyaris review-loop status

# After revising the project for Round 1, continue to Round 2 (emits Round 2 Review Report)
easyaris review-loop continue --summary "Closed Theorem 2 gap and recorded ablation run_003" --resolve-all

# Or stop manually at any round (writes process/review/reviews/LOOP-001_FINAL_SUMMARY.md)
easyaris review-loop stop --reason "All blockers and majors resolved after Round 2"
```

---

## 5. Prompt-Specified LaTeX Templates & Tiered Environment Setup

### Binding Conference / Journal LaTeX Templates

You can specify a template directly inside `easyaris start "..."` or at any time with `easyaris template apply`:

```bash
# Local ZIP archive, folder, or .tex/.cls/.sty file (applied automatically, with Zip-Slip protection)
easyaris template apply ./icml2026_template.zip

# Named venue or LaTeX class (uses local kpsewhich class if installed, else layout-matched fallback)
easyaris template apply IEEEtran

# Remote template URL — NEVER downloaded silently; requires explicit one-time confirmation
easyaris template apply https://example.org/neurips2026.zip --allow-network

# Inspect bound template manifest and scanned files
easyaris template inspect
```

### Two-Tier Workspace Environment Auto-Setup

EasyARIS separates low-risk workspace packages from privileged system changes:

- **Tier 1 — Automatic inside `<workspace>/.venv`:** `easyaris env` (and `easyaris start`) creates an isolated `<workspace>/.venv` (using `uv` if installed, else `python3 -m venv`) and installs domain-appropriate Python packages (`numpy`, `scipy`, `matplotlib`, `pytest`, plus `sympy`/`cvxpy`/`z3-solver`/`pandas` as needed, and `pypdfium2` + `pillow` when `pdftoppm` is absent). Global Python is never modified.
- **Tier 2 — Ask Once (Never Silent):** System package managers (`sudo`, `apt`, `brew`, `winget`, TeX Live, `tectonic`, Poppler) are never run automatically. Inspect the OS-specific confirmation plan anytime:

```bash
easyaris env --plan
```

---

## 6. Full Reference for Advanced Workflow Subcommands

All legacy and low-level commands remain 100% supported (whether invoked via `easyaris`, `ar`, `autoresearch-kit`, `./easyaris`, or `python3 skills/autoresearch/scripts/ar_cli.py`):

| Command | Purpose | Key Example |
| :--- | :--- | :--- |
| `init` | Explicit workspace initialization with full flags (`--domain`, `--venue`, `--entry-mode`, `--mode`, `--progression`, `--template`, `--auto-setup-venv`) | `easyaris init -w ./ws --domain mathematics --venue annals-of-mathematics` |
| `probe` | Probe OS, CPU/RAM/GPU, TeX, solvers, and Python / `.venv` capabilities | `easyaris probe --workspace ./ws` |
| `catalog` | List 24 domains & 97 venues, or register reusable custom styles | `easyaris catalog list-domains` / `easyaris catalog list-venues --domain computer-systems` |
| `track` | Full candidate branch lifecycle (`add`, `score`, `prune`, `focus`, `init-subproject`, `status`) | `easyaris track add --workspace ./ws --title "Sparse SOS bound"` |
| `state` | Low-level state machine controller (`transition`, `set-gate`, `record-run`, `decide`, `checkpoint`, `pause`, `unpause`, `resume`) | `easyaris state transition --workspace ./ws --to SCOUT` |
| `validate` | Fine-grained ledger, citation, review, and run-record validation (`--propagate-stale`, `--fail-on-stale`) | `easyaris validate ./ws --propagate-stale --fail-on-stale` |
| `run` | Record or check reproducible experiment run manifests (`run_manifest.json`) | `easyaris run record --run-dir ./ws/runs/run_001 --command "python3 src/eval.py"` / `easyaris run check --run-dir ./ws/runs/run_001` |
| `handoff` | Build stripped blind-review packets (removes promotional phrasing & simulated scores) | `easyaris handoff build --workspace ./ws --role critical_reviewer --round 1` |
| `fig-render` | Compile TikZ `.tex` (`pdflatex` / `tectonic`) or run Matplotlib `.py` (auto-uses `.venv`) and render 300 DPI QA PNGs (`pdftoppm` / `pypdfium2`) | `easyaris fig-render --input ./ws/manuscript/figures/fig1.tex --pass-index 1` |
| `paper-audit` | Alias for `audit` with optional standalone `--tex` / `--bib` / `--log` / `--pdf` flags | `easyaris paper-audit ./ws` |

---

## 7. Related Guides

- [Usage Modes & 24 × 97 Discipline Catalog](modes-and-domains.md)
- [Installation Hub (23 Software Families · 7 Methods)](install/README.md)
- [How to Use Each Installation Method (Step-by-Step Examples)](install/methods-examples.md)
- [Research Integrity & AI Disclosure Policy](research-integrity.md)
- [Publication-Grade Figure Guide](figure-aesthetics-guide.md)
- [Modular Section-by-Section Writing Guide](section-by-section-writing.md)

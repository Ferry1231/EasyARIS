# Workspace Organization & Packaging Standards (Layout v2.0)

Standard scientific research separates **primary deliverables**, **structured workflow process records**, **standardized release outputs**, and **internal runtime/scratch state**. Every EasyARIS workspace initialized with `easyaris start` / `ar_cli.py init` uses **Layout v2.0** by default and enforces clear placement rules throughout the workflow.

---

## 1. Standardized Directory Architecture (Layout v2.0)

Every standard workspace exposes **at most 6 visible top-level folders** plus `README.md` and `research.yaml`. Runtime bookkeeping and temporary scratch live inside hidden `.autoresearch/`:

```text
<workspace>/
├── README.md                         # Auto-generated workspace guide, live counts & commands
├── research.yaml                     # Human-editable project config (modes, domain, venue, budgets)
├── manuscript/                       # Primary paper deliverables
│   ├── main.tex                      # Modular root LaTeX document
│   ├── main.pdf                      # Compiled manuscript PDF (when TeX engine available)
│   ├── references.bib                # Verified BibTeX bibliography
│   ├── claim_evidence.md             # Claim-to-evidence traceability table
│   ├── sections/                     # Modular .tex section drafts
│   ├── figures/                      # Publication-ready vector PDF/PNG figures & sources
│   └── tables/                       # LaTeX tables (.tex)
├── src/                              # Clean, runnable research code & plotting scripts
├── experiments/                      # Experiment specs, recorded runs & raw plot data
│   ├── specs/                        # Benchmark/ablation configurations & experiment plans
│   ├── runs/                         # Immutable per-run directories: run_001_<slug>/
│   │   └── run_001_<slug>/           #   run_manifest.json, metrics.json, plot_data/, logs
│   └── plot_data/                    # Shared aggregated plotting data (CSV/JSON/NPZ)
├── proofs/                           # Mathematical proofs, lemmas, formalizations & scripts
├── process/                          # Categorized workflow process archive (never mixed with root)
│   ├── literature/                   # Venue-blind search context, plans, ledger, notes & audits
│   │   ├── context/                  #   research_context.json (venue-free) & venue_context.json
│   │   ├── search/                   #   retrieval_brief.md, research_space.json, coverage_report.json
│   │   ├── library/                  #   candidates.jsonl, full_text/, reading_notes/
│   │   ├── assessment/               #   novelty_review.md, venue_alignment.md, cross_domain_analysis.md
│   │   └── verification/             #   venue_bias_report.json, citation_audit.json
│   ├── planning/                     # Exploration & project scoping
│   │   ├── topics/                   #   Candidate directions/topics (candidates.json)
│   │   ├── tracks/                   #   Multi-candidate/adaptive/portfolio track registry
│   │   └── plans/                    #   Formal specification & falsification plans (PLAN-001.json)
│   ├── verification/                 # Scientific audit trail
│   │   ├── claims/                   #   Claim ledger (ledger.jsonl)
│   │   ├── decisions/                #   Gate decisions & scope changes (DEC-001.json)
│   │   └── evidence/                 #   Cross-run verification memos & negative findings
│   ├── review/                       # Independent peer review & revision history
│   │   ├── reviews/                  #   Structured reviews (REV-001.json, PEER_REVIEW_*.md)
│   │   ├── revisions/                #   Whole-project revision plans & loop state
│   │   └── handoffs/                 #   Stripped blind-review handoff packets
│   └── checkpoints/                  # Milestone snapshots (CP_r01_<stage>.md, REPORT_latest.md)
├── release/                          # Standardized publication-ready results package
│   ├── README.md                     # Deliverables manifest & reproduction guide
│   ├── manifest.json                 # Structured inventory (bundle_status, sections, claims, runs)
│   ├── paper/                        # Clean LaTeX source, figures, tables, bib & PDF (no build junk)
│   ├── code/                         # Clean runnable code (no __pycache__, .venv, or scratch)
│   ├── proofs/                       # Verified proof artifacts (included when non-empty)
│   ├── results/                      # Key metrics, plot_data & run manifests (included when non-empty)
│   ├── reports/                      # Verification summary, limitations, disclosure & final review
│   └── <project_id>_deliverables.zip # Optional one-click portable archive via `easyaris pack`
└── .autoresearch/                    # Hidden engine runtime & temporary scratch
    ├── state.json                    # Workflow state machine & budget counters
    ├── events.jsonl                  # Append-only audit event log
    ├── environment.json              # Detected tool/hardware capabilities
    ├── custom_registry/              # Auto-generated guides for unlisted domains/venues
    └── scratch/                      # Temporary scripts, figure QA passes (figure_qa/), debug dumps
```

---

## 2. Strict File Placement Contract

Every agent, script, and subagent MUST place artifacts strictly according to this table:

| Artifact Category | Canonical Destination (Layout v2.0) |
| :--- | :--- |
| Paper `.tex`, `.bib`, compiled `.pdf`, `claim_evidence.md` | `manuscript/` (`sections/`, `figures/`, `tables/`) |
| Clean implementation, training, evaluation, plotting code | `src/` |
| Experiment configs, hyperparameter grids | `experiments/specs/` |
| Per-run outputs, `metrics.json`, `run_manifest.json`, per-run `plot_data/` | `experiments/runs/<run-id>/` |
| Shared cross-run plotting data (CSV/JSON/NPZ) | `experiments/plot_data/` |
| Formal proofs, Lean/Coq/SymPy verification scripts, derivations | `proofs/` |
| Literature ledgers, reading notes, search briefs, bias/citation audits | `process/literature/` |
| Candidate topics, idea tracks, formal research plans | `process/planning/{topics,tracks,plans}/` |
| Claim ledger, gate decisions, verification memos | `process/verification/{claims,decisions,evidence}/` |
| Blind reviews, revision plans, stripped handoff packets | `process/review/{reviews,revisions,handoffs}/` |
| Milestone checkpoints & progress reports | `process/checkpoints/` |
| Standardized deliverables bundle & portable ZIP | `release/` (`paper/`, `code/`, `proofs/`, `results/`, `reports/`) |
| Temporary scripts, intermediate debug files, `figure_qa` passes, cache | `.autoresearch/scratch/` |
| Engine state, event log, environment probe, custom domain/venue guides | `.autoresearch/` |

---

## 3. Hard Hygiene Rules & Prohibitions

1. **Zero Scratch Folders at Workspace Root:** NEVER create `tmp/`, `temp/`, `scratch/`, `cache/`, `logs/`, or `.ar_tmp/` at the workspace root. All temporary scripts, scratch outputs, and figure QA passes (`qa_pass*`) MUST go inside `.autoresearch/scratch/`.
2. **Zero Stray Data or Figure Folders at Root:** NEVER create `plot_data/`, `figures/`, `figs/`, or `tables/` at the workspace root. Put plotting data inside `experiments/runs/<run-id>/plot_data/` (or `experiments/plot_data/`) and publication figures/tables inside `manuscript/figures/` and `manuscript/tables/`.
3. **Zero Loose Root Files:** Do NOT leave stray `.py`, `.sh`, `.csv`, `.json`, `.log`, `.aux`, `.out`, `.pdf`, or scratch `.md` files in the workspace root. Only `README.md`, `research.yaml`, `.gitignore`, and deliberate project root files belong there.
4. **No Legacy Flat Folders in Layout v2.0:** Do NOT recreate flat top-level folders (`claims/`, `reviews/`, `revisions/`, `handoffs/`, `decisions/`, `evidence/`, `plans/`, `topics/`, `tracks/`, `checkpoints/`, `literature/`, `runs/`) in a Layout v2.0 workspace. Always resolve paths through the CLI (`easyaris`) or `ws_path(ws, key)`.
5. **Clean Standardized Naming:** Use lowercase `snake_case` without spaces for files and folders. Follow structured IDs: `PLAN-001.json`, `CLM-001`, `REV-001.json`, `DEC-001.json`, `CP_r01_<stage>.md`, `run_001_<short_slug>`, `fig_01_<slug>.tex`.
6. **Zero Build Clutter in `release/`:** Never copy LaTeX auxiliary files (`*.aux`, `*.log`, `*.out`, `*.fls`, `*.fdb_latexmk`, `*.synctex.gz`, `*.toc`, `*.bbl`, `*.blg`), Python caches (`__pycache__/`, `*.pyc`), virtual environments (`.venv/`), or figure QA directories (`qa_pass*`) into `release/` or exported ZIP archives. Note: keep `manuscript/main.log` inside `manuscript/` until `POLISH_WHOLE` finishes so `easyaris audit` can inspect LaTeX warnings; `easyaris pack` automatically excludes `*.log` from `release/paper/`.

---

## 4. Stage-End Hygiene Gates & CLI Commands

Run workspace hygiene checks before major handoffs and ALWAYS before `PACKAGE`:

- **After `EXECUTE`:** Confirm every run lives under `experiments/runs/<run-id>/` with `run_manifest.json` and no stray `tmp/` or root `plot_data/` was left behind (`easyaris tidy --check`).
- **After `WRITE_MODULAR` / `POLISH_WHOLE`:** Confirm figures/tables are inside `manuscript/figures/` and `manuscript/tables/`, QA passes stay inside `.autoresearch/scratch/figure_qa/`, and run `easyaris tidy --clean-build` to clean auxiliary clutter.
- **At `PACKAGE` (Mandatory):** Run `easyaris pack --tidy` (or `easyaris tidy --clean-build && easyaris pack`) so the workspace is spotless, `README.md` is refreshed, `release/` contains only clean categorized deliverables, and a portable `<project_id>_deliverables.zip` is ready to share.

### Everyday CLI Commands

```bash
# 1. Audit workspace cleanliness (returns exit code 1 under --strict if cluttered)
easyaris tidy --check
easyaris tidy --check --strict

# 2. Preview cleanup or Legacy v1.0 -> Standard v2.0 migration without modifying files
easyaris tidy --dry-run

# 3. Organize workspace, migrate legacy flat folders into process/, relocate stray tmp/ & plot_data/, clean build junk
easyaris tidy --clean-build

# 4. Also clear .autoresearch/scratch/ temporary files when no longer needed
easyaris tidy --clean-build --purge-scratch

# 5. One-click clean + standardized release/ assembly + portable ZIP export
easyaris pack --tidy
easyaris pack --tidy --include-process          # Also bundle process/ inside ZIP for full auditability
easyaris pack --output ./submission_bundle.zip  # Custom ZIP destination
```

---

## 5. Legacy v1.0 Compatibility & Safe Migration

- Older workspaces with root `state.json` and flat top-level folders (`Layout v1.0`) remain **100% readable and runnable** across every `easyaris` command without forced migration.
- Running `easyaris tidy` on a Legacy v1.0 workspace safely migrates all standard directories into `process/`, `experiments/runs/`, and `.autoresearch/`, rewrites internal relative path pointers (`state.json`, `research.yaml`, `claims/ledger.jsonl`, `decisions/*.json`), regenerates `README.md` and `.gitignore`, and logs a `workspace_organized` event.
- **Safety guarantee:** Ambiguous user-created files or unknown root directories are **never deleted or silently moved** — `tidy` preserves them untouched and reports suggested target folders so the user stays in full control.

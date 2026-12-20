# Workspace Organization & One-Click Packaging (Layout v2.0)

**English** | [Chinese](zh/workspace-organization.md)

EasyARIS enforces a clean, standardized research workspace (**Layout v2.0**) that separates **primary deliverables**, **structured workflow process records**, **standardized release bundles**, and **hidden engine runtime/scratch state**. Every new project created by `easyaris start` uses Layout v2.0 automatically, and older flat workspaces (`Layout v1.0`) remain fully compatible and can be upgraded in one command via `easyaris tidy`.

---

## 1. Standardized Directory Architecture

Instead of dumping 15–20 flat bookkeeping folders and temporary `tmp/` / `plot_data/` clutter into the project root, every standard EasyARIS workspace exposes **at most 6 clean top-level folders** plus `README.md` and `research.yaml`:

```text
<workspace>/
├── README.md                         # Auto-generated workspace overview, counts & CLI guide
├── research.yaml                     # Human-editable project config (modes, domain, venue, budgets)
├── manuscript/                       # Primary paper deliverables
│   ├── main.tex                      # Modular root LaTeX document
│   ├── main.pdf                      # Compiled paper PDF (when TeX engine available)
│   ├── references.bib                # Verified BibTeX bibliography
│   ├── claim_evidence.md             # Claim-to-evidence traceability table
│   ├── sections/                     # Modular .tex section drafts
│   ├── figures/                      # Publication-ready vector PDF/PNG figures & sources
│   └── tables/                       # Programmatically generated LaTeX tables
├── src/                              # Clean, runnable research code & plotting scripts
├── experiments/                      # Experiment specs, recorded runs & raw plot data
│   ├── specs/                        # Experiment configs, ablation plans & task specs
│   ├── runs/                         # Immutable per-run outputs: run_001_<slug>/
│   └── plot_data/                    # Shared cross-run numeric plot datasets
├── proofs/                           # Mathematical proofs, derivations & formal scripts
├── process/                          # Categorized workflow process archive
│   ├── literature/                   # Venue-blind search contexts, plans, ledger, notes & audits
│   ├── planning/                     # topics/, tracks/, plans/
│   ├── verification/                 # claims/, decisions/, evidence/
│   ├── review/                       # reviews/, revisions/, handoffs/
│   └── checkpoints/                  # Milestone snapshots (CP_*.md, REPORT_latest.md)
├── release/                          # Standardized publication-ready results package
│   ├── README.md                     # Deliverables guide & reproduction checklist
│   ├── manifest.json                 # Structured deliverables inventory & bundle status
│   ├── paper/                        # Clean LaTeX, figures, tables, bib & PDF (zero build junk)
│   ├── code/                         # Clean runnable code (caches & .venv excluded)
│   ├── proofs/                       # Verified proof files (included when non-empty)
│   ├── results/                      # Key metrics, plot_data & run manifests (when non-empty)
│   ├── reports/                      # Claim-evidence, limitations, disclosure, replay & review
│   └── <project_id>_deliverables.zip # Portable archive produced by `easyaris pack`
└── .autoresearch/                    # Hidden engine runtime & temporary scratch
    ├── state.json                    # Workflow state machine & budget counters
    ├── events.jsonl                  # Append-only audit event stream
    ├── environment.json              # Detected tool/hardware capabilities
    ├── custom_registry/              # Auto-generated guides for unlisted domains/venues
    └── scratch/                      # Temporary scripts, figure QA passes (figure_qa/) & debug files
```

---

## 2. Process vs. Results Placement Rules

| Artifact Category | Canonical Location | Strictly Prohibited |
| :--- | :--- | :--- |
| Manuscript, figures, tables, BibTeX | `manuscript/` (`sections/`, `figures/`, `tables/`) | Loose `.tex`/`.pdf`/`.aux` files or `figures/` at root |
| Runnable code & plotting scripts | `src/` | Loose `.py`/`.sh` files at workspace root |
| Experiment configs & per-run outputs | `experiments/specs/`, `experiments/runs/<id>/` | Flat `runs/` or root `plot_data/` folders |
| Mathematical proofs & formal checks | `proofs/` | Proof drafts mixed with scratch files |
| Literature, plans, claims, reviews, handoffs, checkpoints | `process/{literature,planning,verification,review,checkpoints}/` | 15+ flat process folders cluttering root |
| Temporary scripts, debug logs, figure QA renders | `.autoresearch/scratch/` (`figure_qa/`) | Root `tmp/`, `temp/`, `scratch/`, `logs/`, or `qa_pass*` inside `manuscript/figures/` |
| Final shareable deliverables | `release/{paper,code,proofs,results,reports}/` | LaTeX build junk (`*.aux`, `*.log`, `*.out`), `__pycache__/`, `.venv/` inside `release/` |

---

## 3. Organizing & Auditing Existing Workspaces (`easyaris tidy`)

If an older project uses the legacy flat v1.0 layout, or an agent session left stray `tmp/`, `plot_data/`, `__pycache__/`, or LaTeX build files behind, use `easyaris tidy` (alias `easyaris organize`):

```bash
# 1. Audit workspace cleanliness (returns exit code 1 under --strict when cluttered)
easyaris tidy --check
easyaris tidy --check --strict

# 2. Preview every planned move or cleanup without touching any file
easyaris tidy --dry-run

# 3. Organize workspace: migrate v1 -> v2, move stray tmp/ & plot_data/, clean build junk
easyaris tidy --clean-build

# 4. Also clear temporary files inside .autoresearch/scratch/
easyaris tidy --clean-build --purge-scratch
```

### Safety Guarantees
- **Zero data loss:** Ambiguous user-created files or unknown root folders are **never deleted or silently relocated** — `easyaris tidy` keeps them untouched and reports suggested target folders.
- **Automatic pointer updates:** When migrating a legacy v1.0 workspace to Layout v2.0, `tidy` automatically rewrites workspace-relative references inside `.autoresearch/state.json`, `research.yaml`, `process/verification/claims/ledger.jsonl`, and `process/verification/decisions/*.json` so `easyaris check` and `easyaris run check` keep passing seamlessly.
- **Audit-safe build cleanup:** `--clean-build` cleans `.aux`, `.out`, `.fls`, `.fdb_latexmk`, `.synctex.gz`, `__pycache__/`, and `qa_pass*` while preserving `manuscript/main.log` inside `manuscript/` so `easyaris audit` can still inspect LaTeX warnings.

---

## 4. One-Click Standardized Packaging (`easyaris pack`)

When your research is ready to review, archive, or share with collaborators, run `easyaris pack` (alias `easyaris package`):

```bash
# Clean workspace, assemble categorized release/ bundle, and export portable ZIP
easyaris pack --tidy

# Also include the categorized process/ archive inside the ZIP for full auditability
easyaris pack --tidy --include-process

# Export to a custom ZIP path
easyaris pack --tidy --output ./exports/my_paper_submission.zip

# Refresh release/ folder cleanly without generating a ZIP
easyaris pack --no-zip
```

### What `easyaris pack` Produces
1. **`release/paper/`** — Clean LaTeX source, `sections/`, `figures/`, `tables/`, `references.bib`, and compiled `main.pdf` (every `*.aux`, `*.log`, `*.out`, `*.bbl`, `*.synctex.gz`, and `qa_pass*` folder is stripped automatically).
2. **`release/code/`** — Clean source code from `src/` (omitted if empty; `__pycache__/`, `*.pyc`, and `.venv/` excluded).
3. **`release/proofs/`** — Verified proof files from `proofs/` (omitted if empty).
4. **`release/results/`** — Recorded `run_manifest.json`, `metrics.json`, and `plot_data/` from `experiments/runs/` (omitted if empty).
5. **`release/reports/`** — Generated `claim_evidence.md`, `limitations.md`, `disclosure.md`, `reproduction.md`, and latest final peer-review / loop summary report when present.
6. **`release/README.md` & `release/manifest.json`** — Structured inventory with explicit `bundle_status` (`verified_draft`, `negative_result`, or `incomplete_budget_stop`).
7. **`release/<project_id>_deliverables.zip`** — Self-contained, clean ZIP archive ready to send or upload (plus `process_archive/` when `--include-process` is set).

---

## 5. Legacy v1.0 Backward Compatibility

Workspaces initialized before Layout v2.0 (with root `state.json` and flat folders) continue to work out of the box across every EasyARIS command (`status`, `report`, `check`, `peer-review`, `revise`, `review-loop`, `lit`, `release`, `pack`). You can keep working in place or migrate safely at any time with `easyaris tidy --clean-build`.

See also: [EasyARIS CLI Guide](cli-guide.md) · [Research Integrity & Gates](research-integrity.md) · [Workspace Organization Reference](../skills/autoresearch/references/workspace-organization.md).

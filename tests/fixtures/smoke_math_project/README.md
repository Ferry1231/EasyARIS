# Exact Bernstein Saturation Gap vs. Degree-2 Sum-of-Squares Certificate on [-1, 1]

- **Project ID:** `smoke-bernstein-vs-sos` | **Layout:** `v2.0` | **Stage:** `STOP`
- **Domain / Target Venue:** `unspecified` / `generic-preprint`
- **Modes:** starting point=`domain-driven` | oversight=`review-on-demand` | progression=`adaptive`

## Workspace Directory Map

| Folder | Role | Current Contents |
| :--- | :--- | :--- |
| `manuscript/` | Paper source, figures, tables, bibliography & compiled PDF | `7` file(s) |
| `src/` | Clean runnable research & baseline code | `1` file(s) |
| `experiments/` | Experiment specs (`specs/`) and recorded runs (`runs/<run-id>/`) | `1` run(s) |
| `proofs/` | Mathematical proofs, lemmas & formal verification files | `2` file(s) |
| `process/` | Standardized research process archive (`literature/`, `planning/`, `verification/`, `review/`, `checkpoints/`) | `2` papers · `3` claims |
| `release/` | Final publication-ready deliverable package (`paper/`, `code/`, `proofs/`, `results/`, `reports/`) | `7` file(s) |
| `.autoresearch/` | Internal workflow state (`state.json`, `events.jsonl`, `environment.json`, `scratch/`) | Managed by CLI |

## Everyday Commands

```bash
easyaris report                      # Live progress, deliverables, gates & hygiene status
easyaris check                       # Validate ledgers, citations, runs & workspace hygiene
easyaris tidy --clean-build          # Organize process files & clean build/cache clutter
easyaris pack --tidy                 # Assemble clean release/ folder + portable ZIP archive
```

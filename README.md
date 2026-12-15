# `autoresearch-skill` — Subscription-First Cross-Host AutoResearch Skill & Deterministic Local Toolkit

**English** | [中文文档 (README_ZH.md)](README_ZH.md)

> **Run an end-to-end, auditable scientific research workflow using the AI subscription you already pay for — NO massive pay-per-token API bills, NO fabricated citations, and NO simulated "Strong Accept / Oral" gate bypasses.**

`autoresearch-skill` combines a lean, progressive-disclosure **Open Agent Skill** (`skills/autoresearch/SKILL.md`) with a **Python 3.10+ standard-library-only deterministic verification engine** (`skills/autoresearch/scripts/ar_cli.py`). Start from a coarse research domain and drive a rigorous 11-state loop all the way to verified theorems, sealed code experiments, publication-grade TikZ/Matplotlib figures, and a section-by-section polished LaTeX manuscript — or to an equally honest **negative result** or **budget-exhaustion wrap-up**.

---

## Why Subscription-First + Deterministic Local Gates?

- **Zero Mandatory API Orchestrator:** Runs directly inside ChatGPT/Codex, Claude Code, Google Antigravity, TRAE, DeepSeek Harness (`dsh`), or WorkBuddy (App, IDE, or CLI) using your existing subscription.
- **Zero Required Python Dependencies:** All 10 local toolkit modules (`ar_cli.py`, `state_manager.py`, `ledger_validator.py`, `archive_sealer.py`, `handoff_builder.py`, `figure_qa.py`, `paper_auditor.py`, `build_release_bundle.py`, `env_probe.py`, `init_project.py`) use **Python 3.10+ stdlib only** (`dependencies = []`). Optional tools (`pdflatex`, `pdftoppm`, `matplotlib`, `sympy`, `pytest`) are detected gracefully by `ar_cli.py probe`.
- **Single Source of Truth:** All skill logic lives once in `skills/autoresearch/`. Host directories under `plugins/` are thin wrappers only — zero duplicated prompts or scripts.

---

## 60-Second Quickstart

### 1. Install for Your AI Host (macOS / Linux / Windows)

```bash
# macOS / Linux (pick your host or run `./install.sh` for interactive menu)
./install.sh --host codex --scope global                      # ~/.agents/skills/autoresearch
./install.sh --host claude-code --scope global --install-plugin  # Skill + blind-review subagents
./install.sh --host antigravity --scope global                # ~/.gemini/config/skills/autoresearch
./install.sh --host trae --scope global                       # ~/.trae/skills/autoresearch
./install.sh --host dsh --scope global                        # ~/.agents/skills/autoresearch + dsh notes
./install.sh --host workbuddy --scope global                  # ~/.workbuddy/skills/autoresearch
./install.sh --export-zip ./autoresearch-skill.zip            # Clean .zip for GUI Upload Skill
```

Windows PowerShell:
```powershell
.\install.ps1 -HostName codex -Scope global
.\install.ps1 -HostName claude-code -Scope global -InstallPlugin
.\install.ps1 -ExportZip .\autoresearch-skill.zip
```

Dedicated App + IDE + CLI tutorials:
- [Codex](docs/install/codex.md) · [Claude Code](docs/install/claude-code.md) · [Antigravity](docs/install/antigravity.md) · [TRAE](docs/install/trae.md) · [DeepSeek Harness (`dsh`)](docs/install/dsh.md) · [WorkBuddy](docs/install/workbuddy.md)
- Honest verification status matrix: [docs/compatibility.md](docs/compatibility.md)

### 2. Invoke with Just 3 Inputs

Prompt your host (e.g., `$autoresearch` in Codex, `/autoresearch` or `/goal` in Antigravity, or skill activation in Claude Code / TRAE / `dsh` / WorkBuddy):

```text
Domain: Sharp polynomial positivity bounds vs. SOS certificates on compact intervals
Profile: ml-theory-ot
Mode: review-on-demand  (or: guided | autonomous)
```

### 3. Try the Deterministic Local CLI Directly

```bash
# Probe OS, CPU/GPU, LaTeX/TikZ, poppler, and optional Python packages
python3 skills/autoresearch/scripts/ar_cli.py probe

# Initialize a standardized research workspace
python3 skills/autoresearch/scripts/ar_cli.py init \
  --workspace ./my_research --project-id my-study --profile ml-theory-ot --mode review-on-demand

# Validate claim DAG (with automatic stale propagation), literature citations, and sealed archives
python3 skills/autoresearch/scripts/ar_cli.py validate --workspace ./my_research --propagate-stale

# Optional pip CLI installation (still zero runtime dependencies)
pip install -e .
autoresearch-kit --help
```

---

## Eleven-State Workflow & Hard Verification Gates

```text
INIT ─► SCOUT ─► SELECT ─► SPECIFY ─► RED_TEAM ─► EXECUTE ─► VERIFY ─► DECIDE
                    ▲         ▲          │           ▲          │        │
                    └─────────┴──────────┘           └──────────┘        ├──► WRITE_MODULAR ─► POLISH_WHOLE ─► PACKAGE ─► STOP
                              (scope narrow / topic pivot)               ├──► PACKAGE (honest negative_result)
                                                                         └──► STOP (budget exhausted / blocker halt)
```

### Three Human Oversight Modes
| Mode | Behavior |
| :--- | :--- |
| `guided` | Pauses for human approval after topic selection (`SELECT`), major pivots, and before `PACKAGE`. |
| `review-on-demand` *(default)* | Runs autonomously while writing concise `checkpoints/CP_*.md` milestones so you can inspect or steer anytime. |
| `autonomous` | Runs end-to-end inside strict `max_rounds` / `max_wall_seconds` / `max_execution_runs` budgets, stopping gracefully on exhaustion or missing permissions. |

### Hard Gates Enforced in Python (`state_manager.py` + `ledger_validator.py`)
- **Zero Simulated-Score Overrides:** Review files containing `"Strong Accept / Oral"` never bypass open `blocker` issues or unproved theorem promotions.
- **Orthogonal Theory vs. Empirical Status:** Empirical finite-grid/PGD agreement (`supported_finite`) can **never** upgrade a `conjectured` claim into `allowed_in_manuscript_as: theorem`.
- **Automatic Stale Propagation:** Incrementing an upstream assumption version (`ASM-001` v1 -> v2) or refuting a lemma transitively flags every downstream theorem and experiment as `stale: true`, blocking manuscript writing until re-verified.
- **Immutable SHA-256 Run Seals:** `archive_sealer.py` seals completed `runs/<run-id>/` directories and fails non-zero upon any silent file edit, deletion, or insertion.
- **Blind-Review Isolation:** `handoff_builder.py` strips author self-praise, venue-tier hype, and simulated scores before generating critic/verifier packets (`handoffs/r<NN>_*.md`).

---

## Four Built-In Domain Profiles

| Profile | File | Specialized Guardrails |
| :--- | :--- | :--- |
| **Mathematics & Combinatorics** | [math-combinatorics.md](skills/autoresearch/references/profiles/math-combinatorics.md) | Extremal bounds, flag algebras, symmetry reduction checks, zero-solver `python3 -S` exact rational (`Fraction`) certificate replay. |
| **ML Theory & Optimal Transport** | [ml-theory-ot.md](skills/autoresearch/references/profiles/ml-theory-ot.md) | Same-class upper/lower bounds, trivial/static baseline checks, SOS/SDP Slater duality, storage vs. fixed-accuracy wall time. |
| **Theoretical & High-Energy Physics** | [theo-hep-physics.md](skills/autoresearch/references/profiles/theo-hep-physics.md) | Symbolic EFT/amplitudes/RG flow, dimensional analysis, gauge/Lorentz/discrete symmetry, Ward identities, classical/weak-coupling/large-$N$ limits. |
| **CS, AI & Systems** | [cs-ai-systems.md](skills/autoresearch/references/profiles/cs-ai-systems.md) | Leak-free train/val/test splits, compute/token-matched strong baselines, multi-seed CIs, ablations, honest `"unknown"` telemetry when unavailable. |

---

## Oral-Grade Figure Studio & Section-by-Section Paper Pipeline

- **Figure Studio** ([docs/figure-aesthetics-guide.md](docs/figure-aesthetics-guide.md)):
  - Routes conceptual teasers & architecture pipelines strictly to **native standalone LaTeX TikZ** (`tikz_teaser_starter.tex`, matching paper fonts, >= 4–5 pt padding, visual math primitives instead of text walls).
  - Routes quantitative plots strictly to **decoupled Matplotlib** (`matplotlib_pub_style.py`, Okabe–Ito colorblind-safe palette, `pdf.fonttype=42`, reading solely from sealed `runs/*/plot_data/`).
  - Enforces a **10-Point Oral Visual Rubric** across **>= 2 passes** of 300 DPI PNG inspection via `ar_cli.py fig-render`.
- **Section-by-Section -> Whole-Paper Writing** ([docs/section-by-section-writing.md](docs/section-by-section-writing.md)):
  - Locks `macros.tex` & claims first (Unit 0), audits appendix proofs before main theorems (Unit 1), programmatically generates tables with `\caption` strictly ABOVE `\begin{tabular}` (Unit 2), optimizes main sections one by one with **Title & Abstract written LAST** (Unit 3), then runs holistic micro-typography + `ar_cli.py paper-audit` without margin/font/negative-`\vspace` hacks (Unit 4).

---

## Six Non-Negotiable Scientific Integrity Laws

Full policy: [docs/research-integrity.md](docs/research-integrity.md).
1. Never fabricate citations, solver runs, proofs, or numbers.
2. Never use simulated reviewer scores (`"Strong Accept / Oral"`) to override hard verification gates.
3. Never overwrite sealed experimental archives (`runs/<run-id>/` with SHA-256 manifests).
4. Never silently drop negative results or failed gates; downgrade claims or pivot honestly.
5. Never auto-submit to conferences/arXiv or leak private data without explicit user authorization.
6. Never claim third-party host compatibility as verified without running a live local test.

---

## Examples & Verification Suite

- [`examples/replay_negative_gate/`](examples/replay_negative_gate/): Proves `state_manager.py` blocks unproved theorem promotion despite a `"Strong Accept / Oral"` score until the claim is honestly downgraded to `negative_result`.
- [`examples/replay_stale_claim/`](examples/replay_stale_claim/): Proves narrowing `ASM-001` (v1 -> v2) transitively marks downstream lemmas, theorems, and empirical findings `stale: true`.
- [`examples/smoke_math_project/`](examples/smoke_math_project/): Complete verified end-to-end run proving and certifying in `python3 -S` exact rational (`Fraction`) arithmetic the sharp parity-resolved Bernstein saturation gap ($-1/(r-1)$ for even $r \ge 2$, $-1/r$ for odd $r \ge 3$) vs. exact $0$ SOS gap at $r = 2$ for $f(x) = x^2$ on $[-1, 1]$.

Run the full test suite (works with `pytest` OR stdlib `unittest`):
```bash
pytest -v
# Or zero-dependency stdlib fallback:
python3 -m unittest discover -s tests -v
```

## License

MIT License — see [LICENSE](LICENSE).

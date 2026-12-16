# `autoresearch-skill` — Subscription-First Cross-Host AutoResearch Skill & Deterministic Local Toolkit

**English** | [中文文档 (README_ZH.md)](README_ZH.md)

> **Start an end-to-end, auditable scientific research workflow with a single sentence using the AI subscription you already pay for — NO massive API bills, NO rigid config forms, NO fabricated citations, and NO simulated "Strong Accept / Oral" gate bypasses.**

`autoresearch-skill` pairs a lean, progressive-disclosure **Open Agent Skill** (`skills/autoresearch/SKILL.md`) with a **Python 3.10+ standard-library-only deterministic verification, routing, and multi-track engine** (`skills/autoresearch/scripts/ar_cli.py`). Give it one sentence — *"帮我在人工智能领域，并完成一项面向 NeurIPS 的研究"* — and it automatically infers your entry mode, oversight mode, idea progression strategy, discipline guide (from **24 first-level academic disciplines**), and conference/journal playbook (from **97 flagship venues** + **user-defined custom modes**).

---

## Why Subscription-First + Deterministic Local Gates?

- **One-Sentence Zero-Friction UX:** Never forces users to fill out verbose configuration sheets; `ar_cli.py infer` and `ar_cli.py init --prompt "..."` automatically resolve all modes, discipline, and target venue while allowing any flag to be overridden explicitly.
- **Zero Mandatory API Orchestrator:** Runs directly inside ChatGPT/Codex, Claude Code, Google Antigravity, TRAE, DeepSeek Harness (`dsh`), or WorkBuddy (App, IDE, or CLI) on your existing subscription.
- **Zero Required Python Dependencies:** All 13 local toolkit modules use **Python 3.10+ stdlib only** (`dependencies = []`). Optional tools (`pdflatex`, `pdftoppm`, `matplotlib`, `sympy`, `pytest`) are probed gracefully.
- **Single Source of Truth:** All skill docs, registries, templates, and scripts live once in `skills/autoresearch/`. Host directories under `plugins/` are thin wrappers only.

---

## 60-Second Quickstart

### 1. Install for Your AI Host (macOS / Linux / Windows)

```bash
# macOS / Linux (run `./install.sh` for interactive menu or pass --host directly)
./install.sh --host codex --scope global                         # ~/.agents/skills/autoresearch
./install.sh --host claude-code --scope global --install-plugin  # Skill + isolated blind-review subagents
./install.sh --host antigravity --scope global                   # ~/.gemini/config/skills/autoresearch
./install.sh --host trae --scope global                          # ~/.trae/skills/autoresearch
./install.sh --host dsh --scope global                           # ~/.agents/skills/autoresearch + dsh notes
./install.sh --host workbuddy --scope global                     # ~/.workbuddy/skills/autoresearch
./install.sh --export-zip ./autoresearch-skill.zip               # Clean .zip for GUI Upload Skill
```

Windows PowerShell:
```powershell
.\install.ps1 -HostName codex -Scope global
.\install.ps1 -HostName claude-code -Scope global -InstallPlugin
.\install.ps1 -ExportZip .\autoresearch-skill.zip
```

Dedicated App + IDE + CLI tutorials:
- [Codex](docs/install/codex.md) · [Claude Code](docs/install/claude-code.md) · [Antigravity](docs/install/antigravity.md) · [TRAE](docs/install/trae.md) · [DeepSeek Harness (`dsh`)](docs/install/dsh.md) · [WorkBuddy](docs/install/workbuddy.md)
- Honest compatibility & test matrix: [docs/compatibility.md](docs/compatibility.md)

### 2. Invoke with a Single Sentence (Auto-Inferred Modes)

```text
帮我在人工智能领域，并完成一项面向 NeurIPS 的研究。
```
Or:
```text
I have an idea: accelerate Sinkhorn optimal transport via low-rank projection, targeting ICML.
```

The router infers `entry_mode`, `oversight_mode`, `progression_mode`, `discipline_id`, and `venue_id`, loads **only** the active discipline + venue mode guides, and begins immediately.

### 3. Try the Deterministic Local CLI Directly

```bash
# Auto-infer all modes, discipline, and venue from a single sentence
python3 skills/autoresearch/scripts/ar_cli.py infer \
  --prompt "帮我在形式化验证领域研究 SMT 求解器并行启发式，面向 CAV，同时探索多个方向优胜劣汰"

# Zero-friction workspace init from one sentence
python3 skills/autoresearch/scripts/ar_cli.py init \
  --workspace ./my_research --prompt "帮我在人工智能领域，并完成一项面向 NeurIPS 的研究"

# Browse all 24 disciplines & 97 venues, or add your own custom discipline/venue mode
python3 skills/autoresearch/scripts/ar_cli.py catalog list-disciplines
python3 skills/autoresearch/scripts/ar_cli.py catalog list-venues --discipline artificial-intelligence
python3 skills/autoresearch/scripts/ar_cli.py catalog add-venue --from-json skills/autoresearch/assets/templates/custom_venue_spec.json

# Optional pip CLI installation (still zero runtime dependencies)
pip install -e .
autoresearch-kit --help
```

---

## Three Orthogonal Usage Mode Axes

Full guide: [docs/modes-and-disciplines.md](docs/modes-and-disciplines.md)

| Axis | Supported Options | Purpose |
| :--- | :--- | :--- |
| **1. User Entry Mode (`entry_mode`)** | `idea-driven` · `topic-driven` · `domain-driven` | Adapts `SCOUT`/`SELECT` from auditing your concrete idea directly to exploring a focused topic or scouting an entire fuzzy domain. |
| **2. Human Oversight Mode (`mode`)** | `guided` · `review-on-demand` *(default)* · `autonomous` | Controls whether the agent pauses for approval, emits checkpoints while continuing, or runs unattended inside hard budgets. |
| **3. Idea Progression Mode (`progression_mode`)** | `focused` · `multi-candidate` · `adaptive` · `portfolio` | Managed via `ar_cli.py track`: single deep dive, parallel pruning by early evidence, explore-then-focus convergence, or independent multi-project portfolios under `tracks/<id>/`. |

---

## 24 First-Level Disciplines × 97 Flagship Conferences & Journals (+ Custom Extensibility)

Every discipline has its own dedicated research-and-verification guide (`skills/autoresearch/references/disciplines/<id>.md`), and every flagship venue has its own tailored editorial/writing/rejection-risk playbook (`skills/autoresearch/references/venues/<discipline>/<venue>.md`):

1. **Mathematics** (`annals-of-mathematics`, `jams`, `inventiones`, `advances-in-mathematics`)
2. **Theoretical & Computational Physics** (`prl`, `jhep`, `prd`, `jcp-physics`)
3. **Artificial Intelligence** (`neurips`, `icml`, `iclr`, `acl`, `cvpr`)
4. **Computer Systems & Networking** (`osdi`, `sosp`, `sigcomm`, `nsdi`)
5. **Data Mining & Databases** (`sigmod`, `vldb`, `kdd`, `icde`)
6. **Algorithms & Learning Theory** (`stoc`, `focs`, `soda`, `colt`)
7. **Operations Research & Optimization** (`operations-research`, `management-science`, `mathematical-programming`, `siam-jopt`)
8. **Statistics & Causal Inference** (`annals-of-statistics`, `jasa`, `jrssb`, `biometrika`)
9. **Computational Mathematics & Numerical Analysis** (`siam-jnum`, `siam-sisc`, `math-comp`, `numerische-mathematik`)
10. **Information Theory & Communications** (`ieee-tit`, `isit`, `ieee-jsac`, `ieee-tcom`)
11. **Control Theory** (`ieee-tac`, `automatica`, `siam-jco`, `cdc`)
12. **PL & Software Engineering** (`popl`, `pldi`, `icse`, `fse`)
13. **Formal Methods & Automated Reasoning** (`cav`, `lics`, `itp`, `tacas`)
14. **Cryptography & Security** (`crypto`, `eurocrypt`, `ieee-sp`, `ccs`)
15. **Computational Economics & Game Theory** (`acm-ec`, `econometrica`, `games-econ-behavior`, `wine`)
16. **Computational Finance** (`mathematical-finance`, `finance-and-stochastics`, `siam-jfm`, `journal-of-finance`)
17. **Computer Graphics** (`siggraph`, `tog`, `eurographics`, `ieee-tvcg`)
18. **Computational Chemistry & Materials Science** (`jctc`, `jcp-chem`, `npj-computational-materials`, `jacs`)
19. **Computational Biology & Medicine** (`nature-methods`, `nature-medicine`, `ismb-bioinformatics`, `recomb`)
20. **Computational Neuroscience** (`nature-neuroscience`, `plos-comp-bio`, `journal-of-neuroscience`, `neural-computation`)
21. **EDA & Computer Architecture** (`isca`, `micro`, `asplos`, `dac`)
22. **Robotics & Engineering Simulation** (`rss`, `icra`, `ijrr`, `ieee-tro`)
23. **Computational Earth & Space Sciences** (`james`, `grl`, `apj`, `gmd`)
24. **Computational Social Science & Humanities** (`pnas`, `nature-human-behaviour`, `icwsm`, `cscw`)

**Add Your Own Discipline or Conference/Journal Mode:** Use `ar_cli.py catalog add-discipline` / `add-venue` (with CLI flags or JSON templates) to register custom fields/venues and **automatically generate first-class mode guidance `.md` files** integrated into auto-inference.

---

## Eleven-State Workflow, Hard Gates, Figure Studio & Paper Pipeline

```text
INIT ─► SCOUT ─► SELECT ─► SPECIFY ─► RED_TEAM ─► EXECUTE ─► VERIFY ─► DECIDE
                    ▲         ▲          │           ▲          │        │
                    └─────────┴──────────┘           └──────────┘        ├──► WRITE_MODULAR ─► POLISH_WHOLE ─► PACKAGE ─► STOP
                              (scope narrow / topic pivot)               ├──► PACKAGE (honest negative_result)
                                                                         └──► STOP (budget exhausted / blocker halt)
```

- **Hard Verification Gates (`state_manager.py` + `ledger_validator.py`):** Blocks manuscript promotion on any open `blocker` issue, any `stale` claim after upstream assumption drift, any unproved theorem promotion (simulated `"Strong Accept / Oral"` scores are stripped and ignored), or any tampered SHA-256 run seal (`archive_sealer.py`).
- **Oral-Grade Figure Studio** ([docs/figure-aesthetics-guide.md](docs/figure-aesthetics-guide.md)): Native LaTeX TikZ teasers + decoupled Matplotlib plots from sealed `plot_data/` + >= 2 passes of 300 DPI PNG QA (`ar_cli.py fig-render`).
- **Section-by-Section -> Whole-Paper Pipeline** ([docs/section-by-section-writing.md](docs/section-by-section-writing.md)): Proofs first -> programmatic tables (`\caption` strictly ABOVE `\begin{tabular}`) -> section-by-section body -> Title & Abstract LAST -> micro-typography + `ar_cli.py paper-audit`.
- **Scientific Integrity Policy** ([docs/research-integrity.md](docs/research-integrity.md)): Six non-negotiable anti-fabrication, immutability, honest negative-result, and explicit-authorization laws.

---

## Examples & Verification Suite

- [`examples/replay_negative_gate/`](examples/replay_negative_gate/): Hard-gate blocking against `"Strong Accept / Oral"` unproved theorem until honest downgrade to `negative_result`.
- [`examples/replay_stale_claim/`](examples/replay_stale_claim/): Automatic transitive DAG `stale` propagation when `ASM-001` bumps v1 -> v2.
- [`examples/smoke_math_project/`](examples/smoke_math_project/): Complete verified end-to-end run proving and certifying in `python3 -S` exact rational arithmetic the sharp parity-resolved Bernstein saturation gap ($-1/(r-1)$ even, $-1/r$ odd) vs. exact $0$ SOS gap at $r = 2$.

Run the full test suite (`pytest` OR stdlib `unittest`):
```bash
pytest -v
python3 -m unittest discover -s tests -v
```

## License

MIT License — see [LICENSE](LICENSE).

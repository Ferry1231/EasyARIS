# EasyARIS (`autoresearch-skill`) — Subscription-First Cross-Host AutoResearch Skill & Deterministic Local Toolkit

**English** | [Chinese (README_ZH.md)](README_ZH.md)

> **Start an end-to-end, auditable scientific research workflow with a single sentence using the AI subscription you already pay for — zero runaway API bills, zero mandatory config forms, zero fabricated citations, and zero simulated "Strong Accept / Oral" gate bypasses.**

EasyARIS pairs a lean, progressive-disclosure **Open Agent Skill** (`skills/autoresearch/SKILL.md`) with a **Python 3.10+ standard-library-only deterministic verification, routing, and multi-track engine** (`skills/autoresearch/scripts/ar_cli.py`). Give it one sentence at any level of specificity (`Domain -> Direction -> Topic -> Idea`), and it automatically infers your entry mode, oversight mode, progression strategy, and active style guides across **24 first-level domains × 97 flagship conferences/journals** — and **automatically creates tailored custom domain/venue templates and style guides** whenever your request falls outside the built-in catalog.

---

## Why Subscription-First + Deterministic Local Gates?

- **One-Sentence Zero-Friction UX:** Never forces users to fill out verbose config forms. `ar_cli.py infer` and `ar_cli.py init --prompt "..."` resolve entry mode, oversight mode, progression strategy, domain, direction hint, and target venue automatically while letting you override any flag.
- **Automatic Out-of-Catalog Domain & Venue Onboarding:** If your prompt targets a field outside the 24 built-in domains (e.g., *Precision Agriculture*, *Astrobiology*, *Computational Archaeology*) or a venue outside the 97 built-in conferences/journals (e.g., *Computers and Electronics in Agriculture*, *AAAI*, *CoRL*), EasyARIS automatically detects it and scaffolds a tailored custom JSON specification and `.md` style guide inside `<workspace>/.autoresearch/custom_registry/`.
- **Agent-Driven Research, Domain-Calibrated Style:** The agent drives genuine scientific discovery, ideation, proofs, and execution; domain and venue guides calibrate each field's distinct research style, verification gates, baseline rigor, and manuscript conventions.
- **18 Coding-Agent Hosts, Self-Hosted Only (Zero Official-Marketplace Gatekeeping):** Ships root-level self-hosted marketplace and native GitHub plugin manifests alongside universal CLI (`npx skills add`, `gh skill install`), agent prompt install, ZIP GUI export, and manual/project-local installation.
- **Zero Required Python Dependencies:** All 14 local toolkit modules use **Python 3.10+ stdlib only** (`dependencies = []`). Optional tools (`pdflatex`, `pdftoppm`, `matplotlib`, `sympy`, `pytest`) are probed gracefully.

---

## Installation Hub (18 Hosts · 7 Installation Channels)

Instead of crowding this README with platform-specific commands, every host has its own dedicated installation guide covering all applicable self-hosted methods (Self-Hosted Marketplace, Native GitHub Plugin, Agent Prompt Install, `npx skills add`, `gh skill install`, ZIP GUI Upload, and Manual / Project-Local Install).

- **Full 7-Channel Guide & 18-Host Matrix:** [docs/install/README.md](docs/install/README.md)
- **Honest Verification & Compatibility Matrix:** [docs/compatibility.md](docs/compatibility.md)

### Universal Quick Commands (Works Across Most Hosts)

```bash
# 1. Universal Open Agent Skills CLI
npx skills add Ferry1231/EasyARIS --skill autoresearch

# 2. GitHub CLI skill installer (gh v2.90+)
gh skill install Ferry1231/EasyARIS autoresearch --scope user

# 3. Repository universal installer (macOS / Linux / Windows)
./install.sh --host claude-code --scope global --install-plugin
./install.sh --export-zip ./autoresearch-skill.zip
```

### Per-Host Dedicated Installation Guides (Desktop, IDE & CLI)

- **Self-Hosted Marketplace CLI / TUI Hosts:** [Claude Code](docs/install/claude-code.md) · [Codex](docs/install/codex.md) · [Cursor / `cursor-agent`](docs/install/cursor.md) · [Factory Droid](docs/install/factory-droid.md) · [GitHub Copilot CLI](docs/install/github-copilot.md) · [Grok Build CLI](docs/install/grok-build.md) · [TRAE / `traecli`](docs/install/trae.md) · [WorkBuddy / `codebuddy`](docs/install/workbuddy.md)
- **Direct GitHub Plugin / Extension CLI Hosts:** [Antigravity (`agy`)](docs/install/antigravity.md) · [Devin CLI (`devin`)](docs/install/devin.md) · [Gemini CLI (`gemini`)](docs/install/gemini-cli.md) · [Kimi Code (`kimi`)](docs/install/kimi-code.md) · [OpenCode (`opencode`)](docs/install/opencode.md) · [Pi (`pi`)](docs/install/pi.md) · [Qwen Code (`qwen`)](docs/install/qwen-code.md) · [Hermes Agent (`hermes`)](docs/install/hermes.md) · [Muse (`muse`)](docs/install/muse.md)
- **CLI Skill-Directory & Bridge Hosts:** [DeepSeek Harness (`dsh`)](docs/install/dsh.md) (plus desktop ZIP upload in [WorkBuddy](docs/install/workbuddy.md))

---

## 60-Second Quickstart

### 1. Invoke with One Sentence at Any Granularity

| Level | Example Single-Sentence Prompt | Auto-Inferred Setup |
| :--- | :--- | :--- |
| **Domain** (`domain-driven`) | `Help me conduct research in artificial intelligence targeting NeurIPS` | `domain-driven` · `review-on-demand` · `adaptive` · `artificial-intelligence` / `neurips` |
| **Direction** (`direction-driven`) | `Help me conduct research in the LLM inference systems direction of computer systems targeting OSDI` | `direction-driven` · `review-on-demand` · `adaptive` · `computer-systems` / `osdi` |
| **Topic** (`topic-driven`) | `Help me study KV cache scheduling in LLM inference systems targeting OSDI` | `topic-driven` · `review-on-demand` · `multi-candidate` · `computer-systems` / `osdi` |
| **Idea** (`idea-driven`) | `I propose using cross-modal consistency gating to suppress visual hallucination targeting NeurIPS` | `idea-driven` · `review-on-demand` · `focused` · `artificial-intelligence` / `neurips` |
| **Out-of-Catalog Auto-Custom** | `Help me conduct research in precision agriculture targeting Computers and Electronics in Agriculture` | `domain-driven` · `review-on-demand` · `adaptive` · auto-creates `precision-agriculture` + custom journal guide |

More prompt examples: [examples/quickstart_prompts.md](examples/quickstart_prompts.md)

### 2. Try the Deterministic Local CLI Directly

```bash
# Auto-infer modes, domain, direction hint, venue, or unlisted-domain flags
python3 skills/autoresearch/scripts/ar_cli.py infer \
  --prompt "Help me conduct research in the LLM inference systems direction of computer systems targeting OSDI"

# Zero-friction workspace initialization (auto-scaffolds custom guides if domain/venue is unlisted)
python3 skills/autoresearch/scripts/ar_cli.py init \
  --workspace ./my_research \
  --prompt "Help me conduct research in precision agriculture targeting Computers and Electronics in Agriculture"

# Browse all 24 built-in domains & 97 venues, or register reusable custom modes explicitly
python3 skills/autoresearch/scripts/ar_cli.py catalog list-domains
python3 skills/autoresearch/scripts/ar_cli.py catalog list-venues --domain computer-systems
python3 skills/autoresearch/scripts/ar_cli.py catalog add-domain --from-json examples/custom_mode_example/custom_domain_spec.json
python3 skills/autoresearch/scripts/ar_cli.py catalog add-venue --from-json examples/custom_mode_example/custom_venue_spec.json
```

---

## Three Orthogonal Usage Mode Axes

Full reference: [docs/modes-and-domains.md](docs/modes-and-domains.md)

| Axis | Supported Options | Purpose |
| :--- | :--- | :--- |
| **1. User Entry Mode (`entry_mode`)** | `domain-driven` · `direction-driven` · `topic-driven` · `idea-driven` | Matches the 4-level granularity spectrum (`Domain -> Direction -> Topic -> Idea`) and adapts `SCOUT`/`SELECT` breadth accordingly. |
| **2. Human Oversight Mode (`mode`)** | `guided` · `review-on-demand` *(default)* · `autonomous` | Controls whether the agent pauses for approval, writes checkpoints while continuing, or runs unattended inside hard budgets. |
| **3. Idea Progression Mode (`progression_mode`)** | `focused` · `multi-candidate` · `adaptive` · `portfolio` | Managed via `ar_cli.py track`: single deep dive, parallel pruning by early evidence, explore-then-focus convergence, or independent multi-project portfolios under `tracks/<id>/`. |

---

## 24 First-Level Domains × 97 Flagship Conferences & Journals (+ Auto-Customization)

Every built-in domain has a dedicated style and rigor guide (`skills/autoresearch/references/domains/<id>.md`), and every flagship venue has its own editorial, verification, and rejection-prevention playbook (`skills/autoresearch/references/venues/<domain>/<venue>.md`). Unlisted domains and venues are automatically detected and customized on initialization:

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

Custom mode walkthrough: [examples/custom_mode_example/README.md](examples/custom_mode_example/README.md)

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
- **Publication-Grade Figure Studio** ([docs/figure-aesthetics-guide.md](docs/figure-aesthetics-guide.md)): Native LaTeX TikZ teasers + decoupled Matplotlib plots from sealed `plot_data/` + at least 2 passes of 300 DPI PNG QA (`ar_cli.py fig-render`).
- **Section-by-Section -> Whole-Paper Pipeline** ([docs/section-by-section-writing.md](docs/section-by-section-writing.md)): Proofs first -> programmatic tables (`\caption` strictly ABOVE `\begin{tabular}`) -> section-by-section body -> Title & Abstract LAST -> micro-typography + `ar_cli.py paper-audit`.
- **Scientific Integrity Policy** ([docs/research-integrity.md](docs/research-integrity.md)): Six non-negotiable anti-fabrication, immutability, honest negative-result, and explicit-authorization laws.

---

## Examples & Automated Verification

- Clean user-facing prompt & custom-mode examples: [examples/README.md](examples/README.md)
- Automated regression tests & replay fixtures (`tests/fixtures/`):
  ```bash
  pytest -v
  python3 -m unittest discover -s tests -v
  ```

## License

MIT License — see [LICENSE](LICENSE).

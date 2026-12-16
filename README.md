# EasyARIS (`autoresearch-skill`) — Subscription-Based Cross-Software AutoResearch Skill & Local Verification Toolkit

**English** | [Chinese (README_ZH.md)](README_ZH.md)

> **Launch an end-to-end, auditable scientific research workflow with a single sentence using the AI subscription you already pay for — no extra API billing, no mandatory setup forms, no fabricated citations, and no bypassing verification checks with simulated review scores.**

EasyARIS combines an on-demand **Open Agent Skill** (`skills/autoresearch/SKILL.md`) with a **Python 3.10+ standard-library-only local verification, routing, and multi-branch toolkit** (`skills/autoresearch/scripts/ar_cli.py`). Start with one sentence at any level of specificity (`Domain -> Direction -> Topic -> Idea`), and it automatically infers your entry mode, oversight mode, research progression strategy, and active style guides across **24 first-level domains × 97 flagship conferences/journals** — and **automatically builds tailored custom domain and venue templates** whenever your field is not in the built-in catalog.

---

## Why Use Your Existing Subscription + Local Automated Verification?

- **One-Sentence Entry:** Never forces you to fill out lengthy configuration forms. `ar_cli.py infer` and `ar_cli.py init --prompt "..."` resolve entry mode, oversight mode, progression strategy, domain, research direction, and target venue automatically while allowing any flag override.
- **Automatic Setup for Unlisted Domains & Venues:** If your prompt targets a field outside the 24 built-in disciplines (e.g., *Precision Agriculture*, *Astrobiology*, *Computational Archaeology*) or a venue outside the 97 built-in conferences/journals (e.g., *Computers and Electronics in Agriculture*, *AAAI*, *CoRL*), EasyARIS detects it automatically and creates a tailored JSON specification and `.md` style guide inside `<workspace>/.autoresearch/custom_registry/`.
- **Agent-Driven Research, Discipline-Calibrated Style:** The agent drives genuine scientific inquiry, ideation, proofs, and execution; domain and venue guides calibrate each discipline's research conventions, verification rigor, baseline standards, and writing structure.
- **18 AI Coding Tools Supported Directly from GitHub (No Official Store Review Required):** Ships repository-root custom GitHub marketplace catalogs and native plugin manifests alongside universal CLI tools (`npx skills add`, `gh skill install`), agent-prompt installation, ZIP GUI upload, and manual/project-local installation.
- **No Required Third-Party Python Dependencies:** All 14 local toolkit modules use **Python 3.10+ standard library only** (`dependencies = []`). Optional tools (`pdflatex`, `pdftoppm`, `matplotlib`, `sympy`, `pytest`) are detected automatically when available.

---

## Installation Hub (18 AI Software Tools · 7 Installation Methods)

To keep this README concise, each supported software tool has its own dedicated installation guide covering all applicable direct-from-GitHub methods (Custom GitHub Marketplace, Native GitHub Plugin, Agent Install Prompt, `npx skills add`, `gh skill install`, ZIP GUI Upload, and Manual / Project-Local Installation).

- **Full 7-Method Guide & 18-Software Index:** [docs/install/README.md](docs/install/README.md)
- **Compatibility & Honest Testing Matrix:** [docs/compatibility.md](docs/compatibility.md)

### Universal Quick Commands (Works Across Most Software)

```bash
# 1. Universal Open Agent Skills CLI
npx skills add Ferry1231/EasyARIS --skill autoresearch

# 2. GitHub CLI skill installer (gh v2.90+)
gh skill install Ferry1231/EasyARIS autoresearch --scope user

# 3. Repository universal installer (macOS / Linux / Windows)
./install.sh --software claude-code --scope global --install-plugin
./install.sh --export-zip ./autoresearch-skill.zip
```

### Per-Software Dedicated Installation Guides (Desktop, IDE & CLI)

- **Custom GitHub Marketplace (CLI / Interactive):** [Claude Code](docs/install/claude-code.md) · [Codex](docs/install/codex.md) · [Cursor / `cursor-agent`](docs/install/cursor.md) · [Factory Droid](docs/install/factory-droid.md) · [GitHub Copilot CLI](docs/install/github-copilot.md) · [Grok Build CLI](docs/install/grok-build.md) · [TRAE / `traecli`](docs/install/trae.md) · [WorkBuddy / `codebuddy`](docs/install/workbuddy.md)
- **Direct GitHub Plugin / Extension CLI:** [Antigravity (`agy`)](docs/install/antigravity.md) · [Devin CLI (`devin`)](docs/install/devin.md) · [Gemini CLI (`gemini`)](docs/install/gemini-cli.md) · [Kimi Code (`kimi`)](docs/install/kimi-code.md) · [OpenCode (`opencode`)](docs/install/opencode.md) · [Pi (`pi`)](docs/install/pi.md) · [Qwen Code (`qwen`)](docs/install/qwen-code.md) · [Hermes Agent (`hermes`)](docs/install/hermes.md) · [Muse (`muse`)](docs/install/muse.md)
- **CLI Skill Directory & Tool Bridge:** [DeepSeek Harness (`dsh`)](docs/install/dsh.md) (plus desktop ZIP upload in [WorkBuddy](docs/install/workbuddy.md))

---

## 60-Second Quickstart

### 1. Start with One Sentence at Any Granularity

| Level | Example Single-Sentence Prompt | Auto-Inferred Setup |
| :--- | :--- | :--- |
| **Domain** (`domain-driven`) | `Help me conduct research in artificial intelligence targeting NeurIPS` | `domain-driven` · `review-on-demand` · `adaptive` · `artificial-intelligence` / `neurips` |
| **Direction** (`direction-driven`) | `Help me conduct research in the LLM inference systems direction of computer systems targeting OSDI` | `direction-driven` · `review-on-demand` · `adaptive` · `computer-systems` / `osdi` |
| **Topic** (`topic-driven`) | `Help me study KV cache scheduling in LLM inference systems targeting OSDI` | `topic-driven` · `review-on-demand` · `multi-candidate` · `computer-systems` / `osdi` |
| **Idea** (`idea-driven`) | `I propose using cross-modal consistency gating to suppress visual hallucination targeting NeurIPS` | `idea-driven` · `review-on-demand` · `focused` · `artificial-intelligence` / `neurips` |
| **Unlisted Domain Auto-Setup** | `Help me conduct research in precision agriculture targeting Computers and Electronics in Agriculture` | `domain-driven` · `review-on-demand` · `adaptive` · auto-creates `precision-agriculture` + custom journal guide |

More prompt examples: [examples/quickstart_prompts.md](examples/quickstart_prompts.md)

### 2. Try the Local Verification CLI Directly

```bash
# Auto-infer modes, domain, direction hint, venue, or unlisted-domain flags
python3 skills/autoresearch/scripts/ar_cli.py infer \
  --prompt "Help me conduct research in the LLM inference systems direction of computer systems targeting OSDI"

# One-sentence workspace initialization (auto-creates custom guides if domain/venue is unlisted)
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

## Three Independent Usage Mode Dimensions

Full reference: [docs/modes-and-domains.md](docs/modes-and-domains.md)

| Dimension | Supported Options | Purpose |
| :--- | :--- | :--- |
| **1. Entry Mode (`entry_mode`)** | `domain-driven` · `direction-driven` · `topic-driven` · `idea-driven` | Matches the 4-level granularity spectrum (`Domain -> Direction -> Topic -> Idea`) and adapts initial exploration breadth accordingly. |
| **2. Human Oversight Mode (`mode`)** | `guided` · `review-on-demand` *(default)* · `autonomous` | Controls whether the agent pauses for approval, writes concise checkpoints while continuing, or runs unattended within strict budgets. |
| **3. Idea Progression Mode (`progression_mode`)** | `focused` · `multi-candidate` · `adaptive` · `portfolio` | Managed via `ar_cli.py track`: deep single-idea investigation, parallel candidate pruning by early evidence, explore-then-focus convergence, or independent multi-project portfolios under `tracks/<id>/`. |

---

## 24 First-Level Domains × 97 Flagship Conferences & Journals (+ Auto-Customization)

Every built-in discipline includes a dedicated research style guide (`skills/autoresearch/references/domains/<id>.md`), and every flagship venue includes its own editorial, verification, and review guide (`skills/autoresearch/references/venues/<domain>/<venue>.md`). Unlisted domains and venues are automatically detected and configured during initialization:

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

## Eleven-Stage Workflow, Verification Gates, Figures & Modular Writing

```text
INIT ─► SCOUT ─► SELECT ─► SPECIFY ─► RED_TEAM ─► EXECUTE ─► VERIFY ─► DECIDE
                    ▲         ▲          │           ▲          │        │
                    └─────────┴──────────┘           └──────────┘        ├──► WRITE_MODULAR ─► POLISH_WHOLE ─► PACKAGE ─► STOP
                              (scope narrow / topic pivot)               ├──► PACKAGE (honest negative_result)
                                                                         └──► STOP (budget exhausted / blocker halt)
```

- **Strict Verification Gates (`state_manager.py` + `ledger_validator.py`):** Blocks manuscript drafting if any critical review issue (`blocker`) remains open, any claim is marked `stale` after an upstream assumption change, any theorem lacks a reviewed proof (simulated `"Strong Accept / Oral"` scores are stripped and ignored), or any SHA-256 run archive fails integrity checks (`archive_sealer.py`).
- **Publication-Grade Figures** ([docs/figure-aesthetics-guide.md](docs/figure-aesthetics-guide.md)): Native LaTeX TikZ schematic figures + decoupled Matplotlib plots from verified `plot_data/` + at least 2 rounds of 300 DPI PNG visual review (`ar_cli.py fig-render`).
- **Section-by-Section -> Whole-Paper Writing** ([docs/section-by-section-writing.md](docs/section-by-section-writing.md)): Proofs first -> programmatic tables (`\caption` strictly ABOVE `\begin{tabular}`) -> section-by-section body -> Title & Abstract LAST -> micro-typography + `ar_cli.py paper-audit`.
- **Scientific Integrity Policy** ([docs/research-integrity.md](docs/research-integrity.md)): Six core anti-fabrication, archive-immutability, honest negative-result, and explicit-authorization principles.

---

## Examples & Automated Verification

- Practical prompt & custom-mode examples: [examples/README.md](examples/README.md)
- Automated regression tests & test fixtures (`tests/fixtures/`):
  ```bash
  pytest -v
  python3 -m unittest discover -s tests -v
  ```

## License

MIT License — see [LICENSE](LICENSE).

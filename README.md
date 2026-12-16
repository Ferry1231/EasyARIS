<!-- section:hero -->
<p align="right"><strong>English</strong> · <a href="README_ZH.md">Chinese</a></p>

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/readme/hero-en-dark.png">
    <img src="assets/readme/hero-en-light.png" alt="EasyARIS — an auditable research workflow for AI agents" width="100%">
  </picture>
</div>

<h1 align="center">EasyARIS</h1>

<p align="center">
  <strong>From a research question to an evidence-backed research workflow, using the AI coding software you already use.</strong>
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-285A46?style=flat-square" alt="MIT License"></a>
  <a href="pyproject.toml"><img src="https://img.shields.io/badge/python-3.10%2B-3A4A45?style=flat-square" alt="Python 3.10+"></a>
  <a href="skills/autoresearch/SKILL.md"><img src="https://img.shields.io/badge/spec-Agent_Skills-3A4A45?style=flat-square" alt="Open Agent Skills"></a>
  <a href="pyproject.toml"><img src="https://img.shields.io/badge/version-0.3.0-3A4A45?style=flat-square" alt="Version 0.3.0"></a>
</p>

<p align="center">
  <a href="#quickstart">Get started</a> ·
  <a href="#examples">See it in action</a> ·
  <a href="#workflow">How it works</a> ·
  <a href="#docs">Docs</a>
</p>

EasyARIS is an installable **Agent Skill** (`skills/autoresearch/SKILL.md`) paired with a **local Python verification toolkit** (`skills/autoresearch/scripts/ar_cli.py`). Your existing AI agent drives exploration, derivations, and experiments; local standard-library scripts manage workflow state, claim evidence, checksum-locked run archives, budgets, and release packaging.

---

<!-- section:quickstart -->
<a id="quickstart"></a>
## Get started

Choose **one** installation method for your software (do not stack native plugin installation and `npx skills add` together, to avoid duplicate skills). Running the local verification CLI requires **Python 3.10+** on `PATH` (no third-party Python packages required).

### Option A — Ask your current agent to install it (Most Recommended)

Paste this prompt into Claude Code, Codex, Antigravity, Cursor / Grok Build, Gemini CLI, Qoder, or any compatible coding software:

```text
Install EasyARIS from https://github.com/Ferry1231/EasyARIS.
Read the installation guide for my current software and verify that the autoresearch skill loads.
Ask before making any permission-sensitive changes.
```

### Option B — Universal Skills CLI

Requires **Node.js 22.20 or later** (`vercel-labs/skills`). Installs into the current project by default; add `-g` to make it available across projects:

```bash
npx skills add Ferry1231/EasyARIS --skill autoresearch
```

> **Note:** Need step-by-step examples for CLI plugin commands, `gh skill install`, ZIP GUI upload, or manual installation? See [How to Use Each Installation Method](docs/install/methods-examples.md) and your software's dedicated guide. Installing only via `npx skills add` provides portable skill instructions and local scripts without software-specific native plugin extensions.

### Start a research session in one sentence

Once installed, prompt your agent naturally:

```text
Find a promising, computationally feasible research topic in optimal transport,
targeting ICML. Use review-on-demand mode.
```

*(This is an invocation example showing how EasyARIS routes domain, venue style, and oversight mode — not a promise of producing an ICML-acceptable paper. You can also mention a local/venue LaTeX template in your sentence; missing Python packages are auto-installed inside an isolated `<workspace>/.venv`, while system package installs or remote template downloads always ask once first.)*

Or try the concise local CLI directly without an external model (run `pip install -e .` once to use `easyaris` or `ar` globally; see [CLI Guide](docs/cli-guide.md)):

```bash
./easyaris infer "Find a feasible topic in optimal transport targeting ICML." --brief
./easyaris report ./tests/fixtures/smoke_math_project
```

**Software guides:** [Claude Code](docs/install/claude-code.md) · [Codex](docs/install/codex.md) · [Antigravity](docs/install/antigravity.md) · [Cursor / Grok Build](docs/install/cursor.md) · [Gemini CLI](docs/install/gemini-cli.md) · [Qoder](docs/install/qoder.md) · [WorkBuddy / CodeBuddy](docs/install/workbuddy.md) · [TRAE](docs/install/trae.md) · [All 20 software guides](docs/install/README.md)

---

<!-- section:examples -->
<a id="examples"></a>
## See it in action

Below is a **reproducible local toolkit walkthrough** captured directly from `ar_cli.py` against the repository's verification fixtures — it demonstrates routing, verification-gate blocking, workspace auditing, and release output (not a full externally executed autonomous paper run):

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/walkthrough-en-dark.png">
  <img src="assets/readme/walkthrough-en-light.png" alt="Local toolkit walkthrough showing ar_cli.py infer, gate blocking an unproved theorem despite a simulated Oral score, workspace validation passing, and SHA-256 release bundle output" width="100%">
</picture>

### Reproducible offline verification fixtures

Replay locally with `pytest tests/test_e2e_replay_gates.py -v`:

| Fixture | Paradigm | Verified Behavior | Source |
| :--- | :--- | :--- | :--- |
| **Negative-Gate Replay** | Theoretical falsification | Blocks `DECIDE -> WRITE_MODULAR` while `CLM-002` is unproved and refuted by `f(x)=x^2`, ignoring a simulated `"Strong Accept / Oral (9/10)"` score until downgraded to `negative_result`. | [replay_negative_gate](tests/fixtures/replay_negative_gate/README.md) |
| **Bernstein vs. SOS Smoke** | Exact math checks | Passes claim, citation (`lasserre2001global`, `lorentz1986bernstein`), and SHA-256 run checks, producing `claim_evidence.md`, `limitations.md`, `disclosure.md`, and `manifest.json`. | [smoke_math_project](tests/fixtures/smoke_math_project/release/README.md) |
| **Stale-Claim Propagation** | Dependency tracking | Propagates `stale: true` downstream after an upstream assumption changes and blocks drafting until re-verified. | [replay_stale_claim](tests/fixtures/replay_stale_claim/README.md) |

*(No end-to-end external LLM paper run is claimed here; future authorized runs with full logs and human/model attribution will be linked separately.)*

---

<!-- section:workflow -->
<a id="workflow"></a>
## How it works

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/workflow-en-dark.png">
  <img src="assets/readme/workflow-en-light.png" alt="EasyARIS two-layer workflow: upper agent stages from Entry through Decide to Verified Draft, Negative Result, or Honest Halt with copper backtrack arcs; lower local Python verification toolkit" width="100%">
</picture>

EasyARIS runs a **12-state machine** (`11 active stages + terminal STOP`) enforced by `scripts/state_manager.py`:

- **Forward path:** `INIT` -> `SCOUT` -> `SELECT` -> `SPECIFY` -> `RED_TEAM` -> `EXECUTE` -> `VERIFY` -> `DECIDE` -> `WRITE_MODULAR` -> `POLISH_WHOLE` -> `PACKAGE` -> `STOP`.
- **Backtracking:** `RED_TEAM` and `DECIDE` route back to `SPECIFY`, `SCOUT`, or `EXECUTE` when definitions, assumptions, proofs, or baselines fail; `WRITE_MODULAR` and `POLISH_WHOLE` return to `VERIFY` or `DECIDE` if drift appears.
- **Three explicit endings:** `verified_draft`, honest `negative_result` (`DECIDE -> PACKAGE -> STOP`), or `incomplete_budget_stop` (`-> STOP`) on budget limits or open blockers.
- **Role boundary:** the agent drives discovery, proofs, and code; local scripts verify transitions, citations, claim dependencies, SHA-256 integrity, and review-packet stripping. Blind-review isolation depends on software subagent or non-interactive CLI support — same-thread self-review is not independent peer review.

Full state machine and checkpoints: [workflow-state-machine.md](skills/autoresearch/references/workflow-state-machine.md).

---

<!-- section:modes -->
<a id="modes"></a>
## Choose how you research

Every session combines **three independent choices** (inferred automatically from one sentence or overridden explicitly):

### 1. Where can you start? (`entry_mode`)

| Starting point | Identifier | Example input | What the agent does first |
| :--- | :--- | :--- | :--- |
| **Domain** | `domain-driven` | *Artificial Intelligence* | Surveys directions and topics, screening feasibility before narrowing. |
| **Direction** | `direction-driven` | *Multimodal LLMs* | Maps well-scoped open topics inside that sub-field. |
| **Topic** | `topic-driven` | *Visual hallucination in VLMs* | Formulates 2–4 competing methods and tests early evidence. |
| **Idea** | `idea-driven` | *Cross-modal consistency gating* | Audits novelty and simple baselines on your idea, then specifies it. |

### 2. Human oversight (`mode`)

- **Guided (`guided`):** Pauses for approval after selection, before major pivots or pruning, and before packaging.
- **Review-on-demand (`review-on-demand`, default):** Continues autonomously while writing `checkpoints/CP_*.md` summaries so you can intervene anytime.
- **Autonomous (`autonomous`):** Runs inside preset budgets (`max_rounds`, `max_wall_seconds`, `max_execution_runs`); stops on budget exhaustion, permission prompts, or external blockers. Never submits papers automatically.

### 3. Research progression (`progression_mode`)

| Strategy | Identifier | Branch management (`ar_cli.py track`) |
| :--- | :--- | :--- |
| **Focused** | `focused` | Locks one branch (`TRK-001`) and investigates it in depth. |
| **Multi-candidate** | `multi-candidate` | Explores multiple ideas and prunes weaker branches by early evidence (sequential unless your software supports parallel subagents). |
| **Adaptive** | `adaptive` | Explores within an early budget, prunes weak options, then focuses remaining budget on the strongest branch. |
| **Portfolio** | `portfolio` | Runs multiple independent sub-projects under `tracks/<track-id>/` with isolated ledgers, checksums, and releases. |

Full guide and examples: [docs/modes-and-domains.md](docs/modes-and-domains.md) · [examples/quickstart_prompts.md](examples/quickstart_prompts.md).

---

<!-- section:domains -->
<a id="domains"></a>
## Built-in research guides

EasyARIS ships **24 discipline style guides** and **97 conference/journal guides** to calibrate verification rigor, baselines, and writing structure — not as a claim of acceptance at those venues:

- **Mathematical sciences:** Mathematics, Algorithms & Learning Theory, Operations Research, Statistics & Causal Inference, Numerical Analysis (*Annals of Mathematics*, *STOC*, *Mathematical Programming*, *JASA*, *SINUM*)
- **AI, systems & computing:** AI, Computer Systems, Databases, Information Theory, PL & SE, Formal Methods, Cryptography & Security, Graphics, EDA & Architecture (*NeurIPS*, *ICML*, *OSDI*, *SIGMOD*, *POPL*, *CAV*, *CRYPTO*)
- **Physics & engineering:** Physics, Control Theory, Robotics & Engineering Simulation (*PRL*, *IEEE TAC*, *RSS*, *ICRA*)
- **Computational life & earth sciences:** Chemistry & Materials, Biology & Medicine, Neuroscience, Earth & Space (*JCTC*, *Nature Methods*, *PLOS Comp. Biol.*, *JAMES*)
- **Economics & social sciences:** Economics & Game Theory, Finance, Computational Social Science (*ACM EC*, *Mathematical Finance*, *PNAS*)

See all 24 × 97 guides and custom registration in [docs/modes-and-domains.md](docs/modes-and-domains.md). Unlisted domains trigger a starter template in `<workspace>/.autoresearch/custom_registry/` (an initial scaffold, not an expert-calibrated guarantee; wet-lab work, private clinical data, and specialized solvers still require human expertise and external tools).

**Subscription & cost model:** Uses your existing AI software subscription with no mandatory separate inference API. Subscription quotas, optional search APIs, GPUs, datasets, solvers, and LaTeX tools may still carry their own setup or costs.

---

<!-- section:verification -->
<a id="verification"></a>
## Evidence, not just output

- **Citation provenance:** Citations in `manuscript/` are checked against `literature/ledger.jsonl`; unverified citations are flagged, and theorem-level comparisons require `verified_full_text`.
- **Claim status tracking:** `claims/ledger.jsonl` separates theoretical status (`conjectured`, `draft_proof`, `argument_reviewed`, `formally_checked`, `refuted`) from experimental status (`untested`, `smoke_passed`, `supported_finite`, `failed`, `blocked`) and propagates `stale: true` after upstream assumption changes.
- **Checksum-locked runs:** `ar_cli.py seal create/verify` stores SHA-256 digests for `runs/<run-id>/` to detect tampering. Checksums prove **file integrity only**, not scientific correctness.
- **Counterexamples & stripped review packets:** `handoff_builder.py` strips promotional phrasing and simulated scores (`"Strong Accept"`, `"Oral"`) before review; AI critique does not replace peer review.
- **Strict stage gates:** `state_manager.py` blocks `WRITE_MODULAR` and `PACKAGE` whenever open `blocker` issues, `stale` claims, unverified theorem promotions, or tampered archives remain.
- **Honest termination:** `negative_result` and `incomplete_budget_stop` are valid documented outcomes.

Human authors remain responsible for verifying claims, novelty, and venue rules. EasyARIS never submits papers automatically. Full policy: [docs/research-integrity.md](docs/research-integrity.md).

---

<!-- section:install -->
<a id="install"></a>
## Installation and compatibility

EasyARIS supports **20 AI coding software families** directly from GitHub (no official store review required). Choose **one** method per software to avoid duplicates.

**Compatibility status:** Local Python scripts, all 22 JSON manifests + Hermes/OpenCode/Gemini adapters, and `install.sh` / `install.ps1` are **verified locally**. None of the 20 third-party tools is installed in our isolated test container, so **all 20 below are `Manifest / installer checked (not locally run)`** — none is claimed `Runtime verified`.

| Software | CLI | Guide | Status |
| :--- | :--- | :--- | :--- |
| **Claude Code** | `claude` | [Install](docs/install/claude-code.md) | Manifest / installer checked |
| **Codex (App / CLI / IDE)** | `codex` | [Install](docs/install/codex.md) | Manifest / installer checked |
| **Antigravity** | `agy` | [Install](docs/install/antigravity.md) | Manifest / installer checked |
| **Cursor / Grok Build Desktop** | `cursor-agent` | [Install](docs/install/cursor.md) | Manifest / installer checked |
| **Gemini CLI** | `gemini` | [Install](docs/install/gemini-cli.md) | Manifest / installer checked |
| **GitHub Copilot CLI** | `copilot` | [Install](docs/install/github-copilot.md) | Manifest / installer checked |
| **WorkBuddy / CodeBuddy CLI** | `codebuddy` | [Install](docs/install/workbuddy.md) | Manifest / installer checked |
| **TRAE / TRAE CLI** | `traecli` | [Install](docs/install/trae.md) | Manifest / installer checked |

<details>
<summary>View all 20 supported software families, alternative CLI installers, and uninstall commands</summary>

| Software | CLI | Dedicated Guide | Verification Status |
| :--- | :--- | :--- | :--- |
| **Devin CLI** | `devin` | [docs/install/devin.md](docs/install/devin.md) | Manifest / installer checked |
| **Factory Droid** | `droid` | [docs/install/factory-droid.md](docs/install/factory-droid.md) | Manifest / installer checked |
| **Grok Build CLI** | `grok` | [docs/install/grok-build.md](docs/install/grok-build.md) | Manifest / installer checked |
| **Kimi Code** | `kimi` | [docs/install/kimi-code.md](docs/install/kimi-code.md) | Manifest / installer checked |
| **OpenCode** | `opencode` | [docs/install/opencode.md](docs/install/opencode.md) | Manifest / installer checked |
| **Pi** | `pi` | [docs/install/pi.md](docs/install/pi.md) | Manifest / installer checked |
| **Qwen Code** | `qwen` | [docs/install/qwen-code.md](docs/install/qwen-code.md) | Manifest / installer checked |
| **Hermes Agent** | `hermes` | [docs/install/hermes.md](docs/install/hermes.md) | Manifest / installer checked |
| **Muse** | `muse` | [docs/install/muse.md](docs/install/muse.md) | Manifest / installer checked |
| **DeepSeek Harness** | `dsh` | [docs/install/dsh.md](docs/install/dsh.md) | Manifest / installer checked |
| **Qoder (International)** | `qoder` | [docs/install/qoder.md](docs/install/qoder.md) | Manifest / installer checked |
| **Qoder CN (China Edition)** | `qodercn` | [docs/install/qoder-cn.md](docs/install/qoder-cn.md) | Manifest / installer checked |

Alternative cross-software channels:

```bash
# GitHub CLI skill installer (requires gh v2.90+)
gh skill install Ferry1231/EasyARIS autoresearch --scope user

# Repository installer (copy / symlink / uninstall / ZIP export)
./install.sh --software claude-code --scope global --install-plugin
./install.sh --software claude-code --scope global --uninstall
./install.sh --export-zip ./autoresearch-skill.zip
```

Full 7-method hub & compatibility breakdown: [docs/install/README.md](docs/install/README.md) · [docs/compatibility.md](docs/compatibility.md).

</details>

---

<!-- section:docs -->
<a id="docs"></a>
## Documentation

- **CLI Usage & Progress Review Guide:** [docs/cli-guide.md](docs/cli-guide.md)
- **Installation Hub (20 Software Tools · 7 Methods):** [docs/install/README.md](docs/install/README.md) · [Step-by-Step Examples](docs/install/methods-examples.md)
- **Compatibility & Verification Matrix:** [docs/compatibility.md](docs/compatibility.md)
- **Usage Modes & 24 × 97 Discipline Catalog:** [docs/modes-and-domains.md](docs/modes-and-domains.md)
- **Research Integrity & AI Disclosure Policy:** [docs/research-integrity.md](docs/research-integrity.md)
- **Publication-Grade Figure Guide (TikZ + Matplotlib):** [docs/figure-aesthetics-guide.md](docs/figure-aesthetics-guide.md)
- **Modular Section-by-Section Writing Guide:** [docs/section-by-section-writing.md](docs/section-by-section-writing.md)
- **Prompt & Custom-Mode Examples:** [examples/README.md](examples/README.md) · [examples/custom_mode_example/README.md](examples/custom_mode_example/README.md)
- **Visual Asset Sources & Font Licenses:** [assets/readme/sources/README.md](assets/readme/sources/README.md)

---

<!-- section:contributing -->
<a id="contributing"></a>
## Contributing and license

Contributions, real end-to-end verification logs across supported software, and discipline-guide refinements are welcome via GitHub issues and pull requests. Before opening a PR, run the local test suite (which checks schemas, gates, manifests, links, and bilingual synchronization):

```bash
pytest -v
python3 -m unittest discover -s tests -v
```

Released under the **MIT License** — see [LICENSE](LICENSE).

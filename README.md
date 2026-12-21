<!-- section:hero -->
<p align="right"><strong>English</strong> · <a href="README_ZH.md">Chinese</a></p>

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/readme/hero-en-dark.png">
    <img src="assets/readme/hero-en-light.png" alt="EasyARIS: Easy Auto-Research In Sleep — one sentence to verified code, experiments, papers, and review-revision loops" width="100%">
  </picture>
</div>

<h1 align="center">EasyARIS: Easy Auto-Research In Sleep</h1>

<p align="center">
  <strong>Low-cost, end-to-end automated research using only the AI coding subscription you already have — from one sentence to runnable code, experiment results, a complete LaTeX paper, and multi-round independent review.</strong>
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-285A46?style=flat-square" alt="MIT License"></a>
  <a href="pyproject.toml"><img src="https://img.shields.io/badge/python-3.10%2B-2B6CB0?style=flat-square" alt="Python 3.10+"></a>
  <a href="skills/autoresearch/SKILL.md"><img src="https://img.shields.io/badge/spec-Agent_Skills-6B46C1?style=flat-square" alt="Open Agent Skills"></a>
  <a href="pyproject.toml"><img src="https://img.shields.io/badge/version-0.3.0-B85D3B?style=flat-square" alt="Version 0.3.0"></a>
  <a href="https://www.zhihu.com/project/detail/30993"><img src="https://img.shields.io/badge/zhihu-AI_Works-0066FF?style=flat-square&logo=zhihu&logoColor=white" alt="Zhihu AI Works"></a>
</p>

<p align="center">
  <a href="https://ferry1231.github.io/EasyARIS/"><strong>Project Homepage</strong></a> ·
  <a href="#news">News</a> ·
  <a href="#quickstart">Get started</a> ·
  <a href="#commands">Common commands</a> ·
  <a href="#examples">See it in action</a> ·
  <a href="#workflow">How it works</a> ·
  <a href="#docs">Docs</a>
</p>

- **Low-cost — works with your existing AI subscription:** No extra inference API bill required. Install EasyARIS directly into **WorkBuddy**, **Codex**, **Claude Code**, **Antigravity**, **Cursor / Grok Build**, **Qoder**, **ZCode**, **MiniMax Code**, **USTC TokenWorks**, or your favorite CLI tool (**23 AI software families** supported).
- **One sentence, four starting points, full end-to-end output:** Start with just a broad discipline, a rough direction, a concrete topic, or your own specific idea. One sentence drives literature search, derivation/coding, experiments, figures, and a complete LaTeX paper.
- **Verifiable outputs + multi-round Review–Revision Loop:** Local zero-dependency Python checks (`skills/autoresearch/scripts/ar_cli.py`) guard citations, proofs, and reproducible experiment runs — paired with a domain-routed independent review & whole-project revision loop (**default 5 rounds**, customizable, with a report after every round and external-model review support).

<details>
<summary><strong>Join the EasyARIS community on WeChat</strong> · Show group QR codes (Group 1 is full — please join Group 2 or 3)</summary>

**Note:** Group 1 is full — please scan the QR code for **Group 2** or **Group 3** in WeChat to ask questions, share research workflows, or give feedback. Click a code to enlarge it. These invitations expire on December 23, 2026.

| Group 1 (Full) | Group 2 | Group 3 |
| :---: | :---: | :---: |
| [![QR code for EasyARIS WeChat group 1](assets/readme/wechat-group-1.png)](assets/readme/wechat-group-1.png) | [![QR code for EasyARIS WeChat group 2](assets/readme/wechat-group-2.png)](assets/readme/wechat-group-2.png) | [![QR code for EasyARIS WeChat group 3](assets/readme/wechat-group-3.png)](assets/readme/wechat-group-3.png) |

</details>

---

<!-- section:news -->
<a id="news"></a>
## News

- **[2026-12-21]** Upgraded both inner (`RED_TEAM` / `VERIFY`) and outer (`peer-review` / `review-loop`) reviews to **parallel multi-persona review panels** (4 distinct reviewing dispositions with zero-averaging meta-synthesis via `handoff panel` / `handoff aggregate` / `review-loop record-panel`), fixed Round-1 premature loop early-stopping on deterministic pre-audit, fixed PDF page-footer false positives in `paper_auditor.py`, and upgraded external Markdown/table review parsing. See [CLI Guide](docs/cli-guide.md).
- **[2026-12-21]** Added native zero-build Cordis plugin support for **USTC TokenWorks** (`https://tokenworks.ustc.edu.cn/`) and **DeepSeek Harness (`dsh`)** (`package.json` `dsh.bundle` + `cordis.patch.yml` + `plugins/dsh/index.js` + bilingual `locale/*.json`), alongside **ZCode** and **MiniMax Code**, expanding EasyARIS to **23 AI coding software families**. See [USTC TokenWorks Guide](docs/install/tokenworks.md) · [ZCode Guide](docs/install/zcode.md) · [MiniMax Code Guide](docs/install/minimax-code.md).
- **[2026-12-20]** Standardized workspace directory layout (**Layout v2.0**: 6 clean top-level folders + hidden `.autoresearch/`) and added one-click workspace organization & deliverables packaging (`easyaris tidy` / `easyaris pack`, with safe migration for legacy workspaces). See [Workspace Organization & Packaging](docs/workspace-organization.md).

---

<!-- section:quickstart -->
<a id="quickstart"></a>
## Get started

Pick **one** installation method for your software (avoid stacking a native plugin and `npx skills add` together so you don't get duplicate skills). The local checker only needs **Python 3.10+** on `PATH` (no third-party Python packages needed).

### Option A — Ask your current agent to install it (Most Recommended)

Paste this prompt into Claude Code, Codex, Antigravity, WorkBuddy, Cursor / Grok Build, Gemini CLI, Qoder, ZCode, MiniMax Code, USTC TokenWorks, or any compatible coding software:

```text
Install EasyARIS from https://github.com/Ferry1231/EasyARIS.
Read the installation guide for my current software and verify that the autoresearch skill loads.
Ask before making any permission-sensitive changes.
```

### Option B — Universal Skills CLI

Needs **Node.js 22.20 or later** (`vercel-labs/skills`). Installs into the current project by default; add `-g` to install globally:

```bash
npx skills add Ferry1231/EasyARIS --skill autoresearch
```

> **Note:** Want step-by-step examples for CLI plugin commands, `gh skill install`, ZIP GUI upload, or manual setup? See [How to Use Each Installation Method](docs/install/methods-examples.md). Installing via `npx skills add` gives you the portable skill and local scripts without software-specific native plugin extras.

### Start a full research run in one sentence

Once installed, just tell your agent what you want to work on:

```text
Find a promising, computationally feasible research topic in optimal transport,
targeting ICML. Use review-on-demand mode.
```

*(This example shows how EasyARIS picks the discipline, target venue style, and oversight level — it is not a promise of acceptance at ICML. You can also mention a local or conference LaTeX template in the same sentence; missing Python packages are auto-installed into an isolated `<workspace>/.venv`, while system package installs or remote template downloads always ask once first.)*

You can also try the short local CLI directly without calling any external model (run `pip install -e .` once to use `easyaris` or `ar` anywhere; see the [CLI Guide](docs/cli-guide.md)):

```bash
./easyaris infer "Find a feasible topic in optimal transport targeting ICML." --brief
./easyaris report ./tests/fixtures/smoke_math_project
./easyaris review-loop start --rounds 5 -w ./tests/fixtures/smoke_math_project
```

### How to update EasyARIS

When EasyARIS gets new features or bug fixes, update your installed skill using whichever method is easiest for you:

- **Easiest (any AI software):** Paste one sentence to your agent:
  ```text
  Update my installed EasyARIS autoresearch skill to the latest version from https://github.com/Ferry1231/EasyARIS, then verify it loads cleanly.
  ```
- **Built-in self-update CLI** *(works even if you never cloned the repo — also runnable as `python3 <skill_dir>/scripts/ar_cli.py update`)*:
  ```bash
  easyaris update --check                                # check installed version vs. latest GitHub commit
  easyaris update --all-installed                        # pull or download latest & atomically refresh all installed copies
  easyaris update --export-zip ./autoresearch-skill.zip  # also build a fresh ZIP for GUI upload tools
  ```
- **Or update via your original installation channel:**

| How you installed | Update command |
| :--- | :--- |
| **Custom Marketplace CLI** | `claude plugin update autoresearch@easyaris-marketplace` *(or `zcode` / `grok` / `qoder` / `qodercn` / `droid` / `traecli` / `codebuddy`)* |
| **Direct Plugin / Extension CLI** | `gemini extensions update autoresearch` · `qwen extensions update autoresearch` · `agy plugin install https://github.com/Ferry1231/EasyARIS` · `dsh plugin add github:Ferry1231/EasyARIS` · `pi update` |
| **`npx skills` / `gh skill`** | `npx skills add Ferry1231/EasyARIS --skill autoresearch` *(add `-g` for global)* · `gh skill install Ferry1231/EasyARIS autoresearch --scope user --force` |
| **Cloned repo / universal script** | `./install.sh --update` *(macOS/Linux)* or `.\install.ps1 -Update` *(Windows)* — runs `git pull` and refreshes all installed copies *(symlinks update on `git pull` automatically)* |
| **GUI ZIP / Folder upload** | Run `easyaris update --export-zip ./autoresearch-skill.zip` and re-upload/re-import in your software's Skill / Plugin menu (USTC TokenWorks also updates directly in **Plugins**) |

*(Restart your AI software or open a fresh session afterward if it caches skills at startup.)*

**Software guides:** [Claude Code](docs/install/claude-code.md) · [Codex](docs/install/codex.md) · [Antigravity](docs/install/antigravity.md) · [Cursor / Grok Build](docs/install/cursor.md) · [Gemini CLI](docs/install/gemini-cli.md) · [Qoder](docs/install/qoder.md) · [ZCode](docs/install/zcode.md) · [MiniMax Code](docs/install/minimax-code.md) · [USTC TokenWorks](docs/install/tokenworks.md) · [WorkBuddy / CodeBuddy](docs/install/workbuddy.md) · [TRAE](docs/install/trae.md) · [All 23 software guides](docs/install/README.md)

---

<!-- section:commands -->
<a id="commands"></a>
## Common workflows and commands

You can either run these commands yourself in the terminal or simply ask your AI agent in plain language (it will call the same local CLI under the hood). After running `pip install -e .` once, use `easyaris` (or `ar`) anywhere — or use `./easyaris` directly inside the repo without installing. Inside a workspace folder, `-w <dir>` can be omitted.

### 1. Mid-stage progress report and human review

Check where the project stands at any moment, or record review notes, approvals, pauses, and backtracks directly onto disk:

```bash
# Generate a live Markdown progress report (stage, deliverables, gates, blockers)
easyaris report
easyaris report --save                          # save snapshot to process/checkpoints/REPORT_latest.md

# Mid-stage human review: request revision, approve, pause, or backtrack
easyaris review "Add a stronger real-trace baseline before drafting." -a revise --severity blocker
easyaris review "Theory and baseline plan look solid." -a approve
easyaris review "Hold execution while I verify Lemma 1." -a pause
easyaris review "Narrow Theorem 1 assumptions." -a backtrack --to SPECIFY
```

### 2. Independent review, external peer-review, and whole-project revision

Audit the complete project (scope, literature, proofs, code, experiment runs, and paper) using standards auto-routed to your discipline and target venue — or bring in a peer-review from any external model:

```bash
# Run domain/venue-routed independent review on full deliverables
easyaris peer-review
easyaris peer-review rubric                     # inspect which discipline/venue criteria are used

# Revise the WHOLE project (not just paper text) — three ways:
easyaris revise --mode internal --apply-backtrack
easyaris revise --mode external-prompt          # export a bias-stripped prompt for another model
easyaris revise --mode external --file ./external_review.md --model "External-Model" --apply-backtrack
# Or pass external reviewer notes inline:
easyaris revise --mode external --text "Blocker: Lemma 2 misses compactness; Major: add multi-seed ablation."
```

### 3. Multi-round Review–Revision Loop (default 5 rounds)

Run repeated internal review + revision rounds with a Review Report after every round, pausing so you decide whether to continue or stop:

```bash
# Start a loop (uses workspace default rounds, initially 5; override with --rounds N)
easyaris review-loop start --rounds 5
easyaris review-loop status

# After applying Round 1 fixes, continue to Round 2 (emits Round 2 Review Report)
easyaris review-loop continue --summary "Closed Theorem 2 gap and recorded run_003" --resolve-all

# Or stop manually at any round (writes final loop summary report)
easyaris review-loop stop --reason "All blockers and majors resolved"
```

### 4. View and configure parameters anytime (`easyaris config`)

Adjust review rounds, workflow budgets, oversight/progression modes, domain/venue, or page limit directly from the built-in CLI (or pass the same flags to `easyaris start`):

```bash
# View all active workspace parameters
easyaris config

# Set review loop rounds and workflow budgets
easyaris config --review-rounds 3 --max-rounds 15 --max-runs 30 --max-hours 6

# Switch oversight mode, progression strategy, target venue, or page limit
easyaris config --mode guided --progression adaptive --venue neurips --page-limit 9
```

### 5. Venue-blind literature retrieval and novelty audit (`easyaris lit`)

Keep global prior-art discovery strictly isolated from your target conference or journal — generate a clean, venue-stripped standalone retrieval brief (`process/literature/search/retrieval_brief.md`), run cross-domain & adversarial novelty checks, audit venue concentration (`R_target`, `R_largest`, `H_venue`), and refresh stale novelty verdicts whenever assumptions change:

```bash
# Generate standalone venue-blind retrieval brief (zero target-venue leakage)
easyaris lit brief --role standalone_retrieval --mode scout
easyaris lit brief --role cross_domain_scout --mode deep
easyaris lit brief --role novelty_reviewer --mode adversarial

# Audit coverage, saturation & venue bias (R_target / R_largest / H_venue / query bias)
easyaris lit audit

# Incrementally refresh impacted novelty verdicts after changing an assumption or method
easyaris lit update-spec --trigger assumption_change --summary "Relaxed compactness assumption"
```

### 6. Standardized workspace organization and one-click packaging (`easyaris tidy` / `easyaris pack`)

Keep research deliverables cleanly separated from workflow bookkeeping (**Layout v2.0**: 6 visible folders — `manuscript/`, `src/`, `experiments/`, `proofs/`, `process/`, `release/` — plus hidden `.autoresearch/`), migrate older flat workspaces safely, clean build clutter, and package publication-ready results into a clean folder + portable ZIP in one command:

```bash
# Audit workspace cleanliness or preview cleanup / v1 -> v2 migration
easyaris tidy --check --strict
easyaris tidy --dry-run

# Auto-organize messy folders, relocate stray tmp/ & plot_data/, clean LaTeX/Python build junk
easyaris tidy --clean-build

# One-click clean + categorized release/{paper,code,proofs,results,reports} + portable ZIP
easyaris pack --tidy
easyaris pack --tidy --include-process          # also archive process/ inside the ZIP
```

Full command reference and layout rules: [EasyARIS CLI Guide](docs/cli-guide.md) · [Workspace Organization & Packaging](docs/workspace-organization.md).

---

<!-- section:examples -->
<a id="examples"></a>
## See it in action

Below is a **real local output capture** from running `ar_cli.py` on the repository's built-in test projects — showing automatic routing, blocking an unproved theorem even when a fake `"Strong Accept"` score is injected, passing workspace checks, and building a structured release folder:

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/walkthrough-en-dark.png">
  <img src="assets/readme/walkthrough-en-light.png" alt="Local toolkit walkthrough showing ar_cli.py infer, blocking an unproved theorem despite a fake Oral score, workspace checks passing, and structured release output" width="100%">
</picture>

### Reproducible offline test projects

Run `pytest tests/test_e2e_replay_gates.py -v` locally to replay these checks yourself:

| Test project | What it tests | What happens | Files |
| :--- | :--- | :--- | :--- |
| **Negative-Gate Replay** | Catching false claims | Stops drafting when `CLM-002` is disproved by `f(x)=x^2`, ignoring a fake `"Strong Accept / Oral (9/10)"` score until it is honestly downgraded to a negative result. | [replay_negative_gate](tests/fixtures/replay_negative_gate/README.md) |
| **Bernstein vs. SOS Smoke** | Exact math checks | Verifies proofs, citations (`lasserre2001global`, `lorentz1986bernstein`), and recorded run logs, then packages the full release summary. | [smoke_math_project](tests/fixtures/smoke_math_project/release/README.md) |
| **Stale-Claim Propagation** | Catching assumption drift | Automatically flags dependent theorems as outdated (`stale: true`) whenever an upstream assumption changes, blocking writing until re-checked. | [replay_stale_claim](tests/fixtures/replay_stale_claim/README.md) |

*(These are local verification examples of the toolkit itself, not externally run end-to-end LLM paper submissions.)*

---

<!-- section:workflow -->
<a id="workflow"></a>
## How it works

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/workflow-en-dark.png">
  <img src="assets/readme/workflow-en-light.png" alt="EasyARIS two-layer workflow: agent research stages on top with revision backtracks and three clear endings; local Python verification toolkit underneath" width="100%">
</picture>

EasyARIS guides your agent through a **12-state workflow** (`11 working stages + STOP`) enforced on disk by `scripts/state_manager.py`:

- **Main flow:** `INIT` -> `SCOUT` -> `SELECT` -> `SPECIFY` -> `RED_TEAM` -> `EXECUTE` -> `VERIFY` -> `DECIDE` -> `WRITE_MODULAR` -> `POLISH_WHOLE` -> `PACKAGE` -> `STOP`.
- **Automatic backtracking:** If a proof breaks, an assumption is too strong, or a baseline beats our idea, the workflow routes back to `SPECIFY`, `SCOUT`, or `EXECUTE` instead of pushing through a flawed draft.
- **Review–Revision Loop (default 5 rounds):** Once deliverables are ready, run `easyaris peer-review` (auto-routed to your discipline and target venue) and `easyaris revise` across the **whole project** (problem scope, literature, proofs, code/experiments, and manuscript) using internal review, an exported external-model prompt, or pasted external reviewer feedback — or run `easyaris review-loop start` for customizable multi-round cycles with a report and continue/stop pause after every round.
- **Three honest endings:** a verified draft (`verified_draft`), an honest negative-result report (`negative_result`) when an idea is falsified, or a clean budget-limit pause (`incomplete_budget_stop`) with all progress saved.
- **Clear division of labor:** your AI agent does the thinking, derivations, coding, and writing; local scripts verify citations, claim dependencies, reproducible run logs, and blind-review stripping. True blind-review isolation depends on whether your AI software supports isolated subagents or fresh CLI sessions.

Full state-machine rules: [workflow-state-machine.md](skills/autoresearch/references/workflow-state-machine.md) · [review-revision-loop.md](skills/autoresearch/references/review-revision-loop.md).

---

<!-- section:modes -->
<a id="modes"></a>
## Choose how you research

Every project combines **three simple settings** — all inferred automatically from one sentence, or overridden whenever you like:

### 1. Where can you start? (`entry_mode`)

| Starting point | Identifier | Example input | What the agent does first |
| :--- | :--- | :--- | :--- |
| **Domain** | `domain-driven` | *Artificial Intelligence* | Explores promising directions and topics, checking feasibility before narrowing down. |
| **Direction** | `direction-driven` | *Multimodal LLMs* | Maps well-scoped open problems inside that sub-field. |
| **Topic** | `topic-driven` | *Visual hallucination in VLMs* | Proposes 2–4 competing methods and tests them with early evidence. |
| **Idea** | `idea-driven` | *Cross-modal consistency gating* | Checks novelty and simple baselines directly on your idea, then locks the plan. |

### 2. How hands-on do you want to be? (`mode`)

- **Guided (`guided`):** Pauses and waits for your go-ahead after topic selection, before major pivots, and before final packaging.
- **Review-on-demand (`review-on-demand`, default):** Keeps moving on its own while saving concise `checkpoints/CP_*.md` progress notes so you can check in or steer anytime.
- **Autonomous (`autonomous`):** Runs hands-free inside your preset round, time, and execution limits; stops cleanly if a limit, permission prompt, or blocker is hit. Never submits papers automatically.

### 3. Single focus or parallel exploration? (`progression_mode`)

| Strategy | Identifier | How candidate ideas are managed (`ar_cli.py track`) |
| :--- | :--- | :--- |
| **Focused** | `focused` | Locks onto one idea (`TRK-001`) and pushes it all the way through. |
| **Multi-candidate** | `multi-candidate` | Tests several ideas and drops weaker ones based on early evidence (runs in parallel when your software supports parallel subagents). |
| **Adaptive** | `adaptive` | Explores broadly within an early budget, drops weak branches, then puts all remaining effort into the strongest winner. |
| **Portfolio** | `portfolio` | Runs several independent mini-projects side by side under `tracks/<track-id>/`, each with its own records and outputs. |

Full guide and prompt examples: [docs/modes-and-domains.md](docs/modes-and-domains.md) · [examples/quickstart_prompts.md](examples/quickstart_prompts.md).

---

<!-- section:domains -->
<a id="domains"></a>
## Built-in research guides

EasyARIS includes **24 discipline guides** and **97 conference/journal guides** to calibrate proof rigor, baselines, experiments, and paper structure (not as a guarantee of acceptance):

- **Math, theory & optimization:** Mathematics, Algorithms & Learning Theory, Operations Research, Statistics & Causal Inference, Numerical Analysis (*Annals of Mathematics*, *STOC*, *Mathematical Programming*, *JASA*, *SINUM*)
- **AI, systems & computing:** AI, Computer Systems, Databases, Information Theory, PL & SE, Formal Methods, Cryptography & Security, Graphics, EDA & Architecture (*NeurIPS*, *ICML*, *OSDI*, *SIGMOD*, *POPL*, *CAV*, *CRYPTO*)
- **Physics & engineering:** Physics, Control Theory, Robotics & Engineering Simulation (*PRL*, *IEEE TAC*, *RSS*, *ICRA*)
- **Computational life & earth sciences:** Chemistry & Materials, Biology & Medicine, Neuroscience, Earth & Space (*JCTC*, *Nature Methods*, *PLOS Comp. Biol.*, *JAMES*)
- **Economics & social sciences:** Economics & Game Theory, Finance, Computational Social Science (*ACM EC*, *Mathematical Finance*, *PNAS*)

Browse all 24 × 97 guides or add your own in [docs/modes-and-domains.md](docs/modes-and-domains.md). If you ask about a field outside the 24 built-in disciplines, EasyARIS automatically creates a starter guide in `<workspace>/.autoresearch/custom_registry/` (wet-lab work, private clinical datasets, and specialized external solvers still require human researchers and local tools).

**Cost model:** Runs on your existing AI coding software subscription with zero mandatory inference APIs. Your own subscription quota, optional GPUs, datasets, solvers, or LaTeX tools may still carry their own setup or costs.

---

<!-- section:verification -->
<a id="verification"></a>
## Verifiable outputs, not just generated text

- **Real citations only:** Every citation in `manuscript/` is checked against `literature/ledger.jsonl`; unverified citations are flagged, and theorem-level comparisons require full-text verification (`verified_full_text`).
- **Clear separation between proofs and experiments:** `claims/ledger.jsonl` tracks mathematical proof status separately from experimental runs, and automatically marks downstream conclusions `stale: true` if an upstream assumption changes.
- **Reproducible experiment run logs:** `ar_cli.py run record/check` saves the exact command, script, random seeds, exit status, and raw output inventory in `runs/<run-id>/run_manifest.json`, catching missing or malformed metrics before drafting. Clean logs support **reproducibility**, not scientific truth on their own.
- **Bias-stripped independent review & multi-round revision:** `handoff_builder.py` and `review_revision_engine.py` strip hype and fake scores (`"Strong Accept"`, `"Oral"`) before review and let you iterate through multi-round project-wide revisions (internal or external model). AI review still complements — never replaces — real human peer review.
- **Hard safety gates:** `state_manager.py` blocks writing and final packaging whenever open blockers, outdated claims, unproved theorems, or incomplete run records remain.
- **Honest endings:** Reporting a negative result (`negative_result`) or stopping cleanly at a budget limit (`incomplete_budget_stop`) are both valid, documented outcomes.

Human authors always hold final responsibility for correctness, novelty, and venue rules. EasyARIS never submits papers automatically. Full policy: [docs/research-integrity.md](docs/research-integrity.md).

---

<!-- section:install -->
<a id="install"></a>
## Installation and compatibility

EasyARIS supports **23 AI coding software families** directly from GitHub (no official store review needed). Pick **one** installation method per tool to avoid duplicates.

**Honest testing note:** All local Python scripts, all 24 JSON plugin/marketplace manifests (+ USTC TokenWorks/DSH Cordis, Hermes, OpenCode, and Gemini adapters), and `install.sh` / `install.ps1` are **tested locally**. Because our isolated Linux test container does not have the 23 third-party apps installed, every tool below is honestly marked **`Manifest / installer checked (not locally run)`**.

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
| **ZCode (Desktop / CLI)** | `zcode` | [Install](docs/install/zcode.md) | Manifest / installer checked |
| **MiniMax Code (Desktop / CLI)** | `mcode` | [Install](docs/install/minimax-code.md) | Manifest / installer checked |
| **USTC TokenWorks (Desktop)** | GUI / `tokenworks` | [Install](docs/install/tokenworks.md) | Manifest / installer checked |

<details>
<summary>View all 23 supported software families, alternative CLI installers, and uninstall commands</summary>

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

# Repository installer (install / update / uninstall / ZIP export)
./install.sh --software claude-code --scope global --install-plugin
./install.sh --update
./install.sh --software claude-code --scope global --uninstall
./install.sh --export-zip ./autoresearch-skill.zip
```

Full 7-method hub & compatibility breakdown: [docs/install/README.md](docs/install/README.md) · [docs/compatibility.md](docs/compatibility.md).

</details>

---

<!-- section:docs -->
<a id="docs"></a>
## Documentation

- **CLI Usage, Review & Multi-Round Revision Guide:** [docs/cli-guide.md](docs/cli-guide.md)
- **Workspace Organization & One-Click Packaging (Layout v2.0):** [docs/workspace-organization.md](docs/workspace-organization.md)
- **Installation Hub (23 Software Tools · 7 Methods):** [docs/install/README.md](docs/install/README.md) · [Step-by-Step Examples](docs/install/methods-examples.md)
- **Compatibility & Verification Matrix:** [docs/compatibility.md](docs/compatibility.md)
- **Usage Modes & 24 × 97 Discipline Catalog:** [docs/modes-and-domains.md](docs/modes-and-domains.md)
- **Research Integrity & AI Disclosure Policy:** [docs/research-integrity.md](docs/research-integrity.md)
- **Publication-Grade Figure Guide (TikZ + Matplotlib):** [docs/figure-aesthetics-guide.md](docs/figure-aesthetics-guide.md)
- **Modular Section-by-Section Writing Guide:** [docs/section-by-section-writing.md](docs/section-by-section-writing.md)
- **Prompt & Custom-Mode Examples:** [examples/README.md](examples/README.md) · [examples/custom_mode_example/README.md](examples/custom_mode_example/README.md)
- **Visual Asset Sources & Font Licenses:** [assets/readme/sources/README.md](assets/readme/sources/README.md)

---

<!-- section:community -->
<a id="community"></a>
## Community

Welcome to join our WeChat discussion groups to share research workflows, feedback, and tips (**Group 1 is full — please join Group 2 or Group 3**):

<table>
  <tr>
    <td align="center">
      <img src="assets/community/wechat-group-1.jpg" alt="EasyARIS WeChat Group 1 QR Code" width="220"><br>
      <strong>EasyARIS Group 1 (Full)</strong>
    </td>
    <td align="center">
      <img src="assets/community/wechat-group-2.jpg" alt="EasyARIS WeChat Group 2 QR Code" width="220"><br>
      <strong>EasyARIS Group 2</strong>
    </td>
    <td align="center">
      <img src="assets/community/wechat-group-3.jpg" alt="EasyARIS WeChat Group 3 QR Code" width="220"><br>
      <strong>EasyARIS Group 3</strong>
    </td>
  </tr>
</table>

---

<!-- section:contributing -->
<a id="contributing"></a>
## Contributing and license

Issues and pull requests are always welcome — whether you want to report a bug, add or improve a discipline/journal guide, share real usage feedback in your AI tool, or refine the verification scripts.

If you are contributing code or doc edits, please run the local test suite before opening a PR (normal users do **not** need to run this):

```bash
pytest -v
# If pytest is not installed, Python's built-in runner works too:
# python3 -m unittest discover -s tests -v
```

Released under the **MIT License** — see [LICENSE](LICENSE).

## Star History

<a href="https://www.star-history.com/#Ferry1231/EasyARIS&Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/star-history/star-history-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="assets/star-history/star-history-light.svg" />
    <img alt="EasyARIS Star History Chart" src="assets/star-history/star-history-light.svg" width="100%" />
  </picture>
</a>

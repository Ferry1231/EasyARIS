# Cross-Host Compatibility & Honest Verification Matrix

**English** | [Chinese](zh/compatibility.md)

`EasyARIS` (`autoresearch-skill`) enforces a strict honesty policy: **we never claim third-party host CLI compatibility as verified unless that host binary was actually installed and executed in a live local test.**

---

## 1. What Was Verified Locally in This Environment

Every component below was executed and verified end-to-end on Linux (`Ubuntu 24.04`, Python `3.12`, Node `22`, `pytest`):

| Component | Verification Status | Evidence |
| :--- | :---: | :--- |
| **Core Deterministic Python Toolkit** (`14` modules under `skills/autoresearch/scripts/`) | **Verified Locally** | Full unit & integration test suite (`pytest -v` and `python3 -m unittest discover -s tests -v`), AST stdlib-only import audit |
| **Out-of-Catalog Domain & Venue Detection + Auto-Customization** (`mode_router.py`, `init_project.py`, `catalog_manager.py`) | **Verified Locally** | End-to-end tests creating workspace-local custom domains, custom venues, generated `.md` style guides, `state resume`, and `release` bundles |
| **24 Built-In Domains × 97 Built-In Venues & Style Guides** | **Verified Locally** | Automated catalog and guide presence checks (`tests/test_modes_and_catalog.py`) |
| **Hard Scientific Integrity Gates** (`state_manager.py`, `ledger_validator.py`, `archive_sealer.py`, `handoff_builder.py`) | **Verified Locally** | Replay tests covering open blockers, simulated score rejection, transitive stale claim propagation, tamper detection, and blind-review stripping |
| **Universal Multi-Host Installer & ZIP Exporter** (`installers/install_skill.py`, `install.sh`, `install.ps1`) | **Verified Locally** | Automated dry-run, copy, symlink, deduplication, CLI alias, uninstall, and clean `.zip` export tests across all 18 host families (incl. `codebuddy` CLI target) (`tests/test_installer.py`) |
| **All Root Plugin & Self-Hosted Marketplace Manifests** (`.claude-plugin/`, `.antigravity-plugin/`, `.agents/plugins/`, `.codex-plugin/`, `.cursor-plugin/`, `.devin-plugin/`, `.github/plugin/`, `.grok-plugin/`, `.kimi-plugin/`, `.muse-plugin/`, `.codebuddy-plugin/`, `.hermes-plugin/`, `gemini-extension.json`, `qwen-extension.json`, `package.json`, `.opencode/`) | **Syntax & Schema Validated Locally** | JSON/YAML/JS/Python parse & path integrity checks across all 19 JSON manifests + Hermes/OpenCode/Gemini entries (`tests/test_manifests_and_bilingual.py`, `node --check`, `py_compile`) |

---

## 2. Host Runtime Compatibility Matrix (18 Coding-Agent Hosts — Desktop, IDE & CLI)

> **Important Honesty Note:** None of the 18 third-party host CLIs/IDEs are installed inside the isolated Linux test container. Therefore, their live runtime invocation is transparently marked **`Spec-aligned (not locally run)`**, while all repository manifests, file layouts, and installer paths have been verified locally.

| # | Host | CLI Binary | Self-Hosted / Native Manifest | Skill Discovery Path (Global / Project) | Blind-Review Isolation Capability | Live Host Status | Install Guide |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | **Claude Code** | `claude` | `.claude-plugin/marketplace.json` + `plugin.json` | `~/.claude/skills/` · `.claude/skills/` | Native subagents (`critical-reviewer`, `independent-verifier`) or headless `claude -p` | Spec-aligned (not locally run) | [claude-code.md](install/claude-code.md) |
| 2 | **Antigravity** | `agy` | `.antigravity-plugin/plugin.json` | `~/.gemini/config/skills/` · `.agents/skills/` | Isolated subagents / `/goal` sessions | Spec-aligned (not locally run) | [antigravity.md](install/antigravity.md) |
| 3 | **Codex** | `codex` | `.agents/plugins/marketplace.json` + `.codex-plugin/plugin.json` | `~/.agents/skills/` · `.agents/skills/` | Fresh headless `codex exec` session | Spec-aligned (not locally run) | [codex.md](install/codex.md) |
| 4 | **Cursor** | `cursor-agent` (`agent`) | `.cursor-plugin/marketplace.json` + `plugin.json` | `~/.cursor/skills/` · `.cursor/skills/` | New isolated Agent tab, `cursor-agent --print`, or Counterexample Reset | Spec-aligned (not locally run) | [cursor.md](install/cursor.md) |
| 5 | **Devin CLI** | `devin` | `.devin-plugin/plugin.json` | `~/.config/devin/skills/` · `.agents/skills/` | Fresh session or Counterexample Reset | Spec-aligned (not locally run) | [devin.md](install/devin.md) |
| 6 | **Factory Droid** | `droid` | `.claude-plugin/marketplace.json` + `plugin.json` | `~/.factory/skills/` · `.factory/skills/` | Fresh session or subagent delegation | Spec-aligned (not locally run) | [factory-droid.md](install/factory-droid.md) |
| 7 | **Gemini CLI** | `gemini` | `gemini-extension.json` + `GEMINI.md` | `~/.gemini/skills/` · `.gemini/skills/` | Fresh headless session or Counterexample Reset | Spec-aligned (not locally run) | [gemini-cli.md](install/gemini-cli.md) |
| 8 | **GitHub Copilot CLI** | `copilot` | `.github/plugin/marketplace.json` + `plugin.json` (plus `.claude-plugin/`) | `~/.copilot/skills/` · `.github/skills/` | Fresh session or Counterexample Reset | Spec-aligned (not locally run) | [github-copilot.md](install/github-copilot.md) |
| 9 | **Grok Build CLI** | `grok` | `.grok-plugin/marketplace.json` + `plugin.json` | `~/.grok/skills/` · `.grok/skills/` | Fresh session or Counterexample Reset | Spec-aligned (not locally run) | [grok-build.md](install/grok-build.md) |
| 10 | **Kimi Code** | `kimi` | `.kimi-plugin/plugin.json` | `~/.kimi/skills/` · `.kimi/skills/` | Kimi Agent subagent or Counterexample Reset | Spec-aligned (not locally run) | [kimi-code.md](install/kimi-code.md) |
| 11 | **OpenCode** | `opencode` (`opencode2`) | `package.json` + `.opencode/plugins/autoresearch.js` | `~/.config/opencode/skills/` · `.opencode/skills/` | Child task subagent or fresh session | Spec-aligned (not locally run) | [opencode.md](install/opencode.md) |
| 12 | **Pi** | `pi` | `package.json` (`"pi": {"skills": ["./skills"]}`) | `~/.pi/agent/skills/` · `.pi/skills/` | Fresh session or Counterexample Reset | Spec-aligned (not locally run) | [pi.md](install/pi.md) |
| 13 | **Qwen Code** | `qwen` | `qwen-extension.json` + `.claude-plugin/plugin.json` | `~/.qwen/skills/` · `.qwen/skills/` | Fresh session or Counterexample Reset | Spec-aligned (not locally run) | [qwen-code.md](install/qwen-code.md) |
| 14 | **Hermes Agent** | `hermes` | `.hermes-plugin/plugin.yaml` + `__init__.py` | `~/.hermes/skills/` · `.hermes/skills/` | Delegated subagent (`platform="subagent"`) | Spec-aligned (not locally run) | [hermes.md](install/hermes.md) |
| 15 | **Muse** | `muse` | `.muse-plugin/plugin.json` | `~/.muse/skills/` · `.muse/skills/` | Fresh session or Counterexample Reset | Spec-aligned (not locally run) | [muse.md](install/muse.md) |
| 16 | **TRAE / TRAE CLI** | `traecli` (`trae-cli`) | `.agents/plugins/marketplace.json` + `.codex-plugin/plugin.json` | `~/.trae/skills/` · `.trae/skills/` | Fresh CLI/chat session or Counterexample Reset | Spec-aligned (not locally run) | [trae.md](install/trae.md) |
| 17 | **DeepSeek Harness (`dsh`)** | `dsh` | Standard Skill + optional `plugins/dsh/` Cordis bridge | `--target-dir` or `~/.agents/skills/` | Fresh session or Counterexample Reset | Spec-aligned (not locally run) | [dsh.md](install/dsh.md) |
| 18 | **WorkBuddy / CodeBuddy Code CLI** | `codebuddy` | `.codebuddy-plugin/marketplace.json` + `plugin.json` + `.zip` bundle | `~/.workbuddy/skills/` · `~/.codebuddy/skills/` | Fresh CLI/chat session or Counterexample Reset | Spec-aligned (not locally run) | [workbuddy.md](install/workbuddy.md) |

---

## 3. Graceful Degradation When Optional Tools Are Absent

`ar_cli.py probe` records local binary availability in `environment_capabilities.json` on `INIT`:
- Missing `pdflatex` / `latexmk`: manuscript `.tex` sources and `paper-audit` still run; PDF compilation is recorded honestly as skipped rather than faked.
- Missing `pdftoppm`: TikZ/Matplotlib source checks still run; 300 DPI raster QA reports missing renderer cleanly.
- Missing `matplotlib` / `sympy` / `numpy`: pure-Python stdlib verification, rational checks, ledger audits, seals, and release packaging continue unaffected.

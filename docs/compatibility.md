# Host Compatibility & Qualification Test Matrix

In accordance with **Scientific Integrity Law #6**, we never mark a third-party host as "verified" unless it was actually executed and verified in the current test environment. Every host entry below explicitly distinguishes what was tested locally from what is spec-aligned and awaiting local host qualification.

---

## 1. Current Verification Matrix

| Component / Host | Surfaces Covered | Skill / Plugin Target Paths | Blind-Review Isolation Mode | Current Status |
| :--- | :--- | :--- | :--- | :--- |
| **Deterministic Local Toolkit (`ar_cli.py`, `install_skill.py`)** | Linux / macOS / Windows (Python 3.10+ stdlib) | `skills/autoresearch/scripts/`, `installers/` | Deterministic packet stripping (`handoff_builder.py`) | **Verified locally** (Linux x86_64, Python 3.12.16, `pytest` + end-to-end smoke run) |
| **Google Antigravity** | App, IDE, `agy` CLI | Global: `~/.gemini/config/skills/autoresearch`<br>Workspace: `<ws>/.agents/skills/autoresearch` | Subagent / `agy -p` headless / adversarial reset | **Spec-aligned / awaiting local `agy` CLI verification** (discovery paths confirmed against Antigravity customization spec; `agy` binary not installed in this CI container) |
| **OpenAI Codex** | ChatGPT/Codex App, IDE Extension, `codex` CLI | Global: `~/.agents/skills/autoresearch` (optional `--legacy-codex` -> `~/.codex/skills/autoresearch`)<br>Workspace: `<ws>/.agents/skills/autoresearch` | `codex exec` fresh session / adversarial reset | **Spec-aligned / awaiting local host verification** (`codex` binary not installed in this container) |
| **Anthropic Claude Code** | Claude Code CLI, IDE Extension, Desktop | Skill: `~/.claude/skills/autoresearch` or `<ws>/.claude/skills/autoresearch`<br>Plugin: `~/.claude/plugins/autoresearch` | Native isolated subagents (`critical-reviewer`, `independent-verifier`) / `claude -p` | **Spec-aligned / awaiting local host verification** (`claude` binary not installed in this container) |
| **TRAE** | TRAE IDE, TRAE CLI | Global: `~/.trae/skills/autoresearch`<br>Workspace: `<ws>/.trae/skills/autoresearch` (or `.agents/skills/`) | Isolated agent tab / adversarial reset | **Spec-aligned / awaiting local host verification** (`trae` binary not installed in this container) |
| **DeepSeek Harness (`dsh`)** | `dsh` CLI + Cordis Plugin | Skill: `~/.agents/skills/autoresearch` or `--target-dir`<br>Bridge: `plugins/dsh/` (`@deepseek-ai/cordis`) | Clean worker turn / adversarial reset | **Spec-aligned / awaiting local host verification** (`dsh` binary not installed in this container) |
| **WorkBuddy** | WorkBuddy Desktop App, Local Workspace | Global: `~/.workbuddy/skills/autoresearch`<br>UI Import: `--export-zip autoresearch-skill.zip` | Fresh review tab / adversarial reset | **Spec-aligned / awaiting local host verification** (`workbuddy` binary not installed in this container) |

---

## 2. Qualification Test Protocol (Run Locally on Your Host)

To qualify any host locally before promoting its badge to **Verified**, run these 5 deterministic checks on a machine where that host is installed:

1. **Install & Discovery Check:**
   - Install with `./install.sh --host <host> --scope global` (or `--scope workspace --workspace <repo>`).
   - Confirm the host discovers `autoresearch` without truncation (`SKILL.md` description is 416 chars, well under Codex's 2% / 8,000-char skill discovery budget).
2. **Progressive Disclosure Check:**
   - Invoke `autoresearch` on a trivial domain and confirm it reads ONLY `SKILL.md` initially and loads `references/*.md` on demand when entering each state.
3. **Deterministic CLI Invocation Check:**
   - Confirm the host can execute `python3 <skill_dir>/scripts/ar_cli.py probe` and `ar_cli.py init` inside its sandbox/terminal.
4. **Blind-Review Isolation Check:**
   - Run `ar_cli.py handoff build --workspace <ws> --role critical_reviewer --round 1` and verify your host's isolated subagent / headless CLI (`agy -p`, `claude -p`, `codex exec`) or adversarial reset produces valid `reviews/REV-001.json` matching `packet_sha256`.
5. **Interrupted-Session Resume Check:**
   - Close the host session mid-run, open a fresh session, and verify `ar_cli.py state resume --workspace <ws>` cleanly restores exact state, open blockers, and remaining budgets.

---

## 3. Optional Local Toolchain Dependencies

All core scripts under `skills/autoresearch/scripts/` require **Python 3.10+ standard library only** (`dependencies = []`). Optional capabilities are automatically detected via `ar_cli.py probe`:

| Optional Tool | Used For | Graceful Behavior When Missing |
| :--- | :--- | :--- |
| `pdflatex` / `latexmk` | Compiling standalone TikZ figures & LaTeX manuscripts | `figure_qa.py` logs `tool_missing: ["pdflatex"]` without crashing; static TeX linting in `paper_auditor.py` still runs. |
| `pdftoppm` / `pdfinfo` / `pdftotext` (`poppler-utils`) | 300 DPI PNG QA rendering, PDF page counts, dangling-line scan | Gracefully skipped with explicit warning in QA/audit JSON. |
| `matplotlib` / `numpy` | Publication-grade quantitative plots | Decoupled `plot_data/*.json` files are still generated and sealed by stdlib Python. |
| `sympy` | Symbolic algebra & physics limit checks | Exact stdlib `fractions.Fraction` verification works out of the box. |
| `pytest` | Running unit & replay test suite | Full test suite also runs cleanly via stdlib `python3 -m unittest discover -s tests -v`. |

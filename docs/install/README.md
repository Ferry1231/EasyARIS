# Installation Hub: 23 AI Coding Software Tools & 7 Installation Methods

**English** | [Chinese](../zh/install/README.md)

EasyARIS (`Ferry1231/EasyARIS`) supports **23 AI coding software tools** with **no dependency on official marketplace approval**. Every plugin manifest and custom GitHub marketplace catalog lives directly in this repository pointing to the single source of truth: `skills/autoresearch/`.

> **New to installing skills?** See [How to Use Each Installation Method (Step-by-Step Examples)](methods-examples.md) for complete walkthroughs covering Agent Prompt (**Most Recommended**), CLI commands, ZIP GUI uploads, offline unpacking, and manual scripts.

---

## 1. Seven Supported Installation Methods

Choose **one** method that fits your software and workflow:

| # | Method | Command / Mechanism | Best For | Step-by-Step Example |
| :-: | :--- | :--- | :--- | :--- |
| **1** | **Send Install Prompt to the Agent (Most Recommended)** | Paste a single prompt instructing your agent to read and follow your software's GitHub install guide | Fastest zero-friction setup in any CLI or IDE software with web/shell access | [How to use it](methods-examples.md#agent-prompt) |
| **2** | **Custom GitHub Marketplace (CLI / Interactive)** | Add `Ferry1231/EasyARIS` as a custom GitHub marketplace, then install `autoresearch@easyaris-marketplace` | Claude Code (`claude`), Codex (`codex`), Cursor / Grok Build Desktop (`cursor-agent`), Factory Droid (`droid`), GitHub Copilot CLI (`copilot`), Grok Build CLI (`grok`), MiniMax Code Desktop (`mcode`), Qoder (`qoder`), Qoder CN (`qodercn`), TRAE CLI (`traecli`), WorkBuddy / CodeBuddy Code CLI (`codebuddy`), ZCode (`zcode`) | [How to use it](methods-examples.md#custom-marketplace) |
| **3** | **Direct GitHub Plugin / Extension CLI** | Install directly from `https://github.com/Ferry1231/EasyARIS` or a local clone using the software CLI or Plugins UI | Antigravity (`agy`), DeepSeek Harness (`dsh`), Devin CLI (`devin`), Gemini CLI (`gemini`), Kimi Code (`kimi`), MiniMax Code CLI (`mcode` local V1 plugin), OpenCode (`opencode`), Pi (`pi`), Qwen Code (`qwen`), Hermes Agent (`hermes`), Muse (`muse`), USTC TokenWorks (Desktop Plugins UI) | [How to use it](methods-examples.md#direct-cli) |
| **4** | **`npx skills add`** | `npx skills add Ferry1231/EasyARIS --skill autoresearch` | Fast cross-software installation via the Open Agent Skills CLI (Node.js 22.20+) | [How to use it](methods-examples.md#npx-skills) |
| **5** | **`gh skill install`** | `gh skill install Ferry1231/EasyARIS autoresearch --scope user` (GitHub CLI v2.90+) | GitHub CLI users (`--agent` + `--scope user\|repo`) | [How to use it](methods-examples.md#gh-skill) |
| **6** | **ZIP / Skill Archive GUI Upload** | `./install.sh --export-zip ./autoresearch-skill.zip` then upload or import in your app's Skill / Plugin UI | WorkBuddy Desktop, USTC TokenWorks (`Import Folder`), Qoder / Qoder CN IDE (`Upload Plugin`), Codex desktop/web uploaders, air-gapped teams | [How to use it](methods-examples.md#zip-upload) |
| **7** | **Manual / Project-Local Install** | `git clone`, `./install.sh --software <name>`, `.\install.ps1 -Software <name>`, or commit `.agents/skills/autoresearch` inside a repo | Shared team repositories, offline machines, custom paths | [How to use it](methods-examples.md#manual-install) |

---

## 2. 23-Software Installation Index (Desktop, IDE & CLI)

Every supported software tool below has a dedicated guide covering its CLI commands (where a CLI version exists), custom GitHub marketplace or native plugin install, verification, updating, and troubleshooting:

| # | Software | CLI Command | Recommended Direct GitHub CLI Install | Dedicated Guide |
| :-: | :--- | :--- | :--- | :--- |
| 1 | **Claude Code** | `claude` | `claude plugin marketplace add Ferry1231/EasyARIS && claude plugin install autoresearch@easyaris-marketplace` | [claude-code.md](claude-code.md) |
| 2 | **Antigravity** | `agy` | `agy plugin install https://github.com/Ferry1231/EasyARIS` | [antigravity.md](antigravity.md) |
| 3 | **Codex (App / CLI / IDE)** | `codex` | `codex plugin marketplace add Ferry1231/EasyARIS` (then `/plugins`) | [codex.md](codex.md) |
| 4 | **Cursor / Grok Build Desktop** | `cursor-agent` (`agent` / `grok`) | `cursor-agent plugin marketplace add https://github.com/Ferry1231/EasyARIS` (Grok Build 2.0 CLI: `grok plugin install ... --trust`) | [cursor.md](cursor.md) |
| 5 | **Devin CLI** | `devin` | `devin plugins install Ferry1231/EasyARIS -y` | [devin.md](devin.md) |
| 6 | **Factory Droid** | `droid` | `droid plugin marketplace add https://github.com/Ferry1231/EasyARIS && droid plugin install autoresearch@easyaris-marketplace --scope user` | [factory-droid.md](factory-droid.md) |
| 7 | **Gemini CLI** | `gemini` | `gemini extensions install https://github.com/Ferry1231/EasyARIS` | [gemini-cli.md](gemini-cli.md) |
| 8 | **GitHub Copilot CLI** | `copilot` | `copilot plugin marketplace add Ferry1231/EasyARIS && copilot plugin install autoresearch@easyaris-marketplace` (or `copilot plugin install Ferry1231/EasyARIS`) | [github-copilot.md](github-copilot.md) |
| 9 | **Grok Build CLI** | `grok` | `grok plugin marketplace add Ferry1231/EasyARIS && grok plugin install autoresearch@easyaris-marketplace --trust` | [grok-build.md](grok-build.md) |
| 10 | **Kimi Code** | `kimi` | `kimi plugin install https://github.com/Ferry1231/EasyARIS` | [kimi-code.md](kimi-code.md) |
| 11 | **OpenCode** | `opencode` (`opencode2`) | Direct GitHub plugin via `opencode.json` (`"plugin"` V1 / `"plugins"` V2 2.0.4+) | [opencode.md](opencode.md) |
| 12 | **Pi** | `pi` | `pi install git:github.com/Ferry1231/EasyARIS` | [pi.md](pi.md) |
| 13 | **Qwen Code** | `qwen` | `qwen extensions install https://github.com/Ferry1231/EasyARIS` | [qwen-code.md](qwen-code.md) |
| 14 | **Hermes Agent** | `hermes` | `hermes plugins install Ferry1231/EasyARIS --enable` | [hermes.md](hermes.md) |
| 15 | **Muse** | `muse` | `muse plugins install ./EasyARIS && muse plugins approve autoresearch` | [muse.md](muse.md) |
| 16 | **TRAE / TRAE CLI** | `traecli` (`trae-cli`) | `traecli plugin marketplace add Ferry1231/EasyARIS && traecli plugin install autoresearch@easyaris-marketplace` | [trae.md](trae.md) |
| 17 | **DeepSeek Harness (`dsh`)** | `dsh` | `dsh plugin add github:Ferry1231/EasyARIS` (or `./install.sh --software dsh --target-dir ~/.dsh/skills`) | [dsh.md](dsh.md) |
| 18 | **WorkBuddy / CodeBuddy Code CLI** | `codebuddy` | `codebuddy plugin marketplace add Ferry1231/EasyARIS && codebuddy plugin install autoresearch@easyaris-marketplace` (Desktop: ZIP upload) | [workbuddy.md](workbuddy.md) |
| 19 | **Qoder (International — IDE / CLI)** | `qoder` (`qodercli`) | `qoder plugins marketplace add https://github.com/Ferry1231/EasyARIS.git && qoder plugins install autoresearch@easyaris-marketplace` | [qoder.md](qoder.md) |
| 20 | **Qoder CN (China Edition — IDE / CLI)** | `qodercn` (`qoderclicn`) | `qodercn plugins marketplace add https://github.com/Ferry1231/EasyARIS.git && qodercn plugins install autoresearch@easyaris-marketplace` | [qoder-cn.md](qoder-cn.md) |
| 21 | **ZCode (Desktop / CLI)** | `zcode` | `zcode plugins marketplace add Ferry1231/EasyARIS && zcode plugins install autoresearch@easyaris-marketplace --scope user` (Desktop: **Plugin Marketplace -> Add -> Add plugin marketplace**) | [zcode.md](zcode.md) |
| 22 | **MiniMax Code (Desktop / `mcode` CLI)** | `mcode` | `./install.sh --software minimax-code --scope global --install-plugin` (Desktop: **Plugins -> Add marketplace -> `Ferry1231/EasyARIS`**; CLI: `mcode plugin enable autoresearch@local`) | [minimax-code.md](minimax-code.md) |
| 23 | **USTC TokenWorks (Desktop)** | GUI / `tokenworks` | **Plugins -> Add Plugin** -> `https://github.com/Ferry1231/EasyARIS` (or **Skills -> Import Folder** / `./install.sh --software tokenworks --scope global`) | [tokenworks.md](tokenworks.md) |

---

## 3. Prerequisites Across All Software

- **Python 3.10+** on `PATH` (all core toolkit scripts under `skills/autoresearch/scripts/` use the Python standard library only; no `pip install` required).
- Optional tools (detected automatically on `init`): `pdflatex`/`latexmk`, `pdftoppm`, `matplotlib`, `numpy`, `sympy`, `pytest`.
- Compatibility and honest testing status across every software tool: [docs/compatibility.md](../compatibility.md).

---

## 4. Keeping EasyARIS Up to Date

- **Ask your agent (any software):** `"Update my installed EasyARIS autoresearch skill to the latest version from https://github.com/Ferry1231/EasyARIS, then verify it loads cleanly."`
- **Built-in self-updater (works even without a git clone):**
  ```bash
  easyaris update --check
  easyaris update --all-installed
  # Or directly from an installed skill folder:
  python3 <skill_dir>/scripts/ar_cli.py update --all-installed
  ```
- **Cloned repository universal script:** `./install.sh --update` (macOS/Linux) or `.\install.ps1 -Update` (Windows) pulls the latest commits and refreshes every detected skill copy automatically (or add `--export-zip ./autoresearch-skill.zip` for GUI ZIP upload tools).
- **Native plugin / CLI managers:** Run your software's native update command (e.g., `claude plugin update autoresearch@easyaris-marketplace`, `zcode plugins update autoresearch@easyaris-marketplace`, `grok plugin update autoresearch@easyaris-marketplace`, `qoder plugins update autoresearch@easyaris-marketplace`, `gemini extensions update autoresearch`, `qwen extensions update autoresearch`, `npx skills add Ferry1231/EasyARIS --skill autoresearch`, or `gh skill install Ferry1231/EasyARIS autoresearch --scope user --force`).


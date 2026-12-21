# How to Use Each Installation Method (Step-by-Step Examples)

**English** | [Chinese](../zh/install/methods-examples.md) | [Back to Installation Hub](README.md)

This guide walks through concrete, end-to-end **How to Use It** examples for all **7 installation methods** supported by EasyARIS (`Ferry1231/EasyARIS`).

> **Rule of thumb:** Pick **one** installation method per software tool to avoid duplicate `autoresearch` entries. Every method installs the same single source of truth (`skills/autoresearch/`) and requires **Python 3.10+** on `PATH` (core toolkit scripts use the Python standard library only).

## Quick Navigation

| # | Method | Best For | Jump to Example |
| :-: | :--- | :--- | :--- |
| **1** | **Send Install Prompt to the Agent (Most Recommended)** | Zero-friction setup — let your agent read the exact guide and install for you | [Example 1](#agent-prompt) |
| **2** | **Custom GitHub Marketplace CLI** | Claude Code, Codex, Cursor / Grok Build, Factory Droid, Copilot CLI, Qoder / Qoder CN, TRAE CLI, CodeBuddy CLI | [Example 2](#custom-marketplace) |
| **3** | **Direct GitHub Plugin / Extension CLI** | Antigravity, DeepSeek Harness (`dsh`), Devin CLI, Gemini CLI, Kimi Code, OpenCode, Pi, Qwen Code, Hermes Agent, Muse, USTC TokenWorks | [Example 3](#direct-cli) |
| **4** | **`npx skills add` (Open Agent Skills CLI)** | Fast cross-software install via Node.js 22.20+ | [Example 4](#npx-skills) |
| **5** | **`gh skill install` (GitHub CLI v2.90+)** | Authenticated GitHub CLI users (`--scope user\|repo`) | [Example 5](#gh-skill) |
| **6** | **ZIP / Skill Archive GUI Upload & Offline Import** | WorkBuddy Desktop, Qoder / Qoder CN IDE `Upload Plugin`, Codex uploaders, air-gapped machines | [Example 6](#zip-upload) |
| **7** | **Manual, Script & Project-Local Install** | Interactive installer, `--mode symlink`, shared team repositories, custom directories | [Example 7](#manual-install) |

---

<a id="agent-prompt"></a>
## 1. Send an Installation Prompt to Your Agent (Most Recommended)

**Why this is the easiest starting point:** You do not need to memorize directory paths, marketplace flags, or CLI syntax. Your coding agent reads your software's dedicated guide directly from GitHub, chooses the right path, asks before permission-sensitive steps, and verifies the skill loads.

### Step-by-Step Example

1. **Open your AI coding software** (for example: Claude Code, Codex, Antigravity, Cursor / Grok Build, Gemini CLI, Qoder / Qoder CN, WorkBuddy, or TRAE).
2. **Paste the universal install prompt** into a fresh chat:

```text
Install EasyARIS from https://github.com/Ferry1231/EasyARIS.
Read the installation guide for my current software and verify that the autoresearch skill loads.
Ask before making any permission-sensitive changes.
```

*(If you want to point your agent straight at a specific software guide — e.g., Claude Code — paste its raw guide URL instead:)*

```text
Read and follow the installation instructions from https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/install/claude-code.md
```

3. **What the agent does next:**
   - Fetches the repository `README.md` and your software's guide under `docs/install/<software>.md`.
   - Runs either the native CLI plugin command (if available) or installs `skills/autoresearch/` into your software's skill directory.
   - Asks for confirmation before running shell commands or modifying global config directories (such as `~/.claude/` or `~/.qoder/`).
   - Verifies Python 3.10+ is available and checks that `autoresearch` appears in the loaded skill list.
4. **Verify and run your first research prompt:**
   - Start a new turn (or reload skills if your software caches skills at startup) and send:

```text
Help me conduct research in the LLM inference systems direction of computer systems targeting OSDI.
```

> **Tip for offline or restricted-network machines:** If your agent cannot fetch GitHub directly, clone `https://github.com/Ferry1231/EasyARIS.git` locally first and ask your agent: `"Read ./EasyARIS/docs/install/<your-software>.md and install the autoresearch skill from this local folder."`

---

<a id="custom-marketplace"></a>
## 2. Custom GitHub Marketplace CLI (No Official Store Review)

EasyARIS bundles **7 self-hosted marketplace manifests** directly in the repository (`.claude-plugin/`, `.agents/plugins/`, `.cursor-plugin/`, `.github/plugin/`, `.grok-plugin/`, `.codebuddy-plugin/`, `.qoder-plugin/`). Every marketplace uses the same catalog name: `easyaris-marketplace`, and plugin name: `autoresearch`.

### Step-by-Step Example A — Claude Code (`claude`)

```bash
# 1. Check that Python 3.10+ and claude CLI are available
python3 --version
claude --version

# 2. Register EasyARIS as a custom GitHub marketplace
claude plugin marketplace add Ferry1231/EasyARIS

# 3. Install the autoresearch plugin (user-wide by default; add --scope project for one repo)
claude plugin install autoresearch@easyaris-marketplace

# 4. Verify the plugin and bundled subagents are loaded
claude plugin list
```

What you should see:
- `autoresearch@easyaris-marketplace` listed as enabled in `claude plugin list`.
- Inside an interactive `claude` session, running `/skills` shows `autoresearch`, and `/agents` shows the bundled `critical-reviewer` and `independent-verifier` subagents.

### Step-by-Step Example B — Grok Build CLI (`grok`, requires `--trust`)

```bash
# 1. Register EasyARIS as a custom marketplace
grok plugin marketplace add Ferry1231/EasyARIS

# 2. Install WITH --trust (required so skills/workflows are activated, not metadata-only)
grok plugin install autoresearch@easyaris-marketplace --trust

# 3. Verify skills are actually active
grok plugin list
grok inspect
```

### Step-by-Step Example C — Qoder (`qoder`) & Qoder CN (`qodercn`)

```bash
# Qoder (International, qoder.com)
qoder plugins marketplace add https://github.com/Ferry1231/EasyARIS.git
qoder plugins install autoresearch@easyaris-marketplace
qoder plugins list

# Qoder CN (China Edition, qoder.cn)
qodercn plugins marketplace add https://github.com/Ferry1231/EasyARIS.git
qodercn plugins install autoresearch@easyaris-marketplace
qodercn plugins list
```

### Step-by-Step Example D — ZCode (`zcode`) & MiniMax Code (`mcode`)

```bash
# ZCode CLI (reads .claude-plugin/marketplace.json + .zcode-plugin/plugin.json)
zcode plugins marketplace add Ferry1231/EasyARIS
zcode plugins install autoresearch@easyaris-marketplace --scope user
zcode plugins enable autoresearch@easyaris-marketplace
zcode plugins list --json

# MiniMax Code CLI (stages clean MiniMax V1 plugin under ~/.minimax/plugins/autoresearch)
git clone https://github.com/Ferry1231/EasyARIS.git && cd EasyARIS
./install.sh --software minimax-code --scope global --install-plugin
mcode plugin list --available --marketplace local
mcode plugin enable autoresearch@local
```

In **ZCode Desktop**, open **Plugin Marketplace -> Add -> Add plugin marketplace** and enter `Ferry1231/EasyARIS`. In **MiniMax Code Desktop**, open **Plugins -> Add marketplace** and enter `Ferry1231/EasyARIS` (or use the staged local plugin under `~/.minimax/plugins/autoresearch`).

### Updating or Uninstalling (Custom Marketplace)

```bash
# Update to the latest EasyARIS commit
claude plugin update autoresearch@easyaris-marketplace
# or for ZCode CLI:
zcode plugins marketplace update easyaris-marketplace && zcode plugins update autoresearch@easyaris-marketplace
# or for Grok Build CLI:
grok plugin update autoresearch@easyaris-marketplace
# or for Qoder / Qoder CN:
qoder plugins update autoresearch@easyaris-marketplace

# Uninstall cleanly
claude plugin uninstall autoresearch@easyaris-marketplace
```

---

<a id="direct-cli"></a>
## 3. Direct GitHub Plugin / Extension CLI

Software tools such as **Antigravity (`agy`)**, **Gemini CLI (`gemini`)**, **Qwen Code (`qwen`)**, **Devin CLI (`devin`)**, **Kimi Code (`kimi`)**, **Pi (`pi`)**, and **Hermes Agent (`hermes`)** install directly from the GitHub repository URL without registering a separate marketplace first.

### Step-by-Step Example A — Gemini CLI (`gemini`)

```bash
# 1. Install directly from GitHub (reads root gemini-extension.json + GEMINI.md + skills/)
gemini extensions install https://github.com/Ferry1231/EasyARIS

# If no GitHub Release tag exists yet, pin the main branch explicitly:
gemini extensions install https://github.com/Ferry1231/EasyARIS --ref=main

# 2. Confirm the extension is active
gemini extensions list

# 3. Start Gemini CLI in your research folder and invoke the skill
cd /path/to/my-research-project
gemini
```

### Step-by-Step Example B — Qwen Code (`qwen`)

```bash
# 1. Install directly from GitHub (reads root qwen-extension.json)
qwen extensions install https://github.com/Ferry1231/EasyARIS

# 2. Verify installation
qwen extensions list

# 3. Launch Qwen Code and check `/skills`
qwen
# Inside Qwen Code, run `/skills` -> look for `EasyARIS AutoResearch` (/autoresearch:autoresearch)
```

### Step-by-Step Example C — Local Clone / Live Development Link

If you want to edit guides or pull updates locally with `git pull`:

```bash
git clone https://github.com/Ferry1231/EasyARIS.git

# Gemini CLI live link:
gemini extensions link ./EasyARIS

# Qwen Code live link:
(cd EasyARIS && qwen extensions link .)

# Antigravity direct GitHub install:
agy plugin install https://github.com/Ferry1231/EasyARIS
```

### Step-by-Step Example D — USTC TokenWorks & DeepSeek Harness (`dsh`)

Root `package.json` + `cordis.patch.yml` + `plugins/dsh/index.js` ship a zero-build Cordis skill plugin with zero external dependencies:

```bash
# USTC TokenWorks Desktop (GUI):
# 1. Open Plugins -> Add Plugin in the sidebar
# 2. Paste https://github.com/Ferry1231/EasyARIS into the top package/URL input
#    (keep the registry selector on default npm / China mirror; do NOT paste into Custom registry)
# 3. Click install and restart TokenWorks

# DeepSeek Harness (dsh) CLI:
dsh plugin add github:Ferry1231/EasyARIS

# Or deploy standalone skills into TokenWorks's isolated directory:
./install.sh --software tokenworks --scope global
```

---

<a id="npx-skills"></a>
## 4. Cross-Software CLI: `npx skills add`

`npx skills add` (`vercel-labs/skills`) installs the portable `autoresearch` skill folder into one or more AI coding tools using a single command.

### Prerequisites

```bash
# Check Node.js version (requires Node.js 22.20 or later)
node -v
# Example expected output: v22.20.0 (or higher)

# Check Python version (requires Python 3.10+)
python3 --version
```

### Step-by-Step Example

1. **Project-local install** (recommended when keeping a single research repository self-contained):

```bash
# Navigate to your research project directory first
cd /path/to/my-research-project

# Install EasyARIS autoresearch into the current project
npx skills add Ferry1231/EasyARIS --skill autoresearch
```

2. **Global install targeting a specific software tool** (available across all projects):

```bash
# Example: target Claude Code globally
npx skills add Ferry1231/EasyARIS --skill autoresearch -a claude-code -g

# Example: target Cursor / Gemini CLI / Qwen Code globally
npx skills add Ferry1231/EasyARIS --skill autoresearch -a cursor -g
npx skills add Ferry1231/EasyARIS --skill autoresearch -a gemini-cli -g
npx skills add Ferry1231/EasyARIS --skill autoresearch -a qwen-code -g
```

3. **Verify the installed files:**
   - Confirm `SKILL.md` and `scripts/ar_cli.py` exist in the destination directory printed by `npx skills add` (e.g., `.agents/skills/autoresearch/SKILL.md` or `~/.claude/skills/autoresearch/SKILL.md`).
   - Open your AI coding software in that workspace and ask: `"List my available skills and confirm autoresearch is loaded."`

> **Note:** `npx skills add` installs the portable skill (`SKILL.md`, 20 stdlib scripts, 24 domain guides, 97 venue guides). It does not install software-specific native plugin extras such as Claude Code's bundled subagent definitions — use Method 1 or Method 2 if you want those native extras.

---

<a id="gh-skill"></a>
## 5. GitHub CLI: `gh skill install`

If you already use GitHub CLI (`gh`) daily, you can install the skill directly through GitHub's official skill installer.

### Prerequisites

```bash
# Requires gh v2.90 or later and an authenticated session
gh --version
gh auth status
```

### Step-by-Step Example

```bash
# 1. Install globally for your user account (example: Claude Code)
gh skill install Ferry1231/EasyARIS autoresearch --agent claude-code --scope user

# Or install only into the current git repository (great for shared lab repos)
cd /path/to/my-research-project
gh skill install Ferry1231/EasyARIS autoresearch --scope repo

# Other common --agent targets:
gh skill install Ferry1231/EasyARIS autoresearch --agent cursor --scope user
gh skill install Ferry1231/EasyARIS autoresearch --agent gemini-cli --scope user
gh skill install Ferry1231/EasyARIS autoresearch --agent github-copilot --scope user
```

### Verify After Install

```bash
# Confirm the local verification CLI works inside the installed skill folder
# (replace ~/.claude/skills/autoresearch with the path reported by gh)
python3 ~/.claude/skills/autoresearch/scripts/ar_cli.py --help
```

---

<a id="zip-upload"></a>
## 6. ZIP / Skill Archive GUI Upload & Offline Import

Use this method for desktop apps with a graphical **Upload Skill / Upload Plugin** dialog (such as **WorkBuddy Desktop**, **Qoder / Qoder CN IDE**, or **Codex desktop/web uploaders**), or when transferring EasyARIS onto an air-gapped workstation.

### Step 1 — Export a Clean `.zip` Bundle

The EasyARIS exporter builds a clean archive containing `autoresearch/SKILL.md`, all 20 stdlib Python scripts, all 24 domain guides, and all 97 venue guides while automatically stripping `__pycache__/`, `*.pyc`, and `.DS_Store`:

**macOS / Linux:**

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS
./install.sh --export-zip ./autoresearch-skill.zip

# Optional: inspect the zip contents before uploading
unzip -l ./autoresearch-skill.zip | head -n 20
```

**Windows PowerShell:**

```powershell
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS
.\install.ps1 -ExportZip .\autoresearch-skill.zip
```

Expected archive top-level structure:

```text
autoresearch/
├── SKILL.md
├── registry/
│   ├── domains.json
│   └── venues.json
├── references/
│   ├── domains/ (24 guides)
│   └── venues/  (97 guides)
├── scripts/     (20 Python stdlib modules)
└── assets/      (templates & palettes)
```

### Step 2 — Upload or Import into Your Software

#### Example 6A — WorkBuddy Desktop GUI

1. Open **WorkBuddy Desktop**.
2. Go to **Skills** (or **Settings -> Skills**).
3. Click **Upload Skill** / **Import ZIP**.
4. Select `./autoresearch-skill.zip` and confirm.
5. Toggle **`autoresearch`** to **Enabled**.
6. Open a new chat and send: `"Confirm that the autoresearch skill is active, then infer the research configuration for: Study KV cache eviction in LLM inference targeting OSDI."`

#### Example 6B — Qoder / Qoder CN IDE GUI

1. Open **Qoder** (International) or **Qoder CN** (China Edition).
2. Open the **Extensions** panel -> **Plugins** -> **Add Plugins** -> **Upload Plugin**.
3. If your IDE expects a full Qoder plugin archive (containing `.qoder-plugin/plugin.json` + `skills/`), zip the cloned repository folder (excluding `.git/`) or import via **Settings -> Skills** using `./autoresearch-skill.zip`.
4. Reload the window (or run `/plugins reload` in the integrated terminal).

#### Example 6C — Air-Gapped / Offline Machine

1. Copy `./autoresearch-skill.zip` to the offline machine (USB drive or internal file share).
2. Extract it into your software's global skills folder so `SKILL.md` sits at `<skills-root>/autoresearch/SKILL.md`:

```bash
# Example for Claude Code (~/.claude/skills/)
mkdir -p ~/.claude/skills
unzip -o ./autoresearch-skill.zip -d ~/.claude/skills/

# Example for Qoder CN (~/.qoder-cn/skills/)
mkdir -p ~/.qoder-cn/skills
unzip -o ./autoresearch-skill.zip -d ~/.qoder-cn/skills/

# Example for cross-software project-local (.agents/skills/)
mkdir -p /path/to/research-repo/.agents/skills
unzip -o ./autoresearch-skill.zip -d /path/to/research-repo/.agents/skills/
```

3. Verify the extracted skill runs cleanly offline:

```bash
python3 ~/.claude/skills/autoresearch/scripts/ar_cli.py infer \
  --prompt "Study sparse SOS bounds in optimal transport targeting ICML" --brief
```

### Step 3 — Updating a ZIP-Installed Skill

Pull the latest `EasyARIS` repository, re-run `./install.sh --export-zip ./autoresearch-skill.zip`, and re-upload (or `unzip -o`) over the previous version.

---

<a id="manual-install"></a>
## 7. Manual, Universal Script & Project-Local Install

EasyARIS includes cross-platform, stdlib-only installers ([`install.sh`](../../install.sh), [`install.ps1`](../../install.ps1), and [`installers/install_skill.py`](../../installers/install_skill.py)) supporting all 23 software families, dry-run previews, symlinks, and clean uninstall.

### Example 7A — Interactive Menu (Beginner Friendly)

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# Launch interactive numbered menu (select software, global vs. workspace, copy vs. symlink)
./install.sh
```

Windows PowerShell:

```powershell
.\install.ps1
```

### Example 7B — Preview First (`--dry-run`), Then Install Globally

```bash
# 1. Preview exact destination paths without modifying any files
./install.sh --software claude-code --scope global --dry-run

# 2. Run the actual global install
./install.sh --software claude-code --scope global

# Optional (Claude Code): also install bundled blind-review subagents
./install.sh --software claude-code --scope global --install-plugin

# Install into multiple tools in a single command
./install.sh --software "cursor,gemini-cli,qoder-cn" --scope global
```

### Example 7C — Symlink Mode (Auto-Updates on `git pull`)

Ideal if you want `git pull` inside `./EasyARIS` to update your installed skill immediately without re-copying files:

```bash
./install.sh --software antigravity --scope global --mode symlink

# Later, update with a single command:
cd /path/to/EasyARIS && git pull
```

### Example 7D — Project-Local Install for Shared Research Repositories

Keep EasyARIS bundled inside a lab or paper repository so every collaborator gets identical skill instructions and verification scripts on `git clone`:

```bash
# Install into <your-research-repo>/.agents/skills/autoresearch (portable standard path)
./install.sh --software agents --scope workspace --workspace /path/to/your-research-repo

# Or install into a software-specific workspace path (e.g., .cursor/skills/autoresearch)
./install.sh --software cursor --scope workspace --workspace /path/to/your-research-repo
```

### Example 7E — Clean Uninstall

```bash
# Remove a global install cleanly
./install.sh --software claude-code --scope global --uninstall

# Remove a project-local install cleanly
./install.sh --software cursor --scope workspace --workspace /path/to/your-research-repo --uninstall
```

---

## Post-Install Verification Checklist (Works for Any Method)

After finishing **any** of the 7 methods above, run these two quick checks:

1. **Local CLI sanity check (no LLM needed):**

```bash
# Replace the path with your installed location (or run `./easyaris infer "..." --brief` from the EasyARIS repo)
python3 <installed-skill-path>/scripts/ar_cli.py infer \
  --prompt "Find a feasible topic in optimal transport targeting ICML." --brief
```

You should see JSON output identifying `domain: operations-research`, `venue: icml`, `entry_mode: direction-driven`, and `mode: review-on-demand`.

2. **First one-sentence prompt inside your AI coding software:**

```text
Help me conduct a review-on-demand research study on KV cache scheduling in LLM inference targeting OSDI.
```

For full details on using the local `easyaris` CLI, progress dashboards, and stage reviews after installation, see the [CLI Usage & Progress Review Guide](../cli-guide.md).

# Installing EasyARIS AutoResearch on ZCode (Desktop & CLI)

**English** | [Chinese](../zh/install/zcode.md) | [Back to Installation Hub](README.md) | [Step-by-Step Examples](methods-examples.md)

- **CLI Command / Binary:** `zcode`
- **Repository Manifests Used:** `.zcode-plugin/plugin.json`, `.claude-plugin/marketplace.json`, and `skills/autoresearch/SKILL.md`
- **Global Skill Path:** `~/.zcode/skills/autoresearch` (also reads `~/.agents/skills/autoresearch`)
- **Project-Local Skill Path:** `<repo>/.zcode/skills/autoresearch` (also reads `<repo>/.agents/skills/autoresearch`)
- **Official Marketplace Review Required:** None (installed directly from `Ferry1231/EasyARIS`)
- **Prerequisite:** Python 3.10+ on `PATH` (no third-party Python dependencies required)

---

## Option 1: Send an Installation Prompt to ZCode (Most Recommended)

Paste this single instruction directly into ZCode Desktop or ZCode CLI to let the agent install EasyARIS for you:

```text
Read and follow the installation instructions from https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/install/zcode.md
```

How to use it: [Agent Prompt Walkthrough](methods-examples.md#agent-prompt).

## Option 2: Custom GitHub Marketplace (Desktop UI & `zcode` CLI — No Official Approval Needed)

ZCode natively supports adding a custom GitHub plugin marketplace (reading `.claude-plugin/marketplace.json` first and resolving `.zcode-plugin/plugin.json` in priority order):

### ZCode Desktop GUI

1. Open any project in ZCode Desktop.
2. Click **Plugin Marketplace** in the left sidebar (or go to **Settings -> Plugins -> Browse plugin marketplace**).
3. Click **Add -> Add plugin marketplace** in the top-right corner and enter:
   ```text
   Ferry1231/EasyARIS
   ```
   *(You can also enter `https://github.com/Ferry1231/EasyARIS.git` or a local cloned directory path.)*
4. Confirm the third-party source verification checkbox and click **Add marketplace**.
5. Open the **Personal** segment, find **EasyARIS AutoResearch (`autoresearch`)**, and click **Install** and enable it.

### ZCode CLI (`zcode`)

```bash
# Add EasyARIS as a custom GitHub marketplace, then install and enable globally
zcode plugins marketplace add Ferry1231/EasyARIS
zcode plugins install autoresearch@easyaris-marketplace --scope user
zcode plugins enable autoresearch@easyaris-marketplace

# Or add and validate from a local clone
git clone https://github.com/Ferry1231/EasyARIS.git
zcode plugins validate ./EasyARIS --json
zcode plugins marketplace add "$(pwd)/EasyARIS"
zcode plugins install autoresearch@easyaris-marketplace --scope user
zcode plugins enable autoresearch@easyaris-marketplace
```

How to use it: [Custom GitHub Marketplace CLI Example](methods-examples.md#custom-marketplace).

## Option 3: Install via `npx skills add`

Install using the cross-software Open Agent Skills CLI (requires Node.js 22.20+):

```bash
npx skills add Ferry1231/EasyARIS --skill autoresearch
```

How to use it: [`npx skills add` Step-by-Step Example](methods-examples.md#npx-skills).

## Option 4: Install via `gh skill install`

Install directly with GitHub CLI (`gh` v2.90+):

```bash
gh skill install Ferry1231/EasyARIS autoresearch --scope user
```

How to use it: [`gh skill install` Step-by-Step Example](methods-examples.md#gh-skill).

## Option 5: ZIP Export / Import From Other Agents

Export a clean skill archive `./autoresearch-skill.zip` for offline unpacking into `~/.zcode/skills/`:

```bash
./install.sh --export-zip ./autoresearch-skill.zip
mkdir -p ~/.zcode/skills
unzip -o ./autoresearch-skill.zip -d ~/.zcode/skills/
```

If EasyARIS is already installed in Claude Code, Codex CLI, OpenCode, Qwen Code, Qoder, TRAE, or CodeBuddy on the same machine, you can also open **Settings -> Skills -> `...` -> Import** inside ZCode Desktop to symlink or copy the skill directly.

How to use it: [ZIP Export & GUI / Offline Upload Walkthrough](methods-examples.md#zip-upload).

## Option 6: Manual & Project-Local Installation

Clone the repository and copy the single source of truth (`skills/autoresearch/`) globally or into a specific project:

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# Global install (~/.zcode/skills/autoresearch)
./install.sh --software zcode --scope global

# Project-local install (<repo>/.zcode/skills/autoresearch)
./install.sh --software zcode --scope workspace --workspace /path/to/your-project
```

Windows PowerShell:

```powershell
.\install.ps1 -Software zcode -Scope global
.\install.ps1 -Software zcode -Scope workspace -Workspace C:\path\to\your-project
```

How to use it: [Manual, Script & Project-Local Walkthrough](methods-examples.md#manual-install).

---

## Verification & First Research Run

1. In ZCode Desktop, open **Settings -> Skills** (click **Refresh**) or **Manage plugins** and verify `autoresearch` is listed and enabled. In `zcode` CLI, run:
   ```bash
   zcode plugins list --json
   zcode skills list --json
   ```
2. Trigger manually with `$autoresearch` (or `/` -> **Skills**), or simply send a single sentence in chat:

```text
Help me conduct research in optimal transport targeting ICML using review-on-demand mode.
```

3. Or test automatic custom-domain setup for a field outside the 24 built-in domains:

```text
Help me conduct research in precision agriculture targeting Computers and Electronics in Agriculture.
```

## Updating & Uninstalling

If installed via the custom GitHub marketplace:

```bash
# Update via ZCode CLI
zcode plugins marketplace update easyaris-marketplace
zcode plugins update autoresearch@easyaris-marketplace

# Uninstall via ZCode CLI
zcode plugins uninstall autoresearch@easyaris-marketplace
```

In ZCode Desktop, click **Refresh** in **Plugin Marketplace** and click **Update** on `autoresearch` (send `/reload` in an open task or start a new session to apply updates).

If installed as a standalone skill directory via the universal installer:

```bash
# Update
./install.sh --update --software zcode

# Uninstall
./install.sh --software zcode --scope global --uninstall
```

## Software & CLI Notes

- EasyARIS places ZCode's native plugin manifest at `.zcode-plugin/plugin.json` (with English and Simplified Chinese `displayName_i18n` / `description_i18n` metadata) and pairs it with `.claude-plugin/marketplace.json`, which ZCode's marketplace loader reads natively.
- When working in an SSH or WSL remote workspace in ZCode Desktop, sync user-level skills or plugins via **Settings -> Data sync** (or **Sync plugins** / **Sync skills to this device** in the task title menu).
- The universal installer accepts `--software zcode-cli` and `--software z-code` as aliases for `--software zcode`.

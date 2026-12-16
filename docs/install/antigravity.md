# Installing EasyARIS AutoResearch on Antigravity

**English** | [Chinese](../zh/install/antigravity.md) | [Back to Installation Hub](README.md) | [Step-by-Step Examples](methods-examples.md)

- **CLI Command / Binary:** `agy`
- **Repository Manifests Used:** `.antigravity-plugin/plugin.json`
- **Global Skill Path:** `~/.gemini/config/skills/autoresearch`
- **Project-Local Skill Path:** `<repo>/.agents/skills/autoresearch`
- **Official Marketplace Review Required:** None (installed directly from `Ferry1231/EasyARIS`)
- **Prerequisite:** Python 3.10+ on `PATH` (no third-party Python dependencies required)

---

## Option 1: Send an Installation Prompt to Antigravity (Most Recommended)

Paste this single instruction directly into Antigravity to let the agent install EasyARIS for you:

```text
Read and follow the installation instructions from https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/install/antigravity.md
```

How to use it: [Agent Prompt Walkthrough](methods-examples.md#agent-prompt).

## Option 2: Native CLI Plugin Install Directly from GitHub (`agy` CLI)

```bash
# Install directly from GitHub via Antigravity CLI
agy plugin install https://github.com/Ferry1231/EasyARIS

# Or install from a local clone
git clone https://github.com/Ferry1231/EasyARIS.git
agy plugin install ./EasyARIS
```

Antigravity CLI (`agy`) reads `.antigravity-plugin/plugin.json` at the repository root and registers `skills/autoresearch` directly without official marketplace review. Manage installed plugins from your terminal via `agy plugin list`, `agy plugin enable autoresearch`, `agy plugin disable autoresearch`, or inside the TUI via `/plugin`.

How to use it: [Direct GitHub Plugin / Extension CLI Example](methods-examples.md#direct-cli).

## Option 3: Install via `npx skills add`

Install using the cross-software Open Agent Skills CLI (requires Node.js 22.20+):

```bash
npx skills add Ferry1231/EasyARIS --skill autoresearch -a antigravity
```

How to use it: [`npx skills add` Step-by-Step Example](methods-examples.md#npx-skills).

## Option 4: Install via `gh skill install`

Install directly with GitHub CLI (`gh` v2.90+):

```bash
gh skill install Ferry1231/EasyARIS autoresearch --agent antigravity --scope user
```

Use `--scope repo` instead of `--scope user` to install into the current repository only.

How to use it: [`gh skill install` Step-by-Step Example](methods-examples.md#gh-skill).

## Option 5: ZIP / Skill Archive GUI Import

Export a clean `.zip` archive when transferring the skill bundle into isolated or offline Antigravity workspaces.

```bash
./install.sh --export-zip ./autoresearch-skill.zip
```

How to use it: [ZIP Export & GUI / Offline Upload Walkthrough](methods-examples.md#zip-upload).

## Option 6: Manual & Project-Local Installation

Clone the repository and copy the single source of truth (`skills/autoresearch/`) globally or into a specific project:

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# Global install (~/.gemini/config/skills/autoresearch)
./install.sh --software antigravity --scope global

# Project-local install (<repo>/.agents/skills/autoresearch)
./install.sh --software antigravity --scope workspace --workspace /path/to/your-project
```

Windows PowerShell:

```powershell
.\install.ps1 -Software antigravity -Scope global
.\install.ps1 -Software antigravity -Scope workspace -Workspace C:\path\to\your-project
```

How to use it: [Manual, Script & Project-Local Walkthrough](methods-examples.md#manual-install).

---

## Verification & First Research Run

1. Run `agy plugin list` in your shell (or open Antigravity App/CLI and run `/autoresearch`), and verify the toolkit with `python3 ~/.gemini/config/skills/autoresearch/scripts/ar_cli.py --version`.
2. Start any research workflow with a single sentence:

```text
Help me conduct research in the LLM inference systems direction of computer systems targeting OSDI.
```

3. Or test automatic custom-domain setup for a field outside the 24 built-in domains:

```text
Help me conduct research in precision agriculture targeting Computers and Electronics in Agriculture.
```

## Updating & Uninstalling

```bash
# Uninstall directory copy via universal installer
./install.sh --software antigravity --scope global --uninstall
```

If installed via native CLI GitHub plugin/extension:

```bash
# Update
agy plugin install https://github.com/Ferry1231/EasyARIS
# Uninstall
agy plugin uninstall autoresearch
```

## Software & CLI Notes

- For long-running autonomous explorations, pair `autoresearch` with `/goal` so Antigravity continues through checkpoints inside your `state.json` budget.
- Use `agy plugin validate ./EasyARIS` if you customize the local clone before installing.

# Installing EasyARIS AutoResearch on Cursor / Grok Build Desktop

**English** | [Chinese](../zh/install/cursor.md) | [Back to Installation Hub](README.md) | [Step-by-Step Examples](methods-examples.md)

> **Rename Notice (Nov 30, 2026):** Cursor Desktop was officially renamed to **Grok Build** (Agents Window / Desktop), and Grok Build 2.0 merged `cursor-agent` (`agent`) into the unified `grok` CLI. Per SpaceXSI's official plugin reference, **Grok Build Desktop / Agents Window and Grok Bot still require `.cursor-plugin/plugin.json` and `.cursor-plugin/marketplace.json`**, so EasyARIS maintains both `.cursor-plugin/` (Desktop / Grok Bot / legacy Cursor) and `.grok-plugin/` (CLI). For the unified `grok` terminal CLI, also see [Grok Build CLI Guide](grok-build.md).

- **CLI Command / Binary:** `cursor-agent` (`agent`; unified into `grok` in Grok Build 2.0)
- **Repository Manifests Used:** `.cursor-plugin/marketplace.json`, `.cursor-plugin/plugin.json`, and `skills/autoresearch/SKILL.md`
- **Global Skill Path:** `~/.cursor/skills/autoresearch`
- **Project-Local Skill Path:** `<repo>/.cursor/skills/autoresearch`
- **Official Marketplace Review Required:** None (installed directly from `Ferry1231/EasyARIS`)
- **Prerequisite:** Python 3.10+ on `PATH` (no third-party Python dependencies required)

---

## Option 1: Send an Installation Prompt to Cursor / Grok Build Desktop (Most Recommended)

Paste this single instruction directly into the editor chat to let the agent install EasyARIS for you:

```text
Read and follow the installation instructions from https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/install/cursor.md
```

How to use it: [Agent Prompt Walkthrough](methods-examples.md#agent-prompt).

## Option 2: Custom GitHub Marketplace & CLI Commands (No Official Approval Needed)

Install directly from `Ferry1231/EasyARIS` via Grok Build Desktop / Cursor or CLI:

```bash
# Register this repository in Cursor / Grok Build CLI
cursor-agent plugin marketplace add https://github.com/Ferry1231/EasyARIS
# Or in the unified Grok Build 2.0 terminal CLI:
grok plugin marketplace add Ferry1231/EasyARIS
grok plugin install autoresearch@easyaris-marketplace --trust

# Launch interactively and install from the Marketplace tab
cursor-agent
# Inside session: run /plugin -> Marketplace -> EasyARIS AutoResearch -> autoresearch
```

Grok Build Desktop (formerly Cursor IDE) users can also open **Customize -> From GitHub Repository** (or `/add-plugin https://github.com/Ferry1231/EasyARIS`) backed by root `.cursor-plugin/marketplace.json` and `.cursor-plugin/plugin.json`. For non-interactive `cursor-agent --print` sessions, direct skill installation into `~/.cursor/skills/autoresearch` (Options 3–6 below) guarantees skills load automatically.

How to use it: [Custom GitHub Marketplace CLI Example](methods-examples.md#custom-marketplace).

## Option 3: Install via `npx skills add`

Install using the cross-software Open Agent Skills CLI (requires Node.js 22.20+):

```bash
npx skills add Ferry1231/EasyARIS --skill autoresearch -a cursor
```

How to use it: [`npx skills add` Step-by-Step Example](methods-examples.md#npx-skills).

## Option 4: Install via `gh skill install`

Install directly with GitHub CLI (`gh` v2.90+):

```bash
gh skill install Ferry1231/EasyARIS autoresearch --agent cursor --scope user
```

Use `--scope repo` instead of `--scope user` to install into the current repository only.

How to use it: [`gh skill install` Step-by-Step Example](methods-examples.md#gh-skill).

## Option 5: ZIP / Skill Archive GUI Import

Export `./autoresearch-skill.zip` and extract into `~/.cursor/skills/` or `<repo>/.cursor/skills/` on air-gapped machines.

```bash
./install.sh --export-zip ./autoresearch-skill.zip
```

How to use it: [ZIP Export & GUI / Offline Upload Walkthrough](methods-examples.md#zip-upload).

## Option 6: Manual & Project-Local Installation

Clone the repository and copy the single source of truth (`skills/autoresearch/`) globally or into a specific project:

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# Global install (~/.cursor/skills/autoresearch)
./install.sh --software cursor --scope global

# Project-local install (<repo>/.cursor/skills/autoresearch)
./install.sh --software cursor --scope workspace --workspace /path/to/your-project
```

Windows PowerShell:

```powershell
.\install.ps1 -Software cursor -Scope global
.\install.ps1 -Software cursor -Scope workspace -Workspace C:\path\to\your-project
```

How to use it: [Manual, Script & Project-Local Walkthrough](methods-examples.md#manual-install).

---

## Verification & First Research Run

1. Open Cursor IDE Agent chat or run `cursor-agent` in your terminal, invoke `/autoresearch` (or list available skills), and verify `autoresearch` is active.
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
./install.sh --software cursor --scope global --uninstall
```

If installed via custom GitHub marketplace or CLI plugin manager:

```bash
# Update
cursor-agent plugin marketplace add https://github.com/Ferry1231/EasyARIS
# Uninstall
# Uninstall from `/plugin` inside cursor-agent or remove ~/.cursor/skills/autoresearch
```

## Software & CLI Notes

- Both Cursor IDE and Cursor CLI (`cursor-agent` / `agent`) discover skills from `~/.cursor/skills/`, `<repo>/.cursor/skills/`, and `<repo>/.agents/skills/`.
- The universal installer accepts `--software cursor-agent` as a direct alias for `--software cursor`.

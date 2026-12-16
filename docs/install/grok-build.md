# Installing EasyARIS AutoResearch on Grok Build CLI

**English** | [Chinese](../zh/install/grok-build.md) | [Back to Installation Hub](README.md) | [Step-by-Step Examples](methods-examples.md)

- **CLI Command / Binary:** `grok` (Grok Build 2.0 unified CLI)
- **Repository Manifests Used:** `.grok-plugin/marketplace.json`, `.grok-plugin/plugin.json`, `.grok-plugin/plugin-index.json` (plus `.cursor-plugin/` for Grok Build Desktop / Agents Window & Grok Bot)
- **Global Skill Path:** `~/.grok/skills/autoresearch`
- **Project-Local Skill Path:** `<repo>/.grok/skills/autoresearch`
- **Official Marketplace Review Required:** None (installed directly from `Ferry1231/EasyARIS`)
- **Prerequisite:** Python 3.10+ on `PATH` (no third-party Python dependencies required)

---

## Option 1: Send an Installation Prompt to Grok Build CLI (Most Recommended)

Paste this single instruction directly into Grok Build CLI to let the agent install EasyARIS for you:

```text
Read and follow the installation instructions from https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/install/grok-build.md
```

How to use it: [Agent Prompt Walkthrough](methods-examples.md#agent-prompt).

## Option 2: Custom GitHub Marketplace & CLI Commands (No Official Approval Needed)

Install directly from `Ferry1231/EasyARIS` via the Grok Build CLI (`--trust` is required to activate plugin skills):

```bash
# Option A: Custom GitHub marketplace via Grok Build CLI
grok plugin marketplace add Ferry1231/EasyARIS
grok plugin install autoresearch@easyaris-marketplace --trust

# Option B: Direct GitHub repository install
grok plugin install Ferry1231/EasyARIS --trust
```

> **Note on Grok Build Desktop (formerly Cursor):** On November 30, 2026, Cursor was renamed to **Grok Build** and merged with Grok CLI into Grok Build 2.0. The terminal CLI (`grok`) reads `.grok-plugin/` (and also accepts `.cursor-plugin/`), while Grok Build Desktop / Agents Window and Grok Bot still require `.cursor-plugin/plugin.json`. See also [Cursor / Grok Build Desktop Guide](cursor.md).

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
gh skill install Ferry1231/EasyARIS autoresearch --scope repo
```

Use `--scope repo` instead of `--scope user` to install into the current repository only.

How to use it: [`gh skill install` Step-by-Step Example](methods-examples.md#gh-skill).

## Option 5: ZIP / Skill Archive GUI Import

Export `./autoresearch-skill.zip` to unpack directly into `~/.grok/skills/` in offline environments.

```bash
./install.sh --export-zip ./autoresearch-skill.zip
```

How to use it: [ZIP Export & GUI / Offline Upload Walkthrough](methods-examples.md#zip-upload).

## Option 6: Manual & Project-Local Installation

Clone the repository and copy the single source of truth (`skills/autoresearch/`) globally or into a specific project:

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# Global install (~/.grok/skills/autoresearch)
./install.sh --software grok-build --scope global

# Project-local install (<repo>/.grok/skills/autoresearch)
./install.sh --software grok-build --scope workspace --workspace /path/to/your-project
```

Windows PowerShell:

```powershell
.\install.ps1 -Software grok-build -Scope global
.\install.ps1 -Software grok-build -Scope workspace -Workspace C:\path\to\your-project
```

How to use it: [Manual, Script & Project-Local Walkthrough](methods-examples.md#manual-install).

---

## Verification & First Research Run

1. Run `grok plugin list` and `grok inspect` (or press `/plugins` inside the TUI and enable `autoresearch` if disabled) to confirm `autoresearch` is loaded and trusted.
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
./install.sh --software grok-build --scope global --uninstall
```

If installed via custom GitHub marketplace or CLI plugin manager:

```bash
# Update
grok plugin marketplace update
grok plugin update autoresearch@easyaris-marketplace
# Uninstall
grok plugin uninstall autoresearch@easyaris-marketplace
```

## Software & CLI Notes

- EasyARIS ships `.grok-plugin/marketplace.json`, `.grok-plugin/plugin.json`, and `.grok-plugin/plugin-index.json` (for `/marketplace` TUI component previews) at the repository root alongside `.cursor-plugin/` for full Grok Build CLI + Desktop + Grok Bot coverage.
- Remember to pass `--trust` on `grok plugin install` and enable the plugin (`grok plugin enable autoresearch` or `Space` in `/plugins`) so skills activate cleanly.

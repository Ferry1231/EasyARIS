# Installing EasyARIS AutoResearch on Gemini CLI

**English** | [Chinese](../zh/install/gemini-cli.md) | [Back to Installation Hub](README.md) | [Step-by-Step Examples](methods-examples.md)

- **CLI Command / Binary:** `gemini`
- **Repository Manifests Used:** `gemini-extension.json` and root `GEMINI.md`
- **Global Skill Path:** `~/.gemini/skills/autoresearch`
- **Project-Local Skill Path:** `<repo>/.gemini/skills/autoresearch`
- **Official Marketplace Review Required:** None (installed directly from `Ferry1231/EasyARIS`)
- **Prerequisite:** Python 3.10+ on `PATH` (no third-party Python dependencies required)

---

## Option 1: Send an Installation Prompt to Gemini CLI (Most Recommended)

Paste this single instruction directly into Gemini CLI to let the agent install EasyARIS for you:

```text
Read and follow the installation instructions from https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/install/gemini-cli.md
```

How to use it: [Agent Prompt Walkthrough](methods-examples.md#agent-prompt).

## Option 2: Native CLI Extension Install Directly from GitHub (`gemini` CLI)

```bash
# Install directly from GitHub via Gemini CLI
gemini extensions install https://github.com/Ferry1231/EasyARIS

# If your Gemini CLI version checks for a GitHub Release first, specify --ref=main:
gemini extensions install https://github.com/Ferry1231/EasyARIS --ref=main

# Or install from a local clone
git clone https://github.com/Ferry1231/EasyARIS.git
gemini extensions install ./EasyARIS
```

Gemini CLI requires `gemini-extension.json` directly at the repository root (not inside a subfolder), paired with root `GEMINI.md` (`@./skills/autoresearch/SKILL.md`) and auto-discovered `skills/autoresearch/SKILL.md`.

How to use it: [Direct GitHub Plugin / Extension CLI Example](methods-examples.md#direct-cli).

## Option 3: Install via `npx skills add`

Install using the cross-software Open Agent Skills CLI (requires Node.js 22.20+):

```bash
npx skills add Ferry1231/EasyARIS --skill autoresearch -a gemini-cli
```

How to use it: [`npx skills add` Step-by-Step Example](methods-examples.md#npx-skills).

## Option 4: Install via `gh skill install`

Install directly with GitHub CLI (`gh` v2.90+):

```bash
gh skill install Ferry1231/EasyARIS autoresearch --agent gemini-cli --scope user
```

Use `--scope repo` instead of `--scope user` to install into the current repository only.

How to use it: [`gh skill install` Step-by-Step Example](methods-examples.md#gh-skill).

## Option 5: ZIP / Skill Archive GUI Import

Export `./autoresearch-skill.zip` for offline transfer into `~/.gemini/skills/`.

```bash
./install.sh --export-zip ./autoresearch-skill.zip
```

How to use it: [ZIP Export & GUI / Offline Upload Walkthrough](methods-examples.md#zip-upload).

## Option 6: Manual & Project-Local Installation

Clone the repository and copy the single source of truth (`skills/autoresearch/`) globally or into a specific project:

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# Global install (~/.gemini/skills/autoresearch)
./install.sh --software gemini-cli --scope global

# Project-local install (<repo>/.gemini/skills/autoresearch)
./install.sh --software gemini-cli --scope workspace --workspace /path/to/your-project
```

Windows PowerShell:

```powershell
.\install.ps1 -Software gemini-cli -Scope global
.\install.ps1 -Software gemini-cli -Scope workspace -Workspace C:\path\to\your-project
```

How to use it: [Manual, Script & Project-Local Walkthrough](methods-examples.md#manual-install).

---

## Verification & First Research Run

1. Run `gemini extensions list` (or open Gemini CLI and ask for loaded extensions/skills) to verify `autoresearch` is present.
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
./install.sh --software gemini-cli --scope global --uninstall
```

If installed via native CLI GitHub plugin/extension:

```bash
# Update
gemini extensions update autoresearch
# Uninstall
gemini extensions uninstall autoresearch
```

## Software & CLI Notes

- Ensure Python 3.10+ is available in the same shell where you invoke `gemini` so `ar_cli.py` runs deterministically.

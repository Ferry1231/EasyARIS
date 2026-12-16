# Installing EasyARIS AutoResearch on Pi

**English** | [Chinese](../zh/install/pi.md) | [Back to Installation Hub](README.md) | [Step-by-Step Examples](methods-examples.md)

- **CLI Command / Binary:** `pi`
- **Repository Manifests Used:** `package.json` (`"pi": {"skills": ["./skills"]}`)
- **Global Skill Path:** `~/.pi/agent/skills/autoresearch`
- **Project-Local Skill Path:** `<repo>/.pi/skills/autoresearch`
- **Official Marketplace Review Required:** None (installed directly from `Ferry1231/EasyARIS`)
- **Prerequisite:** Python 3.10+ on `PATH` (no third-party Python dependencies required)

---

## Option 1: Send an Installation Prompt to Pi (Most Recommended)

Paste this single instruction directly into Pi to let the agent install EasyARIS for you:

```text
Read and follow the installation instructions from https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/install/pi.md
```

How to use it: [Agent Prompt Walkthrough](methods-examples.md#agent-prompt).

## Option 2: Native CLI GitHub Package Install (`pi` CLI)

```bash
# Install persistently from GitHub via Pi CLI
pi install git:github.com/Ferry1231/EasyARIS

# Or run a single temporary CLI session from a local clone
pi -e /path/to/EasyARIS
```

Pi CLI reads the `"pi"` block in root `package.json` and exposes `skills/autoresearch/` directly from Git without npm registry publication.

How to use it: [Direct GitHub Plugin / Extension CLI Example](methods-examples.md#direct-cli).

## Option 3: Install via `npx skills add`

Install using the cross-software Open Agent Skills CLI (requires Node.js 22.20+):

```bash
npx skills add Ferry1231/EasyARIS --skill autoresearch -a pi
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

Export `./autoresearch-skill.zip` if you need to deploy into `~/.pi/agent/skills/` offline.

```bash
./install.sh --export-zip ./autoresearch-skill.zip
```

How to use it: [ZIP Export & GUI / Offline Upload Walkthrough](methods-examples.md#zip-upload).

## Option 6: Manual & Project-Local Installation

Clone the repository and copy the single source of truth (`skills/autoresearch/`) globally or into a specific project:

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# Global install (~/.pi/agent/skills/autoresearch)
./install.sh --software pi --scope global

# Project-local install (<repo>/.pi/skills/autoresearch)
./install.sh --software pi --scope workspace --workspace /path/to/your-project
```

Windows PowerShell:

```powershell
.\install.ps1 -Software pi -Scope global
.\install.ps1 -Software pi -Scope workspace -Workspace C:\path\to\your-project
```

How to use it: [Manual, Script & Project-Local Walkthrough](methods-examples.md#manual-install).

---

## Verification & First Research Run

1. Start `pi` in your terminal and check available skills to confirm `autoresearch` is registered.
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
./install.sh --software pi --scope global --uninstall
```

If installed via native CLI GitHub plugin/extension:

```bash
# Update
pi update
# Uninstall
pi remove git:github.com/Ferry1231/EasyARIS
```

## Software & CLI Notes

- Root `package.json` declares `"keywords": ["pi-package", ...]` and `"pi": {"skills": ["./skills"]}` for zero-configuration Pi CLI discovery.

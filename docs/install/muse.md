# Installing EasyARIS AutoResearch on Muse

**English** | [Chinese](../zh/install/muse.md) | [Back to Installation Hub](README.md) | [Step-by-Step Examples](methods-examples.md)

- **CLI Command / Binary:** `muse`
- **Repository Manifests Used:** `.muse-plugin/plugin.json`
- **Global Skill Path:** `~/.muse/skills/autoresearch`
- **Project-Local Skill Path:** `<repo>/.muse/skills/autoresearch`
- **Official Marketplace Review Required:** None (installed directly from `Ferry1231/EasyARIS`)
- **Prerequisite:** Python 3.10+ on `PATH` (no third-party Python dependencies required)

---

## Option 1: Send an Installation Prompt to Muse (Most Recommended)

Paste this single instruction directly into Muse to let the agent install EasyARIS for you:

```text
Read and follow the installation instructions from https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/install/muse.md
```

How to use it: [Agent Prompt Walkthrough](methods-examples.md#agent-prompt).

## Option 2: Native CLI Plugin Install from Local Clone (`muse` CLI)

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
muse plugins install ./EasyARIS
muse plugins approve autoresearch
```

Muse CLI reads `.muse-plugin/plugin.json` (`schemaVersion: 1`, `compat.source: "native"`) and exposes `skills/autoresearch/SKILL.md` immediately after local approval.

How to use it: [Direct GitHub Plugin / Extension CLI Example](methods-examples.md#direct-cli).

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

Export `./autoresearch-skill.zip` if you need to transfer the skill directory offline.

```bash
./install.sh --export-zip ./autoresearch-skill.zip
```

How to use it: [ZIP Export & GUI / Offline Upload Walkthrough](methods-examples.md#zip-upload).

## Option 6: Manual & Project-Local Installation

Clone the repository and copy the single source of truth (`skills/autoresearch/`) globally or into a specific project:

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# Global install (~/.muse/skills/autoresearch)
./install.sh --software muse --scope global

# Project-local install (<repo>/.muse/skills/autoresearch)
./install.sh --software muse --scope workspace --workspace /path/to/your-project
```

Windows PowerShell:

```powershell
.\install.ps1 -Software muse -Scope global
.\install.ps1 -Software muse -Scope workspace -Workspace C:\path\to\your-project
```

How to use it: [Manual, Script & Project-Local Walkthrough](methods-examples.md#manual-install).

---

## Verification & First Research Run

1. Run `muse plugins list` in your terminal to confirm `autoresearch` is installed and approved.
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
./install.sh --software muse --scope global --uninstall
```

If installed via native CLI GitHub plugin/extension:

```bash
# Update
cd EasyARIS && git pull && muse plugins install ./EasyARIS
# Uninstall
muse plugins uninstall autoresearch
```

## Software & CLI Notes

- Because Muse CLI verifies plugin manifests locally via `muse plugins approve`, no third-party store approval is required.

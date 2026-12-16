# Installing EasyARIS AutoResearch on Devin CLI

**English** | [Chinese](../zh/install/devin.md) | [Back to Installation Hub](README.md) | [Step-by-Step Examples](methods-examples.md)

- **CLI Command / Binary:** `devin`
- **Repository Manifests Used:** `.devin-plugin/plugin.json`
- **Global Skill Path:** `~/.config/devin/skills/autoresearch`
- **Project-Local Skill Path:** `<repo>/.agents/skills/autoresearch`
- **Official Marketplace Review Required:** None (installed directly from `Ferry1231/EasyARIS`)
- **Prerequisite:** Python 3.10+ on `PATH` (no third-party Python dependencies required)

---

## Option 1: Send an Installation Prompt to Devin CLI (Most Recommended)

Paste this single instruction directly into Devin CLI to let the agent install EasyARIS for you:

```text
Read and follow the installation instructions from https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/install/devin.md
```

How to use it: [Agent Prompt Walkthrough](methods-examples.md#agent-prompt).

## Option 2: Native CLI Plugin Install Directly from GitHub (`devin` CLI)

```bash
# Personal scope (syncs across Devin CLI and cloud sessions)
devin plugins install Ferry1231/EasyARIS -y

# Or link a local clone live on this machine only
git clone https://github.com/Ferry1231/EasyARIS.git
devin plugins install --local ./EasyARIS
```

Devin CLI reads `.devin-plugin/plugin.json` at the repository root and loads `skills/autoresearch/` directly from GitHub or a local folder with no marketplace review.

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

Export `./autoresearch-skill.zip` when deploying into restricted CI or enterprise sandboxes.

```bash
./install.sh --export-zip ./autoresearch-skill.zip
```

How to use it: [ZIP Export & GUI / Offline Upload Walkthrough](methods-examples.md#zip-upload).

## Option 6: Manual & Project-Local Installation

Clone the repository and copy the single source of truth (`skills/autoresearch/`) globally or into a specific project:

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# Global install (~/.config/devin/skills/autoresearch)
./install.sh --software devin --scope global

# Project-local install (<repo>/.agents/skills/autoresearch)
./install.sh --software devin --scope workspace --workspace /path/to/your-project
```

Windows PowerShell:

```powershell
.\install.ps1 -Software devin -Scope global
.\install.ps1 -Software devin -Scope workspace -Workspace C:\path\to\your-project
```

How to use it: [Manual, Script & Project-Local Walkthrough](methods-examples.md#manual-install).

---

## Verification & First Research Run

1. Run `devin plugins list` or start a Devin CLI session and ask it to list available skills to confirm `autoresearch` is active.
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
./install.sh --software devin --scope global --uninstall
```

If installed via native CLI GitHub plugin/extension:

```bash
# Update
devin plugins update autoresearch
# Uninstall
devin plugins uninstall autoresearch
```

## Software & CLI Notes

- Passing `--local ./EasyARIS` links directly to your local checkout so any custom domains you add take effect on the next session.

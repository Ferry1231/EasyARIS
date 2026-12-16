# Installing EasyARIS AutoResearch on Hermes Agent

**English** | [Chinese](../zh/install/hermes.md) | [Back to Installation Hub](README.md) | [Step-by-Step Examples](methods-examples.md)

- **CLI Command / Binary:** `hermes`
- **Repository Manifests Used:** `.hermes-plugin/plugin.yaml` and `.hermes-plugin/__init__.py`
- **Global Skill Path:** `~/.hermes/skills/autoresearch`
- **Project-Local Skill Path:** `<repo>/.hermes/skills/autoresearch`
- **Official Marketplace Review Required:** None (installed directly from `Ferry1231/EasyARIS`)
- **Prerequisite:** Python 3.10+ on `PATH` (no third-party Python dependencies required)

---

## Option 1: Send an Installation Prompt to Hermes Agent (Most Recommended)

Paste this single instruction directly into Hermes Agent to let the agent install EasyARIS for you:

```text
Read and follow the installation instructions from https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/install/hermes.md
```

How to use it: [Agent Prompt Walkthrough](methods-examples.md#agent-prompt).

## Option 2: Native CLI Plugin Install Directly from GitHub (`hermes` CLI)

```bash
# Install and enable directly from GitHub via Hermes CLI
hermes plugins install Ferry1231/EasyARIS --enable

# Or install from a local clone
hermes plugins install ./EasyARIS --enable
```

Hermes CLI loads `.hermes-plugin/plugin.yaml` and `.hermes-plugin/__init__.py`, registering `skills/autoresearch/SKILL.md` with a real `pathlib.Path` and attaching a top-level `pre_llm_call` hook (skipping subagent children).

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

Export `./autoresearch-skill.zip` for air-gapped Hermes deployments.

```bash
./install.sh --export-zip ./autoresearch-skill.zip
```

How to use it: [ZIP Export & GUI / Offline Upload Walkthrough](methods-examples.md#zip-upload).

## Option 6: Manual & Project-Local Installation

Clone the repository and copy the single source of truth (`skills/autoresearch/`) globally or into a specific project:

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# Global install (~/.hermes/skills/autoresearch)
./install.sh --software hermes --scope global

# Project-local install (<repo>/.hermes/skills/autoresearch)
./install.sh --software hermes --scope workspace --workspace /path/to/your-project
```

Windows PowerShell:

```powershell
.\install.ps1 -Software hermes -Scope global
.\install.ps1 -Software hermes -Scope workspace -Workspace C:\path\to\your-project
```

How to use it: [Manual, Script & Project-Local Walkthrough](methods-examples.md#manual-install).

---

## Verification & First Research Run

1. Run `hermes plugins list` and confirm `autoresearch` is enabled, or invoke `skill_view("autoresearch")` inside a Hermes CLI session.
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
./install.sh --software hermes --scope global --uninstall
```

If installed via native CLI GitHub plugin/extension:

```bash
# Update
hermes plugins update autoresearch
# Uninstall
hermes plugins uninstall autoresearch
```

## Software & CLI Notes

- The Hermes bootstrap explicitly skips child subagent turns (`platform == "subagent"`) so delegated blind-review sessions remain cleanly isolated.

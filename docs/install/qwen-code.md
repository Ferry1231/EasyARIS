# Installing EasyARIS AutoResearch on Qwen Code

**English** | [Chinese](../zh/install/qwen-code.md) | [Back to Installation Hub](README.md) | [Step-by-Step Examples](methods-examples.md)

- **CLI Command / Binary:** `qwen`
- **Repository Manifests Used:** `qwen-extension.json` and `.claude-plugin/plugin.json`
- **Global Skill Path:** `~/.qwen/skills/autoresearch`
- **Project-Local Skill Path:** `<repo>/.qwen/skills/autoresearch`
- **Official Marketplace Review Required:** None (installed directly from `Ferry1231/EasyARIS`)
- **Prerequisite:** Python 3.10+ on `PATH` (no third-party Python dependencies required)

---

## Option 1: Send an Installation Prompt to Qwen Code (Most Recommended)

Paste this single instruction directly into Qwen Code to let the agent install EasyARIS for you:

```text
Read and follow the installation instructions from https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/install/qwen-code.md
```

How to use it: [Agent Prompt Walkthrough](methods-examples.md#agent-prompt).

## Option 2: Native CLI Extension Install Directly from GitHub (`qwen` CLI)

```bash
# Install directly from GitHub via Qwen Code CLI
qwen extensions install https://github.com/Ferry1231/EasyARIS

# Or link a local clone live for CLI development
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS && qwen extensions link .
```

Qwen Code CLI requires `qwen-extension.json` directly at the extension root (not inside a subfolder). It reads `"skills": "skills"` and `"displayName": "EasyARIS AutoResearch"`, automatically registering `skills/autoresearch/SKILL.md` as `/autoresearch:autoresearch` (or `/autoresearch` when installed directly into `~/.qwen/skills/`) with zero official store review.

How to use it: [Direct GitHub Plugin / Extension CLI Example](methods-examples.md#direct-cli).

## Option 3: Install via `npx skills add`

Install using the cross-software Open Agent Skills CLI (requires Node.js 22.20+):

```bash
npx skills add Ferry1231/EasyARIS --skill autoresearch -a qwen-code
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

Export `./autoresearch-skill.zip` to unpack into `~/.qwen/skills/` on offline machines.

```bash
./install.sh --export-zip ./autoresearch-skill.zip
```

How to use it: [ZIP Export & GUI / Offline Upload Walkthrough](methods-examples.md#zip-upload).

## Option 6: Manual & Project-Local Installation

Clone the repository and copy the single source of truth (`skills/autoresearch/`) globally or into a specific project:

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# Global install (~/.qwen/skills/autoresearch)
./install.sh --software qwen-code --scope global

# Project-local install (<repo>/.qwen/skills/autoresearch)
./install.sh --software qwen-code --scope workspace --workspace /path/to/your-project
```

Windows PowerShell:

```powershell
.\install.ps1 -Software qwen-code -Scope global
.\install.ps1 -Software qwen-code -Scope workspace -Workspace C:\path\to\your-project
```

How to use it: [Manual, Script & Project-Local Walkthrough](methods-examples.md#manual-install).

---

## Verification & First Research Run

1. Run `qwen extensions list` in your shell, or launch `qwen` and run `/skills` to confirm `autoresearch` is loaded.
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
./install.sh --software qwen-code --scope global --uninstall
```

If installed via native CLI GitHub plugin/extension:

```bash
# Update
qwen extensions update autoresearch
# Uninstall
qwen extensions uninstall autoresearch
```

## Software & CLI Notes

- Personal and project skill directories (`~/.qwen/skills/autoresearch` and `<repo>/.qwen/skills/autoresearch`) work identically in Qwen Code CLI and IDE Companion.

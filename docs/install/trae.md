# Installing EasyARIS AutoResearch on TRAE / TRAE CLI

**English** | [Chinese](../zh/install/trae.md) | [Back to Installation Hub](README.md) | [Step-by-Step Examples](methods-examples.md)

- **CLI Command / Binary:** `traecli` (`trae-cli`)
- **Repository Manifests Used:** `.agents/plugins/marketplace.json`, `.codex-plugin/plugin.json` (for TRAE CLI 2.0), and `skills/autoresearch/SKILL.md`
- **Global Skill Path:** `~/.trae/skills/autoresearch`
- **Project-Local Skill Path:** `<repo>/.trae/skills/autoresearch`
- **Official Marketplace Review Required:** None (installed directly from `Ferry1231/EasyARIS`)
- **Prerequisite:** Python 3.10+ on `PATH` (no third-party Python dependencies required)

---

## Option 1: Send an Installation Prompt to TRAE / TRAE CLI (Most Recommended)

Paste this single instruction directly into TRAE / TRAE CLI to let the agent install EasyARIS for you:

```text
Read and follow the installation instructions from https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/install/trae.md
```

How to use it: [Agent Prompt Walkthrough](methods-examples.md#agent-prompt).

## Option 2: Custom GitHub Marketplace & CLI Commands (No Official Approval Needed)

Install directly from `Ferry1231/EasyARIS` via the software CLI or interactive plugin panel:

```bash
# TRAE CLI / TraeCode CLI 2.0 custom GitHub marketplace install
traecli plugin marketplace add Ferry1231/EasyARIS
traecli plugin install autoresearch@easyaris-marketplace

# Note: on some TraeCode CLI builds the binary is named `trae-cli`
# trae-cli plugin list
```

TRAE CLI (`traecli` / TraeCode CLI 2.0) reuses the Codex plugin marketplace format (`.agents/plugins/marketplace.json` + `.codex-plugin/plugin.json`), so it works immediately with this repository without official marketplace approval. TRAE IDE / SOLO users can use `npx skills add` or `./install.sh --software trae` below.

How to use it: [Custom GitHub Marketplace CLI Example](methods-examples.md#custom-marketplace).

## Option 3: Install via `npx skills add`

Install using the cross-software Open Agent Skills CLI (requires Node.js 22.20+):

```bash
npx skills add Ferry1231/EasyARIS --skill autoresearch -a trae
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

Export `./autoresearch-skill.zip` and import or extract into `~/.trae/skills/` or `<repo>/.trae/skills/`.

```bash
./install.sh --export-zip ./autoresearch-skill.zip
```

How to use it: [ZIP Export & GUI / Offline Upload Walkthrough](methods-examples.md#zip-upload).

## Option 6: Manual & Project-Local Installation

Clone the repository and copy the single source of truth (`skills/autoresearch/`) globally or into a specific project:

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# Global install (~/.trae/skills/autoresearch)
./install.sh --software trae --scope global

# Project-local install (<repo>/.trae/skills/autoresearch)
./install.sh --software trae --scope workspace --workspace /path/to/your-project
```

Windows PowerShell:

```powershell
.\install.ps1 -Software trae -Scope global
.\install.ps1 -Software trae -Scope workspace -Workspace C:\path\to\your-project
```

How to use it: [Manual, Script & Project-Local Walkthrough](methods-examples.md#manual-install).

---

## Verification & First Research Run

1. For TRAE CLI, run `traecli plugin list` (or `trae-cli plugin list`) and `/plugins` in a session; for TRAE IDE, open the Skills panel and confirm `autoresearch` is discovered.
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
./install.sh --software trae --scope global --uninstall
```

If installed via custom GitHub marketplace or CLI plugin manager:

```bash
# Update
traecli plugin marketplace upgrade easyaris-marketplace
# Uninstall
traecli plugin uninstall autoresearch@easyaris-marketplace
```

## Software & CLI Notes

- Both TRAE IDE and TRAE CLI discover skills under `~/.trae/skills/autoresearch`, `<repo>/.trae/skills/autoresearch`, and `<repo>/.agents/skills/autoresearch`.
- The universal installer accepts `--software trae-cli` and `--software traecli` as aliases for `--software trae`.

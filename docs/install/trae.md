# Installing EasyARIS AutoResearch on TRAE

**English** | [Chinese](../zh/install/trae.md) | [Back to Installation Hub](README.md)

- **Repository Manifests Used:** `skills/autoresearch/SKILL.md` (standard Open Agent Skill layout)
- **Global Skill Path:** `~/.trae/skills/autoresearch`
- **Project-Local Skill Path:** `<repo>/.trae/skills/autoresearch`
- **Official Marketplace Review Required:** None (100% self-hosted from `Ferry1231/EasyARIS`)
- **Prerequisite:** Python 3.10+ on `PATH` (zero third-party Python dependencies required)

---

## Option 1: Send an Installation Prompt to TRAE

Paste this single instruction directly into TRAE to let the agent install EasyARIS for you:

```text
Fetch and follow the installation instructions from https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/install/trae.md
```

## Option 2: Install via `npx skills add`

Install using the cross-host Open Agent Skills CLI (requires Node.js 18+):

```bash
npx skills add Ferry1231/EasyARIS --skill autoresearch -a trae
```

## Option 3: Install via `gh skill install`

Install directly with GitHub CLI (`gh` v2.90+):

```bash
gh skill install Ferry1231/EasyARIS autoresearch --scope repo
```

Use `--scope repo` instead of `--scope user` to install into the current repository only.

## Option 4: ZIP / Skill Archive GUI Import

Export `./autoresearch-skill.zip` and import or extract into `~/.trae/skills/` or `<repo>/.trae/skills/`.

```bash
./install.sh --export-zip ./autoresearch-skill.zip
```

## Option 5: Manual & Project-Local Installation

Clone the repository and copy the single source of truth (`skills/autoresearch/`) globally or into a specific project:

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# Global install (~/.trae/skills/autoresearch)
./install.sh --host trae --scope global

# Project-local install (<repo>/.trae/skills/autoresearch)
./install.sh --host trae --scope workspace --workspace /path/to/your-project
```

Windows PowerShell:

```powershell
.\install.ps1 -HostName trae -Scope global
.\install.ps1 -HostName trae -Scope workspace -Workspace C:\path\to\your-project
```

---

## Verification & First Research Run

1. Open TRAE IDE, inspect Skills in the agent panel (or ask TRAE to list installed skills), and verify `autoresearch` is discovered.
2. Start any research workflow with a single sentence:

```text
Help me conduct research in the LLM inference systems direction of computer systems targeting OSDI.
```

3. Or test automatic custom-domain onboarding for a field outside the 24 built-in domains:

```text
Help me conduct research in precision agriculture targeting Computers and Electronics in Agriculture.
```

## Updating & Uninstalling

```bash
# Uninstall directory copy via universal installer
./install.sh --host trae --scope global --uninstall
```

## Host-Specific Notes

- TRAE discovers skills from both `~/.trae/skills/autoresearch` (global) and `<repo>/.trae/skills/autoresearch` or `<repo>/.agents/skills/autoresearch` (project-local).

# Installing EasyARIS AutoResearch on Devin CLI

**English** | [Chinese](../zh/install/devin.md) | [Back to Installation Hub](README.md)

- **Repository Manifests Used:** `.devin-plugin/plugin.json`
- **Global Skill Path:** `~/.config/devin/skills/autoresearch`
- **Project-Local Skill Path:** `<repo>/.agents/skills/autoresearch`
- **Official Marketplace Review Required:** None (100% self-hosted from `Ferry1231/EasyARIS`)
- **Prerequisite:** Python 3.10+ on `PATH` (zero third-party Python dependencies required)

---

## Option 1: Native Plugin Install Directly from GitHub (Recommended)

```bash
devin plugins install Ferry1231/EasyARIS
```

Devin CLI reads `.devin-plugin/plugin.json` at the repository root and loads `skills/autoresearch/` directly from GitHub with no marketplace review.

## Option 2: Send an Installation Prompt to Devin CLI

Paste this single instruction directly into Devin CLI to let the agent install EasyARIS for you:

```text
Fetch and follow the installation instructions from https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/install/devin.md
```

## Option 3: Install via `npx skills add`

Install using the cross-host Open Agent Skills CLI (requires Node.js 18+):

```bash
npx skills add Ferry1231/EasyARIS --skill autoresearch
```

## Option 4: Install via `gh skill install`

Install directly with GitHub CLI (`gh` v2.90+):

```bash
gh skill install Ferry1231/EasyARIS autoresearch --scope repo
```

Use `--scope repo` instead of `--scope user` to install into the current repository only.

## Option 5: ZIP / Skill Archive GUI Import

Export `./autoresearch-skill.zip` when deploying into restricted CI or enterprise sandboxes.

```bash
./install.sh --export-zip ./autoresearch-skill.zip
```

## Option 6: Manual & Project-Local Installation

Clone the repository and copy the single source of truth (`skills/autoresearch/`) globally or into a specific project:

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# Global install (~/.config/devin/skills/autoresearch)
./install.sh --host devin --scope global

# Project-local install (<repo>/.agents/skills/autoresearch)
./install.sh --host devin --scope workspace --workspace /path/to/your-project
```

Windows PowerShell:

```powershell
.\install.ps1 -HostName devin -Scope global
.\install.ps1 -HostName devin -Scope workspace -Workspace C:\path\to\your-project
```

---

## Verification & First Research Run

1. Run `devin plugins list` or start a Devin CLI session and ask it to list available skills to confirm `autoresearch` is active.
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
./install.sh --host devin --scope global --uninstall
```

If installed via native GitHub plugin/extension:

```bash
# Update
devin plugins update autoresearch
# Uninstall
devin plugins uninstall autoresearch
```

## Host-Specific Notes

- For workspace-scoped sharing across repositories, commit the skill under `<repo>/.agents/skills/autoresearch` via `./install.sh --host devin --scope workspace --workspace <repo>`.

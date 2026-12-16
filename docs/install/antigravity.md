# Installing EasyARIS AutoResearch on Antigravity

**English** | [Chinese](../zh/install/antigravity.md) | [Back to Installation Hub](README.md)

- **Repository Manifests Used:** `.antigravity-plugin/plugin.json`
- **Global Skill Path:** `~/.gemini/config/skills/autoresearch`
- **Project-Local Skill Path:** `<repo>/.agents/skills/autoresearch`
- **Official Marketplace Review Required:** None (100% self-hosted from `Ferry1231/EasyARIS`)
- **Prerequisite:** Python 3.10+ on `PATH` (zero third-party Python dependencies required)

---

## Option 1: Native Plugin Install Directly from GitHub (Recommended)

```bash
agy plugin install https://github.com/Ferry1231/EasyARIS
```

Antigravity reads `.antigravity-plugin/plugin.json` at the repository root and registers `skills/autoresearch` directly from GitHub with no marketplace approval required.

## Option 2: Send an Installation Prompt to Antigravity

Paste this single instruction directly into Antigravity to let the agent install EasyARIS for you:

```text
Fetch and follow the installation instructions from https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/install/antigravity.md
```

## Option 3: Install via `npx skills add`

Install using the cross-host Open Agent Skills CLI (requires Node.js 18+):

```bash
npx skills add Ferry1231/EasyARIS --skill autoresearch -a antigravity
```

## Option 4: Install via `gh skill install`

Install directly with GitHub CLI (`gh` v2.90+):

```bash
gh skill install Ferry1231/EasyARIS autoresearch --agent antigravity --scope user
```

Use `--scope repo` instead of `--scope user` to install into the current repository only.

## Option 5: ZIP / Skill Archive GUI Import

Export a clean `.zip` archive when transferring the skill bundle into isolated or offline Antigravity workspaces.

```bash
./install.sh --export-zip ./autoresearch-skill.zip
```

## Option 6: Manual & Project-Local Installation

Clone the repository and copy the single source of truth (`skills/autoresearch/`) globally or into a specific project:

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# Global install (~/.gemini/config/skills/autoresearch)
./install.sh --host antigravity --scope global

# Project-local install (<repo>/.agents/skills/autoresearch)
./install.sh --host antigravity --scope workspace --workspace /path/to/your-project
```

Windows PowerShell:

```powershell
.\install.ps1 -HostName antigravity -Scope global
.\install.ps1 -HostName antigravity -Scope workspace -Workspace C:\path\to\your-project
```

---

## Verification & First Research Run

1. Open Antigravity and ask it to list active skills or run `python3 ~/.gemini/config/skills/autoresearch/scripts/ar_cli.py --version`.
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
./install.sh --host antigravity --scope global --uninstall
```

If installed via native GitHub plugin/extension:

```bash
# Update
agy plugin update autoresearch
# Uninstall
agy plugin uninstall autoresearch
```

## Host-Specific Notes

- For long-running autonomous explorations, pair `autoresearch` with `/goal` so Antigravity continues through checkpoints inside your `state.json` budget.
- Workspace-local installs live under `<repo>/.agents/skills/autoresearch` so every collaborator gets the same deterministic toolkit automatically.

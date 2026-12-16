# Installing EasyARIS AutoResearch on GitHub Copilot CLI

**English** | [Chinese](../zh/install/github-copilot.md) | [Back to Installation Hub](README.md)

- **CLI Command / Binary:** `copilot`
- **Repository Manifests Used:** `.github/plugin/marketplace.json`, `.github/plugin/plugin.json`, and `.claude-plugin/marketplace.json`
- **Global Skill Path:** `~/.copilot/skills/autoresearch`
- **Project-Local Skill Path:** `<repo>/.github/skills/autoresearch`
- **Official Marketplace Review Required:** None (installed directly from `Ferry1231/EasyARIS`)
- **Prerequisite:** Python 3.10+ on `PATH` (no third-party Python dependencies required)

---

## Option 1: Custom GitHub Marketplace & CLI Commands (Recommended — No Official Approval Needed)

Install directly from `Ferry1231/EasyARIS` via the software CLI or interactive plugin panel:

```bash
# Option A: Custom GitHub marketplace via Copilot CLI (reads .github/plugin/marketplace.json)
copilot plugin marketplace add Ferry1231/EasyARIS
copilot plugin install autoresearch@easyaris-marketplace

# Option B: Direct GitHub repository plugin install (single command)
copilot plugin install Ferry1231/EasyARIS

# Option C: Direct skill install via Copilot CLI native skill command
git clone https://github.com/Ferry1231/EasyARIS.git
copilot skill add ./EasyARIS/skills/autoresearch
```

Use `copilot plugin list` to inspect installed plugins or `copilot skill list` to inspect directly added skills. Inside an interactive session, run `/plugin` or `/skills list`.

## Option 2: Send an Installation Prompt to GitHub Copilot CLI

Paste this single instruction directly into GitHub Copilot CLI to let the agent install EasyARIS for you:

```text
Read and follow the installation instructions from https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/install/github-copilot.md
```

## Option 3: Install via `npx skills add`

Install using the cross-software Open Agent Skills CLI (requires Node.js 18+):

```bash
npx skills add Ferry1231/EasyARIS --skill autoresearch -a github-copilot
```

## Option 4: Install via `gh skill install`

Install directly with GitHub CLI (`gh` v2.90+):

```bash
gh skill install Ferry1231/EasyARIS autoresearch --agent github-copilot --scope user
```

Use `--scope repo` instead of `--scope user` to install into the current repository only.

## Option 5: ZIP / Skill Archive GUI Import

Export `./autoresearch-skill.zip` if you need to vendor the skill into `<repo>/.github/skills/` offline.

```bash
./install.sh --export-zip ./autoresearch-skill.zip
```

## Option 6: Manual & Project-Local Installation

Clone the repository and copy the single source of truth (`skills/autoresearch/`) globally or into a specific project:

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# Global install (~/.copilot/skills/autoresearch)
./install.sh --software github-copilot --scope global

# Project-local install (<repo>/.github/skills/autoresearch)
./install.sh --software github-copilot --scope workspace --workspace /path/to/your-project
```

Windows PowerShell:

```powershell
.\install.ps1 -Software github-copilot -Scope global
.\install.ps1 -Software github-copilot -Scope workspace -Workspace C:\path\to\your-project
```

---

## Verification & First Research Run

1. Run `copilot plugin list` or `copilot skill list` in your shell, or open Copilot CLI and run `/skills list` to confirm `autoresearch` is loaded.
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
./install.sh --software github-copilot --scope global --uninstall
```

If installed via custom GitHub marketplace or CLI plugin manager:

```bash
# Update
copilot plugin update autoresearch
# Uninstall
copilot plugin uninstall autoresearch
```

## Software & CLI Notes

- Repository-scoped skills under `<repo>/.github/skills/autoresearch` (or `<repo>/.agents/skills/autoresearch`) are shared automatically with everyone using GitHub Copilot on that repository.
- EasyARIS provides `.github/plugin/marketplace.json` and `.github/plugin/plugin.json` as primary Copilot CLI manifests alongside `.claude-plugin/`.

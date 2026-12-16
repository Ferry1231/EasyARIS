# Installing EasyARIS AutoResearch on Grok Build CLI

**English** | [Chinese](../zh/install/grok-build.md) | [Back to Installation Hub](README.md)

- **CLI Command / Binary:** `grok`
- **Repository Manifests Used:** `.grok-plugin/marketplace.json` and `.grok-plugin/plugin.json`
- **Global Skill Path:** `~/.grok/skills/autoresearch`
- **Project-Local Skill Path:** `<repo>/.grok/skills/autoresearch`
- **Official Marketplace Review Required:** None (installed directly from `Ferry1231/EasyARIS`)
- **Prerequisite:** Python 3.10+ on `PATH` (no third-party Python dependencies required)

---

## Option 1: Custom GitHub Marketplace & CLI Commands (Recommended — No Official Approval Needed)

Install directly from `Ferry1231/EasyARIS` via the software CLI or interactive plugin panel:

```bash
# Option A: Custom GitHub marketplace via Grok Build CLI
grok plugin marketplace add Ferry1231/EasyARIS
grok plugin install autoresearch@easyaris-marketplace

# Option B: Direct GitHub repository install
grok plugin install Ferry1231/EasyARIS
```

## Option 2: Send an Installation Prompt to Grok Build CLI

Paste this single instruction directly into Grok Build CLI to let the agent install EasyARIS for you:

```text
Read and follow the installation instructions from https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/install/grok-build.md
```

## Option 3: Install via `npx skills add`

Install using the cross-software Open Agent Skills CLI (requires Node.js 18+):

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

Export `./autoresearch-skill.zip` to unpack directly into `~/.grok/skills/` in offline environments.

```bash
./install.sh --export-zip ./autoresearch-skill.zip
```

## Option 6: Manual & Project-Local Installation

Clone the repository and copy the single source of truth (`skills/autoresearch/`) globally or into a specific project:

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# Global install (~/.grok/skills/autoresearch)
./install.sh --software grok-build --scope global

# Project-local install (<repo>/.grok/skills/autoresearch)
./install.sh --software grok-build --scope workspace --workspace /path/to/your-project
```

Windows PowerShell:

```powershell
.\install.ps1 -Software grok-build -Scope global
.\install.ps1 -Software grok-build -Scope workspace -Workspace C:\path\to\your-project
```

---

## Verification & First Research Run

1. Run `grok plugin list` or start a Grok Build session and confirm `autoresearch` appears in your active skills.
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
./install.sh --software grok-build --scope global --uninstall
```

If installed via custom GitHub marketplace or CLI plugin manager:

```bash
# Update
grok plugin update autoresearch@easyaris-marketplace
# Uninstall
grok plugin uninstall autoresearch@easyaris-marketplace
```

## Software & CLI Notes

- EasyARIS ships dedicated `.grok-plugin/marketplace.json` and `.grok-plugin/plugin.json` manifests at the repository root for immediate direct GitHub CLI installation.

# Installing EasyARIS AutoResearch on Factory Droid

**English** | [Chinese](../zh/install/factory-droid.md) | [Back to Installation Hub](README.md) | [Step-by-Step Examples](methods-examples.md)

- **CLI Command / Binary:** `droid`
- **Repository Manifests Used:** `.claude-plugin/marketplace.json` and `.claude-plugin/plugin.json`
- **Global Skill Path:** `~/.factory/skills/autoresearch`
- **Project-Local Skill Path:** `<repo>/.factory/skills/autoresearch`
- **Official Marketplace Review Required:** None (installed directly from `Ferry1231/EasyARIS`)
- **Prerequisite:** Python 3.10+ on `PATH` (no third-party Python dependencies required)

---

## Option 1: Send an Installation Prompt to Factory Droid (Most Recommended)

Paste this single instruction directly into Factory Droid to let the agent install EasyARIS for you:

```text
Read and follow the installation instructions from https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/install/factory-droid.md
```

How to use it: [Agent Prompt Walkthrough](methods-examples.md#agent-prompt).

## Option 2: Custom GitHub Marketplace & CLI Commands (No Official Approval Needed)

Install directly from `Ferry1231/EasyARIS` via the software CLI or interactive plugin panel:

```bash
# Non-interactive Droid CLI commands
droid plugin marketplace add https://github.com/Ferry1231/EasyARIS
droid plugin install autoresearch@easyaris-marketplace --scope user

# Or register from a local clone
droid plugin marketplace add ./EasyARIS
```

You can also manage installed plugins interactively inside a `droid` terminal session using `/plugins`.

How to use it: [Custom GitHub Marketplace CLI Example](methods-examples.md#custom-marketplace).

## Option 3: Install via `npx skills add`

Install using the cross-software Open Agent Skills CLI (requires Node.js 22.20+):

```bash
npx skills add Ferry1231/EasyARIS --skill autoresearch -a droid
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

Export `./autoresearch-skill.zip` if you need an offline archive to unpack into `~/.factory/skills/`.

```bash
./install.sh --export-zip ./autoresearch-skill.zip
```

How to use it: [ZIP Export & GUI / Offline Upload Walkthrough](methods-examples.md#zip-upload).

## Option 6: Manual & Project-Local Installation

Clone the repository and copy the single source of truth (`skills/autoresearch/`) globally or into a specific project:

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# Global install (~/.factory/skills/autoresearch)
./install.sh --software factory-droid --scope global

# Project-local install (<repo>/.factory/skills/autoresearch)
./install.sh --software factory-droid --scope workspace --workspace /path/to/your-project
```

Windows PowerShell:

```powershell
.\install.ps1 -Software factory-droid -Scope global
.\install.ps1 -Software factory-droid -Scope workspace -Workspace C:\path\to\your-project
```

How to use it: [Manual, Script & Project-Local Walkthrough](methods-examples.md#manual-install).

---

## Verification & First Research Run

1. Run `droid` and open `/plugins` (or ask Droid to list loaded skills) to verify `autoresearch` is enabled.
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
./install.sh --software factory-droid --scope global --uninstall
```

If installed via custom GitHub marketplace or CLI plugin manager:

```bash
# Update
droid plugin update autoresearch@easyaris-marketplace
# Uninstall
droid plugin uninstall autoresearch@easyaris-marketplace
```

## Software & CLI Notes

- Factory Droid CLI natively reads `.claude-plugin/marketplace.json` from any GitHub URL or local directory, requiring zero official store approval.

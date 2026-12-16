# Installing EasyARIS AutoResearch on WorkBuddy / CodeBuddy Code CLI

**English** | [Chinese](../zh/install/workbuddy.md) | [Back to Installation Hub](README.md)

- **CLI Command / Binary:** `codebuddy`
- **Repository Manifests Used:** `.codebuddy-plugin/marketplace.json`, `.codebuddy-plugin/plugin.json` (for CodeBuddy Code CLI), and clean `.zip` bundle (for WorkBuddy Desktop)
- **Global Skill Path:** `~/.workbuddy/skills/autoresearch (Desktop) / ~/.codebuddy/skills/autoresearch (CLI)`
- **Project-Local Skill Path:** `<repo>/.workbuddy/skills/autoresearch / <repo>/.codebuddy/skills/autoresearch`
- **Official Marketplace Review Required:** None (100% self-hosted from `Ferry1231/EasyARIS`)
- **Prerequisite:** Python 3.10+ on `PATH` (zero third-party Python dependencies required)

---

## Option 1: Self-Hosted Marketplace & CLI Commands (Recommended — No Official Approval Needed)

Install directly from `Ferry1231/EasyARIS` via the host CLI or interactive plugin panel:

```bash
# WorkBuddy companion CLI: CodeBuddy Code CLI (`codebuddy`)
codebuddy plugin marketplace add Ferry1231/EasyARIS
codebuddy plugin install autoresearch@easyaris-marketplace

# Or inside an interactive CodeBuddy CLI session
/plugin marketplace add Ferry1231/EasyARIS
/plugin install autoresearch@easyaris-marketplace
/reload-plugins

# Or test a local clone directly for one CLI session without installing
codebuddy --plugin-dir ./EasyARIS
```

WorkBuddy's terminal companion is **CodeBuddy Code CLI (`codebuddy`)**, which natively reads `.codebuddy-plugin/marketplace.json` and `.codebuddy-plugin/plugin.json` directly from GitHub with zero official store review. You can also install the standalone skill folder into `~/.codebuddy/skills/autoresearch` via `./install.sh --host codebuddy --scope global`.

## Option 2: ZIP / Skill Archive GUI Import (Recommended for Desktop GUI)

Recommended for WorkBuddy Desktop GUI users: export `./autoresearch-skill.zip`, open WorkBuddy -> Skills -> Upload Skill, and select the generated `.zip` archive.

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS
./install.sh --export-zip ./autoresearch-skill.zip
```

Windows PowerShell:

```powershell
.\install.ps1 -ExportZip .\autoresearch-skill.zip
```

## Option 3: Send an Installation Prompt to WorkBuddy / CodeBuddy Code CLI

Paste this single instruction directly into WorkBuddy / CodeBuddy Code CLI to let the agent install EasyARIS for you:

```text
Fetch and follow the installation instructions from https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/install/workbuddy.md
```

## Option 4: Install via `npx skills add`

Install using the cross-host Open Agent Skills CLI (requires Node.js 18+):

```bash
npx skills add Ferry1231/EasyARIS --skill autoresearch
```

## Option 5: Manual & Project-Local Installation

Clone the repository and copy the single source of truth (`skills/autoresearch/`) globally or into a specific project:

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# Global install (~/.workbuddy/skills/autoresearch (Desktop) / ~/.codebuddy/skills/autoresearch (CLI))
./install.sh --host workbuddy --scope global
./install.sh --host codebuddy --scope global

# Project-local install (<repo>/.workbuddy/skills/autoresearch / <repo>/.codebuddy/skills/autoresearch)
./install.sh --host workbuddy --scope workspace --workspace /path/to/your-project
./install.sh --host codebuddy --scope workspace --workspace /path/to/your-project
```

Windows PowerShell:

```powershell
.\install.ps1 -HostName workbuddy -Scope global
.\install.ps1 -HostName workbuddy -Scope workspace -Workspace C:\path\to\your-project
```

---

## Verification & First Research Run

1. For WorkBuddy Desktop, check Skills to confirm `autoresearch` is enabled; for CodeBuddy Code CLI (`codebuddy`), run `codebuddy plugin validate ./EasyARIS` or `/plugin` inside a session.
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
./install.sh --host workbuddy --scope global --uninstall
```

If installed via self-hosted marketplace / CLI plugin manager:

```bash
# Update
codebuddy plugin update autoresearch@easyaris-marketplace
# Uninstall
codebuddy plugin uninstall autoresearch@easyaris-marketplace
```

## Host & CLI Notes

- The exported `.zip` excludes `__pycache__`, `.pyc`, and `.DS_Store` while bundling `SKILL.md`, all 14 Python stdlib scripts, 24 domain guides, and 97 venue guides.
- Use `--host workbuddy` for `~/.workbuddy/skills/autoresearch` (Desktop) and `--host codebuddy` (alias `--host workbuddy-cli`) for `~/.codebuddy/skills/autoresearch` (CLI).

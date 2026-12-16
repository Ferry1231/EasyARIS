# Installing EasyARIS AutoResearch on WorkBuddy

**English** | [Chinese](../zh/install/workbuddy.md) | [Back to Installation Hub](README.md)

- **Repository Manifests Used:** `skills/autoresearch/SKILL.md` (clean `.zip` bundle via `--export-zip`)
- **Global Skill Path:** `~/.workbuddy/skills/autoresearch`
- **Project-Local Skill Path:** `<repo>/.workbuddy/skills/autoresearch`
- **Official Marketplace Review Required:** None (100% self-hosted from `Ferry1231/EasyARIS`)
- **Prerequisite:** Python 3.10+ on `PATH` (zero third-party Python dependencies required)

---

## Option 1: ZIP / Skill Archive GUI Import (Recommended)

Recommended method for WorkBuddy desktop/GUI users: export `./autoresearch-skill.zip`, open WorkBuddy -> Skills -> Upload Skill, and select the generated `.zip` file.

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS
./install.sh --export-zip ./autoresearch-skill.zip
```

Windows PowerShell:

```powershell
.\install.ps1 -ExportZip .\autoresearch-skill.zip
```

## Option 2: Send an Installation Prompt to WorkBuddy

Paste this single instruction directly into WorkBuddy to let the agent install EasyARIS for you:

```text
Fetch and follow the installation instructions from https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/install/workbuddy.md
```

## Option 3: Install via `npx skills add`

Install using the cross-host Open Agent Skills CLI (requires Node.js 18+):

```bash
npx skills add Ferry1231/EasyARIS --skill autoresearch
```

## Option 4: Manual & Project-Local Installation

Clone the repository and copy the single source of truth (`skills/autoresearch/`) globally or into a specific project:

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# Global install (~/.workbuddy/skills/autoresearch)
./install.sh --host workbuddy --scope global

# Project-local install (<repo>/.workbuddy/skills/autoresearch)
./install.sh --host workbuddy --scope workspace --workspace /path/to/your-project
```

Windows PowerShell:

```powershell
.\install.ps1 -HostName workbuddy -Scope global
.\install.ps1 -HostName workbuddy -Scope workspace -Workspace C:\path\to\your-project
```

---

## Verification & First Research Run

1. Open WorkBuddy -> Skills and confirm `autoresearch` is listed and toggled on, then start a chat with a single research sentence.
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

## Host-Specific Notes

- The exported `.zip` automatically excludes `__pycache__`, `.pyc`, and `.DS_Store` files while preserving `SKILL.md`, all 14 Python stdlib scripts, 24 domain guides, and 97 venue guides.

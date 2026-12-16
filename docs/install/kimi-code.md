# Installing EasyARIS AutoResearch on Kimi Code

**English** | [Chinese](../zh/install/kimi-code.md) | [Back to Installation Hub](README.md) | [Step-by-Step Examples](methods-examples.md)

- **CLI Command / Binary:** `kimi`
- **Repository Manifests Used:** `.kimi-plugin/plugin.json`
- **Global Skill Path:** `~/.kimi/skills/autoresearch`
- **Project-Local Skill Path:** `<repo>/.kimi/skills/autoresearch`
- **Official Marketplace Review Required:** None (installed directly from `Ferry1231/EasyARIS`)
- **Prerequisite:** Python 3.10+ on `PATH` (no third-party Python dependencies required)

---

## Option 1: Send an Installation Prompt to Kimi Code (Most Recommended)

Paste this single instruction directly into Kimi Code to let the agent install EasyARIS for you:

```text
Read and follow the installation instructions from https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/install/kimi-code.md
```

How to use it: [Agent Prompt Walkthrough](methods-examples.md#agent-prompt).

## Option 2: Native CLI & In-Session Plugin Install (`kimi` CLI)

```bash
# Non-interactive Kimi Code CLI (from your terminal shell)
kimi plugin install https://github.com/Ferry1231/EasyARIS

# Or install from a local clone or exported ZIP archive
kimi plugin install ./EasyARIS
kimi plugin install ./autoresearch-skill.zip

# Or inside an interactive Kimi Code session
/plugins install https://github.com/Ferry1231/EasyARIS
```

Kimi Code CLI reads `.kimi-plugin/plugin.json` directly from GitHub, a local folder, or a ZIP archive and installs into `~/.kimi/plugins/` without marketplace review.

How to use it: [Direct GitHub Plugin / Extension CLI Example](methods-examples.md#direct-cli).

## Option 3: Install via `npx skills add`

Install using the cross-software Open Agent Skills CLI (requires Node.js 22.20+):

```bash
npx skills add Ferry1231/EasyARIS --skill autoresearch -a kimi-cli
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

Export `./autoresearch-skill.zip` and install via `kimi plugin install ./autoresearch-skill.zip` or extract into `~/.kimi/skills/`.

```bash
./install.sh --export-zip ./autoresearch-skill.zip
```

How to use it: [ZIP Export & GUI / Offline Upload Walkthrough](methods-examples.md#zip-upload).

## Option 6: Manual & Project-Local Installation

Clone the repository and copy the single source of truth (`skills/autoresearch/`) globally or into a specific project:

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# Global install (~/.kimi/skills/autoresearch)
./install.sh --software kimi-code --scope global

# Project-local install (<repo>/.kimi/skills/autoresearch)
./install.sh --software kimi-code --scope workspace --workspace /path/to/your-project
```

Windows PowerShell:

```powershell
.\install.ps1 -Software kimi-code -Scope global
.\install.ps1 -Software kimi-code -Scope workspace -Workspace C:\path\to\your-project
```

How to use it: [Manual, Script & Project-Local Walkthrough](methods-examples.md#manual-install).

---

## Verification & First Research Run

1. Run `kimi plugin list` in your shell (or `/plugins` inside a Kimi Code session) to confirm `autoresearch` is enabled.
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
./install.sh --software kimi-code --scope global --uninstall
```

If installed via native CLI GitHub plugin/extension:

```bash
# Update
kimi plugin update autoresearch
# Uninstall
kimi plugin uninstall autoresearch
```

## Software & CLI Notes

- `.kimi-plugin/plugin.json` includes Kimi Code tool-mapping guidance so blind review dispatches isolated subagents whenever the Kimi Agent tool is available.

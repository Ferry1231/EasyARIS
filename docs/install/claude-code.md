# Installing EasyARIS AutoResearch on Claude Code

**English** | [Chinese](../zh/install/claude-code.md) | [Back to Installation Hub](README.md) | [Step-by-Step Examples](methods-examples.md)

- **CLI Command / Binary:** `claude`
- **Repository Manifests Used:** `.claude-plugin/marketplace.json` and `.claude-plugin/plugin.json` (includes `critical-reviewer` and `independent-verifier` isolated subagents)
- **Global Skill Path:** `~/.claude/skills/autoresearch`
- **Project-Local Skill Path:** `<repo>/.claude/skills/autoresearch`
- **Official Marketplace Review Required:** None (installed directly from `Ferry1231/EasyARIS`)
- **Prerequisite:** Python 3.10+ on `PATH` (no third-party Python dependencies required)

---

## Option 1: Send an Installation Prompt to Claude Code (Most Recommended)

Paste this single instruction directly into Claude Code to let the agent install EasyARIS for you:

```text
Read and follow the installation instructions from https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/install/claude-code.md
```

How to use it: [Agent Prompt Walkthrough](methods-examples.md#agent-prompt).

## Option 2: Custom GitHub Marketplace & CLI Commands (No Official Approval Needed)

Install directly from `Ferry1231/EasyARIS` via the software CLI or interactive plugin panel:

```bash
# Non-interactive Claude Code CLI (from your terminal shell)
claude plugin marketplace add Ferry1231/EasyARIS
claude plugin install autoresearch@easyaris-marketplace

# Or inside an interactive Claude Code session
/plugin marketplace add Ferry1231/EasyARIS
/plugin install autoresearch@easyaris-marketplace
```

Pass `--scope project` (or `--scope local`) to `claude plugin install` to install per repository instead of user-wide. Use `claude --plugin-dir ./EasyARIS` to load a local clone for a single CLI session without installing.

How to use it: [Custom GitHub Marketplace CLI Example](methods-examples.md#custom-marketplace).

## Option 3: Local Native Plugin Bundle (Skill + Isolated Subagents)

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS
./install.sh --software claude-code --scope global --install-plugin
```

Copies the skill into `~/.claude/skills/autoresearch` and the plugin bundle (`agents/critical-reviewer.md` and `agents/independent-verifier.md`) into `~/.claude/plugins/autoresearch`.

How to use it: [Manual, Script & Project-Local Walkthrough](methods-examples.md#manual-install).

## Option 4: Install via `npx skills add`

Install using the cross-software Open Agent Skills CLI (requires Node.js 22.20+):

```bash
npx skills add Ferry1231/EasyARIS --skill autoresearch -a claude-code
```

How to use it: [`npx skills add` Step-by-Step Example](methods-examples.md#npx-skills).

## Option 5: Install via `gh skill install`

Install directly with GitHub CLI (`gh` v2.90+):

```bash
gh skill install Ferry1231/EasyARIS autoresearch --agent claude-code --scope user
```

Use `--scope repo` instead of `--scope user` to install into the current repository only.

How to use it: [`gh skill install` Step-by-Step Example](methods-examples.md#gh-skill).

## Option 6: ZIP / Skill Archive GUI Import

Export a portable skill archive if you distribute skills across offline or managed Claude teams.

```bash
./install.sh --export-zip ./autoresearch-skill.zip
```

How to use it: [ZIP Export & GUI / Offline Upload Walkthrough](methods-examples.md#zip-upload).

## Option 7: Manual & Project-Local Installation

Clone the repository and copy the single source of truth (`skills/autoresearch/`) globally or into a specific project:

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# Global install (~/.claude/skills/autoresearch)
./install.sh --software claude-code --scope global

# Project-local install (<repo>/.claude/skills/autoresearch)
./install.sh --software claude-code --scope workspace --workspace /path/to/your-project
```

Windows PowerShell:

```powershell
.\install.ps1 -Software claude-code -Scope global
.\install.ps1 -Software claude-code -Scope workspace -Workspace C:\path\to\your-project
```

How to use it: [Manual, Script & Project-Local Walkthrough](methods-examples.md#manual-install).

---

## Verification & First Research Run

1. Run `claude plugin list` in your terminal, or start a Claude Code session and run `/skills` (or `/plugin`) to confirm `autoresearch` is enabled.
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
./install.sh --software claude-code --scope global --uninstall
```

If installed via custom GitHub marketplace or CLI plugin manager:

```bash
# Update
claude plugin update autoresearch@easyaris-marketplace
# Uninstall
claude plugin uninstall autoresearch@easyaris-marketplace
```

## Software & CLI Notes

- Blind-review isolation runs natively via the bundled `critical-reviewer` and `independent-verifier` subagents, or via a fresh non-interactive CLI session (`claude -p "..."`).
- Run `claude plugin validate ./EasyARIS` to validate the repository's `.claude-plugin/` manifests locally at any time.

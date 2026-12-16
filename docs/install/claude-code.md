# Installing EasyARIS AutoResearch on Claude Code

**English** | [Chinese](../zh/install/claude-code.md) | [Back to Installation Hub](README.md)

- **Repository Manifests Used:** `.claude-plugin/marketplace.json` and `.claude-plugin/plugin.json` (includes `critical-reviewer` and `independent-verifier` isolated subagents)
- **Global Skill Path:** `~/.claude/skills/autoresearch`
- **Project-Local Skill Path:** `<repo>/.claude/skills/autoresearch`
- **Official Marketplace Review Required:** None (100% self-hosted from `Ferry1231/EasyARIS`)
- **Prerequisite:** Python 3.10+ on `PATH` (zero third-party Python dependencies required)

---

## Option 1: Self-Hosted Marketplace (Recommended — No Official Approval Needed)

Add `Ferry1231/EasyARIS` directly as a self-hosted GitHub marketplace and install `autoresearch`:

```bash
/plugin marketplace add Ferry1231/EasyARIS
/plugin install autoresearch@easyaris-marketplace
```

## Option 2: Local Native Plugin Bundle (Skill + Isolated Subagents)

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS
./install.sh --host claude-code --scope global --install-plugin
```

Installs the skill into `~/.claude/skills/autoresearch` and the full plugin bundle (including `agents/critical-reviewer.md` and `agents/independent-verifier.md`) into `~/.claude/plugins/autoresearch`.

## Option 3: Send an Installation Prompt to Claude Code

Paste this single instruction directly into Claude Code to let the agent install EasyARIS for you:

```text
Fetch and follow the installation instructions from https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/install/claude-code.md
```

## Option 4: Install via `npx skills add`

Install using the cross-host Open Agent Skills CLI (requires Node.js 18+):

```bash
npx skills add Ferry1231/EasyARIS --skill autoresearch -a claude-code
```

## Option 5: Install via `gh skill install`

Install directly with GitHub CLI (`gh` v2.90+):

```bash
gh skill install Ferry1231/EasyARIS autoresearch --agent claude-code --scope user
```

Use `--scope repo` instead of `--scope user` to install into the current repository only.

## Option 6: ZIP / Skill Archive GUI Import

Export a portable skill archive if you distribute skills across offline or managed Claude teams.

```bash
./install.sh --export-zip ./autoresearch-skill.zip
```

## Option 7: Manual & Project-Local Installation

Clone the repository and copy the single source of truth (`skills/autoresearch/`) globally or into a specific project:

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# Global install (~/.claude/skills/autoresearch)
./install.sh --host claude-code --scope global

# Project-local install (<repo>/.claude/skills/autoresearch)
./install.sh --host claude-code --scope workspace --workspace /path/to/your-project
```

Windows PowerShell:

```powershell
.\install.ps1 -HostName claude-code -Scope global
.\install.ps1 -HostName claude-code -Scope workspace -Workspace C:\path\to\your-project
```

---

## Verification & First Research Run

1. Start a new Claude Code session and run `/skills` (or ask Claude to list available skills) to confirm `autoresearch` is loaded.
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
./install.sh --host claude-code --scope global --uninstall
```

If installed via self-hosted marketplace:

```bash
# Update
/plugin update autoresearch@easyaris-marketplace
# Uninstall
/plugin uninstall autoresearch@easyaris-marketplace
```

## Host-Specific Notes

- Blind-review isolation runs natively via the bundled `critical-reviewer` and `independent-verifier` subagents, or via a fresh headless session (`claude -p "..."`).
- No Anthropic official marketplace review is required because `.claude-plugin/marketplace.json` makes this GitHub repository a self-hosted marketplace.

# Installing EasyARIS AutoResearch on Codex

**English** | [Chinese](../zh/install/codex.md) | [Back to Installation Hub](README.md)

- **CLI Command / Binary:** `codex`
- **Repository Manifests Used:** `.agents/plugins/marketplace.json` and `.codex-plugin/plugin.json`
- **Global Skill Path:** `~/.agents/skills/autoresearch`
- **Project-Local Skill Path:** `<repo>/.agents/skills/autoresearch`
- **Official Marketplace Review Required:** None (installed directly from `Ferry1231/EasyARIS`)
- **Prerequisite:** Python 3.10+ on `PATH` (no third-party Python dependencies required)

---

## Option 1: Custom GitHub Marketplace & CLI Commands (Recommended — No Official Approval Needed)

Install directly from `Ferry1231/EasyARIS` via the software CLI or interactive plugin panel:

```bash
# Register this GitHub repository as a custom GitHub marketplace via Codex CLI
codex plugin marketplace add Ferry1231/EasyARIS

# Or register from a local clone
codex plugin marketplace add ./EasyARIS
```

After adding the marketplace with `codex plugin marketplace add`, open `/plugins` in Codex CLI or Codex App and install `autoresearch` from `EasyARIS AutoResearch` (no official marketplace review needed).

## Option 2: Send an Installation Prompt to Codex

Paste this single instruction directly into Codex to let the agent install EasyARIS for you:

```text
Read and follow the installation instructions from https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/install/codex.md
```

## Option 3: Install via `npx skills add`

Install using the cross-software Open Agent Skills CLI (requires Node.js 18+):

```bash
npx skills add Ferry1231/EasyARIS --skill autoresearch -a codex
```

## Option 4: Install via `gh skill install`

Install directly with GitHub CLI (`gh` v2.90+):

```bash
gh skill install Ferry1231/EasyARIS autoresearch --agent codex --scope user
```

Use `--scope repo` instead of `--scope user` to install into the current repository only.

## Option 5: ZIP / Skill Archive GUI Import

Export `./autoresearch-skill.zip` for Codex/ChatGPT desktop or web skill-upload panels.

```bash
./install.sh --export-zip ./autoresearch-skill.zip
```

## Option 6: Manual & Project-Local Installation

Clone the repository and copy the single source of truth (`skills/autoresearch/`) globally or into a specific project:

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# Global install (~/.agents/skills/autoresearch)
./install.sh --software codex --scope global

# Project-local install (<repo>/.agents/skills/autoresearch)
./install.sh --software codex --scope workspace --workspace /path/to/your-project
```

Windows PowerShell:

```powershell
.\install.ps1 -Software codex -Scope global
.\install.ps1 -Software codex -Scope workspace -Workspace C:\path\to\your-project
```

---

## Verification & First Research Run

1. Restart Codex CLI/App, run `/skills` (or invoke `$autoresearch`), and confirm the skill description appears.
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
./install.sh --software codex --scope global --uninstall
```

If installed via custom GitHub marketplace or CLI plugin manager:

```bash
# Update
codex plugin marketplace add Ferry1231/EasyARIS
# Uninstall
# Remove via `/plugins` in Codex CLI/App or uninstall skill copy below
```

## Software & CLI Notes

- Older Codex CLI builds that still read `~/.codex/skills` are supported via `./install.sh --software codex --scope global --legacy-codex`.
- For blind-review isolation in Codex CLI, run a fresh non-interactive CLI session with `codex exec` pointed solely at the stripped packet in `handoffs/`.

# Installing EasyARIS AutoResearch on OpenCode

**English** | [Chinese](../zh/install/opencode.md) | [Back to Installation Hub](README.md) | [Step-by-Step Examples](methods-examples.md)

- **CLI Command / Binary:** `opencode` (`opencode2`)
- **Repository Manifests Used:** `package.json`, `.opencode/plugins/autoresearch.js`, and `.opencode/INSTALL.md`
- **Global Skill Path:** `~/.config/opencode/skills/autoresearch`
- **Project-Local Skill Path:** `<repo>/.opencode/skills/autoresearch`
- **Official Marketplace Review Required:** None (installed directly from `Ferry1231/EasyARIS`)
- **Prerequisite:** Python 3.10+ on `PATH` (no third-party Python dependencies required)

---

## Option 1: Send an Installation Prompt to OpenCode (Most Recommended)

Paste this single instruction directly into OpenCode to let the agent install EasyARIS for you:

```text
Read and follow the installation instructions from https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/.opencode/INSTALL.md
```

How to use it: [Agent Prompt Walkthrough](methods-examples.md#agent-prompt).

## Option 2: Native GitHub Plugin for OpenCode CLI via `opencode.json` (V1 & V2 2.0.4+)

```bash
# OpenCode V1 CLI (~/.config/opencode/opencode.json):
{"plugin": ["autoresearch@git+https://github.com/Ferry1231/EasyARIS.git"]}

# OpenCode V2 CLI (2.0.4 or later):
{"plugins": ["autoresearch@git+https://github.com/Ferry1231/EasyARIS.git"]}
```

Restart `opencode` (or `opencode2`) after updating `opencode.json`. The zero-dependency ESM plugin `.opencode/plugins/autoresearch.js` registers `skills/autoresearch/SKILL.md` cleanly in both V1 and V2.

How to use it: [Direct GitHub Plugin / Extension CLI Example](methods-examples.md#direct-cli).

## Option 3: Install via `npx skills add`

Install using the cross-software Open Agent Skills CLI (requires Node.js 22.20+):

```bash
npx skills add Ferry1231/EasyARIS --skill autoresearch -a opencode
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

Export `./autoresearch-skill.zip` if you prefer unpacking into `~/.config/opencode/skills/` manually.

```bash
./install.sh --export-zip ./autoresearch-skill.zip
```

How to use it: [ZIP Export & GUI / Offline Upload Walkthrough](methods-examples.md#zip-upload).

## Option 6: Manual & Project-Local Installation

Clone the repository and copy the single source of truth (`skills/autoresearch/`) globally or into a specific project:

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# Global install (~/.config/opencode/skills/autoresearch)
./install.sh --software opencode --scope global

# Project-local install (<repo>/.opencode/skills/autoresearch)
./install.sh --software opencode --scope workspace --workspace /path/to/your-project
```

Windows PowerShell:

```powershell
.\install.ps1 -Software opencode -Scope global
.\install.ps1 -Software opencode -Scope workspace -Workspace C:\path\to\your-project
```

How to use it: [Manual, Script & Project-Local Walkthrough](methods-examples.md#manual-install).

---

## Verification & First Research Run

1. Launch `opencode` in your terminal and run `/skills` (or ask OpenCode to list registered skills) to confirm `autoresearch` is available.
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
./install.sh --software opencode --scope global --uninstall
```

## Software & CLI Notes

- Notice the key name difference between OpenCode V1 (`"plugin"`) and OpenCode V2 2.0.4+ (`"plugins"`).
- For local V2 plugin development, point `opencode.json` at the cloned repository directory rather than directly at a `.js` file path.

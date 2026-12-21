# Installing EasyARIS AutoResearch on DeepSeek Harness (dsh)

**English** | [Chinese](../zh/install/dsh.md) | [Back to Installation Hub](README.md) | [Step-by-Step Examples](methods-examples.md)

- **CLI Command / Binary:** `dsh` *(for USTC TokenWorks Desktop, see [USTC TokenWorks Installation Guide](tokenworks.md))*
- **Repository Manifests Used:** `package.json` (`dsh.bundle`), `cordis.patch.yml`, `plugins/dsh/index.js`, `skills/autoresearch/SKILL.md`, plus optional Cordis tool bridge `plugins/dsh/src/index.ts`
- **Global Skill Paths:** `~/.dsh/skills/autoresearch` and `~/.agents/skills/autoresearch`
- **Project-Local Skill Paths:** `<repo>/.dsh/skills/autoresearch` and `<repo>/.agents/skills/autoresearch`
- **Official Marketplace Review Required:** None (installed directly from `Ferry1231/EasyARIS`)
- **Prerequisite:** Python 3.10+ on `PATH` (no third-party Python dependencies required)

---

## Option 1: Send an Installation Prompt to DeepSeek Harness (dsh) (Most Recommended)

Paste this single instruction directly into DeepSeek Harness (dsh) to let the agent install EasyARIS for you:

```text
Read and follow the installation instructions from https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/install/dsh.md
```

How to use it: [Agent Prompt Walkthrough](methods-examples.md#agent-prompt).

## Option 2: Native Zero-Build Cordis Bundle Plugin + Optional CLI Tool Bridge

EasyARIS exposes a zero-dependency Cordis bundle plugin directly at the repository root (`package.json` + `cordis.patch.yml` + `plugins/dsh/index.js`) with no build script required:

```bash
# Native DSH profile plugin install directly from GitHub
dsh plugin add github:Ferry1231/EasyARIS

# Or deploy standalone skill files into ~/.dsh/skills/autoresearch
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS
./install.sh --software dsh --target-dir ~/.dsh/skills

# Optional: build the typed Cordis defineTool bridge for dsh CLI
cd plugins/dsh && npm install && npm run build
```

Registers `skills/autoresearch/SKILL.md` on `ctx.skills` at bundled rank (`600`) with zero duplicated workflow logic, and optionally compiles `plugins/dsh/` to expose `skills/autoresearch/scripts/ar_cli.py` as a typed `autoresearch_cli` Cordis tool.

How to use it: [Direct GitHub Plugin / Extension CLI Example](methods-examples.md#direct-cli).

## Option 3: Install via `npx skills add`

Install using the cross-software Open Agent Skills CLI (requires Node.js 22.20+):

```bash
npx skills add Ferry1231/EasyARIS --skill autoresearch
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

Export `./autoresearch-skill.zip` and unpack into your configured `dsh` skills path.

```bash
./install.sh --export-zip ./autoresearch-skill.zip
```

How to use it: [ZIP Export & GUI / Offline Upload Walkthrough](methods-examples.md#zip-upload).

## Option 6: Manual & Project-Local Installation

Clone the repository and copy the single source of truth (`skills/autoresearch/`) globally or into a specific project:

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# Global install (~/.agents/skills/autoresearch)
./install.sh --software dsh --scope global

# Project-local install (<repo>/.agents/skills/autoresearch)
./install.sh --software dsh --scope workspace --workspace /path/to/your-project
```

Windows PowerShell:

```powershell
.\install.ps1 -Software dsh -Scope global
.\install.ps1 -Software dsh -Scope workspace -Workspace C:\path\to\your-project
```

How to use it: [Manual, Script & Project-Local Walkthrough](methods-examples.md#manual-install).

---

## Verification & First Research Run

1. If `dsh-skill-lint` is available in your `dsh` CLI environment, run `dsh-skill-lint ~/.agents/skills/autoresearch` (or your custom `--target-dir`) to validate the skill bundle.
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
./install.sh --software dsh --scope global --uninstall
```

## Software & CLI Notes

- Pass `--target-dir <path>` to `./install.sh --software dsh` whenever your `dsh` CLI configuration reads skills from a custom directory.

# Installing EasyARIS AutoResearch on Qoder (International)

**English** | [Chinese](../zh/install/qoder.md) | [Back to Installation Hub](README.md) | [Step-by-Step Examples](methods-examples.md)

> **Looking for Qoder CN (China Edition, `qoder.cn`, formerly Lingma)?** Use the dedicated [Qoder CN Installation Guide](qoder-cn.md) (`qodercn` / `~/.qoder-cn/skills/`).

- **CLI Command / Binary:** `qoder` (`qodercli`)
- **Repository Manifests Used:** `.qoder-plugin/marketplace.json`, `.qoder-plugin/plugin.json`, and `skills/autoresearch/SKILL.md`
- **Global Skill Path:** `~/.qoder/skills/autoresearch`
- **Project-Local Skill Path:** `<repo>/.qoder/skills/autoresearch` (also reads `<repo>/.agents/skills/autoresearch`)
- **Official Marketplace Review Required:** None (installed directly from `Ferry1231/EasyARIS`)
- **Prerequisite:** Python 3.10+ on `PATH` (no third-party Python dependencies required)

---

## Option 1: Send an Installation Prompt to Qoder (Most Recommended)

Paste this single instruction directly into Qoder IDE or Qoder CLI to let the agent install EasyARIS for you:

```text
Read and follow the installation instructions from https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/install/qoder.md
```

How to use it: [Agent Prompt Walkthrough](methods-examples.md#agent-prompt).

## Option 2: Custom GitHub Marketplace & Native Qoder CLI Plugin (No Official Approval Needed)

Install directly from `Ferry1231/EasyARIS` using Qoder CLI (`qoder` / `qodercli`):

```bash
# Option A: Custom GitHub marketplace via Qoder CLI
qoder plugins marketplace add https://github.com/Ferry1231/EasyARIS.git
qoder plugins install autoresearch@easyaris-marketplace

# Option B: Install from a local clone or test for one session via --plugin-dir
git clone https://github.com/Ferry1231/EasyARIS.git
qoder plugins install ./EasyARIS
# Or load temporarily without installing:
qoder --plugin-dir ./EasyARIS
```

Inside an interactive Qoder CLI session, run `/plugins reload` (or restart Qoder CLI) to activate the newly installed skill. Qoder Desktop / Qoder IDE shares the same `.qoder-plugin/plugin.json` manifest format and can also import a local clone or plugin archive under **Extensions -> Plugins -> Add Plugins -> Upload Plugin**.

How to use it: [Custom GitHub Marketplace CLI Example](methods-examples.md#custom-marketplace).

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

How to use it: [`gh skill install` Step-by-Step Example](methods-examples.md#gh-skill).

## Option 5: ZIP / Skill Archive GUI Import

Export `./autoresearch-skill.zip` for Qoder IDE upload or offline transfer into `~/.qoder/skills/`:

```bash
./install.sh --export-zip ./autoresearch-skill.zip
```

How to use it: [ZIP Export & GUI / Offline Upload Walkthrough](methods-examples.md#zip-upload).

## Option 6: Manual & Project-Local Installation

Clone the repository and copy the single source of truth (`skills/autoresearch/`) globally or into a specific project:

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# Global install (~/.qoder/skills/autoresearch)
./install.sh --software qoder --scope global

# Project-local install (<repo>/.qoder/skills/autoresearch)
./install.sh --software qoder --scope workspace --workspace /path/to/your-project
```

Windows PowerShell:

```powershell
.\install.ps1 -Software qoder -Scope global
.\install.ps1 -Software qoder -Scope workspace -Workspace C:\path\to\your-project
```

How to use it: [Manual, Script & Project-Local Walkthrough](methods-examples.md#manual-install).

---

## Verification & First Research Run

1. Run `qoder plugins validate ./EasyARIS` or `qoder plugins list` (or run `/plugins` and `/skills` inside Qoder CLI) and verify `autoresearch` is listed and enabled.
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
./install.sh --software qoder --scope global --uninstall
```

If installed via custom GitHub marketplace or Qoder CLI plugin manager:

```bash
# Update
qoder plugins marketplace update easyaris-marketplace
qoder plugins update autoresearch@easyaris-marketplace

# Uninstall
qoder plugins uninstall autoresearch@easyaris-marketplace
```

## Software & CLI Notes

- EasyARIS places the manifest strictly at `.qoder-plugin/plugin.json` (never at plugin root), paired with `.qoder-plugin/marketplace.json`, matching Qoder's official plugin reference.
- If `QODER_CONFIG_DIR` or `QODER_CLI_HOME` is customized in your environment, Qoder reads skills under that configured root instead of `~/.qoder`.
- The universal installer accepts `--software qodercli` as an alias for `--software qoder`.

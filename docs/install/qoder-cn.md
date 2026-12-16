# Installing EasyARIS AutoResearch on Qoder CN (China Edition)

**English** | [Chinese](../zh/install/qoder-cn.md) | [Back to Installation Hub](README.md) | [Step-by-Step Examples](methods-examples.md)

> **About Qoder CN:** Qoder CN (`qoder.cn`, formerly Alibaba Cloud Lingma) uses the same `.qoder-plugin/` manifest format as International Qoder, but separates its CLI command (`qodercn`, or `qoderclicn` on earlier releases) and user config root (`~/.qoder-cn/`). For International Qoder (`qoder.com`), see [Qoder Installation Guide](qoder.md).

- **CLI Command / Binary:** `qodercn` (`qoderclicn`)
- **Repository Manifests Used:** `.qoder-plugin/marketplace.json`, `.qoder-plugin/plugin.json`, and `skills/autoresearch/SKILL.md`
- **Global Skill Path:** `~/.qoder-cn/skills/autoresearch`
- **Project-Local Skill Path:** `<repo>/.qoder/skills/autoresearch` (also reads `<repo>/.agents/skills/autoresearch`)
- **Official Marketplace Review Required:** None (installed directly from `Ferry1231/EasyARIS`)
- **Prerequisite:** Python 3.10+ on `PATH` (no third-party Python dependencies required)

---

## Option 1: Send an Installation Prompt to Qoder CN (Most Recommended)

Paste this single instruction directly into Qoder CN IDE or Qoder CN CLI to let the agent install EasyARIS for you:

```text
Read and follow the installation instructions from https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/install/qoder-cn.md
```

How to use it: [Agent Prompt Walkthrough](methods-examples.md#agent-prompt).

## Option 2: Custom GitHub Marketplace & Native Qoder CN CLI Plugin (No Official Approval Needed)

Install directly from `Ferry1231/EasyARIS` using Qoder CN CLI (`qodercn`; substitute `qoderclicn` on earlier releases):

```bash
# Option A: Custom GitHub marketplace via Qoder CN CLI
qodercn plugins marketplace add https://github.com/Ferry1231/EasyARIS.git
qodercn plugins install autoresearch@easyaris-marketplace

# Option B: Install from a local clone or test for one session via --plugin-dir
git clone https://github.com/Ferry1231/EasyARIS.git
qodercn plugins install ./EasyARIS
# Or load temporarily without installing:
qodercn --plugin-dir ./EasyARIS
```

Inside an interactive Qoder CN CLI session, run `/plugins reload` (or exit with `/quit` and restart `qodercn`) to load the skill. Qoder CN IDE / QoderWork CN desktop users can also import a local clone or plugin ZIP under **Extensions -> Plugins -> Add Plugins -> Upload Plugin**.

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

## Option 5: ZIP / Skill Archive GUI Import (Offline & Restricted-Network Friendly)

If GitHub access is slow or restricted on your network, export `./autoresearch-skill.zip` and upload it in Qoder CN IDE / QoderWork CN or unpack into `~/.qoder-cn/skills/`:

```bash
./install.sh --export-zip ./autoresearch-skill.zip
```

How to use it: [ZIP Export & GUI / Offline Upload Walkthrough](methods-examples.md#zip-upload).

## Option 6: Manual & Project-Local Installation

Clone the repository and copy the single source of truth (`skills/autoresearch/`) globally or into a specific project:

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# Global install (~/.qoder-cn/skills/autoresearch)
./install.sh --software qoder-cn --scope global

# Project-local install (<repo>/.qoder/skills/autoresearch)
./install.sh --software qoder-cn --scope workspace --workspace /path/to/your-project
```

Windows PowerShell:

```powershell
.\install.ps1 -Software qoder-cn -Scope global
.\install.ps1 -Software qoder-cn -Scope workspace -Workspace C:\path\to\your-project
```

How to use it: [Manual, Script & Project-Local Walkthrough](methods-examples.md#manual-install).

---

## Verification & First Research Run

1. Run `qodercn plugins validate ./EasyARIS` or `qodercn plugins list` (or run `/plugins` and `/skills` inside Qoder CN CLI) and verify `autoresearch` is enabled.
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
./install.sh --software qoder-cn --scope global --uninstall
```

If installed via custom GitHub marketplace or Qoder CN CLI plugin manager:

```bash
# Update
qodercn plugins marketplace update easyaris-marketplace
qodercn plugins update autoresearch@easyaris-marketplace

# Uninstall
qodercn plugins uninstall autoresearch@easyaris-marketplace
```

## Software & CLI Notes

- Qoder CN shares `.qoder-plugin/plugin.json` and `.qoder-plugin/marketplace.json` with International Qoder while isolating its user directory at `~/.qoder-cn/` (configurable via `QODERCN_CONFIG_DIR` or `QODERCN_CLI_HOME`).
- Project directories still default to `<repo>/.qoder/skills/` (and `<repo>/.agents/skills/` as a compatible fallback), so a repository-level install works across both Qoder and Qoder CN.
- The universal installer accepts `--software qodercn` and `--software qoderclicn` as direct aliases for `--software qoder-cn`.

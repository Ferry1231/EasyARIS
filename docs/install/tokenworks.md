# Installing EasyARIS AutoResearch on USTC TokenWorks

**English** | [Chinese](../zh/install/tokenworks.md) | [Back to Installation Hub](README.md) | [Step-by-Step Examples](methods-examples.md)

- **CLI Command / Binary:** Desktop GUI (`https://tokenworks.ustc.edu.cn/`, v0.2.201+ / v0.3.3 built on the DeepSeek Harness `dsh` desktop runtime; Windows 10/11, macOS 15+ Apple Silicon, Linux x64 AppImage; universal installer target `tokenworks`)
- **Repository Manifests Used:** `package.json` (`dsh.bundle`), `cordis.patch.yml`, `plugins/dsh/index.js`, `locale/en.json`, `locale/zh.json`, and `skills/autoresearch/SKILL.md`
- **Isolated User Skill Path:**
  - Windows: `%APPDATA%\tokenworks-desktop-harness\skills\autoresearch`
  - macOS: `~/Library/Application Support/tokenworks-desktop-harness/skills/autoresearch`
  - Linux: `~/.config/tokenworks-desktop-harness/skills/autoresearch`
- **Shared User Skill Path:** `~/.agents/skills/autoresearch`
- **Project-Local Skill Paths:** `<repo>/.dsh/skills/autoresearch` (highest priority) or `<repo>/.agents/skills/autoresearch`
- **Official Marketplace Review Required:** None (installed directly from `Ferry1231/EasyARIS` via TokenWorks Plugins UI or local folder)
- **Prerequisite:** USTC TokenWorks v0.2.201+ (bundles Python 3.12 and Node.js 24 out of the box; no third-party Python packages or external API keys required)

---

## Option 1: Send an Installation Prompt to USTC TokenWorks (Most Recommended)

Paste this single instruction directly into USTC TokenWorks to let the agent install EasyARIS for you:

```text
Read and follow the installation instructions from https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/install/tokenworks.md
```

How to use it: [Agent Prompt Walkthrough](methods-examples.md#agent-prompt).

## Option 2: Native Zero-Build Plugin Install in USTC TokenWorks GUI

USTC TokenWorks natively installs Cordis bundle plugins directly from GitHub or a local folder with zero build step (powered by root `package.json`, `cordis.patch.yml`, and pure-ESM `plugins/dsh/index.js`):

1. Make sure plugin installation is enabled in **Settings -> General -> Allow installing and creating plugins** (enabled by default on v0.2.201+).
2. Open **Plugins -> Add Plugin** in the left sidebar.
3. Paste the EasyARIS GitHub repository URL into the top **"Package name, GitHub repository URL, or local directory path"** input:

```text
https://github.com/Ferry1231/EasyARIS
```

*(You can also use `github:Ferry1231/EasyARIS`, or clone the repository first and paste the absolute path to your local `EasyARIS` folder.)*

4. Keep the registry selector below on the default npm registry or China mirror — **do not** paste the GitHub URL into the Custom registry field (that box is for npm registries only).
5. Click install and restart USTC TokenWorks when prompted. EasyARIS registers `autoresearch` automatically on `ctx.skills` at bundled rank (`600`), keeping all bundled scripts, domain guides, and templates available immediately.

How to use it: [Direct GitHub Plugin / Extension CLI Example](methods-examples.md#direct-cli).

## Option 3: GUI Skill Folder Import or `npx skills add`

### Import directly via the Skills sidebar

1. Clone or download EasyARIS locally.
2. Open **Skills -> Import Folder** in the USTC TokenWorks sidebar.
3. Select the `skills/autoresearch` directory from the repository.

### Or install into `~/.agents/skills/autoresearch` via `npx skills add`

USTC TokenWorks's DeepSeek Harness runtime also discovers standard Open Agent Skills under `~/.agents/skills/` (requires Node.js 22.20+):

```bash
npx skills add Ferry1231/EasyARIS --skill autoresearch
```

How to use it: [`npx skills add` Step-by-Step Example](methods-examples.md#npx-skills).

## Option 4: Install via `gh skill install`

Install into the active project workspace (`.agents/skills/autoresearch`) with GitHub CLI (`gh` v2.90+):

```bash
gh skill install Ferry1231/EasyARIS autoresearch --scope repo
```

How to use it: [`gh skill install` Step-by-Step Example](methods-examples.md#gh-skill).

## Option 5: ZIP / Skill Archive Export & Offline Import

Export a clean `./autoresearch-skill.zip` archive, unpack its `autoresearch/` folder, and import that folder via **Skills -> Import Folder** in USTC TokenWorks:

```bash
./install.sh --export-zip ./autoresearch-skill.zip
```

How to use it: [ZIP Export & GUI / Offline Upload Walkthrough](methods-examples.md#zip-upload).

## Option 6: Manual & Project-Local Installation (Universal Script)

Clone the repository and deploy `skills/autoresearch/` either into TokenWorks's isolated data directory or into a single research workspace (`<repo>/.dsh/skills/autoresearch`):

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# Global install into TokenWorks isolated harness directory
./install.sh --software tokenworks --scope global

# Project-local install (<repo>/.dsh/skills/autoresearch)
./install.sh --software tokenworks --scope workspace --workspace /path/to/your-project
```

Windows PowerShell:

```powershell
.\install.ps1 -Software tokenworks -Scope global
.\install.ps1 -Software tokenworks -Scope workspace -Workspace C:\path\to\your-project
```

How to use it: [Manual, Script & Project-Local Walkthrough](methods-examples.md#manual-install).

---

## Verification & First Research Run

1. Open **Skills** (or **Plugins**) in the left sidebar and confirm **EasyARIS AutoResearch** (`autoresearch`) appears and is enabled.
2. Open a dedicated project workspace folder, optionally switch the mode selector above the input box to **Research Mode**, and keep workspace write permission active.
3. Confirm the bottom-left network indicator shows campus network connectivity (or connect USTC iWAN when off campus), then type `/autoresearch` or send a single natural sentence:

```text
Help me conduct research in the LLM inference systems direction of computer systems targeting OSDI.
```

4. Or test automatic custom-domain setup for a field outside the 24 built-in domains:

```text
Help me conduct research in precision agriculture targeting Computers and Electronics in Agriculture.
```

## Updating & Uninstalling

- **Native Plugin (Option 2):** Manage updates, disable, or uninstall directly from the **Plugins** page in USTC TokenWorks (or reinstall `https://github.com/Ferry1231/EasyARIS` after new releases).
- **Skill Directory Copy (Options 3–6):**

```bash
# Refresh all installed copies including TokenWorks
easyaris update --all-installed

# Or update from a local EasyARIS clone
./install.sh --update --software tokenworks

# Uninstall directory copy via universal installer
./install.sh --software tokenworks --scope global --uninstall
```

## USTC TokenWorks Notes

- **Isolated Runtime Directory (v0.2.205+):** USTC TokenWorks intentionally ignores `DSH_HOME` and stores its own harness data in `tokenworks-desktop-harness`, so installing EasyARIS here will not conflict with a separate DeepSeek Harness CLI installation. Set `TOKENWORKS_DATA_DIR` or pass `--target-dir <path>` if you maintain a custom location.
- **Zero-Build Native Plugin:** Because root `package.json` uses pure zero-dependency ESM (`plugins/dsh/index.js`) with no `prepare` script, TokenWorks can install the GitHub repository directly without triggering pnpm build-approval blocks or requiring TypeScript compilation.
- **Bundled Toolchain:** TokenWorks ships with built-in Python 3.12 and Node.js 24, so EasyARIS CLI scripts (`ar_cli.py`) run immediately inside your workspace without extra system setup.
- **Safe-Mode Protection (v0.3.2+):** If any third-party plugin encounters an error on startup, TokenWorks automatically skips it or lets you restart in Safe Mode without losing sessions or workspace files.

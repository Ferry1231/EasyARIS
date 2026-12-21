# Installing EasyARIS AutoResearch on MiniMax Code (Desktop & `mcode` CLI)

**English** | [Chinese](../zh/install/minimax-code.md) | [Back to Installation Hub](README.md) | [Step-by-Step Examples](methods-examples.md)

- **CLI Command / Binary:** `mcode`
- **Repository Manifests Used:** `.minimax-plugin/plugin.json` (Plugin V1), `.claude-plugin/marketplace.json`, `assets/readme/logo.png`, and `skills/autoresearch/SKILL.md`
- **Global Skill Path:** `~/.agents/skills/autoresearch` (MiniMax Code also scans `~/.claude/skills/` and `~/.codex/skills/`)
- **Project-Local Skill Path:** `<repo>/.minimax/skills/autoresearch` (also reads `<repo>/.agents/skills/autoresearch` and `<repo>/.claude/skills/autoresearch`)
- **Local Plugin Package Path (`mcode` CLI & Desktop):** `~/.minimax/plugins/autoresearch` (or `$MINIMAX_DATA_DIR/plugins/autoresearch`)
- **Official Marketplace Review Required:** None (installed directly from `Ferry1231/EasyARIS`)
- **Prerequisite:** Python 3.10+ on `PATH` (no third-party Python dependencies required)

---

## Option 1: Send an Installation Prompt to MiniMax Code (Most Recommended)

Paste this single instruction directly into MiniMax Code Desktop or the `mcode` terminal TUI to let the agent install EasyARIS for you:

```text
Read and follow the installation instructions from https://raw.githubusercontent.com/Ferry1231/EasyARIS/refs/heads/main/docs/install/minimax-code.md
```

How to use it: [Agent Prompt Walkthrough](methods-examples.md#agent-prompt).

## Option 2: Native MiniMax Plugin V1 (Desktop Custom Marketplace & `mcode` Local Plugin — No Official Approval Needed)

EasyARIS ships a strict MiniMax Plugin V1 manifest at `.minimax-plugin/plugin.json` (validated against `plugin-v1.schema.json`) alongside `.claude-plugin/marketplace.json`:

### Option A: MiniMax Code Desktop Custom Marketplace

1. Open MiniMax Code Desktop and click **Plugins** in the left navigation bar.
2. Choose **Add marketplace** and enter:
   ```text
   Ferry1231/EasyARIS
   ```
3. Locate **EasyARIS AutoResearch (`autoresearch`)** and click **Install**.

*(MiniMax notes that custom marketplace UI in Desktop is rolling out gradually across builds; if **Add marketplace** is not yet visible in your build, use Option B below.)*

### Option B: Local V1 Plugin Package for `mcode` CLI & Desktop

`mcode plugin` discovers local plugin packages placed directly under the active profile's `plugins/` directory (default `~/.minimax/plugins/`; inspect with `mcode plugin marketplace list`). Stage the clean V1 package automatically with `--install-plugin`:

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# Stages ~/.minimax/plugins/autoresearch (.minimax-plugin/plugin.json + logo + skills/autoresearch)
# and also installs the standalone skill to ~/.agents/skills/autoresearch
./install.sh --software minimax-code --scope global --install-plugin

# Inspect and enable the local plugin in mcode CLI
mcode plugin marketplace list
mcode plugin list --available --marketplace local
mcode plugin enable autoresearch@local
```

Inside an interactive `mcode` TUI session, open `/plugins`, press `Ctrl+R` to refresh local packages, and press `Space` to toggle `autoresearch`.

*(Note: `mcode plugin add` installs from `@official` only and does not accept a GitHub URL directly; discovered packages in `~/.minimax/plugins/` already count as installed local plugins.)*

How to use it: [Custom GitHub Marketplace CLI Example](methods-examples.md#custom-marketplace).

## Option 3: Install via `npx skills add`

Install the standalone skill into `.agents/skills/` or `~/.agents/skills/` (requires Node.js 22.20+):

```bash
# Current project (.agents/skills/autoresearch)
npx skills add Ferry1231/EasyARIS --skill autoresearch

# Global across all projects (~/.agents/skills/autoresearch)
npx skills add Ferry1231/EasyARIS --skill autoresearch -g
```

How to use it: [`npx skills add` Step-by-Step Example](methods-examples.md#npx-skills).

## Option 4: Install via `gh skill install`

Install directly with GitHub CLI (`gh` v2.90+):

```bash
gh skill install Ferry1231/EasyARIS autoresearch --scope user
```

How to use it: [`gh skill install` Step-by-Step Example](methods-examples.md#gh-skill).

## Option 5: ZIP / Skill Archive Offline Import

Export `./autoresearch-skill.zip` and unpack it into `~/.agents/skills/` (global) or `<repo>/.minimax/skills/` (project-local):

```bash
./install.sh --export-zip ./autoresearch-skill.zip
mkdir -p ~/.agents/skills
unzip -o ./autoresearch-skill.zip -d ~/.agents/skills/
```

How to use it: [ZIP Export & GUI / Offline Upload Walkthrough](methods-examples.md#zip-upload).

## Option 6: Manual & Project-Local Installation

Clone the repository and install via the universal cross-platform script:

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS

# Global standalone skill (~/.agents/skills/autoresearch)
./install.sh --software minimax-code --scope global

# Global standalone skill + local MiniMax V1 plugin (~/.minimax/plugins/autoresearch)
./install.sh --software minimax-code --scope global --install-plugin

# Project-local install (<repo>/.minimax/skills/autoresearch)
./install.sh --software minimax-code --scope workspace --workspace /path/to/your-project
```

Windows PowerShell:

```powershell
.\install.ps1 -Software minimax-code -Scope global -InstallPlugin
.\install.ps1 -Software minimax-code -Scope workspace -Workspace C:\path\to\your-project
```

How to use it: [Manual, Script & Project-Local Walkthrough](methods-examples.md#manual-install).

---

## Verification & First Research Run

1. Open a new `mcode` session (or MiniMax Code Desktop task) and run `/skills` (for standalone skills) or `/plugins` (for the local V1 plugin) — press `Ctrl+R` to refresh and verify `autoresearch` is enabled.
2. Invoke directly with `/autoresearch` (or select `@EasyARIS AutoResearch` in the composer when installed as a plugin), or just send one sentence:

```text
Help me conduct research in optimal transport targeting ICML using review-on-demand mode.
```

3. Or test automatic custom-domain setup for a field outside the 24 built-in domains:

```text
Help me conduct research in precision agriculture targeting Computers and Electronics in Agriculture.
```

## Updating & Uninstalling

```bash
# Update standalone skill + local MiniMax V1 plugin copy automatically
./install.sh --update --software minimax-code --install-plugin

# Or via the built-in self-updater (also refreshes ~/.minimax/plugins/autoresearch/skills/autoresearch)
easyaris update --all-installed

# Uninstall both skill copy and local MiniMax V1 plugin
./install.sh --software minimax-code --scope global --install-plugin --uninstall
```

If installed via MiniMax Code Desktop's custom marketplace, refresh and update directly inside the **Plugins** panel.

## Software & CLI Notes

- EasyARIS places MiniMax Code's Plugin V1 manifest strictly at `.minimax-plugin/plugin.json` (`schemaVersion: 1`, portable ASCII paths, `assets/readme/logo.png` 512×512 PNG icon, `skills: ["skills/autoresearch/SKILL.md"]`, and no symlinks).
- MiniMax Code Desktop and `mcode` CLI share the same data directory (`~/.minimax` by default, or `MINIMAX_DATA_DIR` / `--profile <name>`), so staging the local plugin into `~/.minimax/plugins/autoresearch` makes it available to both surfaces.
- Avoid enabling both the local plugin and a duplicate standalone copy if you want only one `/autoresearch` entry in `/skills`; pick whichever surface you prefer.
- The universal installer accepts `--software minimax` and `--software mcode` as aliases for `--software minimax-code`.

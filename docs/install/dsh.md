# Installing & Using `autoresearch-skill` on DeepSeek Harness (`dsh`)

> **Compatibility Status:** `spec-aligned / awaiting local host verification` (see [../compatibility.md](../compatibility.md)).

DeepSeek Harness (`dsh`) supports both standard Agent Skills (`SKILL.md` + `references/` + `scripts/`) and Cordis plugins (`@deepseek-ai/cordis`, `@deepseek-ai/dsh-tools`). We ship a thin TypeScript Cordis bridge in `plugins/dsh/` that invokes `skills/autoresearch/scripts/ar_cli.py` without duplicating any logic.

---

## 1. Installation

### Option A: Install Skill Bundle via Universal Installer
```bash
# Default cross-tool target (~/.agents/skills/autoresearch) + prints dsh registration guidance
./install.sh --host dsh --scope global

# Custom dsh skills directory (e.g., ~/.dsh/skills/autoresearch)
./install.sh --host dsh --target-dir ~/.dsh/skills

# Workspace-only install
./install.sh --host dsh --scope workspace --workspace /path/to/your/project
```

Windows PowerShell:
```powershell
.\install.ps1 -HostName dsh -TargetDir "$HOME\.dsh\skills"
```

### Option B: Validate Skill Format with `dsh-skill-lint`
If your local `dsh` toolchain includes `dsh-skill-lint`, lint the installed skill folder before launching:
```bash
dsh-skill-lint ~/.agents/skills/autoresearch
```

### Option C: Optional Cordis Tool Wrapper (`plugins/dsh/`)
Inside a `dsh` installation where `@deepseek-ai/cordis` and `@deepseek-ai/dsh-tools` are available:
```bash
cd plugins/dsh
npm install
npm run build
```
Register `@autoresearch-skill/dsh-cordis-bridge` in your `dsh` Cordis configuration so agents can call the `autoresearch_cli` tool directly.

---

## 2. Invoking the Skill (`dsh` CLI & UI)

Start a `dsh` session pointing to your workspace and prompt:
```text
Use the autoresearch skill to start a research workspace in ./research_workspace.
Domain: Symbolic one-loop EFT matching and symmetry limit verification
Profile: theo-hep-physics
Mode: review-on-demand
```

---

## 3. Blind-Review Isolation & Resume Tips
- **Clean Worker Review:** Generate `handoffs/r01_critical_reviewer.md` via `ar_cli.py handoff build` (or the `autoresearch_cli` Cordis tool) and run an isolated `dsh` worker turn given ONLY that handoff path.
- **Resuming:** Run `python3 ~/.agents/skills/autoresearch/scripts/ar_cli.py state resume --workspace ./research_workspace` in any new `dsh` session.

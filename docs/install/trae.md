# Installing & Using `autoresearch-skill` on TRAE (IDE & CLI)

> **Compatibility Status:** `spec-aligned / awaiting local host verification` (see [../compatibility.md](../compatibility.md)).

TRAE discovers skills from `.trae/skills/` (primary) and `.agents/skills/` (cross-tool standard).

---

## 1. Installation

### Option A: One-Line Installer (Recommended)
```bash
# macOS / Linux — global install (~/.trae/skills/autoresearch)
./install.sh --host trae --scope global

# Workspace install (<project>/.trae/skills/autoresearch)
./install.sh --host trae --scope workspace --workspace /path/to/your/project

# Optional: also install into <project>/.agents/skills/autoresearch for multi-IDE teams
./install.sh --host agents --scope workspace --workspace /path/to/your/project
```

Windows PowerShell:
```powershell
.\install.ps1 -HostName trae -Scope global
```

### Option B: Manual Copy
```bash
mkdir -p ~/.trae/skills
cp -R skills/autoresearch ~/.trae/skills/autoresearch
```

---

## 2. Invoking the Skill

### TRAE IDE (Builder / Solo / Chat)
1. Open your project folder in TRAE IDE (confirm `.trae/skills/autoresearch/SKILL.md` or `~/.trae/skills/autoresearch/SKILL.md` exists).
2. In the TRAE agent pane, prompt:
   ```text
   Activate the autoresearch skill.
   Domain: <your coarse research domain>
   Profile: cs-ai-systems
   Mode: review-on-demand
   ```

### TRAE CLI
From your repository directory:
```text
Use the autoresearch skill installed in .trae/skills/autoresearch to initialize ./research_workspace and run the 11-state research loop.
```

---

## 3. Blind-Review Isolation & Resume Tips
- **Single-Tab Isolation:** After running `ar_cli.py handoff build --workspace ./research_workspace --role critical_reviewer --round 1`, open a **new clean TRAE chat/agent tab** and pass ONLY `handoffs/r01_critical_reviewer.md` (or follow the 5-probe Counterexample-First Adversarial Reset in `references/handoff-protocol.md`).
- **Session Recovery:** Run `python3 ~/.trae/skills/autoresearch/scripts/ar_cli.py state resume --workspace ./research_workspace` whenever starting a fresh IDE tab.

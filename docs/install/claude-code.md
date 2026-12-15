# Installing & Using `autoresearch-skill` on Anthropic Claude Code (CLI, IDE & Desktop)

> **Compatibility Status:** `spec-aligned / awaiting local host verification` (see [../compatibility.md](../compatibility.md)).

Claude Code supports both direct Agent Skills (`~/.claude/skills/autoresearch`) AND native plugins (`plugins/claude-code/`) bundling isolated `critical-reviewer` and `independent-verifier` subagents for true single-subscription blind review!

---

## 1. Installation

### Option A: One-Line Installer — Skill + Isolated Blind-Review Plugin (Recommended)
```bash
# macOS / Linux — installs ~/.claude/skills/autoresearch AND ~/.claude/plugins/autoresearch
./install.sh --host claude-code --scope global --install-plugin

# Workspace-only install (into <project>/.claude/)
./install.sh --host claude-code --scope workspace --workspace /path/to/your/project --install-plugin
```

Windows PowerShell:
```powershell
.\install.ps1 -HostName claude-code -Scope global -InstallPlugin
```

### Option B: Skill-Only Manual Copy
```bash
mkdir -p ~/.claude/skills
cp -R skills/autoresearch ~/.claude/skills/autoresearch
```

---

## 2. Invoking the Skill

### Claude Code CLI
Launch `claude` inside your working directory and start with:
```text
Use the autoresearch skill.
Domain: Extremal graph density bounds via exact rational flag certificates
Profile: math-combinatorics
Mode: review-on-demand
```

### Claude Code IDE Extension (VS Code / JetBrains) & Desktop App
1. Install globally (`~/.claude/skills/autoresearch` + `--install-plugin`) or inside your repo's `.claude/` directory.
2. Start a new Claude Code session in the IDE panel and reference the `autoresearch` skill with your 3 inputs (domain, optional profile/budget, mode).

---

## 3. Isolated Blind Review & Verification (Two Native Options)

### Option 1: Bundled Subagents (`isolation_mode: "subagent"`)
When installed with `--install-plugin`, Claude Code loads `plugins/claude-code/agents/critical-reviewer.md` and `independent-verifier.md`:
1. Build the stripped handoff packet:
   ```bash
   python3 ~/.claude/skills/autoresearch/scripts/ar_cli.py handoff build \
     --workspace ./research_workspace --role critical_reviewer --round 1
   ```
2. Ask Claude Code to delegate review strictly to the `critical-reviewer` subagent pointing ONLY to `handoffs/r01_critical_reviewer.md`.

### Option 2: Fresh Headless CLI (`isolation_mode: "headless_cli"`)
```bash
claude -p "Act strictly as an adversarial Critical Reviewer. Read ONLY ./research_workspace/handoffs/r01_critical_reviewer.md and artifacts listed inside it. Output ./research_workspace/reviews/REV-001.json with isolation_mode='headless_cli' and simulated_score_disallowed=true."
```

---

## 4. Quirks & Resumption
- **Context Compaction:** Because Claude Code compacts long sessions automatically, always rely on `state.json`, `claims/ledger.jsonl`, and `checkpoints/CP_*.md` on disk rather than chat memory.
- **Resume After Restart:** Run `python3 ~/.claude/skills/autoresearch/scripts/ar_cli.py state resume --workspace ./research_workspace`.
- **Permissions:** For unattended `autonomous` loops, pre-approve Python stdlib script execution within your workspace directory only — never enable unrestricted network or auto-submit permissions.

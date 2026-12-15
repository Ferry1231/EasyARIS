# Installing & Using `autoresearch-skill` on WorkBuddy (Desktop App & Local Workspace)

> **Compatibility Status:** `spec-aligned / awaiting local host verification` (see [../compatibility.md](../compatibility.md)).

WorkBuddy discovers skills in `~/.workbuddy/skills/` and also supports one-click GUI import via **Upload Skill** using a `.zip` package.

---

## 1. Installation

### Option A: One-Line Local Install (Recommended)
```bash
# macOS / Linux -> ~/.workbuddy/skills/autoresearch
./install.sh --host workbuddy --scope global
```

Windows PowerShell:
```powershell
.\install.ps1 -HostName workbuddy -Scope global
```

### Option B: Export Clean `.zip` for WorkBuddy GUI "Upload Skill"
```bash
# macOS / Linux
./install.sh --export-zip ./autoresearch-skill.zip

# Windows PowerShell
.\install.ps1 -ExportZip .\autoresearch-skill.zip
```
Then open **WorkBuddy** -> **Skills** -> **Upload Skill**, choose `autoresearch-skill.zip`, and enable `autoresearch`.

### Option C: Manual Copy
```bash
mkdir -p ~/.workbuddy/skills
cp -R skills/autoresearch ~/.workbuddy/skills/autoresearch
```

---

## 2. Invoking the Skill

Open WorkBuddy in your project workspace and start a task:
```text
Use the autoresearch skill.
Domain: Compute-matched agent routing benchmarks with strict split isolation
Profile: cs-ai-systems
Mode: guided
```

---

## 3. Blind-Review Isolation & Resume Tips
- **GUI Blind Review:** After running `ar_cli.py handoff build --workspace ./research_workspace --role critical_reviewer --round 1`, open a **fresh WorkBuddy conversation** (no prior author thread) and attach ONLY `handoffs/r01_critical_reviewer.md` plus referenced artifacts. If staying inside one thread, enforce the 5-probe Counterexample-First Adversarial Reset in `references/handoff-protocol.md`.
- **Resuming:** Start any new WorkBuddy session with `python3 ~/.workbuddy/skills/autoresearch/scripts/ar_cli.py state resume --workspace ./research_workspace`.

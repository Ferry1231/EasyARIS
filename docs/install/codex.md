# Installing & Using `autoresearch-skill` on OpenAI Codex (App, IDE & CLI)

> **Compatibility Status:** `spec-aligned / awaiting local host verification` (see [../compatibility.md](../compatibility.md)).

OpenAI Codex discovers skills following the Open Agent Skills directory layout (`~/.agents/skills/` globally and `<workspace>/.agents/skills/` per repository). `SKILL.md` keeps its description under 450 characters so it fits comfortably inside Codex's skill discovery budget.

---

## 1. Installation

### Option A: One-Line Installer (Recommended)
```bash
# macOS / Linux — global install (~/.agents/skills/autoresearch)
./install.sh --host codex --scope global

# Include legacy ~/.codex/skills/autoresearch path if your Codex build checks it
./install.sh --host codex --scope global --legacy-codex

# Workspace-only install (checked into or scoped to one project)
./install.sh --host codex --scope workspace --workspace /path/to/your/project
```

Windows PowerShell:
```powershell
.\install.ps1 -HostName codex -Scope global
# Or with legacy path:
.\install.ps1 -HostName codex -Scope global -LegacyCodex
```

### Option B: Manual Copy
```bash
mkdir -p ~/.agents/skills
cp -R skills/autoresearch ~/.agents/skills/autoresearch
```

### Option C: Export `.zip` for ChatGPT / Codex Web Upload
```bash
./install.sh --export-zip ./autoresearch-skill.zip
```

---

## 2. Invoking the Skill

### Codex CLI
1. Verify skill discovery with `/skills`.
2. Start a research workflow explicitly using `$autoresearch`:
   ```text
   $autoresearch
   Domain: Sharp polynomial approximation bounds vs SOS certificates on [-1, 1]
   Profile: ml-theory-ot
   Mode: review-on-demand
   Max rounds: 10
   ```

### Codex Desktop App & IDE Extension
1. Ensure the skill is installed globally (`~/.agents/skills/autoresearch`) or in the open repository's `.agents/skills/autoresearch/`.
2. Open a new Codex task/thread and invoke `$autoresearch` with your coarse domain, optional profile/venue, and oversight mode (`guided`, `review-on-demand`, or `autonomous`).

---

## 3. Host-Specific Tips & Blind-Review Isolation

- **Headless Isolated Blind Review (CLI):**
  First generate a stripped handoff packet:
  ```bash
  python3 ~/.agents/skills/autoresearch/scripts/ar_cli.py handoff build \
    --workspace ./research_workspace --role critical_reviewer --round 1
  ```
  Then invoke a fresh, context-isolated Codex CLI run reading ONLY that packet:
  ```bash
  codex exec "Act strictly as an adversarial Critical Reviewer. Read ONLY ./research_workspace/handoffs/r01_critical_reviewer.md and artifacts listed inside it. Write ./research_workspace/reviews/REV-001.json with simulated_score_disallowed=true and isolation_mode='headless_cli'."
  ```
- **Sandbox Permissions:** If running in Codex's workspace-write sandbox, keep the research workspace inside the active project directory so `ar_cli.py` can seal runs and write `state.json` cleanly.
- **Resuming After Disconnect:** Open a fresh Codex thread and run:
  ```bash
  python3 ~/.agents/skills/autoresearch/scripts/ar_cli.py state resume --workspace ./research_workspace
  ```

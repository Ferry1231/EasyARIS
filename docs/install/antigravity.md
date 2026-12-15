# Installing & Using `autoresearch-skill` on Google Antigravity (App, IDE & `agy` CLI)

> **Compatibility Status:** `spec-aligned / awaiting local agy CLI verification` (discovery paths confirmed against Antigravity's customization hierarchy; see [../compatibility.md](../compatibility.md)).

Antigravity automatically discovers skills from:
- **Workspace (highest priority):** `<workspace>/.agents/skills/autoresearch` (walks up from CWD to repo root)
- **Global (machine-local):** `~/.gemini/config/skills/autoresearch` (overrides `~/.agents/skills/`)

---

## 1. Installation

### Option A: One-Line Installer (Recommended)
```bash
# macOS / Linux — global install (~/.gemini/config/skills/autoresearch)
./install.sh --host antigravity --scope global

# Workspace install (<project>/.agents/skills/autoresearch)
./install.sh --host antigravity --scope workspace --workspace /path/to/your/project
```

Windows PowerShell:
```powershell
.\install.ps1 -HostName antigravity -Scope global
```

### Option B: Manual Copy
```bash
mkdir -p ~/.gemini/config/skills
cp -R skills/autoresearch ~/.gemini/config/skills/autoresearch
```

---

## 2. Invoking the Skill (App, IDE & `agy` CLI)

### Interactive Mode (App / IDE)
Invoke the skill directly with `/autoresearch` (or describe your research goal so progressive disclosure activates `autoresearch`):
```text
/autoresearch
Domain: Minimax lower bounds vs SOS relaxations in bounded optimal transport
Profile: ml-theory-ot
Mode: review-on-demand
```

### Long-Running Overnight Mode (`/goal`)
Combine `autoresearch` with Antigravity's `/goal` slash command for unattended multi-round execution within hard budgets:
```text
/goal Use the autoresearch skill in autonomous mode (max_rounds=12, max_wall_seconds=14400) to investigate <your domain> and produce either a verified draft or an honest negative-result release bundle.
```
Reference templates are also stored in [plugins/antigravity/plugin-manifest.json](../../plugins/antigravity/plugin-manifest.json).

### Headless Blind Review (`agy -p`)
First build a stripped blind-review packet:
```bash
python3 ~/.gemini/config/skills/autoresearch/scripts/ar_cli.py handoff build \
  --workspace ./research_workspace --role critical_reviewer --round 1
```
Then launch an isolated headless critic turn:
```bash
agy -p "Act strictly as an adversarial Critical Reviewer. Read ONLY ./research_workspace/handoffs/r01_critical_reviewer.md and referenced artifacts. Write ./research_workspace/reviews/REV-001.json with isolation_mode='headless_cli' and simulated_score_disallowed=true."
```

---

## 3. Quirks & Resumption
- **Progressive Disclosure:** Antigravity injects only `name` and `description` from `SKILL.md` upfront. Keep `references/*.md` loaded strictly per-phase as directed by `SKILL.md`.
- **Resuming Interrupted Runs:** Run `python3 ~/.gemini/config/skills/autoresearch/scripts/ar_cli.py state resume --workspace ./research_workspace` in any new session to inspect exact state, open blockers, and stale claims.

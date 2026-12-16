# Codex (App / CLI / IDE) Skill Integration Guide

Codex natively discovers Open Agent Skills from `~/.agents/skills/autoresearch` (global) and `<workspace>/.agents/skills/autoresearch` (workspace). No duplicate plugin logic is required — everything runs directly from `../../skills/autoresearch/`.

## Install
```bash
# Standard global install (~/.agents/skills/autoresearch)
./install.sh --software codex --scope global

# Include legacy ~/.codex/skills/autoresearch symlink/copy if using an older Codex build
./install.sh --software codex --scope global --legacy-codex

# Workspace-only install
./install.sh --software codex --scope workspace --workspace /path/to/repo
```

## Invoke
- In Codex CLI or IDE chat: invoke `$autoresearch` or list available skills with `/skills`.
- Keep `SKILL.md` description concise (< 450 chars) so it stays well within Codex's skill discovery budget.

See [docs/install/codex.md](../../docs/install/codex.md) for full App, IDE, and CLI setup plus non-interactive blind-review commands.

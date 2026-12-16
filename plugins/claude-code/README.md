# Claude Code Plugin Configuration (`autoresearch`)

This directory packages **only** Claude Code–specific plugin metadata (`.claude-plugin/plugin.json`) and isolated subagent definitions (`agents/critical-reviewer.md`, `agents/independent-verifier.md`). All research workflow logic and Python scripts live in the single source of truth: `../../skills/autoresearch/`.

## Install Skill + Plugin
```bash
# Install skill to ~/.claude/skills/autoresearch AND plugin bundle (with synced skill) to ~/.claude/plugins/autoresearch
./install.sh --software claude-code --scope global --install-plugin
```

Or workspace-scoped:
```bash
./install.sh --software claude-code --scope workspace --workspace /path/to/repo --install-plugin
```

See [docs/install/claude-code.md](../../docs/install/claude-code.md) for full Claude Code CLI, IDE, and non-interactive blind-review instructions.

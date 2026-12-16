# Antigravity Plugin Configuration (`autoresearch`)

This adapter exposes `../../skills/autoresearch/` for Google Antigravity (App, IDE, and `agy` CLI) with zero duplicated logic.

## Install
```bash
# Global (installs to ~/.gemini/config/skills/autoresearch, overriding ~/.agents/skills/)
./install.sh --software antigravity --scope global

# Workspace (installs to <workspace>/.agents/skills/autoresearch)
./install.sh --software antigravity --scope workspace --workspace /path/to/repo
```

## Recommended Usage
- Interactive: `/autoresearch` with a single sentence stating your domain/direction/topic/idea and target conference or journal.
- Overnight / thorough runs: combine with `/goal` in `autonomous` or `review-on-demand` mode.
- Non-interactive blind review: `agy -p "..."` targeting only `handoffs/r<NN>_critical_reviewer.md`.

See [docs/install/antigravity.md](../../docs/install/antigravity.md) for complete setup details.

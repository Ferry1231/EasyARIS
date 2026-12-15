# Antigravity Thin Plugin Wrapper (`autoresearch`)

This wrapper exposes `../../skills/autoresearch/` for Google Antigravity (App, IDE, and `agy` CLI) with zero duplicated logic.

## Install
```bash
# Global (installs to ~/.gemini/config/skills/autoresearch, overriding ~/.agents/skills/)
./install.sh --host antigravity --scope global

# Workspace (installs to <workspace>/.agents/skills/autoresearch)
./install.sh --host antigravity --scope workspace --workspace /path/to/repo
```

## Recommended Invocation Templates
- Interactive: `/autoresearch` with your coarse domain, profile, and oversight mode.
- Overnight / thorough runs: combine with `/goal` in `autonomous` or `review-on-demand` mode.
- Headless blind review: `agy -p "..."` targeting only `handoffs/r<NN>_critical_reviewer.md`.

See [docs/install/antigravity.md](../../docs/install/antigravity.md) for complete setup details.

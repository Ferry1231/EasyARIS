# TRAE (IDE / CLI) Skill Wrapper Guide

TRAE discovers Open Agent Skills in `.trae/skills/` (primary) and `.agents/skills/` (cross-tool fallback). All workflow instructions and stdlib verification scripts live directly in `../../skills/autoresearch/`.

## Install
```bash
# Global TRAE install (~/.trae/skills/autoresearch)
./install.sh --host trae --scope global

# Workspace install (<workspace>/.trae/skills/autoresearch)
./install.sh --host trae --scope workspace --workspace /path/to/repo

# Optional: also mirror into .agents/skills/ for multi-host repos
./install.sh --host agents --scope workspace --workspace /path/to/repo
```

See [docs/install/trae.md](../../docs/install/trae.md) for TRAE IDE and CLI setup instructions.

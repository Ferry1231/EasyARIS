# TRAE (IDE / CLI) Skill Integration Guide

TRAE discovers Open Agent Skills in `.trae/skills/` (primary) and `.agents/skills/` (cross-software fallback). All workflow instructions and stdlib verification scripts live directly in `../../skills/autoresearch/`.

## Install
```bash
# Global TRAE install (~/.trae/skills/autoresearch)
./install.sh --software trae --scope global

# Workspace install (<workspace>/.trae/skills/autoresearch)
./install.sh --software trae --scope workspace --workspace /path/to/repo

# Optional: also mirror into .agents/skills/ for multi-software repos
./install.sh --software agents --scope workspace --workspace /path/to/repo
```

See [docs/install/trae.md](../../docs/install/trae.md) for TRAE IDE and TRAE CLI (`traecli`) setup instructions.

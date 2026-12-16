# DeepSeek Harness (`dsh`) Integration & Optional Cordis Bridge

This directory provides a minimal Cordis plugin bridge (`@deepseek-ai/cordis`, `@deepseek-ai/dsh-tools`) exposing `skills/autoresearch/scripts/ar_cli.py` as a structured `autoresearch_cli` tool inside `dsh`, alongside the standard Agent Skill directory `../../skills/autoresearch/`.

## Install Skill Bundle
```bash
# Copies skills/autoresearch into ~/.agents/skills/autoresearch (or custom --target-dir)
./install.sh --software dsh --scope global
# Or target a specific dsh skill directory:
./install.sh --software dsh --target-dir ~/.dsh/skills
```

## Optional Cordis Tool Bridge
Inside a `dsh` workspace that provides `@deepseek-ai/cordis` and `@deepseek-ai/dsh-tools`:
```bash
cd plugins/dsh
npm install
npm run build
```

See [docs/install/dsh.md](../../docs/install/dsh.md) for `dsh-skill-lint` verification and usage steps.

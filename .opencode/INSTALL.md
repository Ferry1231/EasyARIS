# Installing EasyARIS AutoResearch for OpenCode

## Prerequisites

- [OpenCode.ai](https://opencode.ai) installed (`opencode` CLI or desktop app)
- Python 3.10+ on `PATH`

## Installation

### OpenCode V1

Add the GitHub plugin entry to `opencode.json`:

```json
{
  "plugin": ["autoresearch@git+https://github.com/Ferry1231/EasyARIS.git"]
}
```

### OpenCode V2 (2.0.4 or later)

Add the GitHub plugin entry to `opencode.json`:

```json
{
  "plugins": ["autoresearch@git+https://github.com/Ferry1231/EasyARIS.git"]
}
```

Restart OpenCode. OpenCode installs the plugin directly from GitHub without any marketplace review and registers `skills/autoresearch/SKILL.md`.

## Alternative: Local Skill Copy

If you prefer installing the skill files directly without a plugin entry:

```bash
git clone https://github.com/Ferry1231/EasyARIS.git
cd EasyARIS
./install.sh --software opencode --scope global
```

## Verify Installation

Ask OpenCode:

> List your available skills and verify whether `autoresearch` is loaded.

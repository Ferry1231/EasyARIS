# WorkBuddy Skill Wrapper & Zip Packaging Guide

WorkBuddy supports both direct local skills under `~/.workbuddy/skills/autoresearch` and GUI import via **Upload Skill** (`.zip`).

## Option A: Direct Local Install
```bash
./install.sh --host workbuddy --scope global
```

## Option B: Export Clean `.zip` for WorkBuddy UI Upload
```bash
./install.sh --export-zip ./autoresearch-skill.zip
```
Then open WorkBuddy -> **Skills** -> **Upload Skill** and select `autoresearch-skill.zip`.

See [docs/install/workbuddy.md](../../docs/install/workbuddy.md) for desktop app and workspace workflows.

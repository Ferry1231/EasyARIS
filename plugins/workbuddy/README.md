# WorkBuddy & CodeBuddy Code CLI Integration Guide

WorkBuddy Desktop supports local skills under `~/.workbuddy/skills/autoresearch` and GUI import via **Upload Skill** (`.zip`). Its companion terminal tool, CodeBuddy Code CLI (`codebuddy`), supports direct custom GitHub marketplace installation and `~/.codebuddy/skills/autoresearch`.

## Option A: Direct Local Install
```bash
./install.sh --software workbuddy --scope global
./install.sh --software codebuddy --scope global
```

## Option B: Export Clean `.zip` for WorkBuddy UI Upload
```bash
./install.sh --export-zip ./autoresearch-skill.zip
```
Then open WorkBuddy -> **Skills** -> **Upload Skill** and select `autoresearch-skill.zip`.

See [docs/install/workbuddy.md](../../docs/install/workbuddy.md) for desktop app, CodeBuddy Code CLI, and workspace workflows.

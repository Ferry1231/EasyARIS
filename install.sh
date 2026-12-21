#!/usr/bin/env bash
# Universal macOS/Linux installer for EasyARIS AutoResearch Skill (23 AI coding tools)
# Usage (non-interactive):
#   ./install.sh --software claude-code --scope global --install-plugin
#   ./install.sh --software tokenworks --scope global
#   ./install.sh --software zcode --scope global
#   ./install.sh --software minimax-code --scope global --install-plugin
#   ./install.sh --software qoder --scope global
#   ./install.sh --software qoder-cn --scope global
#   ./install.sh --software all --dry-run
#   ./install.sh --export-zip ./autoresearch-skill.zip
# Usage (interactive):
#   ./install.sh

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
INSTALLER_PY="${SCRIPT_DIR}/installers/install_skill.py"

if ! command -v python3 >/dev/null 2>&1; then
  echo "Error: python3 (3.10+) is required to run EasyARIS AutoResearch." >&2
  exit 1
fi

if [[ $# -gt 0 ]]; then
  exec python3 "${INSTALLER_PY}" "$@"
fi

if [[ ! -t 0 ]]; then
  exec python3 "${INSTALLER_PY}" --software agents --scope global
fi

echo "============================================================"
echo "  EasyARIS AutoResearch Universal Installer (macOS / Linux)"
echo "============================================================"
echo "Select target software:"
echo "   1) Cross-software standard (~/.agents/skills/autoresearch)"
echo "   2) Claude Code (Skill + Blind-Review Subagent Plugin)"
echo "   3) Antigravity (~/.gemini/config/skills/autoresearch)"
echo "   4) Codex (App / CLI / IDE)"
echo "   5) Cursor / Grok Build Desktop (~/.cursor/skills/autoresearch)"
echo "   6) Devin CLI (~/.config/devin/skills/autoresearch)"
echo "   7) Factory Droid (~/.factory/skills/autoresearch)"
echo "   8) Gemini CLI (~/.gemini/skills/autoresearch)"
echo "   9) GitHub Copilot CLI (~/.copilot/skills/autoresearch)"
echo "  10) Grok Build CLI (~/.grok/skills/autoresearch)"
echo "  11) Kimi Code (~/.kimi/skills/autoresearch)"
echo "  12) OpenCode (~/.config/opencode/skills/autoresearch)"
echo "  13) Pi (~/.pi/agent/skills/autoresearch)"
echo "  14) Qwen Code (~/.qwen/skills/autoresearch)"
echo "  15) Hermes Agent (~/.hermes/skills/autoresearch)"
echo "  16) Muse (~/.muse/skills/autoresearch)"
echo "  17) TRAE (~/.trae/skills/autoresearch)"
echo "  18) DeepSeek Harness (dsh)"
echo "  19) WorkBuddy Desktop (~/.workbuddy/skills/autoresearch)"
echo "  20) CodeBuddy Code CLI / WorkBuddy CLI (~/.codebuddy/skills/autoresearch)"
echo "  21) Qoder International (~/.qoder/skills/autoresearch)"
echo "  22) Qoder CN / China Edition (~/.qoder-cn/skills/autoresearch)"
echo "  23) ZCode (~/.zcode/skills/autoresearch)"
echo "  24) MiniMax Code (Skill + Local V1 Plugin ~/.minimax/plugins/autoresearch)"
echo "  25) USTC TokenWorks (tokenworks-desktop-harness/skills/autoresearch)"
echo "  26) All supported software"
echo "  27) Export clean .zip bundle (for GUI Upload Skill)"
echo "  28) Update EasyARIS (git pull + refresh all installed skills)"
read -rp "Choice [1-28] (default 1): " choice
choice="${choice:-1}"

case "${choice}" in
  1)  exec python3 "${INSTALLER_PY}" --software agents --scope global ;;
  2)  exec python3 "${INSTALLER_PY}" --software claude-code --scope global --install-plugin ;;
  3)  exec python3 "${INSTALLER_PY}" --software antigravity --scope global ;;
  4)  exec python3 "${INSTALLER_PY}" --software codex --scope global ;;
  5)  exec python3 "${INSTALLER_PY}" --software cursor --scope global ;;
  6)  exec python3 "${INSTALLER_PY}" --software devin --scope global ;;
  7)  exec python3 "${INSTALLER_PY}" --software factory-droid --scope global ;;
  8)  exec python3 "${INSTALLER_PY}" --software gemini-cli --scope global ;;
  9)  exec python3 "${INSTALLER_PY}" --software github-copilot --scope global ;;
  10) exec python3 "${INSTALLER_PY}" --software grok-build --scope global ;;
  11) exec python3 "${INSTALLER_PY}" --software kimi-code --scope global ;;
  12) exec python3 "${INSTALLER_PY}" --software opencode --scope global ;;
  13) exec python3 "${INSTALLER_PY}" --software pi --scope global ;;
  14) exec python3 "${INSTALLER_PY}" --software qwen-code --scope global ;;
  15) exec python3 "${INSTALLER_PY}" --software hermes --scope global ;;
  16) exec python3 "${INSTALLER_PY}" --software muse --scope global ;;
  17) exec python3 "${INSTALLER_PY}" --software trae --scope global ;;
  18) exec python3 "${INSTALLER_PY}" --software dsh --scope global ;;
  19) exec python3 "${INSTALLER_PY}" --software workbuddy --scope global ;;
  20) exec python3 "${INSTALLER_PY}" --software codebuddy --scope global ;;
  21) exec python3 "${INSTALLER_PY}" --software qoder --scope global ;;
  22) exec python3 "${INSTALLER_PY}" --software qoder-cn --scope global ;;
  23) exec python3 "${INSTALLER_PY}" --software zcode --scope global ;;
  24) exec python3 "${INSTALLER_PY}" --software minimax-code --scope global --install-plugin ;;
  25) exec python3 "${INSTALLER_PY}" --software tokenworks --scope global ;;
  26) exec python3 "${INSTALLER_PY}" --software all --scope global --install-plugin ;;
  27)
    read -rp "Output zip path (default ./autoresearch-skill.zip): " zpath
    zpath="${zpath:-./autoresearch-skill.zip}"
    exec python3 "${INSTALLER_PY}" --export-zip "${zpath}"
    ;;
  28) exec python3 "${INSTALLER_PY}" --update ;;
  *)
    echo "Invalid selection: ${choice}" >&2
    exit 1
    ;;
esac

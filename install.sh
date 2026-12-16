#!/usr/bin/env bash
# Universal macOS/Linux installer for EasyARIS AutoResearch Skill (18 AI hosts)
# Usage (non-interactive):
#   ./install.sh --host claude-code --scope global --install-plugin
#   ./install.sh --host codex --scope global
#   ./install.sh --host cursor --scope global
#   ./install.sh --host all --dry-run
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
  exec python3 "${INSTALLER_PY}" --host agents --scope global
fi

echo "============================================================"
echo "  EasyARIS AutoResearch Universal Installer (macOS / Linux)"
echo "============================================================"
echo "Select target host:"
echo "   1) Cross-tool standard (~/.agents/skills/autoresearch)"
echo "   2) Claude Code (Skill + Blind-Review Subagent Plugin)"
echo "   3) Antigravity (~/.gemini/config/skills/autoresearch)"
echo "   4) Codex (App / CLI / IDE)"
echo "   5) Cursor (~/.cursor/skills/autoresearch)"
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
echo "  21) All supported hosts"
echo "  22) Export clean .zip bundle (for GUI Upload Skill)"
read -rp "Choice [1-22] (default 1): " choice
choice="${choice:-1}"

case "${choice}" in
  1)  exec python3 "${INSTALLER_PY}" --host agents --scope global ;;
  2)  exec python3 "${INSTALLER_PY}" --host claude-code --scope global --install-plugin ;;
  3)  exec python3 "${INSTALLER_PY}" --host antigravity --scope global ;;
  4)  exec python3 "${INSTALLER_PY}" --host codex --scope global ;;
  5)  exec python3 "${INSTALLER_PY}" --host cursor --scope global ;;
  6)  exec python3 "${INSTALLER_PY}" --host devin --scope global ;;
  7)  exec python3 "${INSTALLER_PY}" --host factory-droid --scope global ;;
  8)  exec python3 "${INSTALLER_PY}" --host gemini-cli --scope global ;;
  9)  exec python3 "${INSTALLER_PY}" --host github-copilot --scope global ;;
  10) exec python3 "${INSTALLER_PY}" --host grok-build --scope global ;;
  11) exec python3 "${INSTALLER_PY}" --host kimi-code --scope global ;;
  12) exec python3 "${INSTALLER_PY}" --host opencode --scope global ;;
  13) exec python3 "${INSTALLER_PY}" --host pi --scope global ;;
  14) exec python3 "${INSTALLER_PY}" --host qwen-code --scope global ;;
  15) exec python3 "${INSTALLER_PY}" --host hermes --scope global ;;
  16) exec python3 "${INSTALLER_PY}" --host muse --scope global ;;
  17) exec python3 "${INSTALLER_PY}" --host trae --scope global ;;
  18) exec python3 "${INSTALLER_PY}" --host dsh --scope global ;;
  19) exec python3 "${INSTALLER_PY}" --host workbuddy --scope global ;;
  20) exec python3 "${INSTALLER_PY}" --host codebuddy --scope global ;;
  21) exec python3 "${INSTALLER_PY}" --host all --scope global --install-plugin ;;
  22)
    read -rp "Output zip path (default ./autoresearch-skill.zip): " zpath
    zpath="${zpath:-./autoresearch-skill.zip}"
    exec python3 "${INSTALLER_PY}" --export-zip "${zpath}"
    ;;
  *)
    echo "Invalid selection: ${choice}" >&2
    exit 1
    ;;
esac

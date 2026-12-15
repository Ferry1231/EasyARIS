#!/usr/bin/env bash
# Universal macOS/Linux installer for autoresearch-skill
# Usage (non-interactive):
#   ./install.sh --host codex --scope global
#   ./install.sh --host claude-code --install-plugin
#   ./install.sh --host all --dry-run
#   ./install.sh --export-zip ./autoresearch-skill.zip
# Usage (interactive):
#   ./install.sh

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
INSTALLER_PY="${SCRIPT_DIR}/installers/install_skill.py"

if ! command -v python3 >/dev/null 2>&1; then
  echo "Error: python3 (3.10+) is required to run autoresearch-skill." >&2
  exit 1
fi

if [[ $# -gt 0 ]]; then
  exec python3 "${INSTALLER_PY}" "$@"
fi

if [[ ! -t 0 ]]; then
  exec python3 "${INSTALLER_PY}" --host agents --scope global
fi

echo "============================================================"
echo "  autoresearch-skill Universal Installer (macOS / Linux)"
echo "============================================================"
echo "Select target host:"
echo "  1) Cross-tool standard (~/.agents/skills/autoresearch)"
echo "  2) Codex (App / CLI / IDE)"
echo "  3) Claude Code (Skill + Blind-Review Subagent Plugin)"
echo "  4) Antigravity (~/.gemini/config/skills/autoresearch)"
echo "  5) TRAE (~/.trae/skills/autoresearch)"
echo "  6) DeepSeek Harness (dsh)"
echo "  7) WorkBuddy (~/.workbuddy/skills/autoresearch)"
echo "  8) All supported hosts"
echo "  9) Export clean .zip bundle (for UI Upload Skill)"
read -rp "Choice [1-9] (default 1): " choice
choice="${choice:-1}"

case "${choice}" in
  1) exec python3 "${INSTALLER_PY}" --host agents --scope global ;;
  2) exec python3 "${INSTALLER_PY}" --host codex --scope global ;;
  3) exec python3 "${INSTALLER_PY}" --host claude-code --scope global --install-plugin ;;
  4) exec python3 "${INSTALLER_PY}" --host antigravity --scope global ;;
  5) exec python3 "${INSTALLER_PY}" --host trae --scope global ;;
  6) exec python3 "${INSTALLER_PY}" --host dsh --scope global ;;
  7) exec python3 "${INSTALLER_PY}" --host workbuddy --scope global ;;
  8) exec python3 "${INSTALLER_PY}" --host all --scope global --install-plugin ;;
  9)
    read -rp "Output zip path (default ./autoresearch-skill.zip): " zpath
    zpath="${zpath:-./autoresearch-skill.zip}"
    exec python3 "${INSTALLER_PY}" --export-zip "${zpath}"
    ;;
  *)
    echo "Invalid selection: ${choice}" >&2
    exit 1
    ;;
esac

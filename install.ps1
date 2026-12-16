<#
.SYNOPSIS
  Universal Windows PowerShell installer for EasyARIS AutoResearch Skill (18 AI hosts).
.EXAMPLE
  .\install.ps1 -HostName claude-code -Scope global -InstallPlugin
  .\install.ps1 -HostName codex -Scope global
  .\install.ps1 -HostName cursor -Scope global
  .\install.ps1 -HostName all -DryRun
  .\install.ps1 -ExportZip .\autoresearch-skill.zip
#>
param(
  [ValidateSet(
    "claude-code", "antigravity", "codex", "cursor", "devin", "factory-droid",
    "gemini-cli", "github-copilot", "grok-build", "kimi-code", "opencode",
    "pi", "qwen-code", "hermes", "muse", "trae", "dsh", "workbuddy", "codebuddy",
    "agents", "all", "claude", "agy", "cursor-agent", "droid", "gemini", "copilot",
    "grok", "kimi", "qwen", "trae-cli", "traecli", "workbuddy-cli"
  )]
  [string]$HostName = "",
  [ValidateSet("global", "workspace")]
  [string]$Scope = "global",
  [ValidateSet("copy", "symlink")]
  [string]$Mode = "copy",
  [string]$Workspace = "",
  [string]$TargetDir = "",
  [string]$ExportZip = "",
  [switch]$LegacyCodex,
  [switch]$InstallPlugin,
  [switch]$DryRun,
  [switch]$Uninstall
)

$ErrorActionPreference = "Stop"
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$InstallerPy = Join-Path $ScriptDir "installers\install_skill.py"

$PythonCmd = Get-Command python -ErrorAction SilentlyContinue
if (-not $PythonCmd) {
  $PythonCmd = Get-Command python3 -ErrorAction SilentlyContinue
}
if (-not $PythonCmd) {
  Write-Error "Python 3.10+ is required. Install Python from https://www.python.org/ and retry."
  exit 1
}

if (-not $HostName -and -not $ExportZip) {
  Write-Host "============================================================"
  Write-Host "  EasyARIS AutoResearch Universal Installer (Windows)"
  Write-Host "============================================================"
  Write-Host "   1) Cross-tool standard (~/.agents/skills/autoresearch)"
  Write-Host "   2) Claude Code (+ Plugin)"
  Write-Host "   3) Antigravity"
  Write-Host "   4) Codex"
  Write-Host "   5) Cursor"
  Write-Host "   6) Devin CLI"
  Write-Host "   7) Factory Droid"
  Write-Host "   8) Gemini CLI"
  Write-Host "   9) GitHub Copilot CLI"
  Write-Host "  10) Grok Build CLI"
  Write-Host "  11) Kimi Code"
  Write-Host "  12) OpenCode"
  Write-Host "  13) Pi"
  Write-Host "  14) Qwen Code"
  Write-Host "  15) Hermes Agent"
  Write-Host "  16) Muse"
  Write-Host "  17) TRAE / TRAE CLI"
  Write-Host "  18) DeepSeek Harness (dsh)"
  Write-Host "  19) WorkBuddy Desktop"
  Write-Host "  20) CodeBuddy Code CLI / WorkBuddy CLI"
  Write-Host "  21) All supported hosts"
  Write-Host "  22) Export clean .zip bundle"
  $Choice = Read-Host "Choice [1-22] (default 1)"
  if (-not $Choice) { $Choice = "1" }
  switch ($Choice) {
    "1"  { $HostName = "agents" }
    "2"  { $HostName = "claude-code"; $InstallPlugin = $true }
    "3"  { $HostName = "antigravity" }
    "4"  { $HostName = "codex" }
    "5"  { $HostName = "cursor" }
    "6"  { $HostName = "devin" }
    "7"  { $HostName = "factory-droid" }
    "8"  { $HostName = "gemini-cli" }
    "9"  { $HostName = "github-copilot" }
    "10" { $HostName = "grok-build" }
    "11" { $HostName = "kimi-code" }
    "12" { $HostName = "opencode" }
    "13" { $HostName = "pi" }
    "14" { $HostName = "qwen-code" }
    "15" { $HostName = "hermes" }
    "16" { $HostName = "muse" }
    "17" { $HostName = "trae" }
    "18" { $HostName = "dsh" }
    "19" { $HostName = "workbuddy" }
    "20" { $HostName = "codebuddy" }
    "21" { $HostName = "all"; $InstallPlugin = $true }
    "22" { $ExportZip = ".\autoresearch-skill.zip" }
    default { Write-Error "Invalid choice: $Choice"; exit 1 }
  }
}

$ArgsList = @($InstallerPy, "--scope", $Scope, "--mode", $Mode)
if ($HostName) { $ArgsList += @("--host", $HostName) }
if ($Workspace) { $ArgsList += @("--workspace", $Workspace) }
if ($TargetDir) { $ArgsList += @("--target-dir", $TargetDir) }
if ($ExportZip) { $ArgsList += @("--export-zip", $ExportZip) }
if ($LegacyCodex) { $ArgsList += "--legacy-codex" }
if ($InstallPlugin) { $ArgsList += "--install-plugin" }
if ($DryRun) { $ArgsList += "--dry-run" }
if ($Uninstall) { $ArgsList += "--uninstall" }

& $PythonCmd.Source @ArgsList
exit $LASTEXITCODE

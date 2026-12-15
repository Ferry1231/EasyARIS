<#
.SYNOPSIS
  Universal Windows PowerShell installer for autoresearch-skill.
.EXAMPLE
  .\install.ps1 -HostName codex -Scope global
  .\install.ps1 -HostName claude-code -InstallPlugin
  .\install.ps1 -HostName all -DryRun
  .\install.ps1 -ExportZip .\autoresearch-skill.zip
#>
param(
  [ValidateSet("codex", "claude-code", "antigravity", "trae", "dsh", "workbuddy", "agents", "all")]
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
  Write-Host "  autoresearch-skill Universal Installer (Windows)"
  Write-Host "============================================================"
  Write-Host "  1) Cross-tool standard (~/.agents/skills/autoresearch)"
  Write-Host "  2) Codex"
  Write-Host "  3) Claude Code (+ Plugin)"
  Write-Host "  4) Antigravity"
  Write-Host "  5) TRAE"
  Write-Host "  6) DeepSeek Harness (dsh)"
  Write-Host "  7) WorkBuddy"
  Write-Host "  8) All supported hosts"
  Write-Host "  9) Export clean .zip bundle"
  $Choice = Read-Host "Choice [1-9] (default 1)"
  if (-not $Choice) { $Choice = "1" }
  switch ($Choice) {
    "1" { $HostName = "agents" }
    "2" { $HostName = "codex" }
    "3" { $HostName = "claude-code"; $InstallPlugin = $true }
    "4" { $HostName = "antigravity" }
    "5" { $HostName = "trae" }
    "6" { $HostName = "dsh" }
    "7" { $HostName = "workbuddy" }
    "8" { $HostName = "all"; $InstallPlugin = $true }
    "9" { $ExportZip = ".\autoresearch-skill.zip" }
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

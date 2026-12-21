<#
.SYNOPSIS
  Universal Windows PowerShell installer for EasyARIS AutoResearch Skill (23 AI coding tools).
.EXAMPLE
  .\install.ps1 -Software claude-code -Scope global -InstallPlugin
  .\install.ps1 -Software tokenworks -Scope global
  .\install.ps1 -Software zcode -Scope global
  .\install.ps1 -Software minimax-code -Scope global -InstallPlugin
  .\install.ps1 -Software qoder -Scope global
  .\install.ps1 -Software qoder-cn -Scope global
  .\install.ps1 -Software all -DryRun
  .\install.ps1 -ExportZip .\autoresearch-skill.zip
#>
param(
  [Alias("HostName")]
  [ValidateSet(
    "claude-code", "antigravity", "codex", "cursor", "devin", "factory-droid",
    "gemini-cli", "github-copilot", "grok-build", "kimi-code", "opencode",
    "pi", "qwen-code", "hermes", "muse", "trae", "dsh", "tokenworks", "workbuddy", "codebuddy",
    "qoder", "qoder-cn", "zcode", "minimax-code", "agents", "all",
    "claude", "agy", "cursor-agent", "droid", "gemini", "copilot",
    "grok", "kimi", "qwen", "trae-cli", "traecli", "ustc-tokenworks", "token-works", "ciyuangongfang",
    "workbuddy-cli", "qodercli", "qodercn", "qoderclicn", "zcode-cli", "z-code", "minimax", "mcode"
  )]
  [string]$Software = "",
  [ValidateSet("global", "workspace")]
  [string]$Scope = "global",
  [ValidateSet("copy", "symlink")]
  [string]$Mode = "copy",
  [string]$Workspace = "",
  [string]$TargetDir = "",
  [string]$ExportZip = "",
  [switch]$LegacyCodex,
  [switch]$InstallPlugin,
  [switch]$Update,
  [switch]$NoPull,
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

if (-not $Software -and -not $ExportZip -and -not $Update) {
  Write-Host "============================================================"
  Write-Host "  EasyARIS AutoResearch Universal Installer (Windows)"
  Write-Host "============================================================"
  Write-Host "   1) Cross-software standard (~/.agents/skills/autoresearch)"
  Write-Host "   2) Claude Code (+ Plugin)"
  Write-Host "   3) Antigravity"
  Write-Host "   4) Codex"
  Write-Host "   5) Cursor / Grok Build Desktop"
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
  Write-Host "  21) Qoder International (~/.qoder/skills)"
  Write-Host "  22) Qoder CN / China Edition (~/.qoder-cn/skills)"
  Write-Host "  23) ZCode (~/.zcode/skills)"
  Write-Host "  24) MiniMax Code (+ Local V1 Plugin ~/.minimax/plugins)"
  Write-Host "  25) USTC TokenWorks (%APPDATA%\tokenworks-desktop-harness\skills)"
  Write-Host "  26) All supported software"
  Write-Host "  27) Export clean .zip bundle"
  Write-Host "  28) Update EasyARIS (git pull + refresh installed skills)"
  $Choice = Read-Host "Choice [1-28] (default 1)"
  if (-not $Choice) { $Choice = "1" }
  switch ($Choice) {
    "1"  { $Software = "agents" }
    "2"  { $Software = "claude-code"; $InstallPlugin = $true }
    "3"  { $Software = "antigravity" }
    "4"  { $Software = "codex" }
    "5"  { $Software = "cursor" }
    "6"  { $Software = "devin" }
    "7"  { $Software = "factory-droid" }
    "8"  { $Software = "gemini-cli" }
    "9"  { $Software = "github-copilot" }
    "10" { $Software = "grok-build" }
    "11" { $Software = "kimi-code" }
    "12" { $Software = "opencode" }
    "13" { $Software = "pi" }
    "14" { $Software = "qwen-code" }
    "15" { $Software = "hermes" }
    "16" { $Software = "muse" }
    "17" { $Software = "trae" }
    "18" { $Software = "dsh" }
    "19" { $Software = "workbuddy" }
    "20" { $Software = "codebuddy" }
    "21" { $Software = "qoder" }
    "22" { $Software = "qoder-cn" }
    "23" { $Software = "zcode" }
    "24" { $Software = "minimax-code"; $InstallPlugin = $true }
    "25" { $Software = "tokenworks" }
    "26" { $Software = "all"; $InstallPlugin = $true }
    "27" { $ExportZip = ".\autoresearch-skill.zip" }
    "28" { $Update = $true }
    default { Write-Error "Invalid choice: $Choice"; exit 1 }
  }
}

$ArgsList = @($InstallerPy, "--scope", $Scope, "--mode", $Mode)
if ($Software) { $ArgsList += @("--software", $Software) }
if ($Workspace) { $ArgsList += @("--workspace", $Workspace) }
if ($TargetDir) { $ArgsList += @("--target-dir", $TargetDir) }
if ($ExportZip) { $ArgsList += @("--export-zip", $ExportZip) }
if ($LegacyCodex) { $ArgsList += "--legacy-codex" }
if ($InstallPlugin) { $ArgsList += "--install-plugin" }
if ($Update) { $ArgsList += "--update" }
if ($NoPull) { $ArgsList += "--no-pull" }
if ($DryRun) { $ArgsList += "--dry-run" }
if ($Uninstall) { $ArgsList += "--uninstall" }

& $PythonCmd.Source @ArgsList
exit $LASTEXITCODE

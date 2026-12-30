<#
.SYNOPSIS
Installs ASkills for every T3 Code provider on this machine.

.DESCRIPTION
Copies the skills into the global skill folders read by T3 Code providers and
adds the default reply style (Simple Dimple + Anti-Yap) to each provider's
global instructions file. Only its own marked block is touched, so existing
instructions stay intact.

.PARAMETER DryRun
Show what would change without writing anything.

.PARAMETER Uninstall
Remove the installed skills and the managed reply-style blocks.

.PARAMETER NoSkills
Skip installing the skills.

.PARAMETER NoInstructions
Skip installing the default reply style.

.PARAMETER HomeDir
Override the home directory (default: ASKILLS_HOME, then the user profile).

.EXAMPLE
powershell -ExecutionPolicy Bypass -File .\install.ps1 -DryRun
#>
[CmdletBinding()]
param(
    [switch]$Selection,
    [switch]$DryRun,
    [switch]$Uninstall,
    [switch]$NoSkills,
    [switch]$NoInstructions,
    [string]$HomeDir = ''
)

$ErrorActionPreference = 'Stop'

$RepoRoot = $PSScriptRoot
if (-not $RepoRoot) { $RepoRoot = Split-Path -Parent $MyInvocation.MyCommand.Path }
if ($Selection) {
    if ($NoSkills -or $NoInstructions) { throw 'Selection installs skills and instructions together.' }
    $options = @()
    if ($HomeDir) { $options += @('--home', $HomeDir) }
    if ($DryRun) { $options += '--dry-run' }
    if ($Uninstall) { $options += '--uninstall' }
    python (Join-Path $RepoRoot 'selection.py') @options
    if ($LASTEXITCODE) { throw 'Selection install failed' }
    return
}
$SkillsSource = Join-Path $RepoRoot 'skills'
$BlockSource = Join-Path $RepoRoot 'defaults\reply-style.md'

if (-not $HomeDir) {
    if ($env:ASKILLS_HOME) { $HomeDir = $env:ASKILLS_HOME }
    else { $HomeDir = [Environment]::GetFolderPath('UserProfile') }
}
$HomeDir = [IO.Path]::GetFullPath($HomeDir)
if ($env:CLAUDE_CONFIG_DIR) { $ClaudeDir = [IO.Path]::GetFullPath($env:CLAUDE_CONFIG_DIR) }
else { $ClaudeDir = Join-Path $HomeDir '.claude' }

if (-not $NoSkills -and -not (Test-Path -LiteralPath $SkillsSource -PathType Container)) {
    throw "Skills folder not found: $SkillsSource"
}

$DefaultText = ''
if (-not $Uninstall -and -not $NoInstructions) {
    if (-not (Test-Path -LiteralPath $BlockSource -PathType Leaf)) {
        throw "Default reply style not found: $BlockSource"
    }
    $DefaultText = ([IO.File]::ReadAllText($BlockSource)) -replace "`r`n", "`n"
    $DefaultText = $DefaultText.Trim()
}

$StartMarker = '<!-- askills:default:start -->'
$EndMarker = '<!-- askills:default:end -->'
$Utf8NoBom = New-Object System.Text.UTF8Encoding($false)

# Global skill folders. ~/.agents/skills is the shared Agent Skills standard
# read by Codex, OpenCode, Copilot, Pi, Kiro, Cursor, and fx. The other folders
# cover Claude Code, older Kiro, and Antigravity.
$SkillTargets = @(
    @{ Path = (Join-Path $HomeDir '.agents\skills') }
    @{ Path = (Join-Path $ClaudeDir 'skills') }
    @{ Path = (Join-Path $HomeDir '.kiro\skills') }
    @{ Path = (Join-Path $HomeDir '.gemini\config\skills') }
)

# Global instructions files. Kind 'cursor' is a whole file with .mdc frontmatter.
$InstructionTargets = @(
    @{ Provider = 'Codex'; Path = (Join-Path $HomeDir '.codex\AGENTS.md'); Kind = 'markdown' }
    @{ Provider = 'Claude Code'; Path = (Join-Path $ClaudeDir 'CLAUDE.md'); Kind = 'markdown' }
    @{ Provider = 'OpenCode'; Path = (Join-Path $HomeDir '.config\opencode\AGENTS.md'); Kind = 'markdown' }
    @{ Provider = 'GitHub Copilot'; Path = (Join-Path $HomeDir '.copilot\copilot-instructions.md'); Kind = 'markdown' }
    @{ Provider = 'Pi'; Path = (Join-Path $HomeDir '.pi\agent\AGENTS.md'); Kind = 'markdown' }
    @{ Provider = 'Kiro'; Path = (Join-Path $HomeDir '.kiro\steering\AGENTS.md'); Kind = 'markdown' }
    @{ Provider = 'fx'; Path = (Join-Path $HomeDir '.fx\AGENTS.md'); Kind = 'markdown' }
    @{ Provider = 'Antigravity'; Path = (Join-Path $HomeDir '.gemini\AGENTS.md'); Kind = 'markdown' }
    @{ Provider = 'Cursor'; Path = (Join-Path $HomeDir '.cursor\rules\askills.mdc'); Kind = 'cursor' }
)

function Ensure-ParentDir([string]$Path) {
    $dir = Split-Path -Parent $Path
    if ($dir -and -not (Test-Path -LiteralPath $dir)) {
        [void](New-Item -ItemType Directory -Path $dir -Force)
    }
}

function Get-ManagedBlock {
    return "$StartMarker`n$DefaultText`n$EndMarker"
}

function Get-CursorFileText {
    return "---`ndescription: ASkills default reply style (Simple Dimple + Anti-Yap)`nalwaysApply: true`n---`n$StartMarker`n$DefaultText`n$EndMarker`n"
}

$skillDirs = @()
if (Test-Path -LiteralPath $SkillsSource -PathType Container) {
    $skillDirs = @(Get-ChildItem -LiteralPath $SkillsSource -Directory | Sort-Object Name)
}

# --- Skills -----------------------------------------------------------------

if (-not $NoSkills) {
    foreach ($target in $SkillTargets) {
        foreach ($skill in $skillDirs) {
            $dest = Join-Path $target.Path $skill.Name
            if ($DryRun) {
                if ($Uninstall) { Write-Host "[dry-run] would remove $dest" }
                else { Write-Host "[dry-run] would copy $($skill.Name) -> $dest" }
                continue
            }
            if ($Uninstall) {
                if (Test-Path -LiteralPath $dest) {
                    Remove-Item -LiteralPath $dest -Recurse -Force
                    Write-Host "[removed] $dest"
                }
                continue
            }
            if (-not (Test-Path -LiteralPath $target.Path)) {
                [void](New-Item -ItemType Directory -Path $target.Path -Force)
            }
            if (Test-Path -LiteralPath $dest) { Remove-Item -LiteralPath $dest -Recurse -Force }
            Copy-Item -LiteralPath $skill.FullName -Destination $target.Path -Recurse -Force
            Write-Host "[installed] $dest"
        }
    }
}

# --- Default reply style ----------------------------------------------------

if (-not $NoInstructions) {
    foreach ($target in $InstructionTargets) {
        $path = $target.Path
        $exists = Test-Path -LiteralPath $path -PathType Leaf
        $raw = ''
        if ($exists) { $raw = [IO.File]::ReadAllText($path) }
        $hadCrlf = $raw.Contains("`r`n")
        $norm = $raw -replace "`r`n", "`n" -replace "`r", "`n"
        $hasStart = $norm.Contains($StartMarker)

        if ($Uninstall) {
            if (-not $exists -or -not $hasStart) { continue }
            if ($target.Kind -eq 'cursor') {
                if ($DryRun) { Write-Host "[dry-run] would remove $path"; continue }
                Remove-Item -LiteralPath $path -Force
                Write-Host "[removed] $path"
                continue
            }
            $pattern = '(?s)\n?' + [regex]::Escape($StartMarker) + '.*?' + [regex]::Escape($EndMarker) + '\n?'
            $updated = [regex]::Replace($norm, $pattern, "`n")
            $updated = ($updated -replace "`n{3,}", "`n`n").Trim()
            if ($updated.Length -gt 0) { $updated += "`n" }
            if ($DryRun) { Write-Host "[dry-run] would remove ASkills block from $path"; continue }
            if ($updated.Length -eq 0) {
                Remove-Item -LiteralPath $path -Force
                Write-Host "[removed] $path (empty after removing block)"
            } else {
                $outText = if ($hadCrlf) { $updated -replace "`n", "`r`n" } else { $updated }
                [IO.File]::WriteAllText($path, $outText, $Utf8NoBom)
                Write-Host "[updated] $path (block removed)"
            }
            continue
        }

        if ($target.Kind -eq 'cursor') {
            $desired = Get-CursorFileText
            if ($exists -and ($norm -ceq $desired)) { Write-Host "[unchanged] $path"; continue }
            if ($DryRun) {
                if ($exists) { Write-Host "[dry-run] would update $path" } else { Write-Host "[dry-run] would create $path" }
                continue
            }
            Ensure-ParentDir $path
            [IO.File]::WriteAllText($path, $desired, $Utf8NoBom)
            if ($exists) { Write-Host "[updated] $path" } else { Write-Host "[created] $path" }
            continue
        }

        $block = Get-ManagedBlock
        if ($hasStart) {
            $pattern = '(?s)' + [regex]::Escape($StartMarker) + '.*?' + [regex]::Escape($EndMarker)
            $updated = [regex]::Replace($norm, $pattern, $block.Replace('$', '$$'))
            if ($updated -ceq $norm) { Write-Host "[unchanged] $path"; continue }
        } else {
            $trimmed = $norm.TrimEnd()
            if ($trimmed.Length -eq 0) { $updated = $block + "`n" }
            else { $updated = $trimmed + "`n`n" + $block + "`n" }
        }
        if ($DryRun) {
            if ($exists) { Write-Host "[dry-run] would update $path" } else { Write-Host "[dry-run] would create $path" }
            continue
        }
        $outText = if ($hadCrlf) { $updated -replace "`n", "`r`n" } else { $updated }
        Ensure-ParentDir $path
        [IO.File]::WriteAllText($path, $outText, $Utf8NoBom)
        if ($exists) { Write-Host "[updated] $path" } else { Write-Host "[created] $path" }
    }
}

Write-Host ''
if ($DryRun) {
    Write-Host 'Dry run only. Nothing was changed.'
} elseif ($Uninstall) {
    Write-Host 'ASkills removed. Restart agent sessions in T3 Code to pick up the change.'
} else {
    Write-Host 'Done. In T3 Code, run "Restart agent session" from the command palette or start a new thread.'
}

<#
.SYNOPSIS
PowerShell runner for standalone skill repository web-monorepo-turborepo-ui-lib.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/web-monorepo-turborepo-ui-lib'
)

$ErrorActionPreference = 'Stop'
$SkillId = '016'
$SkillSlug = 'web-monorepo-turborepo-ui-lib'
$RepoUrl = 'https://github.com/vbc-official/web-monorepo-turborepo-ui-lib.git'

$RequiredInputs = @(
    @{ Field = 'Monorepo Layout'; Detail = 'Existing `pnpm-workspace.yaml`, `turbo.json`, and list of consuming apps and packages.' },
    @{ Field = 'Build & Styling Strategy'; Detail = 'Whether `packages/ui` compiles to `dist/` (`tsup`/`unbuild`) or transpiles via app bundlers, plus Tailwind/CSS setup.' },
    @{ Field = 'Peer Dependencies'; Detail = 'Shared framework versions (`react`, `react-dom`, `tailwindcss`) that must remain singletons.' },
    @{ Field = 'Versioning & CI Needs'; Detail = 'Internal workspace-only (`workspace:*`) vs. npm publishing, plus CI caching expectations.' }
)
$Checklist = @(
    '`packages/ui` with clean `package.json` `exports`, `peerDependencies`, and `sideEffects`.',
    'Shared TypeScript config and build pipeline preserving `''use client''` and `.d.ts`.',
    'Consuming app Tailwind/CSS integration verified.',
    'Root `turbo.json` pipeline passing `build`, `typecheck`, and `lint` with cache hits.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Shared UI Component Library in a Turborepo or pnpm Monorepo'
            Category = 'Frontend & Web Engineering'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}

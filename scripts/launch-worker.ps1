# Model parameters only. Runtime permissions come from the authorized environment.
[CmdletBinding()]
param(
    [Parameter(Mandatory)]
    [ValidateSet('research', 'complex-code', 'simple-code', 'advisor-a', 'advisor-b')]
    [string]$Profile,
    [string]$TaskFile,
    [switch]$Preview
)

$ErrorActionPreference = 'Stop'
$profileFile = Join-Path $PSScriptRoot '../templates/profiles.json'
$profiles = Get-Content -LiteralPath $profileFile -Raw -Encoding utf8 | ConvertFrom-Json -AsHashtable
$selected = $profiles[$Profile]
$launchArgs = @(
    '--strict-config',
    '--model', $selected.model,
    '-c', ('model_reasoning_effort="{0}"' -f $selected.effort),
    '-c', ('service_tier="{0}"' -f $selected.tier)
)

if ($TaskFile) {
    $launchArgs += Get-Content -LiteralPath $TaskFile -Raw -Encoding utf8
}

if ($Preview) {
    [ordered]@{ executable = 'codex'; arguments = $launchArgs; role = $selected.role } |
        ConvertTo-Json -Depth 4
    return
}

$null = Get-Command codex -ErrorAction Stop
& codex @launchArgs
exit $LASTEXITCODE

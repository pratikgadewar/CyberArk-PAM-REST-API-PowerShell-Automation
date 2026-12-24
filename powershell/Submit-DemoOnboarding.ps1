<#
.SYNOPSIS
Plan or register fictional account metadata in a local demo API. No secrets or credentials.
#>
[CmdletBinding()]
param(
    [string]$InputPath = (Join-Path $PSScriptRoot '../sample-data/accounts.csv'),
    [ValidateRange(1,65535)][int]$Port=8765,
    [switch]$Apply
)
$ErrorActionPreference='Stop'
Import-Module (Join-Path $PSScriptRoot 'Common.psm1') -Force
$rows = @(Import-Csv -LiteralPath $InputPath)
if ($rows.Count -eq 0) { throw 'Empty input.' }
if ($Apply) { Assert-DemoPamApi -Port $Port }
$result = foreach ($row in $rows) {
    $status='Planned'; $detail='Dry run; Safe existence not yet checked'
    if ($row.AccountName -cnotmatch '^demo-[a-z0-9-]{1,40}$' -or $row.Target -cnotmatch '^[a-z0-9-]{1,45}\.example\.invalid$' -or $row.Safe -cnotmatch '^DEMO-[A-Z0-9-]{1,45}$' -or $row.Platform -cnotin @('Windows','Linux','Database')) {
        $status='Review'; $detail='Invalid fictional metadata'
    } elseif ($row.Approval -cne 'APPROVED') {
        $status='Skipped'; $detail='Demo approval required'
    } elseif ($Apply) {
        try {
            $response = Invoke-DemoPamApi -Method POST -Path '/demo/accounts' -Port $Port -Body @{accountName=$row.AccountName;target=$row.Target;safe=$row.Safe;platform=$row.Platform;approval=$row.Approval}
            $status=$response.status; $detail='Local mock only'
        } catch { $status='Error'; $detail='Mock API rejected request or was unavailable; review locally' }
    }
    [pscustomobject]@{Account=$row.AccountName;Safe=$row.Safe;Status=$status;Detail=$detail}
}
$result | Format-Table -AutoSize

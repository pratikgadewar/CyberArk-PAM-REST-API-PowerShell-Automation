<#
.SYNOPSIS
Plan or create fictional Safe metadata in a local demo API. Dry run by default.
#>
[CmdletBinding()]
param(
    [string]$InputPath = (Join-Path $PSScriptRoot '../sample-data/safes.csv'),
    [ValidateRange(1,65535)][int]$Port=8765,
    [switch]$Apply
)
$ErrorActionPreference = 'Stop'
Import-Module (Join-Path $PSScriptRoot 'Common.psm1') -Force
$rows = @(Import-Csv -LiteralPath $InputPath)
if ($rows.Count -eq 0) { throw 'Empty input.' }
if ($Apply) { Assert-DemoPamApi -Port $Port }
$result = foreach ($row in $rows) {
    $status='Planned'; $detail='Dry run; no request sent'
    if ($row.Name -cnotmatch '^DEMO-[A-Z0-9-]{1,45}$' -or $row.Owner -cnotmatch '^Demo[A-Za-z0-9-]{1,32}$') {
        $status='Review'; $detail='Invalid fictional metadata'
    } elseif ($row.Approval -cne 'APPROVED') {
        $status='Skipped'; $detail='Demo approval required'
    } elseif ($Apply) {
        try {
            $response = Invoke-DemoPamApi -Method POST -Path '/demo/safes' -Port $Port -Body @{name=$row.Name;owner=$row.Owner;approval=$row.Approval}
            $status=$response.status; $detail='Local mock only'
        } catch { $status='Error'; $detail='Mock API rejected request or was unavailable; review locally' }
    }
    [pscustomobject]@{Safe=$row.Name;Status=$status;Detail=$detail}
}
$result | Format-Table -AutoSize

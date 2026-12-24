<#
.SYNOPSIS
Read-only reporting from the local fictional PAM API.
#>
[CmdletBinding()]
param(
    [ValidateRange(1,65535)][int]$Port=8765,
    [string]$OutputDirectory=(Join-Path $PSScriptRoot '../output')
)
$ErrorActionPreference='Stop'
Import-Module (Join-Path $PSScriptRoot 'Common.psm1') -Force
Assert-DemoPamApi -Port $Port
$safes = Invoke-DemoPamApi -Method GET -Path '/demo/safes' -Port $Port
$accounts = Invoke-DemoPamApi -Method GET -Path '/demo/accounts' -Port $Port
$null=New-Item -ItemType Directory -Path $OutputDirectory -Force
@($safes.items) | Select-Object name,owner,approval | Export-Csv -LiteralPath (Join-Path $OutputDirectory 'demo-safes.csv') -NoTypeInformation -Encoding utf8
@($accounts.items) | Select-Object accountName,target,safe,platform,approval | Export-Csv -LiteralPath (Join-Path $OutputDirectory 'demo-accounts.csv') -NoTypeInformation -Encoding utf8
$accounts.items | Group-Object platform | Select-Object Name,Count | Format-Table -AutoSize
Write-Host ("Demo report exported: {0} Safes, {1} accounts" -f $safes.count,$accounts.count)

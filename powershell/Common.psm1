Set-StrictMode -Version Latest
function Invoke-DemoPamApi {
    [CmdletBinding()]
    param(
        [Parameter(Mandatory)][ValidateSet('GET','POST')][string]$Method,
        [Parameter(Mandatory)][ValidateSet('/health','/demo/safes','/demo/accounts')][string]$Path,
        [ValidateRange(1,65535)][int]$Port = 8765,
        [hashtable]$Body
    )
    $url = "http://127.0.0.1:${Port}$Path"
    $params = @{Uri=$url; Method=$Method; TimeoutSec=10; ErrorAction='Stop'; MaximumRedirection=0; NoProxy=$true}
    if ($Method -eq 'POST') {
        if ($null -eq $Body) { throw 'Request data required.' }
        $params.ContentType = 'application/json'
        $params.Body = ($Body | ConvertTo-Json -Compress)
    }
    Invoke-RestMethod @params
}
function Assert-DemoPamApi {
    param([int]$Port = 8765)
    $response = Invoke-DemoPamApi -Method GET -Path '/health' -Port $Port
    if ($response.environment -ne 'fictional-local-demo' -or $response.status -ne 'ok') {
        throw 'Expected fictional local mock API. No operation performed.'
    }
}
Export-ModuleMember -Function Invoke-DemoPamApi,Assert-DemoPamApi

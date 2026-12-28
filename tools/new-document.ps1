[CmdletBinding()]
param(
    [Parameter(Mandatory, Position=0)][string]$Name,
    [ValidateSet('technical','report','note')][string]$Mode = 'technical',
    [string]$Title, [string]$Author, [string]$Project, [string]$Number,
    [string]$Output
)
$ErrorActionPreference = 'Stop'
$arguments = @((Join-Path $PSScriptRoot 'new_document.py'), '--mode', $Mode.ToLowerInvariant())
foreach ($key in 'Title','Author','Project','Number','Output') {
    if ($PSBoundParameters.ContainsKey($key)) {
        $arguments += "--$($key.ToLowerInvariant())=$($PSBoundParameters[$key])"
    }
}
& python @arguments '--' $Name
if ($LASTEXITCODE -ne 0) { throw "new_document.py failed ($LASTEXITCODE)" }

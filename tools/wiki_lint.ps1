[CmdletBinding()]
param([string]$Root)
$ErrorActionPreference = 'Stop'
if (-not $Root) { $Root = Split-Path -Parent $PSScriptRoot }
& python -B -X utf8 (Join-Path $PSScriptRoot 'index_links.py') $Root
exit $LASTEXITCODE

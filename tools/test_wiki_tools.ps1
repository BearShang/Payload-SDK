[CmdletBinding()]
param()
$ErrorActionPreference = 'Stop'
& python -B -X utf8 (Join-Path $PSScriptRoot 'test_index_links.py')
exit $LASTEXITCODE

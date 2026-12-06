$ErrorActionPreference = 'Stop'
$Python = 'python'  # Use active ufasta; no dependency upgrades
$Device = 'xpu'
& $Python -u (Join-Path $PSScriptRoot 'setup.py') --device $Device
if ($LASTEXITCODE -ne 0) { throw "nanoGPT setup failed ($LASTEXITCODE)" }

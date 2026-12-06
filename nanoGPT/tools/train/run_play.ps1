param(
    [string]$K = '5',  # Integer, '*', or e.g. '25%'
    [switch]$Audit,
    [int]$AuditDepth = 4,
    [int]$AuditTimeout = 1000
)
$ErrorActionPreference = 'Stop'
$Python = 'python'  # Use active ufasta
$Root = (Resolve-Path (Join-Path $PSScriptRoot '../..')).Path
$Player = Join-Path $Root 'src/player.py'
$Assets = Join-Path $Root 'assets/chimera'
$Weights = Join-Path $Assets 'kingpt_chimera_1m-iters.pt'
$Engine = 'C:/Users/pedro/github/Bobby/stockfish/stockfish.exe'
$Device = 'xpu'
$Depth = 8
$Timeout = 250
$Batch = 8
$ReserveMs = 15
$VerifyThreads = 1
$VerifyHash = 16
$PlayerArgs = @(
    '--assets', $Assets, '--weights', $Weights,
    '--engine', $Engine,
    '--device', $Device,
    '--depth', "$Depth", '--k', "$K",
    '--timeout', "$Timeout", '--batch', "$Batch",
    '--reserve-ms', "$ReserveMs",
    '--verify-threads', "$VerifyThreads", '--verify-hash', "$VerifyHash"
)
if ($Audit) { $PlayerArgs += @('--audit', '--audit-depth', "$AuditDepth", '--audit-timeout', "$AuditTimeout") }
& $Python -u $Player @PlayerArgs
if ($LASTEXITCODE -ne 0) { throw "nanoGPT player failed ($LASTEXITCODE)" }

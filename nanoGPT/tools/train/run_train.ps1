# Kraken v0.1.35. Use the active Python environment. No dependency upgrades.
# Usage: .\run_train.ps1 --mon 1 --positions 10000000 --epochs 10
$ErrorActionPreference = 'Stop'
$Python = 'python'
$Root = (Resolve-Path (Join-Path $PSScriptRoot '../..')).Path
$Data = Join-Path $Root 'data'
$env:PYTHONUTF8 = '1'
$env:PYTHONUNBUFFERED = '1'
# Native Python draws directly on the attached Windows console, not a PS pipeline.
$env:KRAKEN_CONSOLE_PROGRESS = '1'
[Console]::OutputEncoding = [System.Text.UTF8Encoding]::new($false)
$OutputEncoding = [Console]::OutputEncoding

# Defaults are strings so decimal separators are independent of Windows locale.
$Cfg = @{
    'mon'='1'; 'positions'='10000000'; 'new-fraction'='0.70'; 'val-fraction'='0.20';
    'seed'='42'; 'device'='xpu'; 'epochs'='10'; 'extend'=''; 'extend-min-lr'=''; 'patience'='2'; 'lr'='3e-4'; 'min-lr'='3e-5';
    'batch'='16'; 'grad-accum'='4'; 'dtype'='bf16'; 'weight-decay'='0.1'; 'clip'='1.0';
    'engine'='C:/Users/pedro/github/Bobby/stockfish/stockfish.exe'; 'k'='10';
    'depth'='10'; 'movetime'='15000'; 'verify-threads'='1'; 'verify-hash'='16'; 'binpack-local'=''
}
for ($i=0; $i -lt $args.Count; $i++) {
    $Token = [string]$args[$i]
    if ($Token -eq '--help' -or $Token -eq '-help') {
        Write-Host 'run_train.ps1 --mon 1..11 [--positions N] [--new-fraction 0.70] [--val-fraction 0.20]'
        Write-Host '  [--extend 15] [--extend-min-lr 1e-5] (MON 9, keep original --epochs)'
        Write-Host '  [--epochs 10] [--patience 2] [--lr 3e-4] [--min-lr 3e-5] [--batch 16] [--grad-accum 4]'
        Write-Host '  [--device xpu] [--dtype bf16|fp32] [--seed 42] [--binpack-local PATH]'
        Write-Host '  [--engine PATH] [--k 10] [--depth 10] [--movetime 15000] [--verify-threads 1] [--verify-hash 16]'
        return
    }
    if ($Token -notmatch '^--?[A-Za-z][A-Za-z0-9-]*$') { throw "Unexpected argument: $Token" }
    $Key = $Token.TrimStart('-').ToLowerInvariant()
    if (-not $Cfg.ContainsKey($Key)) { throw "Unknown option: $Token" }
    $i++
    if ($i -ge $args.Count) { throw "Missing value: $Token" }
    $Cfg[$Key] = [string]$args[$i]
}
$Mon = [int]$Cfg['mon']
if ($Mon -lt 1 -or $Mon -gt 11) { throw 'MON must be between 1 and 11' }
if (-not (Test-Path -LiteralPath $Data)) { New-Item -ItemType Directory -Path $Data -Force | Out-Null }
$Common = @('--positions', $Cfg['positions'], '--new-fraction', $Cfg['new-fraction'], '--val-fraction', $Cfg['val-fraction'], '--seed', $Cfg['seed'])
$Training = @('--device', $Cfg['device'], '--epochs', $Cfg['epochs'], '--patience', $Cfg['patience'], '--lr', $Cfg['lr'], '--min-lr', $Cfg['min-lr'], '--batch', $Cfg['batch'], '--grad-accum', $Cfg['grad-accum'], '--dtype', $Cfg['dtype'], '--weight-decay', $Cfg['weight-decay'], '--clip', $Cfg['clip'])
$Extension = @()
if ($Cfg['extend']) {
    if ($Mon -ne 9) { throw '--extend is only valid with MON 9' }
    $Extension += @('--extend', $Cfg['extend'])
}
if ($Cfg['extend-min-lr']) {
    if (-not $Cfg['extend']) { throw '--extend-min-lr requires --extend' }
    $Extension += @('--extend-min-lr', $Cfg['extend-min-lr'])
}
$Binpack = @()
if ($Cfg['binpack-local']) { $Binpack += @('--binpack-local', $Cfg['binpack-local']) }
$Bench = @('--engine', $Cfg['engine'], '--device', $Cfg['device'], '--k', $Cfg['k'], '--depth', $Cfg['depth'], '--movetime', $Cfg['movetime'], '--verify-threads', $Cfg['verify-threads'], '--verify-hash', $Cfg['verify-hash'])
$Stages = @(
    @{ Name='Verify original assets and environment'; File='preflight.py'; Extra=@('--device', $Cfg['device']) },
    @{ Name='Download both original Chimera training corpora'; File='download_chimera.py'; Extra=@() },
    @{ Name='Recover selected T78 bestmove dataset (BINP shards)'; File='download_binpack.py'; Extra=$Binpack },
    @{ Name='Convert and sample original Chimera'; File='chimera_convert.py'; Extra=@() },
    @{ Name='Convert and sample binpack'; File='binpack_convert.py'; Extra=@() },
    @{ Name='Consolidate and stratified split'; File='consolidate.py'; Extra=@() },
    @{ Name='Audit corpus'; File='corpus_audit.py'; Extra=@() },
    @{ Name='Tokenize original format'; File='prepare.py'; Extra=@() },
    @{ Name='Train / verify / validate Kraken'; File='train.py'; Extra=($Training + $Extension) },
    @{ Name='Compare loss and export best checkpoint'; File='validate.py'; Extra=$Training },
    @{ Name='Bratko-Kopec benchmark, Chimera vs Kraken'; File='benchmark_bk.py'; Extra=$Bench }
)
$Log = Join-Path $Data 'kraken_chain.log'
function Write-StageLog([string]$Message) {
    $Line = ('{0} {1}' -f (Get-Date -Format 'yyyy-MM-ddTHH:mm:sszzz'), $Message)
    Add-Content -LiteralPath $Log -Value $Line -Encoding UTF8
    Write-Host $Line
}
Write-StageLog "KRAKEN v0.1.37 MON=$Mon positions=$($Cfg['positions']) new=$($Cfg['new-fraction']) validation=$($Cfg['val-fraction'])"
for ($n=$Mon; $n -le $Stages.Count; $n++) {
    $Stage = $Stages[$n-1]
    Write-StageLog "MON=$n/$($Stages.Count) START $($Stage.Name)"
    $Program = Join-Path $PSScriptRoot $Stage.File
    $CommandArgs = @('-u', $Program) + $Common + @($Stage.Extra)
    & $Python @CommandArgs
    $Code = $LASTEXITCODE
    if ($Code -ne 0) {
        Write-StageLog "MON=$n FAILED exit=$Code; chain halted"
        exit $Code
    }
    Write-StageLog "MON=$n OK"
}
Write-StageLog 'KRAKEN trainchain completed. Chimera remains the default; no automatic promotion.'

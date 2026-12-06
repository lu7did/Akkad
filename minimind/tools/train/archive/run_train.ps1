# MiniMind positional SFT pipeline v0.1.10. Invoke: .\run_train.ps1 --mon 1 [--clean]
$ErrorActionPreference = 'Stop'
$mon = 0
$clean = $false
$seenMon = $false
for ($i = 0; $i -lt $args.Count; $i++) {
    switch -Exact ($args[$i]) {
        { $_ -in @('--mon','-mon') } {
            if ($seenMon -or $i + 1 -ge $args.Count) { throw 'Invalid --mon' }
            $i++
            if (-not [int]::TryParse([string]$args[$i], [ref]$mon)) { throw 'Invalid --mon' }
            $seenMon = $true
        }
        '--clean' { if ($clean) { throw 'Duplicate --clean' }; $clean = $true }
        default { throw "Unknown argument: $($args[$i])" }
    }
}
if (-not $seenMon -or $mon -lt 1 -or $mon -gt 5) { throw 'Usage: run_train.ps1 --mon 1..5 [--clean]' }
if ($clean -and $mon -gt 3) { throw '--clean requires a training step' }
# Configuration (edit here). Source and Stockfish paths preserved from v0.1.5.
$Root = (Resolve-Path (Join-Path $PSScriptRoot '../..')).Path
$Python = 'python'
$Zst = Join-Path $Root 'assets/lichess_db_standard_rated_2013-01.pgn.zst'
$PgnJson = Join-Path $Root 'assets/lichess.jsonl' # new schema; do not use legacy lichess.jsonl
$TrainInput = $PgnJson
$Tokenizer = Join-Path $Root 'assets/chess_tokenizer'
$Checkpoints = Join-Path $Root 'assets/checkpoints_sft' # legacy checkpoints are incompatible
$TrainWeights = '' # optional v0.1.9 SFT weights; default: checkpoints_sft/best.pt
$TrainResume = '' # optional SFT checkpoint; same dataset/tokenizer/schedule
$Engine = 'C:/Users/pedro/github/Bobby/stockfish/stockfish.exe'
$AuditPgn = Join-Path $Root 'data/audit_sft.pgn'
$BKJson = Join-Path $Root 'data/bratko_kopec_sft.json'
$MinPlies = 10 # prepare.py enforces Elo > 2000 when known
$Validation = 20
$Subset = 200000 # maximum randomly selected positions before TRAIN/VALID split
$Epoch = 10
$LR = '0.0003'
$LRMin = '0.00001'
$Batch = 32
$AccumulationSteps = 4
$EvalSample = 128
$CPDepth = 12
$Seed = 42
$SubsetSeed = $Seed # change to sample other records without changing the FEN split
#$Device = 'auto'
$Device = 'xpu'
$Games = 20
$Elo = 1350
$MoveTime = 50
$Temperature = '0.2'
$BKMoveTime = 5000
$BKMultiPV = 1
$env:PYTHONUTF8 = '1'
$env:PYTHONIOENCODING = 'utf-8'
function Ensure-PythonPackage([string]$Module, [string]$Package) {
    $probe = @'
import importlib, sys
try:
    importlib.import_module(sys.argv[1])
except Exception:
    sys.exit(1)
'@
    & $Python -c $probe $Module
    if ($LASTEXITCODE -eq 0) { return }
    Write-Host "MON=$script:mon Installing missing $Package"
    & $Python -m pip --version
    if ($LASTEXITCODE -ne 0) {
        & $Python -m ensurepip --upgrade
        if ($LASTEXITCODE -ne 0) { throw 'Cannot initialize pip' }
    }
    & $Python -m pip install --disable-pip-version-check $Package
    if ($LASTEXITCODE -ne 0) { throw "Dependency installation failed: $Package" }
    & $Python -c "import $Module"
    if ($LASTEXITCODE -ne 0) { throw "Dependency still unavailable: $Module" }
}
function Ensure-SFTDependencies {
    Ensure-PythonPackage 'chess' 'python-chess'
    Ensure-PythonPackage 'tokenizers' 'tokenizers'
    Ensure-PythonPackage 'transformers' 'transformers'
    & $Python -c 'import torch'
    if ($LASTEXITCODE -ne 0) { throw 'PyTorch unavailable. Install the version for your CPU/GPU/XPU manually; it will not be replaced automatically.' }
}
function Invoke-Step([string]$Script, [string[]]$Arguments) {
    Write-Host "MON=$script:mon $Script"
    & $Python (Join-Path $PSScriptRoot $Script) @Arguments
    if ($LASTEXITCODE -ne 0) { throw "MON=$script:mon failed (exit $LASTEXITCODE)" }
    $script:mon++
}
if ($mon -eq 1) {
    Ensure-PythonPackage 'chess' 'python-chess'
    Ensure-PythonPackage 'zstandard' 'zstandard'
    Invoke-Step 'prepare.py' @('--in',$Zst,'--out',$PgnJson,'--movemin',$MinPlies,'--seed',$Seed)
}
if ($mon -eq 2) {
    Ensure-SFTDependencies
    Invoke-Step 'crear_tokenizador_ajedrez.py' @('--out',$Tokenizer)
}
if ($mon -eq 3) {
    Ensure-SFTDependencies
    $trainArgs = @('--in',$TrainInput,'--out',$Checkpoints,'--tokenizer',$Tokenizer,'--validation',$Validation,'--subset',$Subset,'--subset-seed',$SubsetSeed,'--epoch',$Epoch,'--lr',$LR,'--lrmin',$LRMin,'--batch',$Batch,'--accumulation',$AccumulationSteps,'--eval-sample',$EvalSample,'--seed',$Seed,'--device',$Device)
    if ($clean) { $trainArgs += '--clean' }
    elseif ($TrainWeights -and $TrainResume) { throw 'TrainWeights and TrainResume are mutually exclusive' }
    elseif ($TrainResume) { $trainArgs += @('--resume',$TrainResume) }
    elseif ($TrainWeights) { $trainArgs += @('--weights',$TrainWeights) }
    Invoke-Step 'train_sft.py' $trainArgs
}
if ($mon -eq 4) {
    Ensure-SFTDependencies
    Invoke-Step 'audit.py' @('--weights',(Join-Path $Checkpoints 'best.pt'),'--tokenizer',$Tokenizer,'--engine',$Engine,'--games',$Games,'--elo',$Elo,'--movetime',$MoveTime,'--temperature',$Temperature,'--out',$AuditPgn,'--seed',$Seed,'--device',$Device,'--in',$TrainInput,'--validation',$Validation,'--subset',$Subset,'--subset-seed',$SubsetSeed,'--sample',$EvalSample,'--cp-depth',$CPDepth)
}
if ($mon -eq 5) {
    Ensure-SFTDependencies
    Invoke-Step '../../src/uci-test.py' @('--weights',(Join-Path $Checkpoints 'best.pt'),'--tokenizer',$Tokenizer,'--device',$Device,'--movetime',$BKMoveTime,'--multipv',$BKMultiPV,'--temperature',0,'--json',$BKJson)
}
Write-Host "Pipeline completed MON=$mon"

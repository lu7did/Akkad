# MiniMind-RAG residual v0.1.21 - reuse pilot, Windows PowerShell 5.1 / 7
# .\run_train_RAG_residual.ps1 --mon 6 [--clean]
$ErrorActionPreference = 'Stop'
# ===== Editable configuration, isolated from the existing pipeline =====
$Root = (Resolve-Path (Join-Path $PSScriptRoot '../..')).Path
$Python = 'python'
$Engine = 'C:/Users/pedro/github/Bobby/stockfish/stockfish.exe'
$Train = Join-Path $Root 'assets/rag_train.jsonl'
$Validate = Join-Path $Root 'assets/rag_validate.jsonl'
$Audit = Join-Path $Root 'assets/rag_audit.jsonl'
$Tokenizer = Join-Path $Root 'assets/rag_tokenizer'
$Checkpoints = Join-Path $Root 'assets/checkpoints/rag_residual'
$Data = Join-Path $Root 'data'
$TrainCache = '' # Auto-resolve old cache by exact key, or unique matching FEN set
$ValidateCache = ''
$Weights = '' # Residual checkpoint only; otherwise use residual best.pt if present
$Depth = 8
$Timeout = 10000
$K = 5
$Device = 'xpu'
$Seed = 42
$Epoch = 10
$LR = '0.0003'
$LRMin = '0.00001'
$Patience = 2
$Batch = 4 # Positions per forward; up to K sequences each
$EffectiveBatch = 32 # gradient accumulation
$AuditReport = Join-Path $Data 'RAG_residual_audit_pipeline.json'
$BKReport = Join-Path $Data 'RAG_residual_BK_pipeline.json'
$UciReport = Join-Path $Data 'RAG_residual_BK_UCI_pipeline.json'
$UciMoveTime = 5000
# ====================================================================
$MON = 6
$Clean = $false
$SeenMon = $false
for ($i=0; $i -lt $args.Count; $i++) {
    switch -Exact ([string]$args[$i]) {
        { $_ -in @('--mon','-mon') } {
            if ($SeenMon -or $i+1 -ge $args.Count) { throw 'Invalid --mon' }
            $i++
            if (-not [int]::TryParse([string]$args[$i], [ref]$MON)) { throw 'Invalid --mon' }
            $SeenMon = $true
        }
        '--clean' { if ($Clean) { throw 'Duplicate --clean' }; $Clean = $true }
        default { throw "Unknown argument: $($args[$i])" }
    }
}
if ($MON -lt 6 -or $MON -gt 8) { throw 'Use --mon 6, 7 or 8 (reuse existing dataset)' }
if ($Clean -and $MON -ne 6) { throw '--clean requires MON=6' }
$env:PYTHONUTF8 = '1'
$env:PYTHONIOENCODING = 'utf-8'
$Best = Join-Path $Checkpoints 'best.pt'
$Common = @('--engine',$Engine,'--tokenizer',$Tokenizer,'--device',$Device,'--depth',$Depth,'--timeout',$Timeout,'--k',$K,'--batch',$Batch,'--seed',$Seed)
function Require-File([string]$Path) {
    if (-not (Test-Path -LiteralPath $Path -PathType Leaf)) { throw "Missing file: $Path" }
}
function Invoke-Program([string]$Script,[string[]]$Arguments) {
    $Program = Join-Path $PSScriptRoot $Script
    Require-File $Program
    Write-Host "MON=$script:MON $Script"
    & $Python $Program @Arguments
    if ($LASTEXITCODE -ne 0) { throw "MON=$script:MON failed ($LASTEXITCODE); restart with --mon $script:MON" }
}
Push-Location -LiteralPath $PSScriptRoot
try {
    Require-File $Engine
    Require-File (Join-Path $Tokenizer 'tokenizer.json')
    # No automatic installation or upgrade of the user's Torch/XPU stack.
    & $Python -c 'import torch, chess, transformers, tokenizers'
    if ($LASTEXITCODE -ne 0) { throw 'Missing Python dependencies' }
    New-Item -ItemType Directory -Path $Data -Force | Out-Null
    if ($MON -eq 6) {
        Require-File $Train; Require-File $Validate; Require-File $Audit
        # Archive only residual weights, never legacy weights, dataset, or retrieval cache.
        $CheckpointFull = [IO.Path]::GetFullPath($Checkpoints)
        $LegacyFull = [IO.Path]::GetFullPath((Join-Path $Root 'assets/checkpoints/rag'))
        if ($CheckpointFull.TrimEnd([char[]]@('\','/')) -ieq $LegacyFull.TrimEnd([char[]]@('\','/'))) { throw 'Residual checkpoint path must differ from legacy rag directory' }
        if ($Clean) {
            $Archive = Join-Path $Data ('RAG_residual_clean_' + (Get-Date -Format 'yyyyMMdd_HHmmss_fff') + '_' + [guid]::NewGuid().ToString('N').Substring(0,8))
            foreach ($Name in @('best.pt','last.pt','initial.pt')) {
                $Old = Join-Path $Checkpoints $Name
                if (Test-Path -LiteralPath $Old -PathType Leaf) {
                    New-Item -ItemType Directory -Path $Archive -Force | Out-Null
                    Move-Item -LiteralPath $Old -Destination (Join-Path $Archive $Name)
                }
            }
        }
        $TrainArgs = $Common + @('--train',$Train,'--validate',$Validate,'--audit',$Audit,'--checkpoints',$Checkpoints,'--epoch',$Epoch,'--lr',$LR,'--lrmin',$LRMin,'--patience',$Patience,'--effective-batch',$EffectiveBatch)
        if ($TrainCache) { Require-File $TrainCache; $TrainArgs += @('--train-cache',$TrainCache) }
        if ($ValidateCache) { Require-File $ValidateCache; $TrainArgs += @('--validate-cache',$ValidateCache) }
        if (-not $Clean) {
            if ($Weights) { Require-File $Weights; $TrainArgs += @('--weights',$Weights) }
            elseif (Test-Path -LiteralPath $Best -PathType Leaf) { $TrainArgs += @('--weights',$Best) }
        }
        Invoke-Program 'RAG_residual_train.py' $TrainArgs
        $MON++
    }
    if ($MON -eq 7) {
        Require-File $Audit; Require-File $Best
        Invoke-Program 'RAG_residual_audit.py' ($Common + @('--audit',$Audit,'--weights',$Best,'--out',$AuditReport))
        $MON++
    }
    if ($MON -eq 8) {
        Require-File $Best
        Invoke-Program 'RAG_residual_audit.py' ($Common + @('--bk','--weights',$Best,'--out',$BKReport))
        # Independent process: previous GPU allocation is released before real UCI test.
        Invoke-Program 'RAG_Bratko-Kopec.py' @('--weights',$Best,'--engine',$Engine,'--tokenizer',$Tokenizer,'--device',$Device,'--depth',$Depth,'--timeout',$Timeout,'--movetime',$UciMoveTime,'--k',$K,'--out',$UciReport)
        $MON++
    }
    Write-Host "Residual pipeline completed MON=$MON"
} catch {
    [Console]::Error.WriteLine("Residual pipeline stopped MON=$MON : $($_.Exception.Message)")
    exit 1
} finally { Pop-Location }

# MiniMind-RAG diagnostic v0.1.20 (PowerShell 5.1 / 7)
# Does NOT invoke run_train_RAG.ps1, install packages, clean, or train production weights.
$ErrorActionPreference = 'Stop'
# ===== Editable settings (same values as TRAIN, not TEACH or PLAY) =====
$Root = (Resolve-Path (Join-Path $PSScriptRoot '../..')).Path
$Python = 'python'
$Engine = 'C:/Users/pedro/github/Bobby/stockfish/stockfish.exe'
$Train = Join-Path $Root 'assets/rag_train.jsonl'
$Validate = Join-Path $Root 'assets/rag_validate.jsonl'
$Audit = Join-Path $Root 'assets/rag_audit.jsonl'
$Weights = Join-Path $Root 'assets/checkpoints/rag/best.pt'
$Tokenizer = Join-Path $Root 'assets/rag_tokenizer'
$Device = 'xpu'
$Depth = 8
$Timeout = 10000
$K = 5
$Batch = 32
$Seed = 42
$LR = '0.0003'
$MemorySample = 128
$Steps = 400
# ====================================================================
$env:PYTHONUTF8 = '1'
$env:PYTHONIOENCODING = 'utf-8'
$Script = Join-Path $PSScriptRoot 'RAG_diagnose.py'
$DiagnosticArgs = @('--train',$Train,'--validate',$Validate,'--audit',$Audit,'--weights',$Weights,'--tokenizer',$Tokenizer,'--engine',$Engine,'--device',$Device,'--depth',$Depth,'--timeout',$Timeout,'--k',$K,'--batch',$Batch,'--seed',$Seed,'--lr',$LR,'--memory-sample',$MemorySample,'--steps',$Steps)
# Additional explicit arguments are forwarded; argparse uses the last value.
& $Python $Script @DiagnosticArgs @args
$Code = $LASTEXITCODE
if ($Code -ne 0) { Write-Host "Diagnostic interrupted or incomplete (exit=$Code). Review the JSON report under data/." }
exit $Code

# MiniMind-RAG pipeline v0.1.19 (Windows PowerShell 5.1 / PowerShell 7)
# Usage: .\run_train_RAG.ps1 --mon 1 [--clean]
$ErrorActionPreference = 'Stop'

# ==================== EDITABLE CONFIGURATION ====================
$Root = (Resolve-Path (Join-Path $PSScriptRoot '../..')).Path
$Python = 'python'
$Engine = 'C:/Users/pedro/github/Bobby/stockfish/stockfish.exe'
$Master = Join-Path $Root 'assets/lichess.jsonl'
$Extracted = Join-Path $Root 'assets/rag_extract.jsonl'
$Prepared = Join-Path $Root 'assets/rag_pilot.jsonl'
$Train = Join-Path $Root 'assets/rag_train.jsonl'
$Validate = Join-Path $Root 'assets/rag_validate.jsonl'
$Audit = Join-Path $Root 'assets/rag_audit.jsonl'
$Tokenizer = Join-Path $Root 'assets/rag_tokenizer'
$Checkpoints = Join-Path $Root 'assets/checkpoints/rag'
$Weights = '' # Optional initial weights; otherwise use best.pt if present
$Configure = Join-Path $Root 'etc/retriever.json' # Empty = CLI local Stockfish
$Data = Join-Path $Root 'data'
$ExtractCount = 100000
$Presample = 1000000
$Balance = '0.5'
$PrepareCount = 10000
$SplitCount = 10000
$PctTrain = 70
$PctValidate = 20
$PctAudit = 10
$ExtractSeed = 42
$PrepareSeed = 43
$SplitSeed = 42
$TrainSeed = 42
$TeacherDepth = 14
$TeacherTimeout = 10000
$TeacherK = 5
$TeacherThreads = 4
$TeacherHash = 128
$TeacherWorkers = 2
$TeacherFlush = 25
$TrainDepth = 8
$TrainTimeout = 10000
$TrainK = 5
$Epoch = 10
$LR = '0.0003'
$LRMin = '0.00001'
$Patience = 2
$Batch = 32
$Device = 'xpu'
$PlayDepth = 8
$PlayTimeout = 5000
$PlayK = 5
$AuditMoveTime = 5000
$BKMoveTime = 5000
$UCITimeout = 60
$ReferenceEngine = '' # Optional independent reference Stockfish
$ReferenceDepth = 18
$ReferenceTimeout = 20000
$AuditReport = Join-Path $Data 'RAG_audit_pipeline.json'
$BKReport = Join-Path $Data 'RAG_Bratko-Kopec_pipeline.json'
$AutoInstallDependencies = $true # Never installs/replaces torch
# ================================================================

$MON = 0
$Clean = $false
$SeenMon = $false
for ($i = 0; $i -lt $args.Count; $i++) {
    switch -Exact ([string]$args[$i]) {
        { $_ -in @('--mon','-mon') } {
            if ($SeenMon -or $i + 1 -ge $args.Count) { throw 'Invalid --mon' }
            $i++
            if (-not [int]::TryParse([string]$args[$i], [ref]$MON)) { throw 'Invalid --mon' }
            $SeenMon = $true
        }
        '--clean' { if ($Clean) { throw 'Duplicate --clean' }; $Clean = $true }
        default { throw "Unknown argument: $($args[$i])" }
    }
}
if (-not $SeenMon -or $MON -lt 1 -or $MON -gt 8) { throw 'Usage: run_train_RAG.ps1 --mon 1..8 [--clean]' }
if ($Clean -and $MON -gt 6) { throw '--clean requires starting at MON 1..6; audit does not train' }
if ($PctTrain -lt 0 -or $PctValidate -lt 0 -or $PctAudit -lt 0 -or ($PctTrain + $PctValidate + $PctAudit) -ne 100) { throw 'Split percentages must be nonnegative and sum to 100' }
if ($ExtractCount -lt 1 -or $PrepareCount -lt 1 -or $SplitCount -lt 1 -or $Presample -lt $ExtractCount -or $PrepareCount -gt $ExtractCount -or $SplitCount -gt $PrepareCount) { throw 'Invalid sample sizes' }
if ($PctTrain -eq 0 -or $PctValidate -eq 0 -or $PctAudit -eq 0) { throw 'Complete pipeline requires nonempty train, validate and audit sets' }
$env:PYTHONUTF8 = '1'
$env:PYTHONIOENCODING = 'utf-8'
$Best = Join-Path $Checkpoints 'best.pt'
$Last = Join-Path $Checkpoints 'last.pt'
$Archive = Join-Path $Data ('RAG_clean_' + (Get-Date -Format 'yyyyMMdd_HHmmss_fff') + '_' + [guid]::NewGuid().ToString('N').Substring(0,8))

function Require-File([string]$Path) {
    if (-not (Test-Path -LiteralPath $Path -PathType Leaf)) { throw "Missing file: $Path" }
}
function Ensure-Package([string]$Module,[string]$Package) {
    & $Python -c "import $Module"
    if ($LASTEXITCODE -eq 0) { return }
    if (-not $AutoInstallDependencies -or $Module -eq 'torch') { throw "Missing or broken Python dependency: $Module (install manually)" }
    & $Python -m pip install --disable-pip-version-check $Package
    if ($LASTEXITCODE -ne 0) { throw "Installation failed: $Package" }
    & $Python -c "import $Module"
    if ($LASTEXITCODE -ne 0) { throw "Import failed: $Module" }
}
function Ensure-ModelDependencies {
    Ensure-Package 'torch' 'torch'
    Ensure-Package 'chess' 'python-chess'
    Ensure-Package 'tokenizers' 'tokenizers'
    Ensure-Package 'transformers' 'transformers'
}
function Save-OldFile([string]$Path,[string]$Group) {
    if (Test-Path -LiteralPath $Path -PathType Leaf) {
        $Target = Join-Path $Archive $Group
        New-Item -ItemType Directory -Path $Target -Force | Out-Null
        Move-Item -LiteralPath $Path -Destination (Join-Path $Target (Split-Path $Path -Leaf)) -ErrorAction Stop
        Write-Host "Archived: $Path -> $Target"
    }
}
function Invoke-Step([string]$Script,[string[]]$Arguments) {
    $Program = Join-Path $PSScriptRoot $Script
    Require-File $Program
    Write-Host "MON=$script:MON $Script"
    & $Python $Program @Arguments
    $Code = $LASTEXITCODE
    if ($Code -ne 0) { throw "MON=$script:MON failed ($Code). Restart with --mon $script:MON" }
    $script:MON++
}
function Get-PlayArguments([int]$MoveTime) {
    $Result = @('--weights',$Best,'--engine',$Engine,'--tokenizer',$Tokenizer,'--device',$Device,'--depth',$PlayDepth,'--timeout',$PlayTimeout,'--movetime',$MoveTime,'--k',$PlayK,'--uci-timeout',$UCITimeout)
    if ($Configure) { Require-File $Configure; $Result += @('--configure',$Configure) }
    return $Result
}

Push-Location -LiteralPath $PSScriptRoot
try {
    New-Item -ItemType Directory -Path $Data -Force | Out-Null
    if ($MON -eq 1) {
        Require-File $Master
        Ensure-Package 'chess' 'python-chess'
        Invoke-Step 'RAG_extract.py' @('--in',$Master,'--out',$Extracted,'--extract',$ExtractCount,'--presample',$Presample,'--balance',$Balance,'--seed',$ExtractSeed)
    }
    if ($MON -eq 2) {
        Require-File $Extracted
        Ensure-Package 'chess' 'python-chess'
        Invoke-Step 'RAG_prepare.py' @('--in',$Extracted,'--out',$Prepared,'--sample',$PrepareCount,'--seed',$PrepareSeed)
    }
    if ($MON -eq 3) {
        Require-File $Prepared
        Ensure-Package 'chess' 'python-chess'
        Require-File $Engine
        $TeachArgs = @('--in',$Prepared,'--engine',$Engine,'--depth',$TeacherDepth,'--timeout',$TeacherTimeout,'--k',$TeacherK,'--threads',$TeacherThreads,'--hash',$TeacherHash,'--workers',$TeacherWorkers,'--flush',$TeacherFlush)
        if ($Clean) {
            # Same journal identity as RAG_teach.py; never touch unrelated journals.
            $Journal = & $Python -c "import hashlib,sys; from pathlib import Path; print('RAG_teach_'+hashlib.sha256(str(Path(sys.argv[1]).resolve()).encode()).hexdigest()[:16]+'.resume.jsonl')" $Prepared
            if ($LASTEXITCODE -ne 0) { throw 'Could not resolve teacher journal' }
            Save-OldFile (Join-Path $Data $Journal) 'teacher'
            $TeachArgs += '--override'
        } else { $TeachArgs += '--resume' }
        Invoke-Step 'RAG_teach.py' $TeachArgs
    }
    if ($MON -eq 4) {
        Require-File $Prepared
        Ensure-Package 'chess' 'python-chess'
        Invoke-Step 'RAG_split.py' @('--in',$Prepared,'--sample',$SplitCount,'--train',$Train,'--validate',$Validate,'--audit',$Audit,'--pct_train',$PctTrain,'--pct_validate',$PctValidate,'--pct_audit',$PctAudit,'--seed',$SplitSeed)
    }
    if ($MON -eq 5) {
        Ensure-Package 'tokenizers' 'tokenizers'
        Ensure-Package 'transformers' 'transformers'
        Ensure-Package 'torch' 'torch'
        Invoke-Step 'RAG_tokenizer.py' @('--out',$Tokenizer)
    }
    if ($MON -eq 6) {
        Require-File $Train
        Require-File $Validate
        Require-File $Engine
        Require-File (Join-Path $Tokenizer 'tokenizer.json')
        Ensure-ModelDependencies
        $TrainArgs = @('--train',$Train,'--validate',$Validate,'--engine',$Engine,'--checkpoints',$Checkpoints,'--tokenizer',$Tokenizer,'--epoch',$Epoch,'--lr',$LR,'--lrmin',$LRMin,'--patience',$Patience,'--batch',$Batch,'--seed',$TrainSeed,'--device',$Device,'--depth',$TrainDepth,'--timeout',$TrainTimeout,'--k',$TrainK)
        if ($Clean) {
            Save-OldFile $Best 'checkpoints'
            Save-OldFile $Last 'checkpoints'
            # All RAG retrieval caches are archived, not deleted; SFT caches untouched.
            Get-ChildItem -LiteralPath $Data -Filter 'RAG_retrieval_*.jsonl' -File | ForEach-Object { Save-OldFile $_.FullName 'retrieval' }
        } elseif ($Weights) {
            Require-File $Weights
            $TrainArgs += @('--weights',$Weights)
        } elseif (Test-Path -LiteralPath $Best -PathType Leaf) {
            $TrainArgs += @('--weights',$Best)
        }
        Invoke-Step 'RAG_trainer.py' $TrainArgs
    }
    if ($MON -eq 7) {
        Require-File $Audit
        Require-File $Best
        Require-File $Engine
        Ensure-ModelDependencies
        $AuditArgs = @('--Audit',$Audit,'--out',$AuditReport) + @(Get-PlayArguments $AuditMoveTime)
        if ($ReferenceEngine) {
            Require-File $ReferenceEngine
            $AuditArgs += @('--reference-engine',$ReferenceEngine,'--reference-depth',$ReferenceDepth,'--reference-timeout',$ReferenceTimeout)
        }
        Invoke-Step 'RAG_audit.py' $AuditArgs
    }
    if ($MON -eq 8) {
        Require-File $Best
        Require-File $Engine
        Ensure-ModelDependencies
        $BKArgs = @('--out',$BKReport) + @(Get-PlayArguments $BKMoveTime)
        Invoke-Step 'RAG_Bratko-Kopec.py' $BKArgs
    }
    Write-Host "Pipeline completed MON=$MON"
} catch {
    [Console]::Error.WriteLine("Pipeline stopped MON=$MON : $($_.Exception.Message)")
    exit 1
} finally { Pop-Location }

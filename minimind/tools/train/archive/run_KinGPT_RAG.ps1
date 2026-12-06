# KinGPT-RAG v0.1.22. No pip installation, no Teacher, no training.
# From miniMind/tools/train: .\run_KinGPT_RAG.ps1 [--mon 1|2|3|4|5]
$ErrorActionPreference = 'Stop'
# ===== All editable settings =====
$Root = (Resolve-Path (Join-Path $PSScriptRoot '../..')).Path
$Python = 'python'
$Engine = 'C:/Users/pedro/github/Bobby/stockfish/stockfish.exe'
$Assets = Join-Path $Root 'assets/kingpt'
$Validate = Join-Path $Root 'assets/rag_validate.jsonl'
$Audit = Join-Path $Root 'assets/rag_audit.jsonl'
$ValidateCache = '' # automatic lookup; explicit override if ambiguous
$AuditCache = ''
$Device = 'xpu'
$Batch = 8
$Depth = 8
$Timeout = 10000
$K = 5
$Temperature = 100 # cp / temperature, external softmax prior
$Seed = 42
$TimingN = 32
$ReferenceLimit = 0 # full published puzzle sample; nonzero for limited smoke test
$ReferenceReport = Join-Path $Root 'data/KinGPT_reference.json'
$Report = Join-Path $Root 'data/KinGPT_compare.json'
# =================================
$MON = 1
if ($args.Count -gt 0) {
    if ($args.Count -ne 2 -or $args[0] -notin @('--mon','-mon') -or -not [int]::TryParse([string]$args[1],[ref]$MON)) { throw 'Usage: run_KinGPT_RAG.ps1 [--mon 1..5]' }
}
if ($MON -lt 1 -or $MON -gt 5) { throw 'Use --mon 1..5' }
$env:PYTHONUTF8 = '1'
$env:PYTHONIOENCODING = 'utf-8'
$Common = @('--assets',$Assets,'--device',$Device,'--batch',$Batch,'--engine',$Engine,'--depth',$Depth,'--timeout',$Timeout,'--k',$K,'--temperature',$Temperature,'--seed',$Seed,'--validate',$Validate,'--audit',$Audit,'--timing-n',$TimingN)
if ($ValidateCache) { $Common += @('--validate-cache',$ValidateCache) }
if ($AuditCache) { $Common += @('--audit-cache',$AuditCache) }
function Invoke-KinGPT([string]$Script,[string[]]$Arguments) {
    Write-Host "MON=$script:MON $Script"
    & $Python (Join-Path $PSScriptRoot $Script) @Arguments
    if ($LASTEXITCODE -ne 0) { throw "MON=$script:MON failed ($LASTEXITCODE); resume --mon $script:MON after correcting the reported issue" }
}
Push-Location -LiteralPath $PSScriptRoot
try {
    if ($MON -eq 1) {
        Invoke-KinGPT 'KinGPT_setup.py' @('--assets',$Assets,'--device',$Device,'--preflight-only')
        $MON++
    }
    if ($MON -eq 2) {
        Invoke-KinGPT 'KinGPT_setup.py' @('--assets',$Assets,'--device',$Device)
        $MON++
    }
    if ($MON -eq 3) {
        Invoke-KinGPT 'KinGPT_bench.py' ($Common + @('--stage','reference','--reference-limit',$ReferenceLimit,'--out',$ReferenceReport))
        $MON++
    }
    if ($MON -eq 4) {
        if (-not (Test-Path -LiteralPath $ReferenceReport)) { throw 'Missing reference report; run MON=3' }
        $Ref = Get-Content -Raw -LiteralPath $ReferenceReport | ConvertFrom-Json
        if (-not $Ref.complete -or -not $Ref.reference.gate.passed) { throw 'Positive control not passed; run MON=3' }
        Invoke-KinGPT 'KinGPT_bench.py' ($Common + @('--stage','compare','--out',$Report))
        $MON++
    }
    if ($MON -eq 5) {
        Invoke-KinGPT 'KinGPT_bench.py' ($Common + @('--stage','uci','--out',$Report))
        $MON++
    }
    Write-Host "MON=$MON Done. Reports: $ReferenceReport ; $Report"
} finally { Pop-Location }

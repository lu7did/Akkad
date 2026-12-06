# KinGPT-RAG v0.1.24. No training, no new Teacher evaluations, no pip installation.
$ErrorActionPreference = 'Stop'
# ===== All editable settings =====
$Root = (Resolve-Path (Join-Path $PSScriptRoot '../..')).Path
$Python = 'python'
$Engine = 'C:/Users/pedro/github/Bobby/stockfish/stockfish.exe'
$Assets = Join-Path $Root 'assets/kingpt'
$Validate = Join-Path $Root 'assets/rag_validate.jsonl'
$Audit = Join-Path $Root 'assets/rag_audit.jsonl'
$ValidateCache = ''
$AuditCache = ''
$Device = 'xpu'
$Batch = 8
$Depth = 8
$Timeout = 10000 # original v22 cache identity; NOT per-move budget
$K = 5
$LLMK = 5
$BeamWidth = 16
$Seed = 42
$Probes = 32
$AuditN = 256 # live sample; offline coverage uses all 3024 positions
$Budget = 250 # same requested wall budget for every live arm, milliseconds
$Reserve = 15
$RetrieveFraction = 0.4
$Threads = 1
$HashMB = 16
$Prior = Join-Path $Root 'data/KinGPT_compare.json'
$Reference = Join-Path $Root 'data/KinGPT_reference.json'
$Baseline = Join-Path $Root 'data/KinGPT_augment.json'
$Report = Join-Path $Root 'data/KinGPT_augment_v24.json'
# =================================
$MON = 1
if ($args.Count -gt 0) {
    if ($args.Count -ne 2 -or $args[0] -notin @('--mon','-mon') -or -not [int]::TryParse([string]$args[1],[ref]$MON)) { throw 'Usage: run_KinGPT_augment_v24.ps1 [--mon 1|2]' }
}
if ($MON -lt 1 -or $MON -gt 2) { throw 'Use --mon 1 or 2' }
$env:PYTHONUTF8 = '1'
$env:PYTHONIOENCODING = 'utf-8'
$Fraction = $RetrieveFraction.ToString([System.Globalization.CultureInfo]::InvariantCulture)
$Common = @('--assets',$Assets,'--device',$Device,'--batch',$Batch,'--engine',$Engine,'--depth',$Depth,'--timeout',$Timeout,'--k',$K,'--llm-k',$LLMK,'--beam-width',$BeamWidth,'--seed',$Seed,'--probes',$Probes,'--audit-n',$AuditN,'--budget',$Budget,'--reserve-ms',$Reserve,'--retrieve-fraction',$Fraction,'--threads',$Threads,'--hash-mb',$HashMB,'--validate',$Validate,'--audit',$Audit,'--prior',$Prior,'--reference',$Reference,'--baseline',$Baseline,'--out',$Report)
if ($ValidateCache) { $Common += @('--validate-cache',$ValidateCache) }
if ($AuditCache) { $Common += @('--audit-cache',$AuditCache) }
function Invoke-Augment([string]$Script,[string[]]$Arguments) {
    Write-Host "MON=$script:MON $Script"
    & $Python (Join-Path $PSScriptRoot $Script) @Arguments
    if ($LASTEXITCODE -ne 0) { throw "MON=$script:MON failed ($LASTEXITCODE); rerun --mon $script:MON after correcting reported issue" }
}
Push-Location -LiteralPath $PSScriptRoot
try {
    if ($MON -eq 1) {
        Invoke-Augment 'KinGPT_setup.py' @('--assets',$Assets,'--device',$Device,'--preflight-only')
        Invoke-Augment 'test_KinGPT_RAG.py' @()
        Invoke-Augment 'test_KinGPT_augment.py' @()
        Invoke-Augment 'test_KinGPT_v24.py' @()
        Invoke-Augment 'KinGPT_augment_v24_bench.py' ($Common + @('--stage','compare'))
        $MON++
    }
    if ($MON -eq 2) {
        Invoke-Augment 'KinGPT_augment_v24_bench.py' ($Common + @('--stage','uci'))
        $MON++
    }
    Write-Host "MON=$MON Done. Report: $Report"
} finally { Pop-Location }

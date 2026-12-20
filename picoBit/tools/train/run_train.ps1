# picoBit training chain v0.1.45 — MON 1 train, MON 2..6 export, MON 7 compare.
# Training options remain those of train.py; recovery/extension arguments are unchanged.
$ErrorActionPreference = 'Stop'
$trainer = Join-Path $PSScriptRoot 'train.py'
$quantizer = Join-Path $PSScriptRoot 'quantization_batch.py'
$root = (Resolve-Path (Join-Path $PSScriptRoot '../..')).Path
$cfg = @{ mon='1'; to='7'; run=''; 'baseline-tolerance'='0.01' }
$trainingArgs = @()
for ($i=0; $i -lt $args.Count; $i++) {
    $token = [string]$args[$i]
    if ($token -eq '--help' -or $token -eq '-h') {
        Write-Host 'picoBit run_train.ps1 v0.1.45'
        Write-Host '  --mon 1..7  --to 1..7  --run PATH  --baseline-tolerance 0.01'
        Write-Host '  MON 1 training; MON 2 FP32; MON 3 INT16; MON 4 INT8; MON 5 INT4; MON 6 BIT; MON 7 comparison'
        Write-Host '  MON 2..7 requires --run EXISTING_RUN with best.pt; MON 1 accepts the original train.py arguments, including --out/--resume/--extend.'
        & python $trainer --help
        exit $LASTEXITCODE
    }
    if ($token -match '^--(mon|to|run|baseline-tolerance)(?:=(.*))?$') {
        $key = $Matches[1]
        if ($token.Contains('=')) {
            $value = $Matches[2]
        } else {
            $i++
            if ($i -ge $args.Count) { throw "Missing value: $token" }
            $value = [string]$args[$i]
        }
        if ([string]::IsNullOrWhiteSpace($value)) { throw "Missing value: $token" }
        $cfg[$key] = $value
    } else {
        $trainingArgs += $args[$i]
    }
}
$mon = [int]$cfg['mon']
$to = [int]$cfg['to']
if ($mon -lt 1 -or $to -gt 7 -or $mon -gt $to) { throw 'Require 1 <= --mon <= --to <= 7' }
$runPath = $null

if ($mon -eq 1) {
    # Preserve the original fresh-run defaults and unchanged resume invocation.
    $resume = ($trainingArgs -contains '--resume') -or (@($trainingArgs | Where-Object { $_ -like '--resume=*' }).Count -gt 0)
    $defaults = @()
    if (-not $resume) {
        $defaults = @(
            '--in', 'C:\Users\pedro\github\Bobby\Chess_History_pb\picoAlpha\sample_history.pb',
            '--sample', '50000', '--validation', '20', '--epoch', '50000',
            '--lr', '0.0005', '--lrmin', '0.0001', '--weight-decay', '0.1'
        )
    }
    if ($trainingArgs -contains '--self-test') {
        & python -u $trainer @defaults @trainingArgs
        exit $LASTEXITCODE
    }
    # Explicitly bind the next MONs to THIS run, never infer it from timestamps.
    $outArg = ''
    for ($j=0; $j -lt $trainingArgs.Count; $j++) {
        $token = [string]$trainingArgs[$j]
        if ($token -eq '--out' -or $token -like '--out=*') {
            if ($outArg) { throw 'Duplicate --out' }
            if ($token -eq '--out') {
                $j++
                if ($j -ge $trainingArgs.Count) { throw '--out requires a path' }
                $outArg = [string]$trainingArgs[$j]
            } else {
                $outArg = $token.Substring(6)
            }
            if ([string]::IsNullOrWhiteSpace($outArg)) { throw '--out requires a path' }
        }
    }
    if ($outArg -and $cfg['run']) { throw 'Use either --out or --run in MON 1, not both' }
    if ($outArg) {
        $runPath = if ([System.IO.Path]::IsPathRooted($outArg)) { [System.IO.Path]::GetFullPath($outArg) } else { [System.IO.Path]::GetFullPath((Join-Path (Get-Location).Path $outArg)) }
    } elseif ($cfg['run']) {
        $runPath = if ([System.IO.Path]::IsPathRooted($cfg['run'])) { [System.IO.Path]::GetFullPath($cfg['run']) } else { [System.IO.Path]::GetFullPath((Join-Path (Get-Location).Path $cfg['run'])) }
        $trainingArgs += @('--out', $runPath)
    } else {
        $stamp = Get-Date -Format 'yyyyMMdd-HHmmss-ffffff'
        $runPath = Join-Path (Join-Path $root 'data/residual_nnue_fp32') $stamp
        $trainingArgs += @('--out', $runPath)
    }
    Write-Host "MON=1/7 START Training | run=$runPath"
    & python -u $trainer @defaults @trainingArgs
    $code = $LASTEXITCODE
    if ($code -ne 0) { Write-Host "MON=1/7 FAILED exit=$code"; exit $code }
    Write-Host 'MON=1/7 OK Training'
    if ($to -eq 1) { exit 0 }
    $mon = 2
} else {
    if (-not $cfg['run']) { throw 'MON 2..7 requires --run PATH of the training run containing best.pt' }
    if ($trainingArgs.Count -ne 0) { throw 'Training arguments are only valid for MON 1' }
    $runPath = (Resolve-Path -LiteralPath $cfg['run']).Path
}
if (-not (Test-Path -LiteralPath (Join-Path $runPath 'best.pt')) -or
    -not (Test-Path -LiteralPath (Join-Path $runPath 'manifest.json'))) {
    throw "Missing best.pt or manifest.json: $runPath"
}
$postArgs = @('--run', $runPath, '--mon', [string]$mon, '--to', [string]$to,
              '--baseline-tolerance', $cfg['baseline-tolerance'])
& python -u $quantizer @postArgs
exit $LASTEXITCODE

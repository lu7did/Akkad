# picoBit NNUE FP32 residual v0.1.42 — experimental defaults.
# Arguments after this script override defaults; --resume restores the plan, --extend extends it.
$ErrorActionPreference = 'Stop'
$trainer = Join-Path $PSScriptRoot 'train.py'
if ($args -contains '--resume' -or @($args | Where-Object { $_ -like '--resume=*' }).Count -gt 0) {
    & python $trainer @args
} else {
    & python $trainer `
        --in "C:\Users\pedro\github\Bobby\Chess_History_pb\picoAlpha\sample_history.pb" `
        --sample 50000 `
        --validation 20 `
        --epoch 50000 `
        --lr 0.0005 `
        --lrmin 0.0001 `
        --weight-decay 0.1 @args
}
exit $LASTEXITCODE

# picoBit v0.1.42 — Extensión experimental con Grokfast

## Base y aplicación

Derivado del parche `akkad_picoBit_extension_patch_v0.1.41.zip`. El `run_train.ps1` adjunto coincide byte a byte con esa base. El adjunto llamado `run_train.py` era un lanzador de seis líneas, no `train.py`; se recuperó este último del ZIP anterior. No se ha comprobado si el `train.py` local tiene cambios adicionales posteriores a v0.1.41.

Extraer el ZIP directamente **dentro del directorio `akkad`** (contiene `picoBit/tools/train/`, sin duplicar la carpeta `akkad`). Se reemplazan `train.py` y `run_train.ps1` y se añaden `grokfast.py`, `test_grokfast_v0142.py` y esta nota. No se modifica `sargon.py`, el exportador, los datos ni los checkpoints.

## Experimento B

Esperar a que la corrida original finalice y publique `epoch-200000.pt`. Debe corresponder al final de su plan, no a un checkpoint intermedio de otro plan. Ejecutar en PowerShell:

```powershell
Set-Location "$HOME\github\bobby\akkad\picoBit\tools\train"
$ck = Get-ChildItem "..\..\data\residual_nnue_fp32" -Recurse -File -Filter "epoch-200000.pt" |
    Sort-Object LastWriteTime -Descending | Select-Object -First 1
if (-not $ck) { throw 'Todavia no existe epoch-200000.pt' }
$ck | Format-List FullName, Length, LastWriteTime
.\run_train.ps1 --resume "$($ck.FullName)" `
    --extend 250000 `
    --extend-learning-rate 0.0001 `
    --extend-weight-decay 0.3 `
    --grokfast --grokfast-alpha 0.98 --grokfast-beta 2.0
```

Si existen varias corridas que terminaron en E200000, el ejemplo selecciona la más reciente: confirmar que es la deseada. El límite 250000 es una decisión experimental configurable; no hay garantía de generalización tardía. No usar `best.pt` ni `--epoch` en la extensión. Mantener `prepared_dataset.pt` junto al checkpoint de recuperación.

## Comportamiento y compatibilidad

- `--extend-learning-rate`: nuevo LR positivo constante, sólo con `--extend` y política `constant` (por defecto). No se cambian los LR nominales originales de `run_args`, que siguen definiendo `--extend-lr restart`. El nuevo scheduler, `schedule_extension` y `effective_lr_at_start` documentan el LR efectivo.
- `--extend-weight-decay`: nuevo decay de AdamW, aplicado después de cargar y comprobar el estado anterior. Se preservan momentos, contador de actualizaciones y demás parámetros de AdamW. El nuevo `run_args.weight_decay` es el efectivo.
- `--grokfast`: activa el filtro EMA de los gradientes. `--grokfast-alpha` (0.98) y `--grokfast-beta` (2) lo parametrizan. Se invoca después de `loss.backward()` y antes de `opt.step()`; no altera el objetivo MAE. Inicialización EMA con el primer gradiente de cada parámetro. Las siguientes actualizaciones son `h = alpha*h + (1-alpha)*g`; se entrega `g + beta*h` a AdamW.
- `--no-grokfast`: desactiva el filtro en una nueva extensión. Sin argumentos Grokfast explícitos se heredan configuración y EMA anteriores. Las modificaciones sólo se admiten al extender el checkpoint final, no al reanudar a mitad de un plan.
- Se preservan la red, la calibración, el corpus congelado, su firma, orden, división, RNG y mejor checkpoint histórico. Se crea un directorio de corrida nuevo; el checkpoint fuente no se sobrescribe.
- Se mantienen checkpoints inmutables cada 10 epochs y al final; el formato de inferencia se conserva. Los nuevos checkpoints completos incluyen `grokfast_config` y `grokfast_state` (EMA por nombre de parámetro, contador de actualizaciones). `best.pt` sigue siendo un snapshot para inferencia, no para reanudar.
- Los checkpoints v0.1.40 y v0.1.41 siguen siendo recuperables. No volver a un entrenador anterior a v0.1.42 para reanudar Grokfast: perdería la dinámica del filtro.

## Recuperación tras corte de luz o reinicio

Seleccionar el último `epoch-*.pt` de la **nueva corrida** Grokfast y ejecutar:

```powershell
.\run_train.ps1 --resume "RUTA_COMPLETA_DEL_CHECKPOINT.pt"
```

No repetir `--extend`, LR, weight decay ni Grokfast en una recuperación ordinaria. Se restauran el horizonte, EMA, AdamW, scheduler, dataset y RNG. Si se ha alcanzado el final del tramo, una nueva extensión con `--extend` es necesaria. Una interrupción puede perder hasta el trabajo posterior al último checkpoint completo.

## Telemetría

En `history.jsonl`, además de los campos previos:

- `train_combined_mae_cp`, `validation_combined_mae_cp`, `generalization_gap_cp`: MAE del modelo final de cada epoch y su diferencia; no comparar el MAE de lotes previos a las actualizaciones con el de validación.
- `lr`, `weight_decay`, `weight_l2`: LR, decay y norma L2 global de parámetros entrenables.
- `gradient_l2`, `grokfast_ema_l2`, `grokfast_applied_gradient_l2`: normas L2 del gradiente bruto, de la EMA sin multiplicar por beta y del gradiente modificado, **del último minibatch efectivo** del epoch. Se mide sólo ese lote para reducir sincronizaciones con el dispositivo.
- `grokfast_enabled`, `grokfast_alpha`, `grokfast_beta`, `grokfast_updates`: estado e intensidad del filtro.

En consola, `W`, `G`, `EMA`, `Gmod` corresponden a esas normas. El histórico de la corrida anterior sigue separado; comparar con E200000 y con el mejor MAE histórico. Una caída sostenida del MAE de validación sin deterioro sustancial del entrenamiento es compatible con grokking, pero no lo demuestra por sí sola (se cambiaron simultáneamente regularización y gradientes). No hay early stopping.

## Verificación

Se ejecutaron con éxito cinco pruebas unittest, con PyTorch CPU 2.10.0 y red residual real sobre 16 registros sintéticos. Para las pruebas se simularon `chess` y el evaluador `sargon` (sin corpus real ni motor Stockfish). Se comprobó la extensión de un checkpoint con esquema v0.1.41, preservación de la fuente y dataset, políticas LR anteriores, restauración exacta bit a bit de pesos, momentos y EMA en CPU, continuidad posterior y desactivación explícita. El nuevo test se entrega para repetir en el entorno real:

```powershell
python .\train.py --self-test
python -m unittest -v test_checkpoint_v0140 test_extension_v0141 test_grokfast_v0142
```

No se probó sobre el checkpoint real E200000, Windows ni XPU. Los tests históricos están en los parches anteriores. No se incluye el corpus. La ejecución sobre el dataset real puede tardar y producir miles de checkpoints adicionales; reservar espacio libre.

Referencia: Lee et al., Grokfast: Accelerated Grokking by Amplifying Slow Gradients, arXiv:2405.20233 (https://arxiv.org/abs/2405.20233).

# picoBit NNUE FP32 residual — v0.1.40

Base exclusiva: `lu7did/akkad`, rama `main`, commit `640c2bf60269a0d02d6868e1c5325117619149ba`.
Blob original de `picoBit/tools/train/train.py`: `dc32d1325ccdf3e39fde31baacb09799094f1274` (contenido reconstruido y SHA Git verificado).

## Instalación y nueva corrida

Extraer el ZIP en el **directorio padre de akkad**, preservando la raíz `akkad/`. No borrar corridas existentes. Desde `akkad/picoBit/tools/train` y el entorno Python habitual:

```powershell
.\run_train.ps1
```

El lanzador activo conserva la base SQLite, muestra de 50.000 posiciones, 20% de validación, 50.000 epochs, batch por defecto de train.py (256), LR inicial 0.0005 y final 0.0001. Ahora pasa explícitamente `--weight-decay 0.1` a AdamW. Se pueden sobreescribir argumentos del lanzador; para control con el weight decay anterior:

```powershell
.\run_train.ps1 --weight-decay 0.0001
```

Para un experimento con LR constante (opcional, no se altera el default anterior):

```powershell
.\run_train.ps1 --lr 0.0003 --lrmin 0.0003 --weight-decay 0.1
```

El entrenador directo conserva default `--weight-decay 0.0001`; `0` desactiva el decay. Se mantiene la aplicación de AdamW sobre todos los parámetros entrenables, incluidos los afines de BatchNorm y el bias de salida, como en la línea base. No es equivalente a una penalización L2 agregada a MAE. No se modifican arquitectura, objetivo MAE, muestreo, calibración, scheduler, verificación ni validación. No hay early stopping en el entrenador activo.

## Persistencia

Cada corrida utiliza por defecto `picoBit/data/residual_nnue_fp32/<timestamp>/`; la ruta absoluta se imprime al comenzar. Se puede fijar mediante `--out`, que exige un directorio nuevo.

- `epoch-000010.pt`, `epoch-000020.pt`, …: checkpoint completo al terminar Train, Verif y Valid de cada múltiplo de 10; también al último epoch aunque no sea múltiplo de 10.
- `best.pt`: pesos de inferencia del menor `VALID_S+B_MAE` de cualquier epoch, incluso si no es múltiplo de 10. No se reemplaza por un modelo peor. Se guarda atómicamente.
- Los checkpoints periódicos incluyen los parámetros y buffers de la red, AdamW (momentos y contador), scheduler, RNG de Torch/dispositivo y generador de permutaciones, configuración, firma SHA256 del corpus ordenado y su partición, métricas y copia de los mejores pesos hasta ese instante.
- `history.jsonl`: conserva telemetría anterior y agrega `weight_decay`, `weight_l2` (norma L2 conjunta de parámetros entrenables), `generalization_gap_cp` (VALID_S+B_MAE menos TRAIN_S+B_MAE verificado).
- No se eliminan ni rotan checkpoints históricos. Escritura `.pt.part`, flush/fsync y reemplazo atómico. En un corte se puede perder hasta 9 epochs terminados más el incompleto, o el intervalo completo si se interrumpe la publicación. No hay guardado intraepoch.
- Espacio orientativo: ~0,9 MB por checkpoint de esta red; ~4,5 GB para 5.000 checkpoints en una corrida de 50.000 epochs, más logs, manifiesto y mejor modelo. Comprobar espacio local real.

## Recuperar o retroceder

```powershell
.\run_train.ps1 --resume "C:\ruta\corrida\epoch-001230.pt"
```

O bien `python train.py --resume "..."`. No repetir argumentos: el checkpoint restaura el plan original (incluido weight decay, LR y horizonte coseno). El programa reconstruye la muestra con la base y semilla originales y verifica firma de registros, etiquetas, orden, partición y configuración/calibración. Si la base cambió, rechaza la recuperación en lugar de mezclar conjuntos. Se permite mover la base indicando `--in` si reproduce exactamente la firma. Se exige el mismo dispositivo efectivo y los mismos hiperparámetros. No se puede cambiar el horizonte de epochs ni WD al reanudar, pues sería otro experimento. No se garantiza reproducibilidad bit a bit entre diferentes versiones de hardware/Torch.

Siempre crea una corrida nueva (opcionalmente `--out NUEVA_RUTA`) y reanuda en E1231. Los checkpoints, mejor modelo e historial de la corrida original no se sobrescriben. El historial nuevo comienza en E1231; `manifest.json` identifica `resume_from` y `first_epoch`. Se recupera también el mejor modelo conocido hasta E1230, no un mejor modelo posterior que ya no forma parte de esa trayectoria. Si el checkpoint es el epoch final no quedan pasos del plan original.

## Evaluar un modelo histórico

```powershell
python export.py --in "C:\ruta\corrida\epoch-001230.pt" --out "C:\ruta\corrida\epoch-001230.h" --manifest "C:\ruta\corrida\manifest.json"
```

También puede usarse `best.pt` como entrada a `export.py`, sin tocar la red productiva. El formato `picobit-residual-nnue-fp32-v1` y el lector existente se mantienen; la recuperación completa añade claves. `best.pt` sigue siendo sólo inferencia; para reanudar se selecciona un checkpoint periódico. Si el mínimo ocurrió entre dos checkpoints, `best.pt` conserva sus pesos exactos, pero no el AdamW de ese epoch. Las corridas anteriores a v0.1.40 no tienen estado suficiente para recuperar optimizador/scheduler; no se inventa ese estado. No se generan checkpoints retroactivamente en un proceso ya en ejecución.

## Alcance y pruebas

`train.py`, `run_train.ps1`, esta nota y `test_checkpoint_v0140.py`. No se alteran las cadenas históricas Bullet/GRMP, `run_genesis.ps1`, ni el exportador. El script experimental activo es el que invoca `train.py` con 50.000 epochs. `picoBit/etc/VERSION` pertenece al evaluador histórico y permanece intacto.

Pruebas CPU en el entorno de desarrollo: dos unittest con tensores reales, red completa 781-64-64-1, AdamW, scheduler, recuperación de E10→E21 idéntica tensor a tensor a la corrida ininterrumpida, checkpoints E10/E20/E21, compatibilidad de `checkpoint_read`, preservación de `best.pt`, rechazo de cambios de WD/corpus, escritura fallida e inmutabilidad. La lectura SQLite, representación ajedrecística y Sargon fueron sustituidas por fixtures sintéticos en las pruebas (python-chess no instalado en el entorno de desarrollo). No se ejecutó el archivo SQLite real del usuario, PowerShell ni XPU/Metal. El exportador existente no se modificó ni se verificó la paridad C/C++ real en estas pruebas.

```powershell
python -m unittest -v test_checkpoint_v0140
```

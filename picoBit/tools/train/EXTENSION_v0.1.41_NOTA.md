# picoBit NNUE FP32 residual — v0.1.41

## Base e instalación

Deriva del ZIP `akkad_picoBit_grokking_patch_v0.1.40_root_corrected.zip` entregado el 8-dic-2026. SHA256 del `train.py` v0.1.40: `429fe113a6b6107c74fa8d29f1ca67fbcfc607db3fb9ad9df33d31224be1b8e1`. En la revisión de GitHub main el entrenador aún era v0.1.39, por eso se conserva como base el parche reciente v0.1.40 instalado por el usuario. No se modifica Sargon, arquitectura, objetivo MAE, weight decay, exportador ni las cadenas históricas.

Extraer el ZIP **directamente dentro del directorio akkad**, con reemplazo de los archivos indicados. Las rutas del ZIP comienzan en `picoBit/`, sin nivel `akkad/` adicional. Esperar a que termine el proceso de entrenamiento v0.1.40 antes de instalar para evitar modificar código de un proceso activo. No borrar ni mover los checkpoints, manifiestos ni históricos.

## Extensión de 50.000 a 100.000 epochs

Desde `akkad/picoBit/tools/train`, con el entorno Python habitual:

```powershell
$ck = "C:\ruta\corrida\epoch-050000.pt"
.\run_train.ps1 --resume "$ck" --extend 100000 --extend-lr constant
```

También se puede ejecutar `python .\train.py --resume "$ck" --extend 100000 --extend-lr constant`.

- `--extend N`: nueva epoch final absoluta, no cantidad adicional. Requiere un checkpoint periódico/final de recuperación, situado en la última epoch del plan guardado, y N estrictamente mayor. No sirve `best.pt`. No se admite extender un plan incompleto: se debe completarlo con `--resume` antes de extenderlo.
- `--extend-lr constant` (default): conserva exactamente el último LR del optimizador (0,0001 esperado en la corrida actual). El nuevo tramo usa `CosineAnnealingLR` con base y mínimo iguales, por lo que es constante.
- `--extend-lr cosine`: nuevo coseno continuo desde el último LR hasta cero. Si el último LR ya es cero, este modo queda en cero; no se recomienda para prolongar aprendizaje en tal caso.
- `--extend-lr restart`: nuevo ciclo desde el LR inicial original al LR mínimo original; puede introducir un salto de LR al comienzo. No reinicia el modelo ni AdamW.

El entrenador verifica el plan original antes de cambiar exclusivamente la epoch final. Restauración estricta de pesos, buffers BatchNorm, AdamW (incluido weight decay), RNG Torch/dispositivo/permutaciones, mejor modelo histórico hasta el checkpoint, y firma exacta del corpus. La política LR de extensión se aplica sólo después de restaurar y verificar el scheduler original. Los checkpoints nuevos guardan `scheduler_origin_epoch` y `schedule_extension`, además del estado del scheduler, de modo que una interrupción durante una extensión permite reanudar el mismo tramo con:

```powershell
.\run_train.ps1 --resume "C:\ruta\nueva_corrida\epoch-075000.pt"
```

No repetir `--extend` ni `--extend-lr` al recuperar una extensión interrumpida. Al completar E100000, puede extenderse de nuevo desde `epoch-100000.pt` con `--extend 150000`. La primera epoch después de E50000 es E50001. `--epoch` y el resto de hiperparámetros permanecen protegidos por la validación existente. Se conservan checkpoints cada 10 epochs y al final.

Cada recuperación/extensión crea un directorio nuevo. `manifest.json` enlaza al checkpoint padre (`resume_from`), registra `first_epoch`, nuevo horizonte y política LR. El `history.jsonl` anterior permanece íntegro y el nuevo empieza en la siguiente epoch. Para graficar la trayectoria completa, concatenar los históricos de la cadena de manifiestos, tomando de cada padre sólo epochs <= epoch del checkpoint desde el cual se retomó (evita duplicados tras interrupciones). No se toca la red productiva.

## Dataset congelado

La v0.1.40 guardaba los IDs/FEN exactos TRAIN/VALID en `manifest.json` pero no los tensores preparados. En la primera migración desde v0.1.40:

1. Si el manifiesto está junto al checkpoint, se consulta SQLite únicamente por los IDs ya seleccionados, en su orden original de cada split. Se verifica FEN, etiquetas, evaluación Sargon y firma SHA256 de filas. No se escanea ni remuestrea el universo de IDs. Hay que recalcular Sargon, calibración y vectores **una vez**. Si falta el manifiesto, se conserva la reconstrucción determinista original, con verificación obligatoria de la firma; si la firma no coincide, se aborta.
2. Se publica `prepared_dataset.pt` mediante escritura atómica, con filas, matrices de características FP32 y objetivos, calibración y metadatos. Cada checkpoint histórico de esta corrida lleva su SHA256. No se copia el dataset dentro de cada checkpoint.
3. En futuras recuperaciones v0.1.41, conservar `prepared_dataset.pt` junto a los checkpoints. Se verifica el SHA256 antes de cargar y la firma de las filas contra el checkpoint; no se consulta SQLite ni se recalculan vectores, Sargon o calibración. El corpus congelado es la autoridad; cambios posteriores en SQLite no afectan esa trayectoria. No se acepta cambiar `--in` para un corpus ya congelado. Si falta el archivo o está alterado, se aborta; no se sustituye silenciosamente por un corpus distinto.

Tamaño orientativo: 50.000 × 781 × 4 bytes = 156,2 MB de características, más filas/objetivos y metadatos. Se escribe una copia por nueva corrida. Cada 50.000 epochs adicionales añade aproximadamente 4,5 GB en 5.000 checkpoints, más dataset preparado e histórico. Comprobar espacio local.

## Pruebas de regresión

```powershell
python -m unittest -v test_checkpoint_v0140 test_extension_v0141
```

Se ejecutaron 3 pruebas CPU con PyTorch 2.10.0+cpu en el entorno de desarrollo, la arquitectura real y tensores reales. Cubren recuperación normal con igualdad tensor a tensor, extensión constante y recuperación interrumpida de la extensión (pesos, optimizador, scheduler y RNG de permutaciones idénticos), nuevas extensiones cosine/restart, rechazo de extensión inválida, preservación del mejor modelo, compatibilidad de lectura para exportación, escritura atómica, rechazo de corpus legado modificado y SHA del cache alterado. La migración utiliza SQLite real con registros sintéticos e IDs exactos. No se ejecutó la base real del usuario, Sargon real, python-chess real ni XPU; el entorno de desarrollo utilizó sustitutos de prueba para representación/evaluación ajedrecística. No se certifica ejecución bit a bit entre dispositivos/versiones de PyTorch. El formato de recuperación v1 y de pesos FP32 se mantienen; v0.1.40 puede migrar hacia v0.1.41, no usar v0.1.40 para reanudar una extensión v0.1.41.

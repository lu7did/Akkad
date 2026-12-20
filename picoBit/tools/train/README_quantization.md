# picoBit — cadena de entrenamiento y validación de cuantizaciones v0.1.45

Parche incremental sobre v0.1.44. El formato de exportación y plan se mantiene en v0.1.44 para reutilizar candidatos válidos. Base de Akkad main: train.py v0.1.42
(blob 00adae44294ad13b38e1cbf8d5f12ce3144d11d6), run_train.ps1
(blob ac0373a6322d02f9764a3232fcf71295712dae78), export.py original
(blob 377519985ecf0fb8a4c430167d6ab4ca09dc8862).
No se modifica train.py, los checkpoints, el corpus ni Sargon.

## MON integrado en run_train.ps1

| MON | Operación |
|---:|---|
| 1 | Entrenamiento FP32 original, conservando el mejor checkpoint. |
| 2 | Exportar FP32. |
| 3 | Exportar INT16. |
| 4 | Exportar INT8. |
| 5 | Exportar INT4 empaquetado. |
| 6 | Exportar BIT empaquetado. |
| 7 | Comparación contra Stockfish sobre todas las mismas muestras de validación. |

La cadena por defecto ejecuta MON 1 a 7. Sigue admitiendo los parámetros
originales `--resume`, `--extend`, `--out`, etc., en MON 1; usa su
directorio de salida exacto para las etapas posteriores. `--to 1` permite
entrenar solamente. La salida no reemplaza ningún peso del motor.

Con el entrenamiento detenido, ejecutar desde `akkad/picoBit/tools/train`:

```powershell
$last = Get-ChildItem "..\..\data\residual_nnue_fp32" -Recurse -Filter "epoch-*.pt" |
    Sort-Object LastWriteTime -Descending | Select-Object -First 1
$run = $last.DirectoryName
.\run_train.ps1 --mon 2 --run $run
```

Es recomendable verificar la ruta de $run si hay varias corridas simultáneas.
No se exige que exista el checkpoint periódico final: best.pt conserva los mejores pesos validados de toda la corrida. Se registra el último checkpoint periódico disponible como diagnóstico, sin inferir el estado del proceso de entrenamiento.
Para extraer solamente, usar `--mon 2 --to 6 --run $run`.
Para repetir sólo la comparación, usar `--mon 7 --run $run`.
Una interrupción en MON 5 permite retomar con `--mon 5 --run $run`.
Los candidatos publicados se verifican y reutilizan, sin regenerarse.

## Identidad del experimento

El plan registra hashes de best.pt, manifest.json y prepared_dataset.pt,
el mejor epoch, MAE registrado y tamaño de la validación. Para corridas nuevas
la comparación usa tensors xva y registros val_rows realmente conservados en
prepared_dataset.pt, con SHA256, firma, calibración, orden, IDs, FEN y etiquetas
comprobados contra el manifiesto. No muestrea de nuevo. Para corridas históricas
sin prepared_dataset.pt, reconstruye únicamente la lista ordenada de FEN del
manifiesto y valida el hash de Sargon; no vuelve a dividir el corpus.

MON 7 verifica primero que el MAE del best.pt recalculado en CPU reproduce el
MAE registrado. La tolerancia por defecto es 0.01 cp, modificable con
`--baseline-tolerance` para diferencias numéricas justificadas entre dispositivos.
Si no coincide se rechaza la comparación; no se oculta ni ajusta el valor base.

MON 2–6 guarda cada cabecera, el payload real (NPZ con los pesos almacenados,
escalas y sesgos) y candidate.json en un directorio separado por formato. El
payload cuantizado no contiene otra copia FP32 de las matrices. Los hashes y
la reproducción exacta de la cabecera se comprueban antes de usar el payload.
MON 7 carga estos artefactos persistidos: no vuelve a cuantizar best.pt.

## Resultados

En `RUN/quantization/` quedan `plan.json`, los cinco subdirectorios de pesos,
`comparison.json` y `comparison.csv`. La tabla por consola/CSV incluye:

- MAE exacto de cada representación respecto de Stockfish (cp).
- Delta contra el MAE original registrado y el maestro FP32 recalculado.
- Delta contra FP32 exportado, aislando el cambio causado por cuantización.
- MAE/RMSE/p95/máximo de la alteración de predicciones respecto del maestro.
- MAE y máximo de alteración específicamente respecto del FP32 exportado.
- Bytes de almacenamiento real. El tiempo Python es diagnóstico; NO NPS del motor.

Los candidatos son experimentales. Una disminución de MAE puede ocurrir incluso
con una gran alteración individual de predicciones; no equivale necesariamente
a mayor fuerza de juego. No se promueve ni se elimina candidato alguno en forma
automática.

## Formatos

| Modo | Bytes de pesos, con padding |
|---|---:|
| FP32 | 216576 |
| INT16 | 108288 |
| INT8 | 54144 |
| INT4 | 27104 |
| BIT | 6792 |

INT4: -7..+7 con dos nibbles por byte. BIT: signo +/-1 con ocho pesos por byte.
La escala por neurona, sesgos y activaciones siguen en FP32; INT16/8/4 es
cuantización simétrica y BIT no equivale a una BNN entrenada. El consumidor C
debe declarar el acumulador como `pb_acc_t`: float FP32 o int32_t cuantizado.
La inferencia de MON 7 es la referencia Python de los payloads exportados, no
la ejecución del motor en RP2040/RP2350. Las cabeceras fueron contrastadas con
implementación Python en pruebas sintéticas C/C++.

La exportación individual sigue disponible con export.py --quant
fp32|int16|int8|int4|bit; no es necesaria para ejecutar la cadena integrada.

## Verificación

```powershell
python -m unittest -v test_quantization test_quantization_batch
```

Once pruebas verificadas: empaquetado, tamaño, equivalencia C99/C++11, verificación
incremental, rechazo y override individual, manifiesto completo, reanudación
MON, comparación, detección de fuente modificada/dataset corrupto y uso de best.pt sin checkpoint periódico final. Las pruebas son sintéticas, sin los pesos reales ni la base local.
El script PowerShell se revisó estáticamente; no hay PowerShell en el entorno
Linux de pruebas.

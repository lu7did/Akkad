# MiniMind — cadena de entrenamiento v0.1.0

Instalar en el mismo entorno Python: `python -m pip install python-chess zstandard transformers`. Conservar la instalación de PyTorch compatible con el hardware (CUDA/XPU/MPS/CPU). No se descarga ni se sustituye automáticamente el modelo adjunto.

## Ejecución

Desde `miniMind/tools/train`:

```powershell
python zst-jsonl.py --in games.pgn.zst --out pgn.jsonl --min-elo 2000
python binpack-jsonl.py --in games.binpack --out binpack.jsonl --converter C:/tools/stockfish-training.exe
python train.py --in pgn.jsonl --out checkpoints --validation 20 --epoch 5 --lr 0.0005 --lrmin 0.00001
python audit.py --weights checkpoints/best.pt --engine C:/tools/stockfish.exe --games 20 --elo 1350
.\run_train.ps1 --mon 1
```

MON 1 = PGN, 2 = binpack, 3 = entrenamiento, 4 = auditoría. Todos los pasos desde MON hasta 4 se ejecutan en orden y solo avanzan si el anterior retorna 0. Editar rutas y `$TrainInput` al comienzo del script: por defecto se usa PGN; los dos JSONL permanecen separados. Para entrenar datos PGN ya preparados sin binpack comenzar en MON 3.

## Contrato

Cada línea JSONL es `{"tokens":[1,...,2]}`. No se almacena PAD. El vocabulario reproducido literalmente del entrenador adjunto tiene 4547 IDs (no 1971 como dice el texto): 4032 desplazamientos, 512 variantes de promoción, 3 especiales. No se cambia el orden de asignación. El modelo conserva 384 unidades, 8 capas, 8 cabezas, 4 cabezas KV por defecto, contexto 512, sin MoE. Se incluye el model_minimind.py adjunto sin cambios.

El lector PGN procesa Zstandard en streaming, conserva partidas estándar completas desde startpos, sin errores de parseo, de al menos 10 medias jugadas y Elo de ambos jugadores >=2000 por defecto.

El binpack contiene posiciones, no necesariamente partidas. Se requiere un ejecutable externo de Stockfish de generación de datos que implemente `convert input.binpack output.plain` (no el motor UCI corriente). Se admite también entrada `.plain` con registros `fen`, `move`, `score`, `ply`, `result`, `e` (resultado desde el turno, -1/0/1). Se reconstruyen solamente secuencias contiguas, desde startpos hasta terminación reglamentaria comprobable, verificando FEN, ply, resultado alternante y legalidad. No se infieren jugadas faltantes ni se agrega EOS a fragmentos. Un binpack filtrado puede producir cero partidas: en ese caso el proceso falla y no reemplaza la salida anterior. No se ha probado el conversor externo contra un binpack real; verificar que su formato plain conserve estos campos.

La partición se hace por partidas completas, con semilla, aproximando el porcentaje de movimientos pedido sin dividir historiales. Se informa el porcentaje real. Los offsets se indexan en RAM; las partidas se leen del disco bajo demanda. Las secuencias se truncan a 512 tokens tal como hace el entrenador adjunto; los movimientos posteriores quedan fuera del loss. Se usa el loss del propio modelo (cross entropy causal, desplazamiento interno, padding -100), promediado por tokens objetivo. AdamW, clipping 1, FP32 y descenso coseno por epoch, sin warmup. Para un solo epoch se usa lr inicial. TRAIN actualiza pesos; VERIF y VALID evalúan con los pesos finales de la época y sin gradientes. best.pt se elige por VALID y contiene solamente state_dict; cada epoch contiene modelo y optimizador. Se eliminan checkpoints anteriores con nombres epoch_*, ckpt_* y best.pt en el directorio indicado, sin recursión. Usar un directorio exclusivo para checkpoints.

Audit juega partidas completas con alternancia de colores, historial real y máscara de legalidad, contra Stockfish UCI limitado a un Elo configurable. Produce PGN y W/D/L, puntuación y Elo relativo estimado (indefinido a 0/100%). No interpreta confianza como centipeones. Usa temperatura 0.2 por defecto según documento adjunto. Los resultados no son Elo oficial.

No se cambia el motor UCI existente ni se introduce FEN como entrada neuronal. No se implementa RL, MCTS ni DPO. Las pruebas locales disponibles son sintácticas y del contrato de tokens; no hay python-chess, zstandard, transformers, Stockfish ni PowerShell en el entorno de prueba. No se ha ejecutado entrenamiento o torneo real.

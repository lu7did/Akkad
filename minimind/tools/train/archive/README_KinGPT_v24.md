> **Nota v0.1.26:** Este documento describe la versión histórica. Para ejecutar el motor vigente, consultar `README_KinGPT_v26.md`. Los argumentos experimentales de `KinGPT_play.py` ya no están disponibles.

# KinGPT-RAG v0.1.24 — optimización y robustez de Augment

Parche incremental sobre **v0.1.23**, con v0.1.22 ya instalado. Descomprimir en la raíz de Akkad (las rutas empiezan por `miniMind/`). No instala paquetes, no descarga nuevos pesos, no reentrena, no altera tokenización ni las probabilidades objetivo, no modifica Teacher, datasets, caches anteriores, ni Nurse. Conserva `ufasta`, el modelo upstream de KinGPT-Chimera y sus 25.269.760 parámetros.

## Cambios autorizados

1. **Fallback a SF Verify.** Si el LLM falla, está ocupado o excede su plazo, descartar únicamente su propuesta. Si hay candidatos válidos de Stockfish y queda tiempo, ejecutar la búsqueda restringida sobre esos candidatos; no regresar prematuramente al primer movimiento. Se mantiene el presupuesto original (40% inicial SF, 65% tope propuesta, reserva 15 ms). Si falla también la verificación o no hay tiempo, conservar Rank 1; si nunca hubo una propuesta válida, conservar un movimiento legal de emergencia. El modo `kingpt` puro no utiliza Stockfish como respaldo; tampoco se añade un motor oculto a `llm_verify`.
2. **Worker persistente.** Un único hilo por instancia de Proposer, utilizado también para su calentamiento. Una petición activa, sin backlog. Cada ticket tiene deadline, identidad propia y cancelación cooperativa entre microbatches. Un ticket vencido nunca se entrega a otra búsqueda. El stop del ticket no modifica el stop de la búsqueda. Si un kernel todavía está ejecutándose, el worker no acepta otra petición; Augment degrada a SF Verify. El watchdog UCI conserva el mejor movimiento legal publicado. Las operaciones XPU no se pueden interrumpir de manera preemptiva desde Python; no se promete un hard real-time. El benchmark espera el drain fuera de la latencia de respuesta y aborta si no drena en 10 s, evitando contaminar la siguiente medida. Los modos UCI anteriores también utilizan el worker persistente, conservando el cálculo exacto y sus políticas existentes.
3. **KV cache exacta.** `KinGPT_kv.py` reutiliza los módulos y pesos del `model.py` original, sin modificar ese archivo. Prefill único del prompt oficial; procesa los sufijos UCI en microbatches agrupados por longitud. Incluye el salto de línea como último target. Las claves/valores del prompt se reutilizan en cada bloque y se usa una máscara causal explícita con desplazamiento absoluto para el sufijo. Las posiciones aprendidas mantienen sus índices absolutos. No se renormaliza sobre el vocabulario permitido, no se recorta el contexto, no se hace beam aproximado ni se comparte la cache entre posiciones. No cambia el objetivo ni la semántica de `logP`. `exact` sigue siendo el cálculo de referencia upstream.
4. **Salida legal.** Toda posición no terminal con al menos un root legal permitido tiene fallback. Prioridad: resultado verificado dentro de plazo, Rank 1 válido del proveedor (o propuesta LLM en el control puro), movimiento legal determinista sin evaluación inventada. `bestmove 0000` queda reservado a posición sin jugadas/roots permitidos. No equivale a garantía de fuerza ajedrecística del fallback.

## Ejecutar la corrida

Desde `miniMind/tools/train` con `ufasta` activo:

```powershell
.\run_KinGPT_augment_v24.ps1
```

Requiere los archivos producidos en las corridas anteriores, incluyendo `data/KinGPT_augment.json`, `data/KinGPT_compare.json`, `data/KinGPT_reference.json`, caches de scores/retrieval existentes y checkpoint original. Mantener configuración anterior: mismo ejecutable Stockfish, device xpu, batch 8, depth 8, K=5, LLM-K=5, seed 42, 250 ms, Threads=1 y Hash=16 MB en benchmark local. Se rechaza una referencia de identidad/configuración distinta; no se cambia silenciosamente la muestra para obtener resultados favorables. El UCI sigue usando el Retriever configurado por la cadena de proveedores; el benchmark local y el UCI pueden diferir por el estado de las tablas y opciones de proveedor, igual que v23.

MON=1: preflight de `ufasta`; regresiones v22 y v23 y tests v24; control exact/KV; comparación de las siete estrategias originales sobre exactamente las 256 posiciones AUDIT y 24 BK de v23. Los resultados se guardan en journals separados `KinGPT_augment_v24_live_*`. Reejecutar MON=1 para continuar una interrupción; el método seleccionado integra la identidad del journal, por lo que si la selección cambia se utiliza un journal distinto.

MON=2: prueba real UCI de los mismos 24 BK, restricción `searchmoves`, cinco solicitudes cortas/alternadas (1, 5, 250, 1, 250 ms) para ejercitar timeout y recuperación. Se registran legalidad, tiempos, verificaciones y degradaciones. Las pruebas cortas no se incluyen en la puntuación BK. Si una respuesta vence el plazo, su legalidad no es prueba de latencia exacta; se registra la latencia efectiva.

```powershell
.\run_KinGPT_augment_v24.ps1 --mon 2
```

No usar `--clean`. No sobrescribir `KinGPT_augment.json`. El nuevo informe es **`miniMind/data/KinGPT_augment_v24.json`**. El script detiene el avance ante excepciones y conserva journal parcial.

## Control de equivalencia y selección

En 32 posiciones de VALIDATE (misma seed y muestra de v23) y 4 contratos explícitos (promociones, en passant, enroque, inicio), comparar **todas** las log-probabilidades exactas de jugadas legales con KV, verificar top-M y top1. Exact también se contrasta con cache anterior de VALIDATE. KV sólo se selecciona si:

- todos los conjuntos de jugadas y top-M/top1 coinciden;
- error absoluto máximo de logP <= 0.001 en cada posición;
- latencia mediana KV en 32 posiciones es al menos 10% menor que exact (sin incluir calentamiento y posiciones especiales).

Si el gate KV falla por error numérico, incompatibilidad XPU o falta de ventaja temporal, se registra el motivo y se selecciona `exact`, conservando los otros tres cambios. No se declara equivalencia KV cuando falla. Las tolerancias y el umbral temporal son decisiones de ingeniería, no de entrenamiento. La prueba local CPU usó un Transformer causal de dos bloques con el mismo layout de módulos y pesos aleatorios, no el checkpoint de KinGPT. La corrida usa el checkpoint real.

## Lectura de informes

`method`: `equivalent`, `faster`, `selected`, `max_logp_error`, `exact_ms`, `kv_ms`, `median_speedup`. Comparación lado a lado en la máquina actual, no sólo con los tiempos históricos.

`live.audit.summary` y `live.bk.summary`: métricas actuales de los siete modos, cobertura, hits, CPL pareado sobre etiquetas existentes estrictamente comparables, profundidad, tiempos, presupuesto del verificador, errores, fallbacks, `llm_degraded`, `sf_only_verified` (LLM falló pero verificación SF completada), `emergency`, `worker_pending`, `worker_queue_ms`, `worker_compute_ms`, `resource_wall_ms`. `fallbacks` incluye degradaciones que **sí** fueron verificadas; no se interpreta como cantidad de búsquedas abandonadas. Los campos `llm_worker_pending` y `drain_ms` indican trabajo que quedó al retornar. Un resultado de emergencia puede por azar coincidir con el Teacher; queda señalado, sin inventar CP. Los mates se mantienen separados.

`versus_v23`: deltas pareados sobre el mismo FEN y las mismas etiquetas; hit_delta es diferencia absoluta en cantidad de aciertos, hit_delta_ci95 en proporción; CPL sólo cuando ambos tienen valores comparables, tiempo real y presupuesto disponible, legalidad y cantidad de verificaciones. Resultados de búsquedas temporales no son deterministas; los controles actuales SF Verify y Direct son indispensables para separar cambios de carga del sistema de la mejora del código.

`uci`, `uci_vs_v23`: resultados UCI y cambios históricos; `verified_delta` incluye verificación SF-only, `degraded` la distingue. `stress` mide las 5 pruebas cortas. `robustness` indica legalidad y contratos cumplidos. `decision` mantiene el mismo criterio de contribución incremental y ventaja práctica de v23; no fuerza un resultado favorable.

Referencias v23 (informe aportado): AUDIT Augment 187/256, SF Verify 190/256, Direct 182/256, 247/256 verificados, presupuesto mediano de verificación 145 ms. BK Augment 17/24, SF Verify 15/24, Direct 19/24. UCI BK 12/24 verificados. Exact mediana 61.67465 ms. Estas cifras son puntos de comparación, no metas garantizadas.

## Uso UCI

Desde `miniMind/src`, si el informe seleccionó KV:

```powershell
python KinGPT_play.py --mode augment --engine C:/Users/pedro/github/Bobby/stockfish/stockfish.exe --device xpu --depth 8 --k 5 --llm-k 5 --timeout 250 --proposal-method kv
```

Si el informe seleccionó exact, usar `--proposal-method exact` (default conservador). Otros modos y argumentos siguen disponibles. Para el match opcional existente, indicar `--augment-report` con la ruta del nuevo informe, por ejemplo desde tools/train:

```powershell
python KinGPT_match.py --engine C:/Users/pedro/github/Bobby/stockfish/stockfish.exe --policy augment --augment-report ../../data/KinGPT_augment_v24.json --pairs 2 --movetime 250 --max-plies 160 --out ../../data/KinGPT_augment_v24_match.json
```

No se cambia el match ni su metodología. No se ejecuta por default. No se estima Elo a partir de 280 posiciones ni de cuatro partidas.

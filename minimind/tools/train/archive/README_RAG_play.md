# MiniMind-RAG v0.1.15 — motor UCI y Retriever

Parche incremental sobre v0.1.12–v0.1.14; fuente de referencia PicoPixie y Nurse: `akkad(20261201-124109).zip`. No modifica el modelo, tokenizador, entrenamiento, registros de Nurse ni el `etc/retriever.json` existente. Copiar o adaptar `etc/retriever.example.json` si se desean los cuatro proveedores.

## Motor

Desde `miniMind/src` (PowerShell):

```powershell
python RAG_play.py --weights ../assets/checkpoints/rag/best.pt --tokenizer ../assets/rag_tokenizer --device xpu --configure ../etc/retriever.json --engine "C:/ruta/stockfish.exe" --depth 8 --timeout 5000
```

`--weights` obligatorio; se verifica la firma de v0.1.14. `--tokenizer` usa por defecto `assets/rag_tokenizer`, `--device auto`, `--depth 8`, `--timeout 1000` ms. El K viene de la configuración (por defecto 5) o de `--k` (1–16). Sin `--configure`, `--engine` define el proveedor local único; si ninguno se especifica, se aplica fallback legal. Si hay configuración, el `engine` de la entrada stockfish tiene prioridad; el marcador `stockfish` o el campo ausente puede resolverse con `--engine`. No se añade un proveedor fuera del orden configurado.

Comandos UCI: `uci`, `isready`, `ucinewgame`, `position startpos [moves ...]`, `position fen ... [moves ...]`, `go` con `movetime`, relojes/incrementos/movestogo, `depth`, `searchmoves`, `nodes`, `mate`, `ponder`, `infinite`, `stop`, `ponderhit`, `quit`, `setoption name MultiPV value N`, `setoption name RAG K value N`. `debug` y `register` no requieren acciones adicionales para este motor libre. Los límites nodes/mate se trasladan a Stockfish local; se omiten proveedores que no implementan esos límites. `infinite`/`ponder` retienen el resultado de una única inferencia hasta stop/ponderhit, no realizan profundización indefinida. `depth` limita la profundidad solicitada al proveedor, no representa profundidad propia de la red. No hay soporte Chess960.

La salida estándar contiene exclusivamente respuestas UCI, incluyendo `info ... multipv ... pv ...`. Los diagnósticos y probabilidades se envían a stderr. Los CP y mates emitidos proceden del proveedor (perspectiva raíz STM), no de MiniMind. `nodes` son los nodos que informa el proveedor, cuando existen; NPS es nodes / tiempo total transcurrido, no rendimiento tensorial. No se inventan evaluaciones o nodos. El ranking es neuronal y no necesariamente ordenado por CP. Los candidatos se permutan de manera reproducible según FEN y se usan los mismos `prefix_ids`/`rank_candidates` de v0.1.14.

El plazo de `go` está limitado por `--timeout`; se reserva una fracción para inferencia. Si el plazo se agota o se recibe stop, se devuelve la mejor respuesta disponible (candidato del proveedor o fallback legal). La inferencia de Torch y las llamadas de red ya iniciadas pueden terminar posteriormente en un hilo, pero sus resultados tardíos no se emiten. No es un sistema de tiempo real duro. La ejecución simultánea de consultas de un mismo proveedor está prohibida. Un FEN terminal produce `bestmove 0000`; `searchmoves` restringe también el fallback.

## Retriever y configuración

`RAG_retriever.py` mantiene la API directa de v0.1.13 usada por Teacher/Trainer. Para invocarlo con cadena:

```powershell
python RAG_retriever.py --configure ../etc/retriever.json --fen "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1" --k 5 --timeout 5000
```

`RAG_providers.py` implementa la cadena común. Cada entrada tiene `type`, `depth`, `timeout`, `latency`, `throttle`. Los últimos tres en ms. `latency` mide tiempo mínimo desde el inicio de la última llamada. `throttle` se activa al recibir HTTP 4xx; el resto de fallos pasan al próximo proveedor sin imponer esa guarda. Ambos temporizadores son independientes por proveedor, con reloj monotónico y sin esperas artificiales. Un proveedor ocupado o en guarda se omite. El primer resultado con al menos una jugada válida detiene la cadena; no se exigen exactamente K. `providers: []` activa exclusivamente el fallback. Hasta cuatro tipos distintos; no se fusionan fuentes.

- `stockfish`: `engine`, MultiPV con python-chess, `depth`, `timeout`. Se conserva el proceso en una instancia del motor de juego.
- `chess-api`: POST HTTPS a `https://chess-api.com/v1`, JSON `fen`, `variants` (máx. 5), `depth` (máx. 18), `maxThinkingTime` (1..100, `thinking_time` en configuración), `searchmoves` vacío como PicoPixie. Se acepta únicamente `type=bestmove` y FEN coincidente. Se leen `centipawns` o `eval` (peones) y `mate`.
- `stockfish-online`: GET HTTPS a `https://stockfish.online/api/s/v2.php`, `fen`, `depth` (máx. 15), `success=true`, `bestmove`, `evaluation` (peones) o `mate`. No devuelve FEN: respuesta asociada a la solicitud y comprobada contra jugadas legales. Ambos HTTP, conforme a `cloud_https.cpp`, `cloud_pv.hpp` y al adaptador de PicoPixie de la base, se interpretan en perspectiva blanca y convierten a STM. Esta convención necesita validación real contra FEN de negras. Ambos protocolos de referencia aceptan una sola jugada final; no se inventan alternativas ni se rellena con otro proveedor. En esa situación la selección neuronal es trivial.
- `sargon-plus`: `network` (GRMP0001 Grumpy/Bashful), `depth`, `qdepth`, `timeout`. `RAG_sargon.py` invoca la clase real de Nurse `SargonPlusPlayer`, `GrumpyEvaluator` con boost=turbo=0 y captura el último nivel completo por su hook. Los scores raíz ya son STM. El sentinel de mate de Sargon no indica distancia: se conserva `mate_outcome`, sin CP o distancia inventados. Se usa un proceso aislado por consulta, cuyo plazo incluye su inicio; si vence, se pasa al siguiente nivel de contingencia.

`url`, `key` (opcional) y `key_env` permiten configurar HTTP. Preferir variables de entorno para claves; no se copia ninguna clave del repositorio. Los paths de red relativos se resuelven respecto al JSON; un nombre de ejecutable sin path puede buscarse en PATH. Las respuestas se deduplican y validan antes de aceptarse. Si todas fallan, `emergency_candidates` de v0.1.13 garantiza 1..K jugadas legales, priorizando capturas, promociones y orden UCI; CP/mate desconocidos. No se confunde este fallback con un teacher ni se cambia el entrenamiento.

## Pruebas

Desde `miniMind/tools/train`: `python test_RAG_play.py`, `python test_RAG_teacher.py`. Las primeras son pruebas offline con dobles para tablero/proveedores y selector neuronal. Las segundas comprueban regresión del contrato anterior. El entorno de construcción carece de python-chess, transformers, tokenizers, ejecutables UCI, checkpoint entrenado y XPU; no se certifica integración real, latencia Windows ni servicios remotos. En el siguiente parche se añadirán registros Nurse (motor UCI externo, evaluator null), auditoría y Bratko-Kopec.

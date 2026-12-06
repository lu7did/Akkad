# KinGPT-RAG v0.1.27 — consolidación operativa

Base: v0.1.26. No se modifica ningún archivo de la serie RAG de MiniMind, ni los pesos, ni el vocabulario. No se requiere entrenamiento ni repetir benchmarks. Aplicar sobre la raíz Akkad (rutas relativas `miniMind/...`, igual que v0.1.26). Finalizar cualquier corrida antigua antes de aplicar.

## Operación

Una sola vez desde `miniMind/tools/train`:

```powershell
python KinGPT_setup.py --device xpu
```

Para jugar desde `miniMind/src`:

```powershell
python KinGPT_play.py --engine C:/Users/pedro/github/Bobby/stockfish/stockfish.exe --timeout 250
```

Nurse invoca `KinGPT_play.py` con esos mismos argumentos. Defaults conservados de v0.1.26: XPU, depth 8, K=5, LLM K=5, batch 8, timeout 5000 ms si no se expresa, fracción Retriever 0.4, reserva 15 ms, verificador 1 thread y 16 MB de hash. `--configure`, `--verify-engine`, `--assets`, `--weights` y restantes parámetros de producción siguen disponibles. No se modifica la configuración de Nurse.

## Dependencias efectivas

- `src/KinGPT_play.py`: UCI autocontenido; ya no hereda RAG_play ni importa RAG_policy/residual.
- `src/KinGPT_backend.py`: carga y puntuación exacta; se eliminaron generación libre y rutinas de referencia experimentales.
- `src/KinGPT_augment.py`: únicamente cooperación concurrente y verificación; sin `run_mode`, beam, KV ni políticas alternativas. Fallback SF Verify preservado.
- `src/KinGPT_worker.py`: worker persistente v0.1.25, intacto.
- `src/RAG_common.py`, `src/RAG_providers.py`, `src/RAG_retriever.py`: infraestructura compartida legítima, intacta. `src/RAG_sargon.py` únicamente si se configura Sargon-Plus. `etc/retriever.json` si se usa --configure.
- `assets/kingpt/model.py`, `meta.pkl`, `kingpt_chimera_1m-iters.pt`, `manifest.json`, LICENSE; PyTorch, python-chess y Stockfish. Setup ya no descarga los tres bancos de puzzles, pero no borra archivos ya instalados.

El método exacto es el único validado previamente en XPU. No se dispone del resultado real KV de v0.1.24; se archiva junto con los experimentos, no se afirma que sea inferior. Las búsquedas UCI `nodes`/`mate` conservan el bypass de protocolo. Se evita sustituir el fallback legal por una respuesta vacía en ese bypass. No se alteran las reglas de decisión ni los presupuestos de la búsqueda normal.

## Archivar manualmente después de aplicar

El ZIP incremental no borra ni mueve archivos. Guardar los archivos siguientes fuera de los directorios activos. El ZIP separado `KinGPT_legacy_v0.1.26.zip` conserva el estado de los archivos KinGPT originales (incluidos los cuatro reemplazados). Los programas históricos requieren restaurar esa versión en una copia separada de Akkad, no importarlos con v0.1.27. Conservar todos los datasets, checkpoints y JSON/JSONL de resultados.

En `miniMind/src`:
- `KinGPT_kv.py`
- `KinGPT_policy.py`

En `miniMind/tools/train`:
- `KinGPT_bench.py`
- `KinGPT_augment_bench.py`
- `KinGPT_augment_v24_bench.py`
- `KinGPT_match.py`
- `run_KinGPT_RAG.ps1`
- `run_KinGPT_augment.ps1`
- `run_KinGPT_augment_v24.ps1`
- `test_KinGPT_RAG.py`
- `test_KinGPT_augment.py`
- `test_KinGPT_v24.py`
- `test_KinGPT_v26.py`
- `README_KinGPT_RAG.md`
- `README_KinGPT_augment.md`
- `README_KinGPT_v24.md`
- `README_KinGPT_v26.md`

El lanzador local `run_kinGPT_play.ps1` no fue aportado ni modificado; no es dependencia de producción. Archivarlo si se desea estrictamente sólo las dos entradas Python, después de guardar sus argumentos propios. No archivar ni modificar ningún RAG_*.py, test_RAG_*.py o run_train_RAG*.ps1 en esta intervención.

## Verificación opcional

La suite acumulativa de las funciones vigentes se conserva fuera del directorio activo, en `miniMind/archive/KinGPT_v0.1.27/test_KinGPT.py`. No importa ningún test antiguo ni necesita sus archivos. Ejecutar desde la raíz Akkad:

```powershell
python miniMind/archive/KinGPT_v0.1.27/test_KinGPT.py
```

Las pruebas de laboratorio usan PyTorch CPU sintético, respuestas de motores simuladas y worker real. No constituyen pruebas con Chimera, Stockfish o XPU reales. La ejecución UCI real se debe verificar en ufasta. No se ofrece un nuevo benchmark; los informes previos quedan preservados como históricos.

# MiniMind-RAG — diagnóstico integral v0.1.20

Aplicar sobre v0.1.19, descomprimir en la raíz de Akkad. Se agregan cuatro archivos, sin reemplazar ninguno. No ejecutar `--clean`, no repetir Teach ni preparar nuevas posiciones. No se alteran los JSONL, cachés, tokenizer ni checkpoints de producción. El informe se escribe exclusivamente en `miniMind/data/RAG_diagnose_<id>.json` y se actualiza por etapas; un fallo conserva las secciones terminadas. Al finalizar se verifican de nuevo los hashes de los datasets, caches y checkpoint.

## Ejecución única

Desde `miniMind/tools/train`, con el mismo entorno `ufasta` del entrenamiento:

```powershell
.\run_diagnose_RAG.ps1
```

La configuración inicial se tomó de v0.1.19. Si el usuario cambió los parámetros después, ajustar **los del Retriever de TRAIN**, no los del Teacher. El wrapper es independiente; no toca `run_train_RAG.ps1`. También acepta argumentos Python al final, por ejemplo `--depth 8 --timeout 10000`. Equivalente directo:

```powershell
python RAG_diagnose.py --engine 'C:/Users/pedro/github/Bobby/stockfish/stockfish.exe' --device xpu
```

Defaults: TRAIN/VALIDATE/AUDIT existentes, best.pt existente, tokenizer RAG existente, seed=42, batch=32, depth=8, timeout=10000 ms, K=5, lr=3e-4, 128 posiciones y máximo 400 actualizaciones por prueba de memorización. El diagnóstico usa el modelo y las funciones reales de v0.1.14. No genera archivos de pesos ni usa el checkpoint entrenado para los ensayos de memorización.

## Protocolo y coste acotado

1. Verificar FEN y disjunción de los tres datasets; legalidad, unicidad, rankings, scores, perspectiva y correspondencia de las etiquetas del entrenador. Identificar las cachés mediante el hash exacto del entrenador (incluye dataset, ejecutable y parámetros); si falta, se puede identificar una única caché con los mismos FEN, pero se marca la procedencia sin verificar. Si hay ambigüedad, usar `--train-cache` / `--validate-cache`; no se regeneran. Un nombre manual solo verifica contenido, no parámetros, por lo que no obtiene aprobación de procedencia automáticamente.
2. Medir profundidades solicitadas/alcanzadas, cobertura del Teacher, distribución por K, estratos, cotas, ausencia de evaluaciones, contradicciones y diferencias CP entre las mejores alternativas. Reportar mezclas de configuraciones de Teacher (por ejemplo, por resume); no se reemplazan etiquetas.
3. Recuperar una vez los candidatos superficiales de AUDIT (1000 posiciones) con los mismos parámetros de TRAIN. No hay búsquedas profundas, ni evaluación de candidatos faltantes. Las 9000 recuperaciones de TRAIN y VALIDATE se leen de las cachés. Ejecutar también una recuperación superficial por cada una de las 24 posiciones BK. No se realiza ninguna consulta HTTP ni se usan proveedores alternativos: se mide el experimento controlado con Stockfish local.
4. Verificar todos los tokens y etiquetas de TRAIN/VALIDATE, padding, índice de logits, máscara y concordancia entre inferencia individual y batch. Reproducir VALID del checkpoint mediante `RAG_trainer.phase` (mismo orden, seed, batch). Diferencias >0.002 loss o >0.5 puntos porcentuales accuracy, o distinto número de ejemplos, impiden aprobar. No supone que una discrepancia sea necesariamente un bug: también puede ser un checkpoint/dataset distinto o configuración incorrecta.
5. Comparar en VALIDATE y AUDIT, en los mismos candidatos: red entrenada, primer movimiento del Retriever, selección uniforme esperada, cobertura/oráculo. Se informa acierto global y acierto sobre el objetivo disponible (cuando se conoce), y se excluyen K=1 del indicador no trivial. Se mide pérdida CE uniforme real `mean(log K)`, probabilidad máxima, sensibilidad al orden (4 permutaciones de hasta 256 ejemplos) y distribución de slots. Se reconstruye una red inicial aleatoria con la semilla de TRAIN y se compara en VALIDATE; si el entrenamiento comenzó con pesos anteriores, este es solo un baseline aleatorio, no su estado inicial real.
6. Comparar CP loss sobre el mismo subconjunto de ambas estrategias con puntuaciones exactas existentes; separar además el subconjunto con MultiPV y profundidad iguales. Los casos con scores restringidos pueden no ser directamente comparables, se identifican aparte mediante cobertura/metadata. No asignar CP arbitrarios a mates. Informar transiciones de mate y errores >=200 cp sobre posiciones comparables. El promedio aleatorio de CP se calcula solo si se conocen todas las evaluaciones de candidatos. No imputar ceros ni comparar promedios con denominadores distintos. Los intervalos del 95% son aproximados y pareados por FEN; posiciones de una misma partida pueden estar correlacionadas, por lo que no constituyen una prueba de independencia.
7. Bratko-Kopec: comparar primer movimiento, red, cobertura de soluciones y aciertos aleatorios esperados sobre la misma lista de candidatos de cada posición, global/táctica/lever. No es un replay exacto del UCI anterior si se cambiaron parámetros o estado del hash. Aquí se compara la función de selección, no el plazo de tiempo real ni los protocolos de proveedores.
8. Ajustar un clasificador lineal pequeño, únicamente diagnóstico, sobre los scores CP/mate y rangos del Retriever de TRAIN (100 pasos CPU). Evalúa si esa información recuperada tiene potencial adicional frente al rank 1. No lee el FEN ni los scores del Teacher como entradas; las etiquetas son las del entrenamiento actual. No se exporta ni se integra en MiniMind. Un resultado negativo no excluye que un modelo más rico pudiera aprovechar esa información.
9. Ensayo de memorización sobre los mismos 128 FEN no triviales de TRAIN, targets exactos conocidos: dos redes nuevas independientes, AdamW y LR constante de TRAIN. Primero orden fijo por FEN, luego permutaciones de producción. Se registran gradientes por grupo de capas, norma global previa al clipping, desplazamiento de pesos y curvas. La segunda prueba se mide con cuatro órdenes generados independientemente y otros cuatro órdenes al finalizar (pueden coincidir con órdenes vistos en TRAIN). Límite total 800 actualizaciones, se termina antes si alcanza el umbral; evaluación intermedia aproximadamente cada 20 pasos. Es un ensayo de memorización deliberada, no de generalización.

## Decisión preestablecida (no cambiar umbrales después de ver el resultado)

| DECISION | Acción |
|---|---|
| BLOCK_INTEGRITY | No escalar. Corregir el contrato que identifica el informe. |
| BLOCK_CHECKPOINT_REPLAY | No escalar. Alinear checkpoint, configuración y cachés. |
| HOLD_LEARNABILITY_FIXED | No escalar sin cambios: no se llegó a 95% y CE <=0.20 en la prueba fija dentro del presupuesto. No prueba por sí solo un bug. |
| HOLD_LEARNABILITY_SHUFFLED | No escalar sin cambios: la red no llegó a 90% y CE <=0.35 en las permutaciones. El problema puede estar en aprender la correspondencia variable candidato-ID. |
| HOLD_LABEL_QUALITY | Revisar etiquetas si >5% cotas/ausencias no exactas, >5% contradicciones o menos de 90% Teacher más profundo que Retriever. Las profundidades no son una calibración ELO; estos umbrales son criterios operativos de diagnóstico. |
| HOLD_CACHE_PROVENANCE | Confirmar parámetros y caché exactos. |
| HOLD_LOW_HEADROOM | El oráculo mejora menos de 5 puntos porcentuales sobre el rank 1 en VALIDATE. No justifica invertir en este selector sin reconsiderar el objetivo. |
| GO_100K_CONTROLLED | Integridad y aprendizaje básico comprobados, calidad operativa de etiquetas y margen de mejora suficiente. Ampliar a 100000 posiciones preservando el audit independiente y comparar primero contra rank 1. No certifica fuerza ni garantiza mejora sobre Stockfish. |

Los umbrales son decisiones de diseño para este diagnóstico, no resultados empíricos ni estándares universales. Las decisiones de arquitectura, nuevas funciones de pérdida o cambios de tokenizador NO están incorporadas en este parche. La comparación final del futuro modelo debe conservar el mismo AUDIT original (no mezclarlo con el conjunto ampliado ni reusarlo para ajuste). El presente diagnóstico usa VALIDATE para las conclusiones de desarrollo y AUDIT/BK para describir resultados, no para ajustar hiperparámetros.

## Informe único

El JSON contiene `decision`, `contract`, `checkpoint_replay`, `metadata`, `evaluation`, `memorization`, `permutation_sensitivity`, `initial_model_validate`, `shallow_cp_rank_probe`, `bratko_kopec`, `cache`, `read_only_verification` y los hashes de entrada. Incluye resultados individuales de VALIDATE/AUDIT, las curvas de ambas pruebas y las posiciones BK. Si alguna etapa no pudo ejecutarse, `complete=false`, `error` y las secciones ya completadas permiten localizar el fallo. Exit 0 significa diagnóstico completo (incluye HOLD); exit 1 significa incompleto. No es una autorización automática para ejecutar el entrenamiento siguiente.

## Verificación local

`python test_RAG_diagnose.py`. Pruebas de estadísticas, máscaras, etiquetas, caché, decisiones y actualizaciones de PyTorch con modelo de prueba. El ensayo de integración real con Hugging Face se ejecuta si las dependencias están instaladas. En el entorno de construcción faltan python-chess, tokenizers, transformers y Stockfish, por lo que no se certificó aquí la ejecución del diagnóstico real sobre los 10000 FEN ni XPU/PowerShell. Se probó con código real de los contratos de v0.1.12–19 y un modelo sintético para las rutas de PyTorch.

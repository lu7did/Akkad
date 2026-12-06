# KinGPT-RAG v0.1.26 — limpieza de interfaz operativa

Base: parches KinGPT v0.1.22–v0.1.25 aplicados sobre Akkad. Extraer el ZIP en la raíz de Akkad, que contiene `miniMind/`. No se modifica ningún peso, corpus, configuración Nurse, proveedor, política de fallback, worker, cálculo de probabilidades ni algoritmo de búsqueda.

## Jugar

Desde `miniMind/src` (ambiente `ufasta`):

```powershell
python KinGPT_play.py --engine C:/Users/pedro/github/Bobby/stockfish/stockfish.exe --device xpu --depth 8 --k 5 --llm-k 5 --timeout 250
```

En Nurse, usar este programa UCI y quitar de `args` los pares `--mode augment` y `--proposal-method exact` (o `kv` si se hubiera configurado). Quitar también `--alpha`, `--margin`, `--temperature`, `--beam-width`, `--sequential` si existieran. El ZIP no modifica brains.json ni engines.json. El identificador UCI es `KinGPT-RAG 0.1.26`.

La única política normal es Augment concurrente (Retriever y LLM en paralelo, unión, búsqueda restringida). La única inferencia de producción es `exact`, fija en el código; no se hace calibración automática al arrancar. Es la última variante comprobada con los pesos reales sobre XPU (v0.1.23). El resultado real de la prueba KV de v0.1.24 no estaba disponible al preparar este parche. La KV cache permanece como instrumento diagnóstico; no se supone validada ni se elimina su implementación. Si posteriormente se autoriza KV, el cambio es interno y no requiere reincorporar un argumento de selección. Se conservan los fallbacks de v0.1.24/v0.1.25 y el tratamiento de `go nodes` y `go mate` (solo búsqueda del proveedor, sin segunda búsqueda que viole el límite explícito). Las alternativas de políticas anteriores no se exponen mediante UCI ni CLI.

## Pruebas y partidas

```powershell
# Desde miniMind/tools/train
python test_KinGPT_v26.py
python -m unittest discover -s . -p 'test_KinGPT*.py' -v
python KinGPT_match.py --engine C:/Users/pedro/github/Bobby/stockfish/stockfish.exe --pairs 2 --movetime 250
```

El match utiliza siempre el motor de producción y no necesita informes anteriores. Ya no acepta `--policy`, `--report`, `--augment-report` ni `--temperature`. Las opciones de presupuesto, candidatos, dispositivo, pesos y verificador permanecen disponibles. El resultado sigue indicando la política efectiva y el método fijo.

Los ensayos v22/v23 permanecen como referencia histórica; sus etapas UCI se retiran explícitamente porque ya no existe su interfaz experimental. Las funciones de cálculo offline, pruebas unitarias y resultados se preservan. Para reproducir esas etapas UCI hay que usar la versión histórica correspondiente en otra copia del proyecto. No se elimina ningún archivo histórico.

El benchmark v24 conserva el ensayo offline de KV frente a exact y sus siete controles para comparar resultados previos. Su etapa UCI invoca la interfaz vigente sin argumentos retirados y registra `engine_version`, `proposal_method`, `offline_proposal_method` y `same_proposal_method`. Si el método offline fue KV, esa diferencia queda expresamente indicada; no se debe presentar la prueba UCI como una validación de KV. El informe de MON=1 es requisito previo de MON=2. Si ya está corriendo v24, finalizar esa corrida antes de extraer v26 para no mezclar versiones. No se requiere repetir la corrida para utilizar v26 como motor.

## Validación local

35 pruebas previas y 5 nuevas aprobadas, sintaxis Python y CLI verificadas. No se ejecutó el checkpoint real ni Stockfish/XPU/PowerShell en el entorno local de creación del parche. No se atribuye ninguna mejora de fuerza o velocidad a esta limpieza.

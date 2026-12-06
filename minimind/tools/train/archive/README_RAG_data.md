# MiniMind-RAG v0.1.12 — preparación de datos

Parche incremental sobre v0.1.11. Descomprimir en la raíz de Akkad. No sustituye ningún programa existente. Python 3.10+; RAG_extract requiere python-chess (`python -m pip install python-chess`). Prepare y Split solamente usan biblioteca estándar.

Desde `miniMind/tools/train`:

```powershell
python RAG_extract.py --in ../../assets/lichess.jsonl --out ../../assets/rag_extract.jsonl --extract 100000 --presample 1000000 --balance 0.5 --seed 42
python RAG_prepare.py --in ../../assets/rag_extract.jsonl --out ../../assets/rag_pilot.jsonl --sample 10000 --seed 43
python RAG_split.py --in ../../assets/rag_pilot.jsonl --sample 10000 --train ../../assets/rag_train.jsonl --validate ../../assets/rag_validate.jsonl --audit ../../assets/rag_audit.jsonl --pct_train 70 --pct_validate 20 --pct_audit 10 --seed 42
```

En la cadena definitiva Teach enriquecerá el piloto antes de Split. Este parche no incluye Teach, consultas a motores, tokenizer ni entrenamiento. Los ejemplos anteriores sirven para comprobar exclusivamente la preparación.

## Extract

Premuestra de hasta un millón de FEN distintos mediante prioridades pseudoaleatorias BLAKE2b dependientes de semilla (bottom-k), con memoria O(presample). No es un reservoir de registros: cada FEN distinto tiene igual probabilidad de entrar en la premuestra independientemente de su frecuencia. Conserva la primera representación del FEN seleccionado. Se validan posiciones mediante python-chess y se excluyen posiciones sin jugadas o con material insuficiente. La identidad es FEN expandido de cuatro campos, incluidos turno, enroques y en passant textual; no se colapsan derechos de EP no capturables ni se distinguen relojes. No se conserva identidad de partida porque el corpus no la tiene.

Clasificación: fase min(24, N+B+2R+4Q), ambos colores, alta >=18, media >=7, baja resto. Material relativo al turno: P=100,N=320,B=330,R=500,Q=900; losing <=-300, inferior <=-100, balanced <100, superior <300, winning resto. Estos nombres no representan evaluación del motor. Complejidad por prioridad: forced (jaque o <=5 legales), tactical (>=30% capturas/jaques/promociones), combinatorial (>=36 legales), quiet (resto). Cada movimiento táctico se cuenta una sola vez. Los 60 estratos potenciales se balancean con mezcla proporcional/uniforme de factor `--balance` (0.5). Se redistribuyen cuotas que exceden disponibilidades; se redondea por restos para obtener el total exacto. No se imponen las cuotas marginales independientes propuestas como ejemplo. `--dry-run` muestra cuotas sin escribir salida.

El registro original se conserva, agregando o recalculando `stratum` con phase, phase_factor, material_state, material_delta, complexity, legal_moves, tactical_moves, tactical_density, in_check. No se altera la etiqueta humana ni se generan candidatos. Entrada admite conversations del SFT anterior o campo fen (cuatro campos expandidos o FEN estándar). JSONL malformado o FEN sintácticamente incorrecto aborta; posiciones sintácticamente válidas pero ilegales se excluyen en Extract. Prepare y Split no validan legalidad, conservan todos los campos, incluso futuras evaluaciones.

## Prepare y Split

Muestreo uniforme de FEN distintos, no de registros repetidos, con hash y semilla configurable. Si no hay suficientes FEN distintos se aborta sin sustituir salidas. Split exige porcentajes exactos que sumen 100, acepta números decimales y sufijo %, calcula cantidades por restos mayores y evita coincidencia de identidad FEN dentro de una misma división. No garantiza independencia por partida ni entre divisiones generadas en ejecuciones distintas. Preserve una partición fija si necesita comparar ciclos.

## Telemetría y seguridad de archivos

Scan expresa bytes leídos/bytes totales (para no contar todo el archivo en una pasada adicional). Class expresa posiciones de premuestra clasificadas. Extract/Prepare/Split expresan registros escritos/objetivo. Cada fase usa una línea actualizada por retorno de carro, ETA hh:mm, por stderr; se imprime un resumen de cuotas en Extract. No acumula salidas. Se escriben temporales en el directorio destino y se sustituyen con os.replace; en Split todos se preparan antes de sustituirlos, pero las tres sustituciones no son una transacción indivisible. Un fallo de filesystem durante la sustitución puede dejar una mezcla de archivos anteriores y nuevos. No se permite que entradas y salidas coincidan. No se generan logs persistentes en este parche.

## Pruebas

```powershell
python test_RAG_data.py
```

Pruebas de cuotas, FEN, redondeo y pipeline Prepare/Split ejecutadas en Linux con datos sintéticos. La prueba de extracción con python-chess se omite si falta esa dependencia. No se ha probado sobre los 24 millones de registros ni en Windows.

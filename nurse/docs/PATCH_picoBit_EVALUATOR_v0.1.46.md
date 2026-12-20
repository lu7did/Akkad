# Nurse — evaluador picoBit para las cinco cuantizaciones (v0.1.46)

Parche incremental de picoBit posterior al v0.1.45 de cuantización.
Base de registro Akkad main: nurse/etc/engines.json blob
1513cf04c22d8a29c44f3e6079ba5fbcc0377e46.
La entrada nueva es picoBit (el registro de Nurse normaliza IDs a minúsculas
internamente). No se cambian los evaluadores bullet, bnn, npz, grumpy ni los
demás componentes. No se cambia el entrenamiento ni se reexportan pesos.

## Instalación y registro de brains

El ZIP tiene raíz `akkad/`. Aplicarlo sobre el checkout existente.
El registro activo `nurse/etc/brains/brains.json` no está incluido ni
sobrescrito. La utilidad registra cinco perfiles, preservando el resto.

Desde la raíz `akkad` y con el entorno Python operativo:

```powershell
python .\nurse\tools\configure_picobit_brains.py --run $run
```

`$run` es el directorio de la corrida de picoBit que contiene quantization/.
Si la variable no está definida, usar su ruta absoluta. También se puede
previsualizar con `--dry-run`, seleccionar otro archivo con `--brains` y ajustar
los presupuestos comunes con `--depth`, `--qdepth`, `--tmax`, `--timeout`.

| Brain | Player | Evaluator | Network relativa a la corrida |
| --- | --- | --- | --- |
| picobit-fp32 | sargon-plus | picoBit | quantization/fp32/weights.npz |
| picobit-int16 | sargon-plus | picoBit | quantization/int16/weights.npz |
| picobit-int8 | sargon-plus | picoBit | quantization/int8/weights.npz |
| picobit-int4 | sargon-plus | picoBit | quantization/int4/weights.npz |
| picobit-bit | sargon-plus | picoBit | quantization/bit/weights.npz |

Defaults comunes: Depth 2, QDepth 2, tmax 15000 ms, timeout 30000 ms.
La utilidad verifica los cinco candidatos y que pertenezcan al mismo plan.
Sólo actualiza esos cinco IDs (si ya existen, se vinculan a la nueva corrida).
La modificación de brains.json se efectúa de forma atómica. No requiere
modificar manualmente la configuración.

## Benchmark

Desde `akkad`:

```powershell
$env:PYTHONPATH = (Resolve-Path .\nurse\src).Path
python -m nurse.evaluators.picobit --version

python -m nurse.benchmark --brain .\nurse\etc\brains\brains.json `
    --ids picobit-fp32 picobit-int16 picobit-int8 picobit-int4 picobit-bit `
    --bratko-kopec
```

El archivo de pesos es `weights.npz`, nunca best.pt ni la cabecera C.
El evaluador identifica el formato por los arrays internos, sus dimensiones,
dtype y packing en lugar de inferirlo del nombre del directorio. Comprueba
provenance SHA256 si candidate.json y plan.json están disponibles; si se
conserva el manifiesto original valida además la identidad del Sargon.
No necesita el dataset, PyTorch ni el código de entrenamiento para inferir.

## Inferencia

Se conserva 781 -> 64 -> 64 -> 1, BN plegada y activaciones ClippedReLU FP32.
La función de evaluación es clip(alpha*Sargon+beta, -clip, +clip) + residual;
las centipeones se expresan en perspectiva de blancas y se redondean a entero
en la interfaz Nurse. El kernel de Sargon se copia fielmente de
picoBit/tools/train/sargon.py (blob 38a809631d68f4e05491ec774ced98c08d67b23d).
Las características usan idéntico orden de color/pieza/casilla, turno, derechos
de enroque y archivo de en passant.

INT4 y BIT se decodifican una sola vez al cargar, con suma FC1 exacta en int32.
Las capas posteriores mantienen FP32, como el exportador original. Por ello, el
tamaño del archivo cuantizado NO equivale al consumo de RAM durante la prueba
Nurse ni el tiempo de inferencia representa el rendimiento en RP2040/RP2350.
Los resultados de juego con igual profundidad permiten comparar precisión; si
el tiempo se usa como límite, también influyen las diferencias de velocidad.

## Pruebas

```powershell
python -m unittest discover -s nurse\tests -p test_picobit_evaluator.py -v
```

Se verificó la equivalencia numérica con el exportador de las cinco variantes
sobre vectores sintéticos (incluidos extremos), el cálculo de características,
la calibración, el rechazo de archivos modificados y la inscripción de los
cinco brains mediante el registro original. La prueba adicional con un
tablero real se omitió en el entorno de preparación porque no tenía
python-chess. No se ejecutó un torneo ni se midió NPS con los pesos reales.

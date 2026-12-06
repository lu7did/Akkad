# Dimensionamiento de redes neuronales antes del entrenamiento

*Sección complementaria a la documentación técnica de MiniMind — Akkad, diciembre de 2026.*

## 1. Planteamiento

Existen heurísticas, resultados teóricos y leyes empíricas que permiten estimar **a priori** el tamaño razonable de una red neuronal, sin necesidad de entrenar sucesivamente arquitecturas diferentes hasta encontrar una satisfactoria. No existe, sin embargo, una fórmula universal para determinar la cantidad óptima de neuronas a partir de la descripción de un problema. La complejidad de la función objetivo no depende exclusivamente de la dimensionalidad de sus entradas y salidas, sino de su estructura, los datos disponibles, el error tolerado y la arquitectura que se utiliza.

| Método | Fundamento | Aplicabilidad a MiniMind |
|---|---|---|
| Teoría de aproximación | Capacidad matemática para representar funciones | Media |
| Dimensionalidad intrínseca | Complejidad efectiva de los datos o de la optimización | Alta |
| Complejidad de información | Entropía y dependencias entre entradas y salidas | Alta |
| Leyes de escalamiento | Parámetros, datos y cómputo | Alta, con cautela |
| Capacidad estructural | Descomposición en operaciones elementales | Muy alta |

En Transformers conviene distinguir $P$, cantidad de parámetros entrenables; $d$, dimensionalidad interna; $L$, número de bloques; y $N$, cantidad de ejemplos suficientemente diversos. Dos redes con la misma cantidad de parámetros pueden tener capacidades muy distintas: el ancho permite almacenar representaciones simultáneas, mientras que la profundidad permite componer sucesivas transformaciones. No es equivalente tener 12 capas de 768 dimensiones que 48 capas de 384 dimensiones, aunque el coste paramétrico sea aproximadamente similar.

![Ancho frente a profundidad](images/01-ancho-profundidad.png)

*Figura 1. Esquema conceptual de redes densas. Un Transformer real tiene atención, conexiones residuales y bloques no representados aquí.*

## 2. Teoría de aproximación

El teorema de aproximación universal garantiza, bajo condiciones específicas, la existencia de redes capaces de aproximar funciones continuas sobre dominios compactos con error arbitrariamente pequeño. No determina por sí mismo el tamaño óptimo ni garantiza que el entrenamiento encuentre los pesos apropiados.

Para determinadas clases de funciones suaves aparecen cotas del tipo

$$P=O(\varepsilon^{-d_x/s}),$$

donde $d_x$ representa la dimensionalidad de entrada, $s$ un grado de suavidad y $\varepsilon$ el error tolerado. La constante, el exponente y la arquitectura dependen de las hipótesis del teorema. Esta relación no debe aplicarse literalmente a cualquier red. Una estructura composicional puede reducir drásticamente la complejidad necesaria respecto de una aproximación genérica.

![Sensibilidad al cambio de una pieza](images/02-sensibilidad-fen.png)

*Figura 2. Con blancas al turno, una sola modificación de la representación (R por r) cambia material, jaque y movimientos legales. Las letras representan piezas según FEN.*

Esto demuestra por qué la longitud de la entrada no basta para dimensionar un motor de ajedrez.

## 3. Complejidad de información

MiniMind aprende una política $q_\theta(Y\mid X)$, donde $X$ es una posición y $Y$ un movimiento. Cada casilla tiene trece estados simbólicos: doce tipos de piezas contando ambos colores y una casilla vacía. Si se ignorasen todas las restricciones de legalidad, la capacidad informativa del tablero sería

$$I_X=64\log_2(13)\approx236.83\ \text{bits}.$$

Agregando un bit de turno, cuatro bits de enroque y una variable de captura al paso con hasta 17 estados, la cota resulta aproximadamente 245,92 bits. Es una cota de codificación, no la entropía real de las posiciones legales. Las casillas están altamente correlacionadas y la mayor parte del espacio cartesiano no representa partidas válidas. Además, el FEN expandido de Akkad omite contadores de jugadas y repetición: no contiene todo el estado histórico necesario para resolver determinadas reglas de tablas.

Si una posición tiene 35 movimientos legales equiprobables, la entropía de la decisión es

$$H(Y\mid X=x)=\log_2(35)\approx5.13\ \text{bits}.$$

No se puede deducir de ello que baste una red de 246 neuronas. La dificultad reside en la transformación que relaciona los datos de entrada con una política adecuada.

En términos de la distribución verdadera $p$ de jugadas humanas y la distribución aprendida $q_\theta$, la pérdida poblacional por respuesta completa se descompone como

$$\mathcal L(\theta)=H_p(Y\mid X)+\mathbb E_X[D_{KL}(p(Y\mid X)\parallel q_\theta(Y\mid X))].$$

Los logaritmos deben usar una misma base; con logaritmos naturales se mide en nats. El primer término es la incertidumbre inherente a las etiquetas; el segundo es el error probabilístico del modelo. En el entrenador SFT real la pérdida se promedia por token de respuesta, no por jugada completa; esta ecuación explica el objetivo ideal y no identifica directamente su valor numérico con el loss registrado.

Dos grandes maestros pueden elegir movimientos diferentes e igualmente razonables. Una red mayor puede mejorar la aproximación, pero no eliminar la ambigüedad de los datos. Es posible estudiar a priori las repeticiones y las distribuciones de movimientos para FEN idénticos. Con $n_{xy}$ ocurrencias, $n_x=\sum_y n_{xy}$ y $N=\sum_x n_x$, los estimadores empíricos son

$$\widehat H(X)=-\sum_x\frac{n_x}{N}\log_2\frac{n_x}{N},$$
$$\widehat H(Y\mid X)=\sum_x\frac{n_x}{N}\left[-\sum_y\frac{n_{xy}}{n_x}\log_2\frac{n_{xy}}{n_x}\right].$$

La entropía condicional empírica está sesgada hacia abajo cuando cada FEN aparece una sola vez. Debe informarse cuántos registros pertenecen a posiciones repetidas y calcular también la incertidumbre dentro de ese grupo. No se puede interpretar un cero empírico como prueba de determinismo. El filtrado por ganador de `prepare.py` tampoco garantiza que cada movimiento sea óptimo.

## 4. Leyes de escalamiento

Kaplan y colaboradores [1] y Hoffmann y colaboradores [2] estudian relaciones empíricas entre tamaño, datos y coste. Una forma usual es

$$\mathcal L(P,D)=\mathcal L_\infty+\frac{A}{P^\alpha}+\frac{B}{D^\beta},$$

con coeficientes que se ajustan a observaciones de una familia de modelos y corpus. En las condiciones del estudio Chinchilla, un orden de magnitud orientativo fue aproximadamente veinte tokens por parámetro. No constituye una constante universal ni un requisito mínimo de toda red.

Para MiniMind v0.1.10, $P=88\,571\,904$ y el dataset informado contiene 23.998.699 registros. Con un 80 % potencial de entrenamiento y una longitud ilustrativa de 77 tokens por ejemplo:

| Magnitud | Estimación |
|---|---:|
| Registros potenciales TRAIN | 19,2 millones |
| Tokens de secuencia disponibles | 1.478 millones |
| Tokens de respuesta (3 por jugada normal) | 57,6 millones |
| Tokens de secuencia/parámetro | 16,69 |
| Tokens supervisados/parámetro | 0,65 |

El entrenamiento SFT calcula el loss sobre origen, destino, promoción si existe y EOS. El tablero proporciona contexto y participa en el gradiente, pero no aporta 64 objetivos independientes. Por ello no es correcto aplicar la regla 20:1 de pretraining directamente a este caso. Tampoco repetir un registro durante diez epochs equivale a disponer de diez ejemplos independientes.

## 5. Dimensionamiento exacto de MiniMind

La implementación densa utiliza atención agrupada (GQA) con 8 cabezas de consulta y 4 de clave/valor, SwiGLU, RMSNorm y embeddings compartidos. Si $V$ es el vocabulario, $d$ el ancho y $h=d/8$ el tamaño de cabeza, su dimensión intermedia es

$$d_{ff}=64\left\lceil\frac{\pi d}{64}\right\rceil.$$

Las proyecciones Q, K, V y O aportan $d^2+d^2/2+d^2/2+d^2=3d^2$ parámetros por capa. Las tres proyecciones SwiGLU aportan $3dd_{ff}$. Las normalizaciones aportan $2d+2h$ por bloque y $d$ al final. El embedding compartido aporta $Vd$. Por tanto, en la arquitectura concreta sin sesgos,

$$P=Vd+L(3d^2+3dd_{ff}+2d+2h)+d.$$

Despreciando redondeo y normalizaciones:

$$P\approx Vd+3(1+\pi)Ld^2\approx Vd+12.425Ld^2.$$

![Arquitecturas alternativas](images/03-parametros.png)

*Figura 3. Cantidades calculadas con V=100 y GQA 8/4, no mediciones de fuerza.*

![Escalamiento por ancho y profundidad](images/07-escalamiento.png)

*Figura 4. Coste aproximadamente cuadrático con el ancho y lineal con el número de bloques.*

Para $d=768$, $L=12$ y $V=100$ se obtiene $d_{ff}=2432$ y $P=88\,571\,904$. FP32 requiere $4P$ bytes de pesos. AdamW FP32 con gradientes y dos momentos requiere aproximadamente $16P$ bytes como mínimo estructural, unos 1,32 GiB, sin contar activaciones, temporales, cachés o memoria del runtime.

Una estimación de operaciones para una pasada sobre $T$ tokens es

$$F_{\rm fwd}\approx2LT(3d^2+3dd_{ff})+2LdT^2+2TdV.$$

El término cuadrático de atención aproxima el triángulo causal ideal; un kernel puede materializar una cantidad mayor de operaciones. No incluye operaciones menores ni predice directamente la latencia. La memoria y la velocidad dependen también del batch, precisión y hardware.

## 6. Investigaciones específicas de ajedrez

Ruoss y colaboradores publicaron *Amortized Planning with Large-Scale Transformers: A Case Study on Chess* [3], con arquitecturas de aproximadamente 9, 136 y 270 millones de parámetros y supervisión basada en Stockfish. El mayor modelo reportó un Elo blitz de 2895 en Lichess contra humanos sin búsqueda explícita de árbol. Los objetivos incluyen valores y clonación de comportamiento. Esto demuestra que la capacidad de aprender planificación amortizada depende también de la calidad y tipo de las etiquetas, no únicamente de la cantidad de parámetros.

![Comparación de tamaños](images/04-referencias.png)

*Figura 5. Comparación de escala paramétrica. Los objetivos, arquitecturas, corpus y condiciones de evaluación no son equivalentes.*

Maia es otra línea especializada en predecir jugadas humanas [4]. No corresponde extrapolar el Elo de un sistema supervisado por Stockfish ni equiparar precisión de imitación a fuerza de juego. La referencia de MiniMind, 88,57 M, es defendible como punto de partida; no demuestra optimalidad.

## 7. Indicadores sin entrenamiento completo

Los métodos de *zero-cost neural architecture search* [5,6] intentan distinguir arquitecturas usando inicialización y, según el método, entradas y gradientes. Son aproximaciones empíricas; no hay garantía de que ordenen correctamente modelos Transformer de ajedrez.

| Técnica | Qué analiza | Precaución |
|---|---|---|
| NASWOT | Diversidad de patrones de activación | Diseñado originalmente para redes con activaciones binarias tipo ReLU; no trasladar directamente a SwiGLU |
| SynFlow | Sensibilidad de parámetros y flujo | No equivale a medir un gradiente SFT ordinario |
| NTK | Relaciones entre entradas y gradientes | Espectro costoso de calcular exactamente |
| Rango efectivo | Distribución espectral de representaciones | Depende del muestreo, centrado y capa |
| Jacobiano | Sensibilidad de las salidas | Una sonda direccional no estima todo su espectro |

### Rango efectivo

Para representaciones de la última posición del prefijo (delimitador `<move>`), extraídas de $n$ FEN diferentes o repetidos, se forma $A\in\mathbb R^{n\times d}$ y se centra por columna. La descomposición en valores singulares es $A=U\Sigma V^\top$. Si $p_i=\sigma_i/\sum_j\sigma_j$, Roy y Vetterli [7] definen

$$r_{\rm eff}=\exp\left(-\sum_i p_i\ln p_i\right).$$

Para una matriz centrada el rango no excede $\min(n-1,d)$. Cuando todos los valores singulares son cero se informa rango efectivo cero. El cociente respecto de ese techo ayuda a interpretar tamaños de muestra distintos, sin convertirlo en medida absoluta de suficiencia.

![Espectros hipotéticos](images/05-rango-efectivo.png)

*Figura 6. Dos espectros ilustrativos; no corresponden a mediciones del entrenamiento.*

El embedding del delimitador, antes de la atención, es idéntico entre ejemplos y puede tener rango cero; esto es esperado y no un fallo. Un rango bajo después de varias capas puede sugerir concentración de las representaciones, pero las representaciones iniciales pueden cambiar al aprender. Un rango alto tampoco garantiza comprensión ajedrecística.

### Flujo de gradientes y Jacobiano

Una pasada forward y backward con la máscara SFT permite calcular, para cada bloque $l$, la norma $\|\nabla_{\theta_l}\mathcal L\|_2$ y su cociente respecto de $\|\theta_l\|_2$. Gradientes no finitos o sistemáticamente nulos en bloques que deberían participar merecen investigación; no existe un rango universal óptimo.

Para el Jacobiano $J=\partial z/\partial E$, siendo $z$ los logits al final del prefijo y $E$ los embeddings de entrada, una sonda aleatoria unitaria $v$ permite calcular exactamente el producto vector-Jacobiano $J^\top v$ mediante diferenciación inversa. Su norma informa sensibilidad en esa dirección; no es una estimación completa del número de condición ni un NTK. En `capacity.py` no se realiza ningún paso de optimizador.

## 8. Dimensionalidad intrínseca

Li y colaboradores [8] propusieron medir la dimensionalidad intrínseca de la optimización restringiendo los parámetros a un subespacio aleatorio:

$$\theta=\theta_0+Rz,\qquad R\in\mathbb R^{P\times k},\quad z\in\mathbb R^k,\quad k\ll P.$$

Si se obtiene una pérdida objetivo optimizando pocos grados de libertad, se aprende algo sobre la dimensión necesaria en esa parametrización. No se deduce automáticamente que una red convencional de $k$ parámetros pueda alcanzar el mismo rendimiento. Este procedimiento requiere entrenamiento y no satisface completamente una exigencia *training-free*.

Como diagnóstico de datos sin entrenamiento, `capacity.py` calcula el número de componentes principales que explican el 95 % de la varianza de un tablero one-hot de $64\times13=832$ componentes. Este valor describe una representación lineal de las casillas; no es la dimensión intrínseca de la política ni un tamaño recomendado de red. No incluye los derechos especiales en ese cálculo PCA.

## 9. Heurística estructural

![Descomposición funcional](images/06-complejidad-estructural.png)

*Figura 7. Descomposición conceptual de las operaciones que una política necesita representar; no equivale a asignar una función fija a cada capa.*

Identificar piezas, comprender trayectorias y obstáculos, detectar relaciones de ataque y defensa, reconocer estructuras posicionales, componer amenazas y decidir entre movimientos son tareas diferentes. La atención facilita interacciones entre posiciones visibles bajo la máscara causal. Sin embargo, el Transformer de propósito general no incorpora explícitamente la geometría bidimensional ni las reglas de ajedrez. La arquitectura puede aprovechar conocimiento del dominio para reducir el trabajo que debe realizar exclusivamente a partir de los ejemplos.

## 10. Programa de análisis previo: capacity.py

Se propone un analizador común para candidatos MiniMind, sin tocar pesos entrenados ni ejecutar actualizaciones. En este primer desarrollo es específico del contrato SFT de Akkad (FEN expandido, tokenizer de 100 símbolos, `model_minimind.py`). No se integra automáticamente en MON ni modifica el entrenamiento activo.

Desde `miniMind/tools/train`:

```powershell
python capacity.py --in ../../assets/lichess.jsonl --tokenizer ../../assets/chess_tokenizer --sample 4096 --dim 768 --layers 12 --device xpu --out capacity.json
```

Para comparar candidatos usando exactamente los mismos ejemplos:

```powershell
python capacity.py --in ../../assets/lichess.jsonl --sample 4096 --probe-sample 1024 --candidates 256x6,384x8,512x8,512x12,768x12 --device xpu --out capacity_comparison.json
```

| Análisis | Resultado |
|---|---|
| Muestreo | Reservoir sampling uniforme sin reemplazo sobre registros de todo el archivo |
| Diversidad | FEN distintos, fracción repetida, entropía marginal y condicional empírica |
| Cobertura | Entropía por casilla, movimientos legales promedio y fase material aproximada |
| PCA | Componentes para 95 % de varianza del tablero one-hot |
| Rango efectivo | Embedding, bloques y normalización final, en el token de decisión |
| Jacobiano | Norma de una sonda vector-Jacobiano de logits respecto a embeddings |
| Gradientes | Normas por bloque sobre loss SFT, sin actualización |
| Coste | Parámetros reales y fórmula, pesos, AdamW estructural, FLOPs aproximados |
| Hardware | Latencia media de batch de prefijos sincronizada, throughput y pico asignado CUDA/XPU cuando disponible |

La fase se aproxima mediante pesos de material no peón: caballo/alfil 1, torre 2, dama 4. Un total mayor o igual a 18 se clasifica como material alto; hasta 6, bajo; el resto, intermedio. No es una clasificación exacta de apertura, medio juego o final. Los umbrales son convenciones del analizador.

`--sample` limita los registros usados para estadísticas, `--probe-sample` los empleados para las sondas neuronales; por defecto 4096 y 512. Para comparar anchos de 768 o más conviene `--probe-sample 1024` o superior. `--seed` fija la selección y la inicialización; comparar varias semillas es más fiable que una sola. `--batch` controla la pasada de inferencia, `--grad-batch` el coste de backward, `--repeats` las repeticiones de latencia. `--data-only` omite la red y no necesita tokenizer ni PyTorch. El archivo JSON recoge la huella del dataset, los parámetros y los resultados. El coste de leer los 24 millones de registros es inevitable para el muestreo uniforme de una pasada y puede ser considerable. No es necesario hacerlo mientras la GPU está entrenando.

No se calcula SynFlow, NASWOT, el NTK completo ni el espectro completo del Jacobiano. Se evita confundir una sonda económica con una implementación completa de esos métodos. No se recomienda automáticamente una arquitectura, porque no hay umbrales de validez demostrados para MiniMind.

## 11. Evaluación preliminar de la arquitectura actual

| Capacidad | Parámetros | Interpretación orientativa |
|---|---:|---|
| Muy pequeña | 1–5 M | Representaciones compactas |
| Pequeña | 5–20 M | Política económica |
| Intermedia | 20–50 M | Mayor capacidad de representación |
| Grande | 50–150 M | Alta capacidad en un dominio especializado |
| Muy grande | 150–300 M | Mayor coste potencial |

Estos rangos son categorías de ingeniería propuestas, no cotas científicas. Con 161.455 registros TRAIN en el experimento actual, el cociente es $88\,571\,904/161\,455\approx548.6$ parámetros por registro. Si se usara aproximadamente el 80 % de los 24 millones de registros disponibles, sería $88\,571\,904/19\,198\,959\approx4.61$. No existe un límite universal de esta relación; refleja únicamente un cambio importante en la cantidad de ejemplos disponibles por parámetro.

## 12. Conclusión

La pregunta de ingeniería es cuál es la arquitectura de menor coste capaz de representar la función objetivo con la precisión requerida, dadas la información disponible y las restricciones del hardware:

$$\min_{\mathcal A} C(\mathcal A)\quad\text{sujeto a}\quad\mathbb E[\mathcal L(f_{\mathcal A}(X),Y)]\le\varepsilon.$$

El coste puede representar parámetros, memoria, FLOPs, latencia y energía. Sin entrenamiento se pueden descartar opciones inviables por coste, problemas de propagación o cobertura insuficiente de los datos, pero no garantizar una pérdida futura ni un Elo. Para MiniMind no aumentaría de momento los 88,57 millones de parámetros: primero examinaría la diversidad de los datos disponibles, el coste y las sondas iniciales de arquitecturas más económicas. La validación posterior con Bratko-Kopec y Stockfish seguirá siendo necesaria para decidir si se conserva la fuerza ajedrecística.

## Referencias

1. Kaplan et al. (2020), *Scaling Laws for Neural Language Models*. https://arxiv.org/abs/2001.08361
2. Hoffmann et al. (2022), *Training Compute-Optimal Large Language Models*. https://arxiv.org/abs/2203.15556
3. Ruoss et al. (2024), *Amortized Planning with Large-Scale Transformers: A Case Study on Chess*. https://arxiv.org/abs/2402.04494
4. McIlroy-Young et al. (2020), *Aligning Superhuman AI with Human Behavior: Chess as a Model System*. https://arxiv.org/abs/2006.01855
5. Mellor et al. (2021), *Neural Architecture Search without Training*. https://arxiv.org/abs/2006.04647
6. Tanaka et al. (2020), *Pruning Neural Networks without Any Data by Iteratively Conserving Synaptic Flow*. https://arxiv.org/abs/2006.05467
7. Roy y Vetterli (2007), *The Effective Rank: A Measure of Effective Dimensionality*. EUSIPCO 2007, Poznań.
8. Li et al. (2018), *Measuring the Intrinsic Dimension of Objective Landscapes*. https://arxiv.org/abs/1804.08838

Todas las figuras son recreaciones originales de los esquemas de la discusión anterior, con escalas matemáticamente calculadas o explícitamente ilustrativas. Las referencias 1–8 aportan antecedentes científicos; las cifras locales proceden de la arquitectura y de la telemetría suministrada, no de una ejecución de `capacity.py` sobre el dataset real.

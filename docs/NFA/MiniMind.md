# MiniMind: aprender a jugar al ajedrez mediante un Transformer causal

*Documento técnico del proyecto Akkad — implementación posicional SFT v0.1.9*  
*3 de diciembre de 2026*

## Resumen

MiniMind es una implementación compacta de un modelo de lenguaje autorregresivo basado en Transformers. En vez de construir una función de evaluación ajedrecística mediante reglas explícitas o entrenar una red para aproximar una puntuación de Stockfish, Akkad utiliza esta arquitectura para aprender una distribución de probabilidad de movimientos condicionada por la posición. El problema se convierte en una tarea de aprendizaje supervisado: dado un tablero, producir una jugada en notación UCI. La representación de entrada es una variante expandida de FEN y la salida consiste en dos coordenadas y, cuando corresponde, una pieza de promoción.

Esta versión utiliza un Transformer denso de 12 capas, dimensión interna 768, ocho cabezas de atención, cuatro cabezas de claves y valores y un vocabulario fijo de 100 símbolos. Tiene 88.571.904 parámetros entrenables. Una capa simbólica externa enumera los movimientos legales; la red puntúa sus secuencias completas y el motor elige una de ellas. No realiza búsqueda minimax, MCTS ni evaluación neuronal del valor de la posición. La calidad de su juego se mide mediante validación independiente, el test Bratko-Kopec y comparaciones contra Stockfish.

**Alcance.** El documento describe el código entregado en los parches v0.1.6–v0.1.9, no una certificación del rendimiento del entrenamiento que está ejecutándose. Se inspeccionaron los archivos de esos parches. Las figuras son originales; los ejemplos de probabilidades y resultados son didácticos salvo indicación explícita. Se interpreta «goldfish» como Stockfish, motor utilizado realmente por `audit.py`.

## Índice

1. [Del lenguaje al ajedrez](#1-del-lenguaje-al-ajedrez)
2. [Arquitectura neuronal](#2-arquitectura-neuronal)
3. [Representación del problema](#3-representación-del-problema)
4. [El tokenizador](#4-el-tokenizador)
5. [Pretraining y SFT](#5-pretraining-y-sft)
6. [Entrenamiento matemático y operacional](#6-entrenamiento-matemático-y-operacional)
7. [Inferencia y paralelismo](#7-inferencia-y-paralelismo)
8. [Alucinaciones y legalidad](#8-alucinaciones-y-legalidad)
9. [Interfaz UCI](#9-interfaz-uci)
10. [Verificación ajedrecística](#10-verificación-ajedrecística)
11. [Límites y evolución](#11-límites-y-evolución)
12. [Referencias](#12-referencias)

## 1. Del lenguaje al ajedrez

### 1.1. Qué es un modelo de lenguaje

Un modelo de lenguaje aprende una distribución sobre secuencias discretas. Para una secuencia de tokens $x_1,\dots,x_T$, la regla de la cadena permite factorizar su probabilidad conjunta:

$$
P_\theta(x_1,\ldots,x_T)=\prod_{t=1}^{T}P_\theta(x_t\mid x_{<t}).
$$

El vector $\theta$ reúne los parámetros de la red. La palabra *autorregresivo* significa que cada símbolo se predice condicionado por los precedentes. Un token puede ser una palabra, un fragmento de palabra, un carácter o una unidad de un lenguaje formal. No existe una obligación matemática de trabajar con lenguaje natural.

En el ajedrez, la tarea que nos interesa es aprender $P_\theta(m\mid s)$, donde $s$ representa una posición y $m$ un movimiento. El modelo aprende regularidades estadísticas de los ejemplos, no ejecuta por sí mismo las reglas de la FIDE. El mismo principio que permite completar una frase permite completar una consulta con una jugada.

### 1.2. Dos enfoques dentro de Akkad

La primera versión de MiniMind utilizaba un vocabulario de 4.547 tokens y aprendía a continuar secuencias completas de movimientos. El modelo recibía, por ejemplo, `BOS e2e4 e7e5 g1f3` y predecía el movimiento siguiente. Para comprender una posición intermedia debía inferir implícitamente el estado de las piezas a partir del historial. Una posición FEN aislada, como las del Bratko-Kopec, no aportaba esa información a la red.

La versión actual suministra directamente el estado del tablero. Se cambia el problema de *modelado de partidas* a *aprendizaje de una política posicional*. No se cambia el principio autorregresivo del Transformer; se modifica la codificación de los datos, la arquitectura dimensional y el objetivo de optimización.

![Cadena de MiniMind en Akkad](images/01-arquitectura.png)

*Figura 1. Flujo completo: preparación de datos, entrenamiento, checkpoint, inferencia y evaluación. El motor de referencia no interviene en el gradiente SFT actual.*

Una política no es lo mismo que una función de valor. Una política asigna probabilidades a acciones; una función de valor estima un resultado esperado, por ejemplo $V(s)=\mathbb E[z\mid s]$ con $z\in\{-1,0,1\}$. MiniMind dispone de la primera, no de la segunda. En AlphaZero, por comparación, se entrenan ambas y se emplea búsqueda Monte Carlo; una NNUE convencional aproxima una evaluación escalar empleada en una búsqueda. MiniMind actual es una política causal de decisión directa.

## 2. Arquitectura neuronal

### 2.1. Modelo denso y parámetros

MiniMind es un Transformer **decoder-only**: no tiene un encoder separado ni atención cruzada. Es una sucesión de bloques de autoatención causal y redes densas no lineales. El archivo local `src/model_minimind.py` ofrece también una variante Mixture of Experts (MoE), pero Akkad selecciona `use_moe=False`. Todas las posiciones pasan por los mismos pesos de cada bloque.

| Parámetro | Símbolo | Valor en Akkad |
|---|---|---:|
| Vocabulario | $V$ | 100 |
| Dimensión oculta | $d$ | 768 |
| Capas | $L$ | 12 |
| Cabezas de consulta | $h_q$ | 8 |
| Cabezas K/V | $h_{kv}$ | 4 |
| Dimensión por cabeza | $d_h=d/h_q$ | 96 |
| Dimensión intermedia | $f$ | 2432 |
| Contexto máximo | $T_{max}$ | 128 |
| Normalización | | RMSNorm |
| Activación | | SiLU, estructura SwiGLU |
| Posición | | RoPE, base $10^6$ |
| Dropout | | 0 por defecto |
| Embedding y salida | | Pesos compartidos |

La dimensión intermedia se obtiene mediante $f=64\lceil d\pi/64\rceil$. Esta elección proviene del código local, no de una ley general de los Transformers.

![Arquitectura tensorial](images/02-transformer.png)

*Figura 2. Los identificadores discretos se convierten en vectores y se transforman en logits sobre los 100 tokens.*

### 2.2. Embedding

Un token es inicialmente un entero, no un número con significado ordinal. Para una matriz entrenable $E\in\mathbb R^{V\times d}$, la representación inicial de un token $x_t$ es la fila $E_{x_t,:}$. Una secuencia de longitud $T$ se convierte así en una matriz $H^{(0)}\in\mathbb R^{T\times d}$; un batch de $B$ secuencias tiene forma $B\times T\times d$.

Dos símbolos como `e2` y `e4` no tienen por qué tener embeddings cercanos inicialmente. Su semejanza, si emerge, es consecuencia del gradiente y de sus funciones en los ejemplos. Las coordenadas del vocabulario tampoco contienen por sí mismas reglas geométricas: su interpretación se aprende.

### 2.3. Un bloque Transformer

![Bloque pre-norm](images/03-bloque.png)

*Figura 3. Cada bloque contiene dos subcapas, ambas precedidas por RMSNorm y acompañadas por conexiones residuales.*

Para una entrada $H$ se calcula:

$$
U=H+\operatorname{Attn}(\operatorname{RMSNorm}_1(H)),\qquad
H'=U+\operatorname{MLP}(\operatorname{RMSNorm}_2(U)).
$$

La conexión residual conserva una ruta directa para información y gradientes. La normalización previa (*pre-norm*) contribuye a estabilizar la optimización de redes profundas. Los pesos de los doce bloques son independientes; no se reutiliza un único bloque doce veces con pesos compartidos.

### 2.4. RMSNorm

Para un vector $x\in\mathbb R^d$:

$$
r(x)=\sqrt{\frac1d\sum_{i=1}^d x_i^2+\epsilon},\qquad
\operatorname{RMSNorm}(x)_i=\gamma_i\frac{x_i}{r(x)}.
$$

$\gamma$ es un vector entrenable y $\epsilon=10^{-6}$ en la configuración del modelo. A diferencia de LayerNorm, RMSNorm no resta la media. Normaliza la magnitud cuadrática media. El modelo también normaliza Q y K por cabeza antes de aplicar RoPE.

### 2.5. Atención: consultas, claves y valores

La autoatención permite que un token incorpore información de otros tokens anteriores. A partir de $X=\operatorname{RMSNorm}(H)$ se calculan tres proyecciones lineales:

$$
Q=XW_Q,\qquad K=XW_K,\qquad V_a=XW_V.
$$

Se usa $V_a$ para distinguir los valores de atención del tamaño de vocabulario $V$. Q expresa qué información consulta un estado; K permite establecer la afinidad con otros estados; $V_a$ contiene los vectores que se combinan.

Para una cabeza, después de la normalización y rotación de Q/K:

$$
A=\operatorname{softmax}_{j}\left(\frac{QK^\top}{\sqrt{d_h}}+M\right),\qquad Y=AV_a.
$$

La división por $\sqrt{d_h}$ evita que la escala de los productos internos crezca excesivamente con la dimensión. El softmax convierte cada fila de afinidades en ponderaciones no negativas que suman uno. El término $M$ es la máscara causal:

$$
M_{ij}=\begin{cases}0&j\leq i,\\-\infty&j>i.\end{cases}
$$

![Máscara triangular](images/15-mascara-causal.png)

*Figura 4. El token de la fila i puede consultar las columnas anteriores y la propia. No puede consultar símbolos futuros.*

En el problema de ajedrez, un token de respuesta puede atender a las 64 casillas anteriores y los derechos especiales. Los estados internos pueden construir relaciones entre piezas y casillas, aunque no existe una garantía de que descubran conceptos equivalentes a clavadas o ataques. La atención no es un motor de reglas ni una explicación causal fiable de la decisión.

### 2.6. Grouped Query Attention (GQA)

![GQA](images/04-gqa.png)

*Figura 5. Ocho cabezas Q comparten cuatro pares K/V; cada par K/V sirve a dos cabezas de consulta.*

En multi-head attention convencional las cabezas Q, K y V tienen la misma cantidad. GQA conserva ocho Q y utiliza cuatro K/V. Para la cabeza $a\in\{0,\ldots,7\}$ se usa el grupo $g(a)=\lfloor a/2\rfloor$. Las matrices tienen formas:

$$
W_Q\in\mathbb R^{768\times768},\quad
W_K,W_V\in\mathbb R^{768\times384},\quad
W_O\in\mathbb R^{768\times768}.
$$

La salida concatena las ocho cabezas y aplica $W_O$. El código utiliza `repeat_kv` para presentar los pares compartidos a la operación de atención. GQA reduce parámetros y memoria de la caché K/V respecto de ocho cabezas K/V independientes. No implica que la ejecución material de todas las operaciones se divida exactamente por dos.

### 2.7. RoPE: Rotary Positional Embedding

La autoatención necesita distinguir el orden de la secuencia. RoPE representa la posición mediante rotaciones de componentes de Q y K. Para el par de coordenadas $i$ de una cabeza, se define una frecuencia $\omega_i=\Theta^{-2i/d_h}$, con $\Theta=10^6$ en esta red. El ángulo en la posición $t$ es $t\omega_i$.

$$
R(\phi)=\begin{pmatrix}\cos\phi&-\sin\phi\\\sin\phi&\cos\phi\end{pmatrix},\quad
q_t'=R_tq_t,\quad k_j'=R_jk_j.
$$

La implementación empareja componentes de las dos mitades del vector (`rotate_half`), una convención equivalente a organizar pares de rotación de modo distinto. Como $R_t^\top R_j=R_{j-t}$, el producto interno incorpora información de desplazamiento relativo:

$$
(q_t')^\top k_j'=q_t^\top R_{j-t}k_j.
$$

La posición de secuencia no equivale a una coordenada geométrica bidimensional del tablero. El orden fijo a8–h1 ofrece una correspondencia estable; aprender relaciones horizontales, verticales y diagonales sigue siendo responsabilidad de la red.

### 2.8. Red feed-forward: SwiGLU

![SwiGLU](images/05-swiglu.png)

*Figura 6. Dos proyecciones expanden la dimensión oculta; una actúa como puerta no lineal sobre la otra.*

Cada bloque posee una red densa aplicada independientemente a cada token:

$$
\operatorname{SiLU}(z)=z\sigma(z),\qquad \sigma(z)=\frac{1}{1+e^{-z}},
$$

$$
\operatorname{MLP}(x)=W_{down}\left[\operatorname{SiLU}(W_{gate}x)\odot(W_{up}x)\right].
$$

En esta ecuación se adopta la convención de vectores columna. $W_{gate},W_{up}\in\mathbb R^{2432\times768}$, $W_{down}\in\mathbb R^{768\times2432}$; $\odot$ representa multiplicación componente a componente. El mecanismo permite modular las características antes de regresar a dimensión 768. La atención intercambia información entre tokens; el MLP transforma las características de cada token. Ambos son necesarios.

### 2.9. Cabeza de lenguaje y distribución de salida

Tras el último bloque se aplica RMSNorm final. El modelo proyecta el estado $h_t$ a 100 logits:

$$
z_t=Eh_t,\qquad p_{t,k}=\frac{\exp(z_{t,k})}{\sum_{j=1}^{100}\exp(z_{t,j})}.
$$

Se reutiliza $E$ como matriz de salida (*weight tying*). Los logits son números reales sin interpretación probabilística directa; solo el softmax proporciona una distribución. No son centipeones ni estimaciones de probabilidad de ganar una partida.

### 2.10. Conteo exacto de parámetros

No basta multiplicar 768 por 12. Las matrices de proyección son cuadráticas en la dimensión y el MLP contiene tres matrices grandes. El código no usa sesgos en estas proyecciones. Por bloque:

$$
N_{attn}=2d^2+2d(h_{kv}d_h)=1.769.472,
$$

$$
N_{MLP}=3df=5.603.328,
$$

$$
N_{norm}=2d+2d_h=1.728.
$$

El total es:

$$
N=Vd+L(N_{attn}+N_{MLP}+N_{norm})+d=88.571.904.
$$

| Componente | Parámetros |
|---|---:|
| Embedding compartido | 76.800 |
| Atención en 12 capas | 21.233.664 |
| MLP en 12 capas | 67.239.936 |
| Normalizaciones de bloques | 20.736 |
| Normalización final | 768 |
| Total | 88.571.904 |

![Distribución de parámetros](images/19-parametros.png)

*Figura 7. Reducir el vocabulario no elimina el coste dominante: más de tres cuartas partes de los parámetros pertenecen a los MLP.*

A FP32, los pesos ocupan aproximadamente 338 MiB. Pesos, gradientes y dos momentos de AdamW requieren en conjunto cerca de 1.352 MiB, sin contar activaciones, memoria temporal, cachés ni copias de checkpoints. La complejidad aproximada por bloque para una secuencia completa es $O(Td^2+Tdf+T^2d)$; el término cuadrático en T corresponde a la atención.

## 3. Representación del problema

### 3.1. De PGN a ejemplos supervisados

PGN (*Portable Game Notation*) almacena partidas, cabeceras, movimientos y resultados. No es el formato directo de entrenamiento del modelo. `prepare.py` procesa PGN individuales, directorios, expresiones glob y archivos comprimidos Zstandard (`.zst`), utilizando `python-chess` para reconstruir tableros y validar movimientos.

![Extracción de ejemplos](images/06-datos.png)

*Figura 8. Cada ejemplo contiene la posición inmediatamente anterior a un movimiento seleccionado, no la posición resultante.*

El filtro conserva los movimientos de blancas si ganaron las blancas, los de negras si ganaron las negras y los de un color sorteado por partida si hubo tablas. Exige Elo mayor que 2000 para cada jugador cuyo rating esté disponible. Descarta partidas incompletas, errores de análisis, resultados inconsistentes, variantes no estándar y partidas de menos de diez plies por defecto (`--movemin`). Un ply es una jugada individual de un color. No se exige que el ganador haya ejecutado mate: una partida terminada por abandono puede ser válida.

Este filtro aproxima una preferencia por ejemplos de jugadores fuertes y victoriosos. No garantiza que cada movimiento guardado sea óptimo. Un jugador puede cometer errores y ganar por errores posteriores del adversario. El conjunto de datos expresa una distribución de decisiones humanas seleccionadas, no una verdad única para cada tablero.

### 3.2. FEN convencional y FEN expandido

FEN (*Forsyth–Edwards Notation*) describe una posición mediante seis campos: colocación de piezas, turno, derechos de enroque, casilla de captura al paso, contador de medias jugadas y número de movimiento. Akkad utiliza una representación propia derivada de FEN con cuatro campos.

FEN convencional de la posición inicial:

```text
rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1
```

FEN expandido:

```text
rnbqkbnrpppppppp................................PPPPPPPPRNBQKBNR w KQkq -
```

![Tablero de entrada](images/18-tablero.png)

*Figura 9. El tablero contiene exactamente 64 caracteres, recorridos por filas desde a8 hasta h1. Las letras son símbolos, no números de material.*

| Campo | Semántica |
|---|---|
| 64 caracteres | Piezas blancas mayúsculas, negras minúsculas, punto para casilla vacía. |
| `w` / `b` | Color que juega. |
| `KQkq` o subconjunto / `-` | Derechos históricos de enroque. |
| Coordenada o `-` | Casilla objetivo de captura al paso; se conserva incluso si no hay una captura legal inmediata. |

Después de `e2e4` el campo de captura al paso es `e3`, según la convención de FEN usada por `board.fen(en_passant='fen')`. Enrocar no es equivalente a observar un rey y una torre en sus casillas iniciales: es necesario conservar los derechos. El símbolo de captura al paso tampoco se deduce siempre de la colocación de piezas.

Esta representación no es un FEN estándar directamente aceptable por todas las bibliotecas. Se reconstruye uno convencional al usar `board_from_expanded`, con contadores `0 1` para el análisis aislado. La omisión de los contadores y del historial implica que el estado neuronal no contiene toda la información para decidir reclamaciones de tablas por repetición o regla de cincuenta jugadas. El motor UCI sí mantiene el tablero y el historial que recibe del cliente. No se debe confundir suficiencia para legalidad local con suficiencia para modelar todo el estado de una partida.

### 3.3. UCI: representación del movimiento

UCI utiliza coordenadas de origen y destino, con una letra adicional para promociones. Ejemplos: `e2e4`, `e1g1` (enroque corto blanco), `e5d6` (posible captura al paso), `e7e8q` (promoción a dama). La notación no requiere indicar el nombre de la pieza: se obtiene del tablero.

### 3.4. JSON Lines

JSONL almacena un objeto JSON válido por línea. No es un array global y no requiere cargar el archivo entero. El formato producido por `prepare.py` es:

```json
{"conversations":[{"role":"user","content":"rnbqkbnrpppppppp................................PPPPPPPPRNBQKBNR w KQkq -"},{"role":"assistant","content":"e2e4"}]}
```

Los roles representan consulta y respuesta; no existe una conversación real entre personas. Cada registro es independiente. No se almacena un ID de partida, el Elo ni el resultado. Se pueden concatenar datasets válidos; el preparador valida la estructura existente antes de agregar ejemplos. El proceso no deduplica registros: ejecutar repetidamente el mismo origen incrementa su peso estadístico. También hace una pasada de conteo para mostrar progreso por archivo y por partida, y descomprime mediante streaming.

El entrenador indexa offsets de bytes de las líneas, realiza acceso aleatorio al archivo y tokeniza al recuperar cada ejemplo. Esta estructura hace viable trabajar con archivos grandes sin retener todos sus textos en RAM. Los índices también consumen memoria y el acceso aleatorio puede ser un cuello de botella de almacenamiento. El JSONL de la versión anterior (`{"tokens":[...]}`) no es compatible con este esquema.

## 4. El tokenizador

### 4.1. Por qué existe un tokenizador

Una red neuronal no procesa cadenas directamente. Necesita índices discretos que seleccionen filas del embedding. El tokenizador establece una correspondencia determinista entre texto e identificadores; el vocabulario, la pretokenización, los símbolos especiales y la decodificación forman parte del contrato del modelo.

En un LLM general suele interesar un vocabulario de subpalabras obtenido estadísticamente mediante BPE u otros métodos. En ajedrez, los símbolos son conocidos de antemano. Se puede construir un vocabulario exacto sin aprender fusiones estadísticas.

### 4.2. Vocabulario de 100 tokens

Se conserva el orden de la propuesta `crear_tokenizador_ajedrez.py` del documento GMAIL003, con una corrección a su pretokenizador y un delimitador añadido.

| Identificadores | Significado |
|---|---|
| 0 | `<unk>`: desconocido |
| 1 | `<s>`: inicio (BOS) |
| 2 | `</s>`: fin (EOS) |
| 3 | `<pad>`: relleno |
| 4–34 | 31 caracteres distintos de FEN/UCI, incluidos espacio y punto |
| 35–98 | Las 64 coordenadas a1…h8 (orden por columna y después fila) |
| 99 | `<move>`: inicio de respuesta |

Las cuatro letras de promoción (`q`, `r`, `b`, `n`) ya forman parte de los caracteres de piezas. Los duplicados se eliminan preservando el primer orden. El mismo símbolo `b` puede actuar como pieza negra, turno o columna en contextos diferentes. El modelo distingue esas funciones mediante su posición y su contexto.

La versión de referencia del PDF separaba solo por espacios; con un modelo WordLevel, eso convertiría todo el tablero continuo en un token desconocido. Akkad utiliza una expresión regular que prioriza coordenadas completas:

```python
Regex(r"[a-h][1-8]|.")
```

El tablero expandido no contiene dígitos, por lo que se divide en 64 caracteres. `e2e4` se divide en `e2`, `e4`; `e7e8q` en `e7`, `e8`, `q`. La captura al paso `e3` constituye una sola coordenada. Los espacios se preservan. El decodificador `Fuse` concatena sin introducir espacios.

### 4.3. Hugging Face como infraestructura

El uso de Hugging Face no significa utilizar pesos de otro LLM, un servicio remoto o un vocabulario de lenguaje natural. `tokenizers` implementa el motor de tokenización; `transformers.PreTrainedTokenizerFast` proporciona la interfaz de alto nivel y `AutoTokenizer.from_pretrained` carga el tokenizador local persistido. Así se puede compartir la misma semántica entre entrenamiento, auditoría y ejecución, y emplear APIs de plantillas de conversación, padding, decodificación y serialización.

El tokenizador se guarda en `assets/chess_tokenizer`. La verificación comprueba vocabulario exacto, IDs especiales, separación de 64 casillas, coordenadas, promociones, plantilla y round-trip de decodificación. Se incorpora una huella SHA-256 del backend, configuración especial y plantilla a los checkpoints. Un cambio de asignación de IDs puede inutilizar el significado de los pesos aunque no cambie el tamaño de las matrices. El entrenador rechaza checkpoints que no satisfacen la firma esperada.

![Proceso de tokenización](images/07-tokenizador.png)

*Figura 10. La plantilla transforma el par FEN/UCI en una única secuencia causal, conservando el límite entre consulta y respuesta.*

### 4.4. Plantilla y longitud

El texto interno es exactamente `<s>` + FEN + `<move>` + UCI + `</s>`, sin espacios adicionales introducidos por los delimitadores. El JSONL conserva los roles `user` y `assistant`, pero el modelo no necesita tokens para esas palabras. La implementación usa la misma construcción en el prefijo de inferencia. No se aplica la plantilla de conversación de un chatbot generalista.

En una posición con los cuatro derechos de enroque, tres espacios, turno y una casilla de captura al paso (o guion), el FEN ocupa 73 tokens; con BOS y `<move>` son 75. La respuesta normal añade tres tokens y una promoción cuatro: como máximo 79 tokens bajo este esquema. El límite de 128 ofrece margen; no hace falta truncar ejemplos válidos. Los contadores FEN omitidos tampoco se tokenizan.

## 5. Pretraining y SFT

### 5.1. Pretraining convencional

El preentrenamiento de un LLM convencional busca aprender representaciones generales y regularidades de su corpus antes de especializarlo. Normalmente minimiza la pérdida de predicción del siguiente token sobre la mayor parte de la secuencia:

$$
\mathcal L_{pre}(\theta)=-\frac{1}{|\mathcal I|}\sum_{t\in\mathcal I}\log P_\theta(x_t\mid x_{<t}),
$$

con $\mathcal I$ el conjunto de tokens no excluidos (por ejemplo, se excluye padding y el primer token sin contexto anterior). Para texto natural esto fomenta el aprendizaje de sintaxis, vocabulario, regularidades semánticas y conocimiento presente en los datos. No garantiza razonamiento correcto ni veracidad.

### 5.2. Supervised Fine-Tuning

SFT utiliza pares de entrada y respuesta supervisada. En el uso convencional parte de un modelo preentrenado para adaptar su comportamiento, pero la misma pérdida puede utilizarse desde pesos aleatorios. El proyecto oficial MiniMind permite ese inicio con `--from_weight none` en su entrenador full SFT. En Akkad el término SFT designa específicamente la pérdida enmascarada sobre la respuesta, aun cuando el modelo se inicialice desde cero.

![Pretrain y SFT](images/09-pretrain-sft.png)

*Figura 11. El pretraining es una etapa opcional en este proyecto. La ruta implementada es SFT directo desde pesos aleatorios o pesos SFT compatibles.*

La función que nos interesa es:

$$
\mathcal L_{SFT}(\theta)=-\frac{1}{\sum_n k_n}\sum_n\sum_{j=1}^{k_n}\log P_\theta(y_{n,j}\mid s_n,y_{n,<j}),
$$

con $s_n$ el prefijo de posición y $y_n$ la respuesta incluyendo EOS. La máscara suprime la pérdida directa sobre el tablero, pero no su participación en el cálculo del gradiente. Los parámetros que procesan el tablero reciben señal por su influencia en la respuesta.

![Máscara SFT](images/17-mascara-sft.png)

*Figura 12. Solo los tokens de la jugada y EOS son objetivos. BOS, tablero, `<move>` y padding se ignoran en la pérdida.*

En PyTorch, el label `-100` representa una posición ignorada. El modelo desplaza los logits y labels internamente: `logits[..., :-1, :]` predice `labels[..., 1:]`. Así, el estado del delimitador `<move>` predice el origen, no el propio delimitador. Durante entrenamiento se usa *teacher forcing*: para predecir el destino se proporciona el origen correcto de los datos; durante inferencia ese origen debe ser propuesto por el modelo o enumerado por el algoritmo.

### 5.3. ¿Por qué no realizar pretraining ahora?

El dominio no requiere aprender lenguaje natural. Si se preentrenara sobre las mismas secuencias, casi toda la pérdida correspondería a predecir símbolos del FEN (incluidos numerosos puntos), no la decisión de ajedrez. Podría ser beneficioso aprender regularidades de la estructura de posiciones, pero también consumir tiempo de cómputo sin mejorar la política. No hay evidencia experimental aquí de que una estrategia supere necesariamente a la otra. Por diseño se prueba primero SFT directo.

Si se decide investigar pretraining, se puede reutilizar el JSONL mediante una máscara diferente que supervise el prefijo además de la respuesta, con la misma arquitectura y el mismo tokenizador. Otra alternativa, conceptualmente distinta, es un currículo supervisado de legalidad, ataques, jaques, transiciones de tablero y finales. Requeriría nuevas tareas y experimentos controlados. Ninguno de esos preentrenamientos está incorporado al launcher actual.

## 6. Entrenamiento matemático y operacional

### 6.1. Entropía cruzada y perplejidad

Para un token objetivo $y$ y una distribución predicha $p$, la entropía cruzada categórica es $-\ln p_y$. Si la respuesta es `e2e4`, la pérdida de un ejemplo es:

$$
\ell=-\frac13\left[\ln P(e2\mid s)+\ln P(e4\mid s,e2)+\ln P(EOS\mid s,e2,e4)\right].
$$

Una promoción tiene cuatro objetivos: origen, destino, pieza y EOS. La pérdida global se pondera por cantidad real de tokens supervisados; por eso las promociones contribuyen con un token adicional. Para probabilidades ilustrativas $0,4$, $0,5$ y $0,9$, la probabilidad conjunta es $0,18$ y la pérdida media es $-\ln(0,18)/3\approx0,572$ nats. Esto no representa una medida obtenida en el entrenamiento actual.

Para logits $z_k$ y un objetivo one-hot, la derivada de la pérdida respecto del logit es:

$$
\frac{\partial\ell}{\partial z_k}=p_k-\mathbf 1[k=y].
$$

Backpropagation aplica la regla de la cadena para propagar esa señal por la cabeza, los bloques de atención, los MLP y el embedding. Aunque las casillas no tengan labels activos, sus representaciones sí reciben gradiente a través de las respuestas.

La perplejidad es $\operatorname{PPL}=\exp(\mathcal L)$. Equivale al inverso de la media geométrica de las probabilidades de los tokens objetivo. Una distribución uniforme sobre 100 tokens tendría pérdida $\ln100\approx4,605$ y PPL 100. Esto no es una cota del loss real de una red inicializada aleatoriamente, cuya distribución puede no ser uniforme.

Un loss de 1,0 en este modelo implica PPL 2,718 por token; no implica elegir entre 2,718 jugadas completas ni acertar el 36,8% de las posiciones. EOS suele ser fácil de predecir, por lo que el loss medio puede ser bajo aunque origen y destino sean incorrectos. El loss de 3,26 obtenido con el vocabulario anterior de 4.547 símbolos no es directamente comparable con el loss SFT actual.

### 6.2. Separación de entrenamiento y validación

La división no se realiza por selección aleatoria independiente de cada fila. La función `index_split` calcula un hash BLAKE2b de 64 bits del FEN expandido, precedido por la semilla. Si $H(s)$ es el entero resultante y $r$ la fracción de validación, el registro pertenece a VALID cuando:

$$
H(s)<\lfloor r2^{64}\rfloor.
$$

Por defecto $r=0,20$. Los FEN idénticos siempre caen en el mismo conjunto, aunque tengan diferentes jugadas objetivo. El reparto por cantidad de registros es aproximado porque algunas posiciones son mucho más frecuentes que otras. El archivo completo tiene además una huella SHA-256 para verificar la continuidad de una reanudación.

Este mecanismo evita fuga directa de posiciones exactamente iguales, pero no evita que posiciones contiguas de una misma partida, posiciones simétricas o patrones casi idénticos estén a ambos lados. Como el JSONL no tiene identificador de partida, no se puede efectuar una separación estricta por partida a partir de este archivo. Para una evaluación más rigurosa se necesita un corpus externo reservado desde la preparación, idealmente con separación temporal y exclusión de posiciones de benchmark.

![Ciclo de entrenamiento](images/08-entrenamiento.png)

*Figura 13. TRAIN modifica los pesos; VERIF y VALID evalúan los pesos resultantes sin actualizarlos.*

### 6.3. Batches, padding y acumulación de gradientes

El batch físico por defecto contiene 32 posiciones. El padding se agrega dinámicamente a la derecha hasta la longitud máxima del batch, con ID 3 y label −100. Las posiciones de respuesta preceden al relleno; la causalidad impide que esos tokens consulten padding futuro. El programa actual no necesita suministrar una máscara de padding adicional para el objetivo supervisado en este esquema.

Cuatro microbatches forman una actualización efectiva nominal de 128 posiciones. Sea $n_b$ la cantidad de tokens objetivo del microbatch $b$ y $\ell_b$ su loss promedio. El gradiente utilizado es:

$$
g=\frac{\sum_b n_b\nabla_\theta\ell_b}{\sum_b n_b}.
$$

Esto es distinto de promediar simplemente losses de microbatches, pues el número de tokens puede variar. El último grupo incompleto también se normaliza por su número efectivo de objetivos. Antes de actualizar se aplica clipping de norma global:

$$
g\leftarrow g\min\left(1,\frac{1}{\lVert g\rVert_2}\right).
$$

El clipping evita pasos excesivos provocados por gradientes muy grandes, pero no sustituye una elección razonable de la tasa de aprendizaje.

### 6.4. AdamW

AdamW utiliza estimaciones exponenciales del primer y segundo momento de los gradientes. Para un paso $t$:

$$
m_t=\beta_1m_{t-1}+(1-\beta_1)g_t,\quad
v_t=\beta_2v_{t-1}+(1-\beta_2)g_t^2,
$$

$$
\widehat m_t=\frac{m_t}{1-\beta_1^t},\qquad
\widehat v_t=\frac{v_t}{1-\beta_2^t},
$$

$$
\theta_t=(1-\eta_t\lambda)\theta_{t-1}-\eta_t\frac{\widehat m_t}{\sqrt{\widehat v_t}+\epsilon}.
$$

La fórmula muestra el weight decay desacoplado de la actualización adaptativa. El código utiliza $\beta_1=0,9$, $\beta_2=0,95$, $\lambda=0,1$ y clipping 1,0. La configuración del optimizador es independiente de la arquitectura de la red. No se utiliza RL, recompensa de Stockfish ni ajuste de parámetros mediante MCTS.

### 6.5. Learning rate cosenoidal

El learning rate inicial es $\eta_{max}=3\cdot10^{-4}$ y el final $\eta_{min}=10^{-5}$, ambos configurables. Si $S$ es el total de actualizaciones efectivas y $u=0,\ldots,S-1$:

$$
\eta(u)=\eta_{min}+\frac{\eta_{max}-\eta_{min}}2\left[1+\cos\left(\frac{\pi u}{S-1}\right)\right].
$$

Para $S=1$ el código utiliza directamente $\eta_{max}$. No hay warmup. Si hay $N$ ejemplos TRAIN, batch físico $B$ y acumulación $A$, el número de pasos por epoch es $\lceil\lceil N/B\rceil/A\rceil$. El límite de epochs es de 1 a 10. No existe early stopping automático: el mejor checkpoint se conserva aunque el ciclo continúe.

![Learning rate cosenoidal](images/16-learning-rate.png)

*Figura 14. Curva teórica para diez epochs de igual longitud, sin warmup. El código actualiza por paso del optimizador.*

### 6.6. TRAIN, VERIF, VALID y checkpoints

TRAIN mide loss durante la actualización de pesos; no todas las posiciones se evalúan con la misma versión de la red. VERIF vuelve a evaluar el conjunto de entrenamiento con los pesos del final del epoch. VALID evalúa el conjunto reservado con esos mismos pesos. VERIF y VALID constituyen, por lo tanto, comparaciones más consistentes. Una disminución de TRAIN no prueba generalización. Si VERIF disminuye y VALID comienza a aumentar, existe evidencia de sobreajuste sobre esa división.

El epoch 0 evalúa la red inicial y puede ser el mejor modelo. `best.pt` se selecciona por menor loss VALID, no por Elo, Bratko-Kopec ni centipawn loss. Los checkpoints de epoch contienen parámetros, AdamW, número de paso, estado aleatorio, firma del modelo, identidad de datos y estado del mejor modelo. El archivo `best.pt` incluye metadatos de compatibilidad, no es un state dict desnudo.

| Modalidad | Resultado |
|---|---|
| `--clean` | Inicialización aleatoria explícita; checkpoints activos anteriores se archivan. |
| Sin argumento de inicialización | Carga `best.pt`, nuevo ciclo y nuevo optimizador. |
| `--weights` | Carga un checkpoint SFT compatible elegido expresamente, con nuevo optimizador. |
| `--resume` | Reanuda el último checkpoint de epoch correspondiente en el directorio de salida, conservando optimizador, división y programa de LR; exige coincidencia de datos y configuración. |

La continuidad de pesos no garantiza ausencia de olvido catastrófico. Ajustar un modelo sobre un corpus nuevo puede deteriorar otras capacidades. El archivo histórico permite regresar a una versión anterior; no impide que se pierda capacidad en los nuevos pesos. La incompatibilidad con el modelo antiguo es estructural: vocabulario, dimensión y capas son distintos.

### 6.7. Implementación y GPU Intel

El entrenador utiliza PyTorch, con selección de CUDA, XPU, MPS o CPU. En el entorno de trabajo se confirmó PyTorch `2.14.0+xpu` e Intel Arc 140V con memoria informada de 16 GB. Para garantizar que no haya fallback a CPU se puede configurar `$Device = 'xpu'` en el lanzador. La memoria de esta GPU integrada es compartida con el sistema; no debe interpretarse como VRAM dedicada.

La implementación documentada utiliza FP32. Una posible mejora es AMP BF16, previa verificación del soporte efectivo y comparación de precisión y velocidad; no está incorporada en v0.1.9. BF16 no equivale a cuantizar permanentemente los pesos. No se dispone todavía de una medición validada de throughput de la ejecución de producción.

## 7. Inferencia y paralelismo

### 7.1. De una posición a la probabilidad de un movimiento

La inferencia recibe el mismo FEN expandido y el mismo prefijo que el entrenamiento. No recibe la respuesta esperada. La salida del primer paso es una distribución de 100 símbolos que se interpreta como candidatos a casilla de origen. Para un movimiento normal $m=(o,d)$, el modelo asigna:

$$
P_\theta(m\mid s)=P(o\mid s)P(d\mid s,o)P(EOS\mid s,o,d).
$$

Para una promoción $m=(o,d,p)$, se agrega $P(p\mid s,o,d)P(EOS\mid s,o,d,p)$ en lugar del último factor normal. Se puntúan secuencias completas incluyendo EOS. No se utiliza el promedio logarítmico por longitud; se busca la probabilidad conjunta del movimiento terminado. Ello puede introducir diferencias de calibración entre movimientos normales y promociones, que conviene medir.

En la práctica se suma el logaritmo de cada probabilidad para evitar underflow:

$$
S(m)=\sum_{j=1}^{k_m}\log P(y_j\mid s,y_{<j}).
$$

Una generación greedy local no maximiza necesariamente $S(m)$. Ejemplo ilustrativo, omitiendo EOS solo para simplificar: el origen A tiene probabilidad 0,60 y su mejor destino 0,20; el origen B tiene probabilidad 0,40 y su mejor destino 0,80. Elegir A por ser el origen más probable produce $0,12$, mientras que B produce $0,32$. La decisión óptima para la secuencia completa es B. Akkad evita esa pérdida enumerando candidatos legales completos.

### 7.2. Árbol de prefijos (trie)

Se construye un trie con las secuencias tokenizadas de todas las jugadas legales, o del subconjunto autorizado por `searchmoves`. El árbol comparte prefijos iguales. Desde la posición inicial, `e2e3` y `e2e4` comparten `e2`; `g1f3` y `g1h3` comparten `g1`. No es necesario calcular dos veces la probabilidad condicional del mismo origen.

![Árbol de prefijos](images/10-trie.png)

*Figura 15. Ejemplo parcial del trie. Las ramas terminan al emitir EOS; cada hoja representa una sola jugada, no una variante de varias medias jugadas.*

### 7.3. KV-cache

En una generación ingenua se repetiría el forward sobre todo el FEN por cada nuevo token. La KV-cache conserva, para cada capa, las claves y valores ya calculados. Debido a la máscara causal, agregar un token al final no modifica los estados K/V de los tokens anteriores. La nueva consulta solo requiere proyectar el token nuevo, aplicar RoPE en la posición correcta y atender a las claves previas más la nueva.

Para una secuencia de longitud $T$, una rama de batch uno, $L$ capas y elementos de $b$ bytes, la memoria ideal de K/V es:

$$
M_{KV}=2LTh_{kv}d_hb.
$$

Con $T=75$, FP32 ($b=4$), doce capas, cuatro cabezas K/V y dimensión 96, son 2.764.800 bytes (≈2,64 MiB) por rama. El algoritmo actual replica/selecciona cachés al expandir un batch de ramas mediante `index_select`; no comparte físicamente toda la memoria del prefijo entre ellas. El pico real depende de la anchura del árbol, copias y buffers temporales.

![KV-cache por niveles](images/11-kv-cache.png)

*Figura 16. Un prefill de FEN y sucesivos forwards de tokens nuevos, agrupados por nivel de prefijo.*

El código solicita `logits_to_keep=1` para no materializar logits de todas las posiciones del prefijo cuando solo necesita la última distribución. A cada nivel toma filas de las cachés de los padres, procesa un batch de tokens nuevos, acumula log-probabilidades y finaliza las secuencias que alcanzan EOS. El resultado es el mismo ranking teórico que se obtendría puntuando individualmente cada secuencia completa bajo el mismo modelo, salvo diferencias numéricas de ejecución.

### 7.4. Qué significa emitir varias jugadas en paralelo

Hay tres conceptos que no deben confundirse:

- **Paralelismo tensorial:** la GPU calcula simultáneamente operaciones de múltiples elementos del batch, cabezas y componentes. No elimina dependencias entre niveles autorregresivos.
- **Paralelismo de candidatos:** el motor agrupa en un batch los orígenes o destinos distintos de un mismo nivel del trie. No son múltiples motores independientes ni hilos de búsqueda sobre futuras posiciones.
- **MultiPV:** el protocolo permite devolver varias alternativas ordenadas, cada una como un frame `info multipv`. No se ejecutan todas en el tablero y no significa que se haya calculado una continuación profunda.

Los movimientos se eligen de manera conjunta sobre el conjunto legal $\mathcal A(s)$, mediante:

$$
q(m\mid s,\mathcal A)=\frac{\exp S(m)}{\sum_{a\in\mathcal A}\exp S(a)}.
$$

Se normaliza al final, no localmente en cada rama. Esto importa: renormalizar los orígenes y destinos por separado cambiaría las probabilidades relativas al eliminar diferente cantidad de masa ilegal en cada rama. La normalización global conserva el orden de las probabilidades conjuntas originales.

### 7.5. Temperatura y selección

Para $\tau>0$, la distribución de muestreo sobre candidatos es proporcional a $\exp(S(m)/\tau)$. Con $\tau\to0^+$ se aproxima a la selección de máxima probabilidad; en el código temperatura cero ejecuta directamente la decisión determinista. Temperaturas mayores aplanan la distribución; no mejoran necesariamente la fuerza.

En UCI, `Temperature` se expresa en centésimas (por ejemplo, 10 equivale a 0,1), mientras que `audit.py --temperature` utiliza directamente el valor real (0,2 por defecto). El motor aplica TopK al muestreo cuando corresponde. En MultiPV las alternativas se mantienen ordenadas por política; con MultiPV=1 y temperatura positiva puede elegirse una alternativa distinta de la máxima. Para experimentos reproducibles de capacidad posicional se utiliza temperatura cero.

## 8. Alucinaciones y legalidad

Una alucinación, en este dominio, puede adoptar tres formas distintas: una secuencia no interpretable como UCI, una jugada sintácticamente correcta pero ilegal en el tablero, o una jugada legal que carece de justificación ajedrecística. Solo las dos primeras se pueden excluir mediante reglas formales. La tercera es un problema de calidad de la política aprendida.

![Control de legalidad](images/12-legalidad.png)

*Figura 17. La red propone probabilidades; la capa simbólica delimita el espacio de decisiones. El diagnóstico greedy mantiene visible la capacidad de la red sin protección.*

Formalmente, si $\mathcal A(s)$ es el conjunto producido por `python-chess`, entonces el motor de producción selecciona $m^*\in\mathcal A(s)$. Para un tablero válido y ejecución correcta del programa, no puede elegir una jugada externa a ese conjunto. Se comprueban el turno, enroque, captura al paso, promociones y la seguridad del rey. Si no hay movimientos, se devuelve la respuesta terminal correspondiente en lugar de inventar una jugada. Un error de ejecución puede provocar `bestmove 0000`, que no es una jugada real y debe tratarse como ausencia de decisión.

La máscara no corrige el aprendizaje interno ni obliga a la red a entender las reglas. Por eso se mide también la salida greedy no restringida. Si la masa original asignada a movimientos legales es pequeña, la normalización final puede hacer que una jugada parezca muy probable simplemente porque se eliminaron todas las secuencias ilegales. Una extensión útil sería medir directamente $Z(s)=\sum_{m\in\mathcal A(s)}P_\theta(m\mid s)$ antes de normalizar; esta métrica no se publica en la versión actual.

Tampoco se deben confundir probabilidades con certeza: una jugada frecuente puede ser inferior a un sacrificio táctico poco frecuente. Para garantizar calidad haría falta evaluación adicional, datos de mejores jugadas, búsqueda o una función de valor entrenada. Ninguna de estas extensiones se debe introducir silenciosamente al medir el SFT actual.

## 9. Interfaz UCI

### 9.1. Contrato externo

`miniMind/src/minimind.py` implementa un motor basado en entrada y salida estándar. Los frames UCI (`id`, `option`, `uciok`, `readyok`, `info`, `bestmove`) se emiten por stdout con flush; los diagnósticos y probabilidades se envían por stderr. Un hilo de trabajo calcula la inferencia mientras el bucle principal atiende comandos.

![Interfaz UCI](images/13-uci.png)

*Figura 18. Separación del protocolo UCI y los diagnósticos; el worker utiliza una copia de la posición.*

Ejemplo de uso desde `akkad/miniMind`:

```powershell
python src/minimind.py --weights assets/checkpoints_sft/best.pt --tokenizer assets/chess_tokenizer --device xpu
```

Una sesión puede comenzar con `uci`, `isready`, `setoption name Temperature value 0`, `position startpos moves e2e4 e7e5`, `go movetime 5000`. Se puede utilizar `position fen` directamente. El motor conserva un tablero real, pero el modelo recibe exclusivamente el FEN de cuatro campos. `go searchmoves` restringe los candidatos; `stop` y `ponderhit` participan en el control del worker. El presupuesto temporal y la profundidad no disparan búsqueda iterativa: se reconocen, pero una inferencia PyTorch en curso no se interrumpe instantáneamente. Por tanto, no se garantiza un límite duro de tiempo.

### 9.2. Interpretación de la telemetría

Ejemplo **ilustrativo**, no captura real:

```text
info depth 1 multipv 1 time 40 nodes 39 nps 975 score cp 0 pv g1f3
info depth 1 multipv 2 time 40 nodes 39 nps 975 score cp 0 pv d2d4
bestmove g1f3
```

| Campo | Significado en MiniMind actual |
|---|---|
| `depth 1` | Selección de política de una jugada, sin árbol ajedrecístico de profundidad uno evaluado mediante minimax. |
| `nodes` | Prefijos de política evaluados; no nodos de alfa-beta ni simulaciones MCTS. |
| `nps` | Prefijos por segundo, derivado de nodes/time. |
| `time` | Tiempo de cálculo informado en milisegundos. |
| `multipv` | Posición en la lista de alternativas emitidas. |
| `pv` | Una jugada raíz, no una variante profunda. |
| `score cp` | Evaluación material después de la jugada, desde la perspectiva del jugador original. |
| `bestmove` | Movimiento elegido finalmente. |

Los centipeones materiales se calculan como $M(s,c)=\sum_p v_p[N_p(s,c)-N_p(s,\bar c)]$, con valores 100, 320, 330, 500 y 900 para peón, caballo, alfil, torre y dama. En mate inmediato y posiciones terminales el código utiliza respuestas especiales. El comando `eval` (extensión) calcula la evaluación estática del tablero actual. En cambio, `go` informa material después de cada candidato. Esta puntuación no interviene en el ranking neuronal. Dos jugadas pueden tener CP idéntico y probabilidades muy diferentes, o CP mejor y menor probabilidad. Para un coordinador como Hive es importante no tratar ese CP como equivalente a la evaluación profunda de Stockfish.

## 10. Verificación ajedrecística

### 10.1. Métricas de aprendizaje

La evaluación interna separa métricas de token y de movimiento. Sea $N$ la cantidad de posiciones de una muestra y $m_i$ la jugada objetivo:

$$
\operatorname{TopK}=\frac1N\sum_{i=1}^{N}\mathbf 1[m_i\in R_i^{(K)}],
$$

siendo $R_i^{(K)}$ los K primeros movimientos legales ordenados por probabilidad. La tasa de movimientos legales de la red sin filtro se define:

$$
\operatorname{LegalAcc}=\frac1N\sum_i\mathbf 1[\widehat m_i\in\mathcal A(s_i)].
$$

| Métrica | Qué comprueba |
|---|---|
| Loss VALID y PPL | Probabilidad de los tokens objetivo reservados. |
| Token accuracy | Acierto de cada token supervisado, incluido EOS. |
| TF-exact | Acierto de todos los tokens bajo teacher forcing. |
| Move accuracy | Coincidencia exacta de la generación greedy libre con el movimiento registrado. |
| Legal accuracy | Legalidad de la salida greedy libre antes del filtro. |
| Top1/3/5 | Coincidencia del movimiento registrado con candidatos legales del ranking completo. |

TF-exact no equivale a generar correctamente de forma autónoma, porque los contextos intermedios son reales. Las métricas autoregresivas se calculan sobre una muestra fija de VALID (128 registros por defecto), no sobre el corpus entero. La muestra puede contener posiciones repetidas. Tampoco una coincidencia exacta con una jugada humana es una evaluación objetiva de fuerza: varias jugadas pueden ser igualmente buenas y la etiqueta puede ser subóptima.

![Tres ejes de auditoría](images/14-auditoria.png)

*Figura 19. Evaluaciones complementarias: resolución de posiciones, calidad según un motor de referencia y resultados de partidas completas.*

### 10.2. Bratko-Kopec

El test Bratko-Kopec, presentado en 1982 por Ivan Bratko y Danny Kopec, consta de 24 posiciones con soluciones de referencia. Doce se orientan a táctica y doce a jugadas posicionales asociadas a rupturas de peones (*pawn levers*). Fue concebido para comparar distintos aspectos del conocimiento humano y computacional, no como una escala Elo universal.

El programa `src/uci-test.py` contiene las 24 posiciones en EPD (Extended Position Description), una extensión de la representación de posición que permite especificar operaciones como `bm` (*best move*). Algunas posiciones aceptan más de una solución. Para cada caso se configura el motor UCI, se envía el tablero y se recupera su jugada o sus alternativas. La nueva arquitectura sí recibe el FEN real de cada posición, a diferencia de la red anterior que solo veía BOS ante un FEN sin historial.

El puntaje de primera elección es:

$$
BK_1=\sum_{i=1}^{24}\mathbf 1[\widehat m_i\in B_i],
$$

con $B_i$ conjunto de soluciones aceptadas. Se informa el total sobre 24 y los subtotales de táctica y levers sobre 12. Por ejemplo, 8 aciertos tácticos y 4 posicionales implicarían 12/24, no un Elo determinado.

El programa también permite MultiPV de 1 a 4. Si una solución aparece en rango $r_i$, asigna un punto suplementario $1/r_i$; si no aparece, cero. Esta medida de rango recíproco es una extensión local, **no el resultado estándar de primera elección**. Una solución en segundo lugar vale 0,5 en la extensión, pero es un fallo de primera elección. Los JSON de salida preservan posiciones, respuestas, rango y tiempo para auditoría posterior.

```powershell
python src/uci-test.py --weights assets/checkpoints_sft/best.pt --tokenizer assets/chess_tokenizer --movetime 5000 --temperature 0 --multipv 1 --json data/bratko_kopec_sft.json
```

El tiempo concedido no necesariamente aumenta la calidad de MiniMind: actualmente no hay profundización iterativa. Para interpretar diferencias deben conservarse la misma versión del modelo, temperatura, conjunto de referencia y configuración. Como el test es pequeño y conocido, memorizar sus soluciones o ajustar continuamente contra él distorsiona su utilidad como benchmark.

### 10.3. Stockfish como evaluador de calidad

Stockfish es un motor de ajedrez de código abierto con búsqueda y evaluación neuronal NNUE. En esta cadena no es un componente interno de la política MiniMind. Es una referencia externa utilizada después del entrenamiento. `audit.py` realiza primero una comparación de posiciones si dispone del JSONL y de una muestra configurada.

Para una posición $s$ y un movimiento elegido $m$, el programa pide a Stockfish una evaluación sin restringir la jugada raíz y otra obligando a evaluar $m$ con `root_moves=[move]`, ambas a profundidad fija (12 por defecto). Se expresan desde la perspectiva del color que juega. La pérdida es:

$$
\Delta_{cp}(s,m)=\max(0,C_{SF}(s)-C_{SF}(s;m)).
$$

Por ejemplo, si la mejor evaluación es +90 cp y la jugada elegida recibe +20 cp, la pérdida es 70 cp. Si las búsquedas limitadas producen una diferencia negativa por efectos de profundidad o orden de búsqueda, el código la recorta a cero. El promedio utiliza solo resultados en CP y excluye los casos donde una de las dos evaluaciones es mate, informando su número.

$$
\operatorname{ACPL}=\frac{1}{N_{cp}}\sum_{i\in I_{cp}}\Delta_{cp}(s_i,m_i).
$$

La evaluación de Stockfish no es una verdad matemática. Depende de versión, profundidad, red NNUE y recursos. La escala CP de Stockfish moderno es normalizada y no debe identificarse sin más con el material exacto. Excluir mates evita asignarles centipeones arbitrarios, pero puede ocultar errores tácticos graves: conviene informar también cuántos mates se pierden o permiten. La ACPL se debe interpretar junto con la distribución de errores, no solo con el promedio.

### 10.4. Stockfish como adversario

En la segunda fase, `audit.py` configura `UCI_LimitStrength=True` y `UCI_Elo`, si la versión del motor soporta el valor solicitado. El launcher utiliza 1350 por defecto, 20 partidas, 50 ms por jugada de Stockfish y temperatura MiniMind 0,2. MiniMind juega alternando colores y se guardan las partidas PGN. El tiempo de Stockfish y el coste de inferencia de MiniMind no constituyen necesariamente un control de reloj simétrico.

Con $W$ victorias, $D$ tablas y $L$ derrotas, se calcula:

$$
r=\frac{W+0,5D}{W+D+L}.
$$

Bajo el modelo logístico habitual de Elo, $r\approx[1+10^{-(R_M-R_{SF})/400}]^{-1}$, por lo que:

$$
R_M\approx R_{SF}+400\log_{10}\frac{r}{1-r}.
$$

Ejemplo hipotético: 8 victorias, 4 tablas y 8 derrotas en 20 partidas producen $r=0,5$ y estimación relativa de 1350 si ese fue el Elo configurado de Stockfish. Si $r=0$ o $r=1$ no existe estimación finita mediante esta fórmula; el programa lo informa. El parámetro UCI_Elo es una fuerza calibrada por Stockfish bajo condiciones particulares, no un rating humano certificado. Veinte partidas tienen incertidumbre estadística alta, y repetir aperturas introduce correlación. Para estudios de fuerza se recomienda un número mayor, aperturas variadas y comparaciones emparejadas con colores invertidos.

### 10.5. Criterio de éxito

Una red útil debe reducir la pérdida VALID sin degradar evaluaciones independientes, aumentar el porcentaje de movimientos legales sin filtro, mejorar el ranking de soluciones de referencia y disminuir los errores contra Stockfish. Ninguna métrica aislada demuestra conocimiento completo. El objetivo final no es reproducir el máximo número de movimientos humanos, sino seleccionar decisiones de calidad en posiciones nuevas.

## 11. Límites y evolución

### 11.1. Qué está implementado y qué no

| Implementado en v0.1.9 | No implementado / no demostrado |
|---|---|
| FEN expandido, JSONL SFT, 100 tokens | Pretraining obligatorio o aprendizaje curricular de reglas |
| Transformer denso 768 × 12 | Cabeza de valor neuronal y estimación WDL |
| Entrenamiento SFT, AdamW, continuidad | Aprendizaje por refuerzo o self-play con actualización de pesos |
| KV-cache y ranking exacto de jugadas legales | Búsqueda ajedrecística alfa-beta o MCTS |
| MultiPV y filtro de legalidad | Garantía de fuerza o ausencia de errores estratégicos |
| Auditoría BK y Stockfish | Elo calibrado externamente o resultados de producción certificados |
| Soporte XPU FP32 | AMP BF16, compilación optimizada y benchmark de rendimiento |

Las pruebas de entrega incluyeron sintaxis, conteo de parámetros, equivalencia numérica de ranking con y sin caché en CPU y continuidad de entrenamiento reducido con sustitutos de interfaces de dependencias. Eso no equivale a una validación completa de la ejecución de producción con Hugging Face, GPU Intel y Stockfish. El entrenamiento en ejecución al redactar este documento todavía no aporta aquí resultados que puedan citarse.

### 11.2. Organización del código y uso de la cadena

```text
akkad/miniMind/
├── src/
│   ├── model_minimind.py
│   ├── minimind.py
│   └── uci-test.py
├── tools/train/
│   ├── prepare.py
│   ├── crear_tokenizador_ajedrez.py
│   ├── chess_sft.py
│   ├── train_sft.py
│   ├── audit.py
│   ├── test_sft.py
│   └── run_train.ps1
├── assets/
│   ├── lichess_sft.jsonl
│   ├── chess_tokenizer/
│   └── checkpoints_sft/
└── data/
    ├── audit_sft.pgn
    └── bratko_kopec_sft.json
```

El lanzador recorre cinco etapas: MON 1 prepara PGN/ZST; MON 2 crea/verifica el tokenizador; MON 3 entrena; MON 4 audita contra Stockfish; MON 5 ejecuta Bratko-Kopec. `--mon 2 --clean` inicia una nueva red usando el JSONL existente; `--mon 3` continúa desde pesos compatibles. `--clean` no limpia el JSONL: MON 1 siempre acumula datos. Se recomienda evitar repetir la preparación del mismo archivo sin intención expresa de sobreponderarlo. La cadena conserva el PyTorch del entorno activo y resuelve dependencias de Python si faltan. La conversión binpack de la cadena anterior no forma parte de la ruta SFT actual.

### 11.3. Próximos experimentos recomendados

El primer experimento debe fijar un corpus de validación externo y registrar las métricas por epoch. Comparar una política aleatoria legal y una política simple de frecuencias de apertura permite establecer referencias menos triviales que un predictor uniforme sobre todo el vocabulario. Es importante separar aperturas de medio juego y finales, y evaluar promociones, enroques y posiciones tácticas de manera específica. El criterio de selección por loss VALID podría complementarse posteriormente con auditoría de calidad ajedrecística, pero cambiarlo requiere una decisión explícita.

Si la fuerza se estanca, las opciones son aumentar la calidad de los objetivos (por ejemplo, etiquetas de mejores jugadas de un motor), incorporar una fase curricular, añadir una cabeza de valor o combinar la política con búsqueda. Esas opciones resuelven problemas diferentes y tienen costes distintos. Una red más grande no soluciona necesariamente etiquetas deficientes ni una función objetivo que no refleja la calidad real del movimiento. Se deben introducir modificaciones una por una y comparar con la línea de base bajo idénticas condiciones.

## 12. Referencias

### Fuentes de implementación local

- Akkad, `akkad_minimind_prepare_patch_v0.1.6.zip`: `prepare.py`.
- Akkad, `akkad_minimind_sft_patch_v0.1.7.zip` y correcciones de organización v0.1.8/v0.1.9: `model_minimind.py`, `chess_sft.py`, `train_sft.py`, `crear_tokenizador_ajedrez.py`, `minimind.py`, `audit.py`, `uci-test.py`, `run_train.ps1`, `README_SFT.md`. Código inspeccionado para este documento; no se ha modificado ningún archivo del proyecto.
- GMAIL002 y GMAIL003: antecedentes de la representación FEN/JSONL y del tokenizador de coordenadas, respectivamente. La implementación local es la fuente de autoridad cuando difiere de los ejemplos iniciales.

### Bibliografía y documentación externa

1. Vaswani, A. et al. (2017). *Attention Is All You Need*. [arXiv:1706.03762](https://arxiv.org/abs/1706.03762).
2. Zhang, B.; Sennrich, R. (2019). *Root Mean Square Layer Normalization*. [arXiv:1910.07467](https://arxiv.org/abs/1910.07467).
3. Su, J. et al. (2021). *RoFormer: Enhanced Transformer with Rotary Position Embedding*. [arXiv:2104.09864](https://arxiv.org/abs/2104.09864).
4. Ainslie, J. et al. (2023). *GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints*. [arXiv:2305.13245](https://arxiv.org/abs/2305.13245).
5. Shazeer, N. (2020). *GLU Variants Improve Transformer*. [arXiv:2002.05202](https://arxiv.org/abs/2002.05202).
6. Loshchilov, I.; Hutter, F. (2019). *Decoupled Weight Decay Regularization*. [arXiv:1711.05101](https://arxiv.org/abs/1711.05101).
7. Gong, J. *MiniMind*. [Repositorio oficial](https://github.com/jingyaogong/minimind), [modelo](https://github.com/jingyaogong/minimind/blob/master/model/model_minimind.py), [full SFT](https://github.com/jingyaogong/minimind/blob/master/trainer/train_full_sft.py), [pretraining](https://github.com/jingyaogong/minimind/blob/master/trainer/train_pretrain.py). La rama pública puede cambiar; las cifras de Akkad corresponden a sus archivos locales.
8. Hugging Face. [Transformers: Tokenizer](https://huggingface.co/docs/transformers/main_classes/tokenizer), [Tokenizers](https://huggingface.co/docs/tokenizers/index).
9. Bratko, I.; Kopec, D. (1982). *The Bratko-Kopec Experiment: A Comparison of Human and Computer Performance in Chess*. Advances in Computer Chess 3. [Artículo](https://www.sciencedirect.com/science/article/pii/B9780080268989500097). [Bratko-Kopec Test](https://kopecchess.com/bratko-kopec-test/). Los EPD del programa local identifican como origen [esta compilación de posiciones](https://gist.github.com/niklasf/73c9565719d124af64ff).
10. Stockfish. [FAQ oficial](https://official-stockfish.github.io/docs/stockfish-wiki/Stockfish-FAQ.html), [repositorio oficial](https://github.com/official-stockfish/Stockfish).
11. [python-chess](https://python-chess.readthedocs.io/): representación de tableros, PGN y protocolo de motores.
12. [PyTorch](https://pytorch.org/docs/stable/index.html): tensores, diferenciación automática, optimizadores y dispositivos de aceleración.
13. [JSON Lines](https://jsonlines.org/): especificación del formato de registros delimitados por línea.

---

*Figuras 1–19: elaboración propia a partir de la implementación local; no muestran mediciones empíricas del entrenamiento en curso. Las ecuaciones utilizan delimitadores LaTeX compatibles con visores Markdown que soportan matemáticas (MathJax, KaTeX o equivalente).*

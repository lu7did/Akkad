# Loss, probabilidad y certidumbre en redes neuronales de ajedrez

**Nota técnica — Proyecto Akkad / nanoGPT — Chimera y Kraken**  
6 de diciembre de 2026

## Resumen

El *loss* mide la discrepancia entre las predicciones de un modelo y los objetivos de entrenamiento. Para un modelo probabilístico entrenado mediante entropía cruzada, el loss de una observación individual es el negativo del logaritmo natural de la probabilidad asignada a la respuesta de referencia. Por ello, existe una relación matemática directa entre loss y probabilidad.

Sin embargo, el loss promedio de un modelo de lenguaje no representa directamente su porcentaje de respuestas correctas, su probabilidad de ganar una partida ni su grado de certeza sobre una jugada completa. En Chimera y Kraken, la distinción es particularmente importante: el modelo predice caracteres sucesivos de una representación textual del ajedrez, mientras que la aplicación necesita seleccionar movimientos legales de calidad.

Esta nota desarrolla la relación matemática entre esos conceptos y sus consecuencias para interpretar la telemetría del entrenamiento y evaluar la utilidad ajedrecística de Kraken.

## 1. De los logits a una distribución de probabilidades

Una red neuronal de clasificación, o un modelo de lenguaje en cada paso de generación, produce un conjunto de valores reales denominados *logits*:

$$
\mathbf{z}=(z_1,z_2,\ldots,z_C).
$$

Estos valores no son probabilidades. La función **softmax** los transforma en una distribución normalizada:

$$
p_i=\frac{e^{z_i}}{\sum_{j=1}^{C}e^{z_j}}.
$$

Por construcción:

$$
0\leq p_i\leq 1,\qquad \sum_{i=1}^{C}p_i=1.
$$

En un clasificador de jugadas completas, cada clase podría corresponder a un movimiento. En Chimera y Kraken, en cambio, las clases de salida corresponden a los 58 caracteres del vocabulario original de KinGPT. El modelo es autorregresivo: produce una distribución para el próximo carácter condicionada por los caracteres anteriores.

## 2. Entropía cruzada y loss de una respuesta

Sea $q_i$ la distribución objetivo y $p_i$ la distribución que predice el modelo. La entropía cruzada se define como:

$$
\mathcal{L}=H(q,p)=-\sum_{i=1}^{C}q_i\ln p_i.
$$

Si el ejemplo tiene una única etiqueta de referencia $y$, se utiliza una distribución *one-hot*:

$$
q_i=\begin{cases}1 & i=y,\\0 & i\ne y.\end{cases}
$$

Entonces la expresión se reduce a la **negative log-likelihood** (NLL):

$$
\boxed{\ell=-\ln p_y.}
$$

Despejando:

$$
\boxed{p_y=e^{-\ell}.}
$$

Esta es la relación fundamental entre loss y probabilidad: para una observación individual, si conocemos su loss de entropía cruzada no ponderada, podemos calcular exactamente la probabilidad que el modelo asignó a la etiqueta correcta o, más precisamente, a la etiqueta suministrada como referencia.

Se utiliza el logaritmo natural; la unidad de información es el *nat*. Si se utilizara logaritmo en base 2, la relación sería $p_y=2^{-\ell}$ y la unidad sería el bit.

| Loss individual | Probabilidad de la etiqueta $e^{-\ell}$ |
|---:|---:|
| 0,000 | 100,00 % (límite ideal) |
| 0,100 | 90,48 % |
| 0,200 | 81,87 % |
| 0,350 | 70,47 % |
| 0,500 | 60,65 % |
| 0,693 | 50,00 % |
| 1,000 | 36,79 % |
| 1,609 | 20,00 % |
| 2,303 | 10,00 % |
| 3,260 | 3,84 % |
| 4,060 | 1,72 % |

El comportamiento es exponencial, no lineal. Cuando $p_y$ tiende a cero, el loss tiende a infinito. Por tanto, la entropía cruzada penaliza especialmente las respuestas erróneas emitidas con una confianza elevada.

Si la función objetivo fuese otra, por ejemplo MSE, esta transformación no sería válida. No existe una conversión universal de cualquier loss a una probabilidad.

## 3. Ejemplo: elegir una jugada de ajedrez

Supongamos una posición en la que un maestro identifica `e2e4` como jugada de referencia. Consideremos, por ahora, un modelo hipotético que asigna probabilidades directamente a jugadas completas.

| Modelo | `e2e4` | `d2d4` | `g1f3` | Otras | Loss respecto a `e2e4` |
|---|---:|---:|---:|---:|---:|
| A | 70 % | 20 % | 8 % | 2 % | 0,3567 |
| B | 40 % | 35 % | 20 % | 5 % | 0,9163 |
| C | 10 % | 85 % | 4 % | 1 % | 2,3026 |

Los modelos A y B seleccionan correctamente la etiqueta de referencia si utilizan la regla de máxima probabilidad. Sin embargo, el loss de A es menor porque concentra más probabilidad en ella.

El modelo C tiene una confianza del 85 % en su propia primera opción, pero asigna solo el 10 % a la referencia y recibe un loss considerablemente mayor.

Por consiguiente, deben distinguirse dos cantidades:

$$
c=\max_i p_i\quad\text{(confianza en la predicción elegida)},
$$

$$
p_y=e^{-\ell}\quad\text{(probabilidad asignada a la referencia)}.
$$

Solo son iguales cuando la etiqueta de referencia coincide con la predicción de máxima probabilidad. Una red puede estar muy convencida de una respuesta incorrecta.

## 4. El loss medio no es un porcentaje de aciertos

Para un conjunto de $N$ observaciones, el loss promedio es:

$$
L=\frac{1}{N}\sum_{i=1}^{N}-\ln p_i(y_i).
$$

Al aplicar la exponencial negativa:

$$
\begin{aligned}
e^{-L}&=\exp\left(\frac{1}{N}\sum_{i=1}^{N}\ln p_i(y_i)\right)\\
&=\left(\prod_{i=1}^{N}p_i(y_i)\right)^{1/N}.
\end{aligned}
$$

Por lo tanto:

$$
\boxed{e^{-L}=\text{media geométrica de las probabilidades asignadas a las etiquetas}.}
$$

No es la media aritmética de esas probabilidades, y tampoco la exactitud (*accuracy*):

$$
\operatorname{Accuracy}=\frac{1}{N}\sum_{i=1}^{N}\mathbf{1}\left[\arg\max_j p_i(j)=y_i\right].
$$

### Un contraejemplo

Dos modelos binarios predicen cuatro respuestas cuyas probabilidades de la etiqueta correcta son:

| Modelo | Caso 1 | Caso 2 | Caso 3 | Caso 4 | Loss medio | Exactitud Top 1 |
|---|---:|---:|---:|---:|---:|---:|
| A | 60 % | 60 % | 60 % | 60 % | 0,5108 | 100 % |
| B | 90 % | 90 % | 40 % | 40 % | 0,5108 | 50 % |

Ambos producen el mismo loss porque $0,6^4=0,9^2\times 0,4^2$. Sin embargo, su porcentaje de aciertos es diferente.

Así, ni siquiera un loss idéntico implica que dos modelos tengan la misma capacidad de selección Top 1.

## 5. Perplejidad: una interpretación complementaria

En modelos de lenguaje se utiliza frecuentemente la perplejidad (*perplexity*, PPL):

$$
\boxed{\operatorname{PPL}=e^L=\frac{1}{e^{-L}}.}
$$

Puede interpretarse como el tamaño de un conjunto uniforme hipotético de alternativas que produciría el mismo loss. No significa que el modelo considere literalmente esa cantidad de jugadas o caracteres en cada paso.

| Loss medio | Media geométrica $e^{-L}$ | Perplejidad $e^L$ |
|---:|---:|---:|
| 0,200 | 81,87 % | 1,221 |
| 0,350 | 70,47 % | 1,419 |
| 0,500 | 60,65 % | 1,649 |
| 1,000 | 36,79 % | 2,718 |
| 2,000 | 13,53 % | 7,389 |
| 3,260 | 3,84 % | 26,050 |

Una predicción uniforme sobre los 58 caracteres del vocabulario de Chimera tendría $L=\ln(58)\approx 4,0604$ y PPL = 58. Es una referencia matemática, no un umbral de competencia ajedrecística.

Un selector uniforme sobre 20 movimientos legales tendría, en cambio, un loss de jugada igual a $\ln(20)\approx 2,9957$. Los dos valores describen tareas diferentes y no deben compararse directamente.

## 6. Particularidades de Chimera y Kraken: el carácter como token

Chimera y Kraken utilizan el mismo modelo nanoGPT, con vocabulario de 58 caracteres y contexto máximo de 128 tokens. Un registro de entrenamiento tiene la siguiente representación (ejemplo ilustrativo):

```text
<|position-start|>
FEN: rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1
Best move (UCI): e2e4
Best move (SAN): e4
<|position-end|>

```

El entrenador de Kraken implementado en `nanoGPT/tools/train/train.py` utiliza un objetivo de modelo de lenguaje causal sobre todo el flujo de caracteres. `prepare.py` convierte los registros al vocabulario original y `TokenBlocks` divide el flujo en bloques de 128 tokens, con desplazamiento de un carácter entre entrada y objetivo. El último bloque puede incluir relleno de etiquetas ignoradas. El contexto se reinicia entre bloques.

Formalmente, para una secuencia de tokens $t_1,\ldots,t_T$:

$$
L_{\mathrm{LM}}=-\frac{1}{T}\sum_{i=1}^{T}\ln P_\theta(t_i\mid h_i),
$$

siendo $h_i$ el contexto anterior disponible dentro del bloque y $T$ la cantidad de tokens objetivo efectivos. Esta expresión incluye todos los campos del texto: marcadores, FEN, encabezados, UCI, SAN y separadores.

El modelo puede reducir el loss aprendiendo a predecir la sintaxis repetitiva, la distribución de caracteres del tablero y los encabezados, sin que mejore en igual proporción su selección de movimientos. Además, en las porciones de FEN el modelo está aprendiendo a predecir los caracteres siguientes de la posición, no a jugar desde una posición completa.

### Ejemplo de dilución del loss

Supongamos, de manera simplificada, un registro de 145 tokens objetivo, de los cuales solo cinco corresponden a los cuatro caracteres UCI y el salto de línea.

| Componente | Tokens | Loss medio por token | Contribución total |
|---|---:|---:|---:|
| Resto del registro | 140 | 0,300 | 42,000 |
| Respuesta UCI + salto de línea | 5 | 1,750 | 8,750 |
| Total | 145 | — | 50,750 |

El loss global sería:

$$
L_{\mathrm{LM}}=\frac{42+8,75}{145}=0,35.
$$

Su media geométrica de probabilidades por token sería 70,47 %. Sin embargo, si los cinco tokens de la respuesta se evaluaran en el contexto de inferencia correspondiente y cada uno tuviera un loss de 1,75, la probabilidad conjunta de esa respuesta sería:

$$
P(\text{UCI y fin}\mid\text{FEN})=e^{-5\times1,75}=e^{-8,75}\approx0,0001585.
$$

Es decir, apenas **0,01585 %**. Se trata de un ejemplo matemático deliberadamente extremo, no de una medición de Chimera o Kraken.

La descomposición explica por qué un loss global de 0,35 no autoriza a afirmar que el motor tiene un 70,47 % de probabilidad de elegir la mejor jugada. El loss de lenguaje y el loss específico de selección responden a objetivos distintos.

## 7. Probabilidad de una jugada completa en un modelo autorregresivo

La probabilidad de una secuencia se obtiene mediante la regla de la cadena:

$$
P_\theta(t_1,\ldots,t_m\mid x)=\prod_{j=1}^{m}P_\theta(t_j\mid x,t_1,\ldots,t_{j-1}).
$$

Aquí $x$ es el prompt que incluye el FEN y el encabezado `Best move (UCI): `.

El backend de Chimera y Kraken calcula la log-probabilidad conjunta de la cadena UCI seguida de un salto de línea. No basta con conocer la probabilidad del primer carácter.

Por ejemplo, para `e2e4\n`:

| Token | Probabilidad condicional hipotética |
|---|---:|
| `e` | 0,80 |
| `2` | 0,95 |
| `e` | 0,65 |
| `4` | 0,99 |
| salto de línea | 0,98 |

$$
P(\texttt{e2e4\\n}\mid x)=0,80\times0,95\times0,65\times0,99\times0,98=0,4792788.
$$

La secuencia completa tiene una probabilidad del 47,93 %, aunque cada carácter individual sea relativamente probable.

$$
\ell_{\mathrm{secuencia}}=-\ln(0,4792788)\approx0,73547.
$$

El loss medio específico de los cinco caracteres sería $0,73547/5\approx0,14709$. No se debe confundir ese promedio con el loss acumulado de la respuesta.

Para una secuencia de $m$ tokens cuyo loss medio específico es $\bar\ell_m$:

$$
\boxed{P(\text{secuencia}\mid x)=e^{-m\bar\ell_m}.}
$$

En la notación UCI, una promoción contiene cinco caracteres de movimiento en lugar de cuatro, más el salto de línea. El backend utiliza la suma de log-probabilidades, no el promedio por longitud; este criterio debe mantenerse constante al comparar los modelos.

## 8. Restricción a jugadas legales y normalización

Sea $D(s)$ el conjunto de movimientos legales permitidos en una posición $s$. Para cada movimiento $a$, el backend calcula:

$$
u_\theta(a\mid s)=\exp\left(\operatorname{logp}_\theta(a\mid s)\right).
$$

Estas probabilidades no tienen por qué sumar uno sobre $D(s)$, puesto que el modelo de lenguaje también puede asignar masa a cadenas ilegales, incompletas o que no siguen el formato esperado. Definimos:

$$
Z(s)=\sum_{b\in D(s)}u_\theta(b\mid s).
$$

Al restringir la distribución a las respuestas legales permitidas, obtenemos:

$$
\boxed{\pi_\theta(a\mid s)=\frac{u_\theta(a\mid s)}{Z(s)}}.
$$

Esta normalización no cambia el orden de las jugadas. Permite interpretar el valor como la probabilidad condicional que el modelo asigna a una jugada dentro del dominio permitido. No certifica que la jugada sea objetivamente buena.

En particular, si el modelo solo asigna una pequeña masa $Z(s)$ a cadenas legales, la normalización puede producir una confianza aparentemente elevada aun cuando la representación textual de la respuesta sea deficiente.

### 8.1. Ejemplo real de la auditoría de Chimera

Los siguientes valores proceden del primer registro de `nanoGPT_audit(1).json`, correspondiente a la posición inicial del ajedrez. Se trata de una observación real del modelo original, no de un ejemplo construido.

| Ranking neuronal | UCI | Log-probabilidad conjunta | Probabilidad dentro del dominio legal | Stockfish depth 4 |
|---:|---|---:|---:|---:|
| 1 | `g1f3` | -1,01933 | 38,02 % | +12 cp |
| 2 | `b1c3` | -1,41918 | 25,49 % | +6 cp |
| 3 | `e2e4` | -1,78350 | 17,70 % | +21 cp |
| 4 | `d2d4` | -2,53090 | 8,38 % | +14 cp |
| 5 | `e2e3` | -3,02928 | 5,09 % | +9 cp |

El dominio contiene 20 jugadas legales. La suma de las probabilidades de las secuencias UCI válidas con salto de línea es $Z\approx0,94919$.

Para `e2e4`, la referencia de Stockfish en esta observación:

$$
u(\texttt{e2e4}\mid s)=e^{-1,78350}\approx0,16805,
$$

$$
\pi(\texttt{e2e4}\mid s)\approx\frac{0,16805}{0,94919}=0,17704.
$$

El loss específico de jugada dentro del dominio legal es:

$$
\ell_{\mathrm{legal}}=-\ln(0,17704)\approx1,73135.
$$

Chimera no situó la referencia en primer lugar, pero sí en tercero. El verificador a profundidad 10 terminó emitiendo `e2e4`. En esta posición, K=3 ya habría incluido dicha jugada en el conjunto de candidatos, aunque no podemos inferir qué habría seleccionado una búsqueda restringida distinta de la realmente ejecutada.

Los cinco primeros movimientos acumulan aproximadamente el 94,68 % de la masa de probabilidad normalizada. La cobertura de la referencia con K=5 es positiva en esta posición, pero esa masa no significa que exista un 94,68 % de probabilidad objetiva de incluir la mejor jugada en otras posiciones.

Las evaluaciones de Stockfish de esta tabla son una referencia de búsqueda a profundidad limitada, no una demostración de cuál es la mejor primera jugada del ajedrez.

## 9. Entropía y certidumbre interna del modelo

El loss exige conocer una referencia. En una partida real no conocemos de antemano la jugada correcta, pero podemos medir la concentración de la distribución que predice el modelo.

La entropía de la política legal es:

$$
H(\pi)=-\sum_{a\in D(s)}\pi(a\mid s)\ln\pi(a\mid s).
$$

Si toda la masa se concentra en una sola jugada, la entropía tiende a cero. Si las $n$ jugadas legales son equiprobables, alcanza su máximo $\ln n$.

Para comparar posiciones con cantidades distintas de movimientos legales, puede emplearse una entropía normalizada:

$$
H_{\mathrm{norm}}=\frac{H(\pi)}{\ln n},\qquad n>1.
$$

Para $n=1$ podemos definirla convencionalmente como cero, pues no existe decisión que tomar.

Una entropía baja describe una política concentrada; una entropía alta, una política dispersa. También son útiles la confianza máxima $\pi(a_1)$, el margen $\pi(a_1)-\pi(a_2)$ y la masa acumulada de los primeros K candidatos:

$$
M_K(s)=\sum_{a\in\operatorname{TopK}(\pi,s)}\pi(a\mid s).
$$

Estas cantidades podrían servir para investigar posteriormente un K adaptativo: menos candidatos cuando la distribución está concentrada y más cuando es dispersa. Sin embargo, la dispersión no garantiza corrección; la conveniencia de ese mecanismo requeriría validación sobre posiciones no utilizadas para ajustar sus parámetros.

## 10. Confianza, calibración y exactitud objetiva

La probabilidad emitida por una red es una estimación del modelo, no una garantía de verdad.

Un modelo estaría bien calibrado para la selección Top 1 si, entre las posiciones en las que declara una confianza cercana al 80 %, su jugada coincide con la referencia aproximadamente el 80 % de las veces.

Si $c_i$ es la confianza máxima del modelo y $a_i$ es el indicador de coincidencia con la referencia, una medida de calibración habitual es el *Expected Calibration Error* (ECE):

$$
\operatorname{ECE}=\sum_{b=1}^{B}\frac{|I_b|}{N}\left|\frac{1}{|I_b|}\sum_{i\in I_b}a_i-\frac{1}{|I_b|}\sum_{i\in I_b}c_i\right|.
$$

Los conjuntos $I_b$ agrupan predicciones por intervalos de confianza. Se omiten los intervalos vacíos.

Por ejemplo, si sobre 100 posiciones el motor declara una confianza media del 90 % y solo acierta 55 de ellas, existe una diferencia de calibración de 35 puntos porcentuales en ese grupo.

En ajedrez hay una dificultad adicional: varias jugadas pueden ser igualmente buenas o casi equivalentes. Una etiqueta única no representa necesariamente toda la distribución de movimientos aceptables. Discrepar de Stockfish a profundidad 4 no equivale automáticamente a cometer un error.

Por ello, conviene evaluar tanto coincidencia exacta como calidad en centipeones, usando el mismo maestro, profundidad y perspectiva de evaluación para todos los candidatos.

## 11. Interpretación de train, verify y validate en Kraken

En la implementación examinada, las tres fases utilizan el mismo objetivo causal de predicción de caracteres y ponderan cada batch por su cantidad de tokens objetivo válidos.

| Fase | Qué mide | Uso |
|---|---|---|
| `train` | Loss acumulado mientras cambian los pesos, en modo entrenamiento | Evolución de la optimización |
| `verify` | Loss sobre el conjunto de entrenamiento con los pesos finales del epoch congelados, en modo evaluación | Ajuste al corpus conocido |
| `validate` | Loss sobre el conjunto reservado, con pesos congelados, en modo evaluación | Generalización al corpus reservado y selección del mejor checkpoint |

El `train loss` no es estrictamente comparable con `verify loss` como si ambos correspondieran al mismo estado de la red: durante `train` se actualizan los pesos y actúa el dropout; durante `verify` se utilizan los pesos finales y el dropout está desactivado.

Ejemplo hipotético de evolución:

| Epoch | Train | Verify | Validate | Media geométrica de validación | Decisión |
|---:|---:|---:|---:|---:|---|
| 1 | 0,450 | 0,410 | 0,440 | 64,40 % | Best |
| 2 | 0,390 | 0,360 | 0,390 | 67,71 % | Best |
| 3 | 0,350 | 0,330 | 0,370 | 69,07 % | Best |
| 4 | 0,320 | 0,300 | 0,380 | 68,39 % | Paciencia 1/2 |
| 5 | 0,290 | 0,270 | 0,395 | 67,37 % | Paciencia 2/2: detener |

En ese ejemplo, `best.pt` corresponde al epoch 3, no al último. La caída del loss de entrenamiento y el aumento del loss de validación son una señal compatible con sobreajuste al corpus de entrenamiento.

El incremento de la media geométrica del 64,40 % al 69,07 % describe la predicción de tokens del corpus, no la exactitud Top 1 ni la probabilidad de victoria.

### Comparar dos losses

Si Chimera obtiene $L_C$ y Kraken $L_K$ sobre exactamente los mismos tokens de evaluación, la mejora relativa de la media geométrica es:

$$
\frac{e^{-L_K}}{e^{-L_C}}=e^{L_C-L_K}.
$$

Por ejemplo, para $L_C=0,45$ y $L_K=0,35$, la razón vale $e^{0,10}\approx1,10517$. La media geométrica aumenta un 10,52 % relativo, de 63,76 % a 70,47 % (6,70 puntos porcentuales aproximadamente). La perplejidad se reduce en $1-e^{-0,10}\approx9,52\%$.

No equivale a una mejora del 10,52 % en potencia ajedrecística.

La comparación requiere igual tokenizer, formato, contexto, conjunto y ponderación de tokens. Comparar un loss de la documentación histórica de KinGPT con el loss del nuevo corpus mixto sin controlar estas condiciones sería metodológicamente incorrecto.

## 12. Métricas para determinar si Kraken es mejor que Chimera

La finalidad del proyecto no es completar texto de ajedrez sino seleccionar candidatos útiles para el verificador. Por ello, el loss global debe complementarse con métricas de política y de juego.

### 12.1. Loss específico de jugada

Dado un conjunto de posiciones de evaluación con una etiqueta UCI de referencia $a_i^*$, definimos:

$$
L_{\mathrm{move}}=-\frac{1}{N}\sum_{i=1}^{N}\ln\pi_\theta(a_i^*\mid s_i).
$$

Esta métrica utiliza la distribución legal normalizada y asigna a cada posición el mismo peso, independientemente de la longitud del FEN. Es más directamente relevante que el loss global para la función de selección de candidatos.

No es el loss que muestra actualmente la telemetría de `train.py`. Sería una métrica complementaria de evaluación, calculable usando las jugadas de referencia ya almacenadas, sin ejecutar una búsqueda de Stockfish por cada registro.

### 12.2. Cobertura Top K

$$
C_K=\frac{1}{N}\sum_{i=1}^{N}\mathbf{1}\left[a_i^*\in\operatorname{TopK}(\pi_\theta,s_i)\right].
$$

Esta medición indica la frecuencia con que la jugada de referencia sobrevive al filtrado neuronal. Cuando hay menos de K jugadas legales, se incluyen todas. Conviene informar también la cobertura sobre el subconjunto donde hay más de K movimientos, puesto que en el resto el acierto es automático.

Para una selección aleatoria uniforme de K candidatos, la cobertura esperada es:

$$
C_K^{\mathrm{azar}}=\frac{1}{N}\sum_{i=1}^{N}\frac{\min(K,n_i)}{n_i},
$$

donde $n_i$ es el número de jugadas legales de cada posición (no terminal). Esta referencia permite medir si el modelo realmente contiene conocimiento útil para ordenar movimientos.

### 12.3. Pérdida potencial en centipeones

Si $v_i(a)$ es la evaluación del maestro de una jugada, expresada desde la perspectiva del jugador al turno y de forma comparable dentro de la posición:

$$
\Delta_{K,i}=\max_{a\in D(s_i)}v_i(a)-\max_{a\in\operatorname{TopK}(\pi_\theta,s_i)}v_i(a).
$$

Esta cantidad representa la pérdida potencial causada exclusivamente por la exclusión de candidatos según la evaluación de referencia. No mide necesariamente la pérdida de la jugada que finalmente emite el verificador a otra profundidad.

Deben informarse media, mediana, percentiles y frecuencia de errores superiores a umbrales como 50 o 100 cp. Los scores de mate se evalúan por separado; no corresponde asignarles arbitrariamente una cantidad finita de centipeones. Tampoco debe confundirse el `score` del binpack con la evaluación individual de cada alternativa: el registro original solo aporta una evaluación y un movimiento, no un ranking completo de alternativas.

### 12.4. Validación competitiva

| Indicador | Pregunta que responde |
|---|---|
| Loss global | ¿Predice mejor los caracteres del corpus? |
| Loss de jugada | ¿Asigna más probabilidad a las jugadas de referencia? |
| Cobertura Top 1, 5 y 10 | ¿Conserva mejores candidatos? |
| Pérdida potencial CP | ¿Qué consecuencias tiene excluir alternativas? |
| Calibración y masa legal | ¿Es fiable la confianza declarada? |
| Bratko-Kopec | ¿Resuelve posiciones tácticas y estratégicas del benchmark? |
| Partidas a igualdad de condiciones | ¿Juega mejor efectivamente? |

Para evaluar el objetivo incremental de Kraken, se debe comparar contra los pesos intactos de Chimera sobre las mismas posiciones y con idéntica configuración de inferencia y verificación. El corpus reservado del 20 % permite comparar ambos modelos en el dominio mixto, pero los ejemplos de Chimera original reutilizados allí pueden haber sido vistos por el checkpoint histórico. Por ello, esa validación no es completamente inédita para Chimera. Es necesario informar por separado las fuentes y mantener una evaluación independiente, particularmente para la preservación táctica y la capacidad de generalización.

La pérdida global y el loss específico de jugada pueden medirse con etiquetas existentes. La pérdida CP requiere evaluaciones de alternativas comparables; puede utilizarse la auditoría ya disponible o una muestra acotada de nuevas posiciones, sin reevaluar masivamente millones de registros.

## 13. Conclusiones

1. Para una observación individual con entropía cruzada de etiqueta única, $p_y=e^{-\ell}$ expresa exactamente la probabilidad asignada a la referencia.
2. Para el loss promedio, $e^{-L}$ expresa la media geométrica de probabilidades, no la exactitud ni la certidumbre de una respuesta completa.
3. La probabilidad de una jugada UCI en un modelo autorregresivo es el producto de las probabilidades condicionales de sus caracteres, incluido el delimitador definido por el backend.
4. El loss actual de Kraken cubre toda la representación textual del corpus. Un loss bajo puede coexistir con una política de movimientos mediocre.
5. La confianza del modelo debe contrastarse con resultados empíricos; el hecho de que un movimiento sea legal o probable no demuestra que sea el mejor.
6. El criterio de aceptación de Kraken debe combinar loss, cobertura Top K, calidad de candidatos y rendimiento competitivo, manteniendo Chimera intacto como referencia.

La conclusión operativa es que **el loss es un indicador necesario para seguir el entrenamiento, pero insuficiente para certificar el conocimiento ajedrecístico de la red**. Una mejora especialmente interesante para el proyecto sería conseguir con Kraken y K=5 la calidad de selección que ofrece Chimera con K=10, sin incrementar el coste de inferencia y sin perder capacidad táctica.

## Referencias y alcance

- Fundamento matemático: regla de la cadena de la probabilidad, función softmax, máxima verosimilitud, entropía cruzada de Shannon y perplejidad. Las identidades se derivan en la nota y no dependen de valores experimentales.
- Implementación examinada: `akkad_kraken_trainchain_patch_v0.1.32.zip`, archivos `nanoGPT/src/backend.py`, `nanoGPT/tools/train/prepare.py`, `nanoGPT/tools/train/kraken_common.py` y `nanoGPT/tools/train/validate.py`; versión de `nanoGPT/tools/train/train.py` incluida en `akkad_kraken_telemetry_patch_v0.1.33.zip`. Los parches v0.1.34 y v0.1.35 no reemplazan estos archivos de entrenamiento o inferencia.
- Ejemplo empírico: `nanoGPT_audit(1).json`, sesión `ce9f195d-f5b7-4ceb-9401-4990c4fd7140`, registro `6483a5b5-ff4c-445b-a1a4-303f55b6310c`. Los valores provienen de `comparison.moves` y `game.move`; la masa legal y acumulada se calcularon a partir de los registros originales.
- Los restantes valores numéricos son ejemplos didácticos, no resultados de un entrenamiento realizado de Kraken. No se han modificado los programas, pesos ni archivos del proyecto.

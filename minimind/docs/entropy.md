En el contexto de **MiniMind**, un loss de **3,26** significa que la red ha aprendido patrones estadísticos de las secuencias de movimientos de ajedrez, pero todavía conserva una incertidumbre considerable al predecir la siguiente jugada.

A diferencia de una NNUE entrenada mediante MSE, MiniMind utiliza una función de pérdida **Cross-Entropy**, cuya interpretación es diferente.

## **1. ¿Qué representa matemáticamente?**

La función de pérdida es:

\\[ L=-\frac{1}{N}\sum\_{i=1}^{N}\ln(p_i) \\]

Donde:

- \\(N\\) es la cantidad de tokens evaluados.
- \\(p_i\\) es la probabilidad que la red asigna al token correcto del entrenamiento.
- \\(L\\) es el loss promedio.

Si el loss es 3,26:

\\[ e^{-3,26}=0,03839 \\]

Esto significa que la **media geométrica de la probabilidad asignada al movimiento correcto es del 3,84 %**, incluyendo los tokens de finalización que intervienen en la pérdida.

No significa que acierte solamente el 3,84 % de las jugadas. La tasa de aciertos es otra métrica.

## **2. Perplejidad de la red**

En los modelos de lenguaje se utiliza una métrica denominada *perplexity* o perplejidad:

\\[ PPL=e^L \\]

Para tu entrenamiento:

\\[ PPL=e^{3,26}=26,05 \\]

Loss

# **3,26**

Perplejidad

# **26,05**

Probabilidad geométrica

# **3,84 %**

Equivalente intuitivo de incertidumbre entre alternativas equiprobables

Es decir, la incertidumbre promedio del modelo equivale a tener que elegir entre aproximadamente 26 alternativas igualmente probables.

## **3. Comparación con una red sin entrenar**

Recordemos que el vocabulario efectivo de nuestro MiniMind contiene 4.547 tokens.

Una red que asignara probabilidades uniformes a todos ellos tendría un loss de:

\\[ L\_{\text{uniforme}}=\ln(4547)=8,4222 \\]

Por lo tanto, pasar de 8,42 a 3,26 representa una reducción importante de la incertidumbre.

Perplejidad — escala logarítmica

Predicción uniforme

4.547

MiniMind actual

26,05

Objetivo hipotético

7,39

Objetivo hipotético

2,72

Predicción perfecta

1

La perplejidad se ha reducido aproximadamente **175 veces respecto de una predicción uniforme sobre todo el vocabulario**.

Sin embargo, parte de esa mejora podría corresponder simplemente al aprendizaje de la geometría del ajedrez, la alternancia de colores y las restricciones de movimiento, más que a la adquisición de conocimiento estratégico.

## **4. Escala de interpretación del loss**

Explorador interactivo de Cross-Entropy

**Loss**

# **3.26**

0

2

4

6

8,5

Perplejidad

# **26,05**

Probabilidad geométrica

# **3.839 %**

Restablecer loss actual

| Loss     | Perplejidad | Probabilidad geométrica |
| -------- | ----------- | ----------------------- |
| 8,42     | 4.547       | 0,022 %                 |
| 5,00     | 148,41      | 0,67 %                  |
| 4,00     | 54,60       | 1,83 %                  |
| **3,26** | **26,05**   | **3,84 %**              |
| 3,00     | 20,09       | 4,98 %                  |
| 2,50     | 12,18       | 8,21 %                  |
| 2,00     | 7,39        | 13,53 %                 |
| 1,50     | 4,48        | 22,31 %                 |
| 1,00     | 2,72        | 36,79 %                 |
| 0,50     | 1,65        | 60,65 %                 |
| 0,00     | 1,00        | 100 %                   |

## **5. ¿Está aprendiendo realmente a jugar al ajedrez?**

Aquí existe una distinción fundamental. Una posición típica de medio juego puede tener entre 25 y 40 movimientos legales. Un predictor que simplemente distribuyera uniformemente la probabilidad entre 30 movimientos legales obtendría:

\\[ \ln(30)=3,4012 \\]

Esto es relativamente próximo al loss actual de 3,26.

Por lo tanto, hay al menos tres niveles de conocimiento que interesa distinguir:

| Conocimiento  | Qué aprende                                             |
| ------------- | ------------------------------------------------------- |
| Sintáctico    | Qué tokens representan movimientos plausibles.          |
| Reglamentario | Qué movimientos son legales dada la secuencia anterior. |
| Ajedrecístico | Qué movimientos son mejores que otros.                  |

El loss actual no permite determinar cuánto ha aprendido de cada categoría.

Además, en el ajedrez pueden existir varias jugadas igualmente buenas. La función Cross-Entropy penaliza a la red si predice una jugada diferente de la registrada, aunque esa alternativa sea objetivamente superior.

Por eso no existe una conversión directa entre loss y ELO.

## **6. Qué métricas agregaría al entrenamiento**

Para el proyecto MiniMind considero especialmente útiles las siguientes:

| Métrica           | Qué mide                                                                       |
| ----------------- | ------------------------------------------------------------------------------ |
| TRAIN loss        | Aprendizaje durante la optimización.                                           |
| VERIF loss        | Conocimiento adquirido sobre las partidas entrenadas.                          |
| VALID loss        | Capacidad de generalización.                                                   |
| Top-1 accuracy    | Porcentaje de movimientos correctamente predichos.                             |
| Top-3 accuracy    | Movimiento correcto entre las tres primeras predicciones.                      |
| Top-5 accuracy    | Movimiento correcto entre las cinco primeras predicciones.                     |
| Legal probability | Masa de probabilidad asignada a movimientos legales antes del enmascaramiento. |
| Legal accuracy    | Predicción correcta después del enmascaramiento.                               |
| Centipawn loss    | Calidad objetiva de las jugadas según Stockfish.                               |

La métrica *Legal probability* sería particularmente interesante para nuestra arquitectura, porque permitiría determinar si el Transformer está aprendiendo implícitamente las reglas del ajedrez, independientemente de la protección que proporciona `python-chess` durante la inferencia.

## **7. Cómo interpretar la evolución entre epochs**

Lo más importante no es el valor absoluto de 3,26 sino su evolución y la relación entre VERIF y VALID.

VERIF lossVALID loss

03690123456789

Ejemplo hipotético de aprendizaje seguido de sobreajuste. No representa los resultados reales de tu entrenamiento.

Si ambos disminuyen, la red está generalizando. Si VERIF continúa disminuyendo mientras VALID aumenta, está comenzando a memorizar los datos de entrenamiento.

## **Mi conclusión**

**Un loss de 3,26 es una señal alentadora de aprendizaje estadístico, pero todavía no es evidencia suficiente de aprendizaje ajedrecístico de calidad.**

No cambiaría por ahora la arquitectura, el learning rate ni la estrategia de entrenamiento solamente por ese valor.

Dejaría finalizar los epochs programados y analizaría:

- La evolución de TRAIN, VERIF y VALID.
- La diferencia entre VERIF y VALID.
- El desempeño efectivo contra Stockfish.
- La calidad de las predicciones antes y después del filtro de legalidad.

Como siguiente modificación de `train.py`, propondría incorporar **Top-1, Top-3, Top-5 y perplejidad** en el resumen de cada epoch. Son métricas que pueden obtenerse de los logits ya calculados, con un coste computacional adicional relativamente pequeño y sin modificar el proceso de aprendizaje.

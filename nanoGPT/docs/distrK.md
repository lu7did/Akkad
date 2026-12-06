El archivo de auditoría proporciona información muy útil. **Chimera demuestra capacidad para concentrar las buenas jugadas en un subconjunto reducido, aunque su capacidad para identificar individualmente la mejor jugada de Stockfish es bastante limitada.**

Hay una diferencia considerable entre exigir que la red identifique exactamente la mejor jugada y exigir que conserve una alternativa de calidad ajedrecística comparable. Esta segunda propiedad es la que más nos interesa para dirigir la búsqueda.

# **1. Integridad de la auditoría**

He procesado directamente todos los registros de `nanoGPT_audit.json`.

Posiciones procesadas

# **329**

FEN completos diferentes

# **166**

Verificaciones exitosas

# **329/329**

Fallos neuronales o fallbacks

# **0**

| Parámetro                          | Valor efectivo |
| ---------------------------------- | -------------- |
| Versión                            | v0.1.31        |
| K                                  | \*             |
| Profundidad del verificador        | 10             |
| Profundidad de auditoría           | 4              |
| Jugadas legales promedio           | 21,27          |
| Mínimo de jugadas legales          | 3              |
| Máximo de jugadas legales          | 41             |
| Contexto neuronal máximo utilizado | 114/128        |
| Referencias completas de Stockfish | 329/329        |

He comprobado que en las 329 posiciones, sin excepción, K efectivo coincide con la cantidad de jugadas legales y con la cantidad de raíces enviadas al verificador.

Por lo tanto, *K= funciona correctamente*\*.

También encontré que 163 posiciones FEN aparecen exactamente dos veces. Es consistente con partidas repetidas prácticamente idénticas. Para evitar atribuir un peso estadístico artificial a esas repeticiones, utilizaré las 166 posiciones FEN diferentes, conservando la primera observación de cada una. Incluso esas posiciones no son estadísticamente independientes, porque proceden de unas pocas partidas.

# **2. Sensibilidad respecto de K**

He recalculado retrospectivamente qué habría ocurrido si Stockfish hubiera recibido solamente los primeros K candidatos de Chimera.

La columna «Cobertura» indica si la mejor jugada del Stockfish de auditoría está incluida en el conjunto neuronal.

La columna «Coincidencia» mide la intersección de ambos conjuntos Top K.

### **Cobertura de la mejor jugada de Stockfish**

Cobertura neuronalSelección aleatoria

0%25%50%75%100%111213141

166 posiciones diferentes. La referencia aleatoria se calcula analíticamente, respetando el número de jugadas legales de cada posición.

| K      | K efectivo promedio | Cobertura  | Coincidencia Top K | Raíces eliminadas\* |
| ------ | ------------------- | ---------- | ------------------ | ------------------- |
| 1      | 1,00                | 24,7 %     | 24,7 %             | 92,4 %              |
| 2      | 2,00                | 39,2 %     | 33,1 %             | 84,8 %              |
| 3      | 3,00                | 48,8 %     | 38,4 %             | 77,2 %              |
| **5**  | **4,86**            | **64,5 %** | **47,6 %**         | **66,4 %**          |
| 7      | 6,60                | 72,3 %     | 54,2 %             | 58,2 %              |
| **10** | **9,18**            | **83,1 %** | **64,1 %**         | **46,3 %**          |
| 12     | 10,90               | 87,3 %     | 69,2 %             | 38,4 %              |
| 15     | 13,39               | 93,4 %     | 78,3 %             | 27,1 %              |
| 20     | 16,65               | 98,2 %     | 88,5 %             | 14,0 %              |
| 25     | 18,61               | 100 %      | 93,3 %             | 7,5 %               |
| \*     | 21,27               | 100 %      | 100 %              | 0 %                 |

\* Promedio del porcentaje de raíces eliminadas en cada posición, no porcentaje de nodos del árbol completo.

La red aporta información: con K=5 consigue una cobertura del 64,5 %, frente al 33,6 % esperado de una selección aleatoria.

Sin embargo, todavía excluye la mejor jugada de referencia en aproximadamente una de cada tres posiciones.

¿Es esto necesariamente grave? El siguiente análisis demuestra que no siempre.

# **3. Distribución de la pérdida en centipeones**

Esta es, a mi juicio, la información más importante de toda la auditoría.

Definimos la pérdida de calidad potencial del conjunto neuronal como:

\\[ L(K)=\max\_{m\in M}V\_{\mathrm{SF}}(m) -\max\_{m\in \mathrm{TopK}}V\_{\mathrm{SF}}(m) \\]

Es decir, la diferencia entre la mejor evaluación disponible y la mejor evaluación que conserva Chimera dentro de sus K candidatos.

No estamos midiendo cuánto se equivoca nanoGPT al calcular centipeones, porque nanoGPT no calcula centipeones. Estamos midiendo la calidad ajedrecística de su selección de hipótesis.

### **Pérdida potencial promedio según K**

0 cp30 cp60 cp90 cp120 cp17131925

| K      | Pérdida media | Mediana  | Percentil 90 | Peor caso  |
| ------ | ------------- | -------- | ------------ | ---------- |
| 1      | 110,2 cp      | 16 cp    | 449 cp       | 779 cp     |
| 2      | 39,8 cp       | 4 cp     | 85 cp        | 773 cp     |
| 3      | 28,7 cp       | 0 cp     | 41 cp        | 596 cp     |
| **5**  | **7,0 cp**    | **0 cp** | **19 cp**    | **134 cp** |
| 7      | 4,9 cp        | 0 cp     | 14 cp        | 134 cp     |
| **10** | **3,4 cp**    | **0 cp** | **6 cp**     | **134 cp** |
| 12     | 3,0 cp        | 0 cp     | 3 cp         | 134 cp     |
| 15     | 1,2 cp        | 0 cp     | 0 cp         | 134 cp     |
| 20     | 0,9 cp        | 0 cp     | 0 cp         | 134 cp     |
| 25     | 0 cp          | 0 cp     | 0 cp         | 0 cp       |

Existe un cambio cualitativo muy marcado entre K=3 y K=5.

Con K=1, Chimera puede cometer errores catastróficos. Con K=5, la pérdida potencial promedio desciende a solamente siete centipeones respecto de Stockfish a profundidad 4.

## **3.1. Función de distribución acumulada**

### **Probabilidad de conservar una jugada de calidad comparable**

Seleccioná K para consultar la distribución empírica.

1

3

5

7

10

15

Pérdida ≤ 0 cp

**68.1 %**

Pérdida ≤ 25 cp

**92.8 %**

Pérdida ≤ 50 cp

**97.0 %**

Pérdida ≤ 100 cp

**98.2 %**

| K      | Sin pérdida CP | Pérdida ≤ 25 cp | Pérdida ≤ 50 cp | Pérdida > 100 cp |
| ------ | -------------- | --------------- | --------------- | ---------------- |
| 1      | 27,7 %         | 56,0 %          | 68,7 %          | 24,1 %           |
| 3      | 53,0 %         | 83,1 %          | 91,0 %          | 7,2 %            |
| **5**  | **68,1 %**     | **92,8 %**      | **97,0 %**      | **1,8 %**        |
| 7      | 74,7 %         | 95,2 %          | 97,6 %          | 0,6 %            |
| **10** | **83,7 %**     | **97,0 %**      | **98,2 %**      | **0,6 %**        |
| 15     | 93,4 %         | 99,4 %          | 99,4 %          | 0,6 %            |

Esto demuestra que la coincidencia exacta de movimientos es un criterio excesivamente restrictivo para evaluar la utilidad de la red.

Con K=5, aunque Chimera solamente conserva la primera jugada de Stockfish en el 64,5 % de las posiciones, conserva alguna jugada con una pérdida inferior o igual a 25 cp en el **92,8 % de los casos**.

# **4. ¿Existe realmente conocimiento ajedrecístico en Chimera?**

Para contestar esta pregunta he agregado un control que no figuraba directamente en el resumen del JSON: comparar los candidatos neuronales contra una selección aleatoria del mismo tamaño.

He utilizado las 159 posiciones diferentes que disponen de evaluaciones CP comparables para todos sus movimientos, excluyendo las siete restantes de esta comparación específica.

### **Pérdida CP: selección neuronal frente a selección aleatoria**

Aleatoria

Chimera

**K = 1**

244.1 cp

106.3 cp

**K = 3**

96.6 cp

29.6 cp

**K = 5**

62.7 cp

7.1 cp

**K = 7**

45.5 cp

4.9 cp

**K = 10**

29.3 cp

3.5 cp

**K = 15**

13.7 cp

1.3 cp

Con K=5, la red consigue reducir aproximadamente un **89 % de la pérdida de calidad** que tendría una selección aleatoria equivalente.

Esto constituye evidencia de que Chimera no está simplemente produciendo movimientos legales: está concentrando alternativas ajedrecísticamente prometedoras en las primeras posiciones de su ranking.

No demuestra todavía que sea mejor seleccionando movimientos que los mecanismos internos de Stockfish.

# **5. Sensibilidad utilizando K porcentual**

También he recalculado retrospectivamente todos los porcentajes relevantes.

| K solicitado | K efectivo medio | Cobertura | Pérdida media | Pérdida ≤ 25 cp |
| ------------ | ---------------- | --------- | ------------- | --------------- |
| 10 %         | 2,25             | 40,4 %    | 41,4 cp       | 77,7 %          |
| 20 %         | 4,24             | 51,8 %    | 29,8 cp       | 83,7 %          |
| 25 %         | 5,43             | 57,2 %    | 19,3 cp       | 89,2 %          |
| 30 %         | 6,46             | 61,4 %    | 16,7 cp       | 90,4 %          |
| 40 %         | 8,52             | 71,7 %    | 9,8 cp        | 94,0 %          |
| 50 %         | 10,92            | 80,7 %    | 3,6 cp        | 95,8 %          |
| 60 %         | 12,75            | 85,5 %    | 2,6 cp        | 96,4 %          |
| 75 %         | 16,05            | 91,6 %    | 1,0 cp        | 98,2 %          |
| 90 %         | 19,23            | 98,8 %    | 0,1 cp        | 100 %           |
| 100 %        | 21,27            | 100 %     | 0 cp          | 100 %           |

Curiosamente, **K fijo funciona mejor que K porcentual para varios presupuestos comparables de candidatos**.

Por ejemplo:

| Configuración | Candidatos medios | Pérdida media |
| ------------- | ----------------- | ------------- |
| K=5           | 4,86              | 7,0 cp        |
| K=25%         | 5,43              | 19,3 cp       |
| K=7           | 6,60              | 4,9 cp        |
| K=30%         | 6,46              | 16,7 cp       |

Una explicación plausible es que el porcentaje reduce demasiado la cantidad de alternativas en posiciones con pocos movimientos legales, precisamente donde algunas decisiones pueden ser críticas.

En esta muestra conservaría K fijo.

# **6. El problema fundamental: el tiempo de inferencia**

Aquí aparece una limitación más importante que la calidad del ranking.

Los 329 registros contienen los tiempos individuales de nanoGPT y Stockfish.

Inferencia neuronal media

# **154,1 ms**

Stockfish depth 10

# **10,0 ms**

### **Distribución del tiempo total del motor**

93,8 %

nanoGPT

**50,68 s**

Stockfish

**3,28 s**

Otros costes internos

**0,06 s**

Tiempo interno acumulado

**54,03 s**

| Componente | Media    | Mediana  | Percentil 90 |
| ---------- | -------- | -------- | ------------ |
| nanoGPT    | 154,1 ms | 156,7 ms | 244,8 ms     |
| Stockfish  | 10,0 ms  | 7,7 ms   | 16,0 ms      |
| Total      | 164,2 ms | 168,1 ms | 257,7 ms     |

La inferencia neuronal consume aproximadamente **15 veces más tiempo que la búsqueda de Stockfish a profundidad 10**.

Y como nanoGPT evalúa actualmente todos los movimientos legales antes de seleccionar el Top K, reducir K no reduce significativamente el tiempo neuronal.

Incluso si la selección de candidatos consiguiera reducir a cero el tiempo de Stockfish, solamente estaríamos eliminando alrededor del 6 % del tiempo interno observado.

**Por lo tanto, en las condiciones actuales no existe una ventaja temporal demostrada.** Para conseguirla necesitaríamos que la reducción del espacio de búsqueda permitiera ahorrar mucho más tiempo en búsquedas considerablemente más profundas, o reducir sustancialmente el coste de inferencia neuronal.

# **7. Análisis de un caso problemático**

Encontré una posición particularmente reveladora.

Juegan negras. Stockfish de auditoría prefiere b6a6.

1rb1k2r/p3p1bp/1qp2pp1/4P3/2Q5/2N1RN2/PP3PPP/R5K1 b k - 0 16

Jugadas legales

**37**

Ranking neuronal de b6a6

**25.º**

Pérdida potencial con K=5

**134 cp**

Pérdida potencial con K=10

**134 cp**

Pérdida potencial con K=20

**134 cp**

Esta posición explica por qué aumentar K indiscriminadamente no siempre resuelve los defectos de la red.

Existen errores de ranking profundos que pueden dejar fuera una alternativa importante incluso cuando admitimos veinte candidatos.

La evaluación es de profundidad 4, por lo que no corresponde afirmar todavía que `b6a6` sea objetivamente la mejor jugada.

# **8. Interpretación del resultado de las partidas**

Coincido con tu interpretación esencial de K=\*.

Cuando todas las jugadas legales se transfieren al verificador, desaparece la restricción del espacio de búsqueda. El componente decisorio vuelve a ser Stockfish.

Hay dos matices:

- El orden de los candidatos, los estados internos del motor y las condiciones temporales pueden introducir diferencias.
- El resultado contiene dos tablas y dos partidas inconclusas por alcanzar el máximo de 200 plies. No son cuatro tablas confirmadas.

El resultado es compatible con una situación de paridad, pero no constituye una estimación estadística fiable de igualdad de ELO.

Por otra parte, ninguno de los 329 registros de auditoría indica vencimiento del deadline interno de nanoGPT. No interpretaría automáticamente los valores `⌛A` de Match como cantidad de timeouts.

# **9. Conclusiones de la auditoría**

| Hipótesis                                           | Evidencia obtenida                      |
| --------------------------------------------------- | --------------------------------------- |
| K=\* funciona correctamente                         | Confirmada en esta muestra              |
| Chimera contiene conocimiento ajedrecístico útil    | Respaldada frente a selección aleatoria |
| Chimera puede reducir considerablemente las raíces  | Confirmada                              |
| K=5 conserva alternativas de buena calidad          | Respaldada frente a Stockfish depth 4   |
| K porcentual supera a K fijo                        | No respaldada                           |
| Chimera reproduce fielmente el ranking de Stockfish | No; correlación ordinal media de 0,264  |
| Chimera acelera Stockfish a profundidad 10          | No respaldada                           |
| Chimera mejora la potencia de Stockfish directo     | No demostrada                           |

# **10. Recomendación**

A partir de los resultados obtenidos, elegiría **K=5 como punto de operación inicial** y K=10 como alternativa conservadora.

# **K = 5**

Reducción media de raíces

# **66,4 %**

Pérdida potencial media

# **7,0 cp**

# **K = 10**

Reducción media de raíces

# **46,3 %**

Pérdida potencial media

# **3,4 cp**

No repetiría una sucesión de experimentos con todos los valores intermedios de K. El informe ya proporciona esa información retrospectivamente.

La principal limitación de esta auditoría es que el Stockfish de referencia opera a profundidad 4, mientras que el motor de juego opera a profundidad 10. La pérdida CP calculada representa el potencial de los candidatos bajo la referencia superficial, no el resultado que necesariamente elegiría el verificador profundo.

**El problema prioritario ha dejado de ser la ausencia de conocimiento ajedrecístico de la red. Ahora es conseguir que ese conocimiento tenga un coste computacional suficientemente bajo como para representar una ventaja frente a Stockfish.**

No he modificado ningún programa ni generado otro parche. Todos los valores de este análisis proceden del JSON que has aportado o de cálculos realizados sobre sus registros individuales.

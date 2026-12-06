He analizado el informe completo `capacity.json`. Los resultados son interesantes porque permiten empezar a evaluar la arquitectura de MiniMind independientemente de su entrenamiento.

Mi conclusión preliminar es que **las 768 dimensiones internas podrían ser excesivas para las representaciones iniciales del problema, mientras que las 12 capas no presentan problemas evidentes de propagación de gradientes**. Sin embargo, debemos contrastar estos indicadores con arquitecturas alternativas antes de concluir que la red está sobredimensionada.

Hay cinco resultados especialmente relevantes:

- La dimensionalidad lineal efectiva del tablero es de 235 dimensiones.
- El rango efectivo de las representaciones neuronales se estabiliza alrededor de 145 dimensiones.
- A partir del cuarto bloque Transformer, el rango efectivo prácticamente deja de crecer.
- Los gradientes llegan a todos los bloques sin desaparecer.
- El dataset presenta una diversidad elevada, con relativamente pocas posiciones repetidas dentro de la muestra.

## **1. Resumen del análisis**

Parámetros entrenables

# **88,57 M**

Coinciden con la fórmula teórica

Rango efectivo final

# **144,62**

18,83 % de las 768 dimensiones

Dimensionalidad PCA 95 %

# **235**

Sobre 832 características de entrada

Rendimiento XPU FP32

# **46,24**

Prefijos procesados por segundo

Todos estos valores corresponden a una red inicializada aleatoriamente, sin utilizar los pesos que estamos entrenando.&#x20;

capacity.json



## **2. Evolución del rango efectivo a través de las capas**

Este es probablemente el indicador más interesante del informe.

050100150200Emb123456789101112Norm

| Bloque              | Rango efectivo | Respecto al ancho |
| ------------------- | -------------- | ----------------- |
| 1                   | 71,14          | 9,26 %            |
| 2                   | 123,25         | 16,05 %           |
| 3                   | 138,99         | 18,10 %           |
| 4                   | 141,76         | 18,46 %           |
| 6                   | 145,61         | 18,96 %           |
| 9                   | 146,07         | 19,02 %           |
| 12                  | 144,81         | 18,86 %           |
| Normalización final | 144,62         | 18,83 %           |

capacity.json

Podemos distinguir tres regiones:

- **Bloques 1 y 2:** expansión rápida de la diversidad de las representaciones.
- **Bloques 3 y 4:** crecimiento considerablemente más lento.
- **Bloques 5 a 12:** estabilización del rango efectivo.

El tercer bloque ya alcanza el 96,1 % del rango efectivo final.

Esto plantea una hipótesis interesante: ¿podría una arquitectura considerablemente menos profunda representar inicialmente una diversidad similar de posiciones?

### **Ancho disponible frente a rango efectivo**

Dimensión interna del Transformer

**768**

Dimensionalidad PCA de los datos

**235**

Rango efectivo final

**144,62**

Las tres magnitudes utilizan dimensiones como unidad, pero no son directamente equivalentes.

Hay que evitar una interpretación incorrecta: **esto no significa que el 81,17 % de las neuronas sean inútiles**.

El rango efectivo mide la concentración del espectro de valores singulares, no la cantidad de neuronas activas o necesarias. Además, estamos analizando una red que todavía no ha aprendido.

Las capas posteriores pueden transformar las representaciones sin aumentar su rango efectivo y, aun así, resultar esenciales para resolver el problema.

### **¿Por qué el embedding tiene rango cero?**

El informe muestra:

```
embedding effective_rank = 0.0
```

Esto es coherente con la metodología de extracción de la representación del último token del prefijo, que en nuestro caso siempre es `<move>`.

Antes de ingresar al primer bloque de atención, ese token tiene el mismo embedding para todas las posiciones. Al centrar la matriz de representaciones, todas las diferencias desaparecen.

El rango comienza a crecer cuando el mecanismo de atención incorpora información del tablero.

No es un defecto de la red, aunque sería conveniente complementar esta medición con un análisis de los embeddings de todos los tokens.

## **3. Flujo de gradientes**

010203040123456789101112

Los gradientes se concentran más intensamente en los primeros bloques.

La relación entre el primero y el último es:

\\[ \frac{\\|\nabla W_1\\|\_2} {\\|\nabla W\_{12}\\|\_2} = \frac{37,442}{5,700} \approx6,57 \\]

También podemos estudiar el gradiente normalizado respecto de la magnitud de los pesos:

\\[ G_l=\frac{\\|\nabla W_l\\|\_2}{\\|W_l\\|\_2} \\]

0%15%30%45%60%123456789101112

capacity.json

No se observa desaparición de gradientes en los bloques iniciales, que sería uno de los problemas habituales de una red excesivamente profunda o mal condicionada.

Por el contrario, todos los bloques reciben una señal de aprendizaje mensurable.

Sin embargo, estos valores no representan el porcentaje de modificación efectiva de los pesos. AdamW, la tasa de aprendizaje y el recorte de gradientes intervienen posteriormente en esa modificación.

Tampoco podemos diagnosticar estabilidad general a partir de un único backward. Sería necesario repetir la medición con diferentes semillas y batches.

## **4. Complejidad y diversidad del dataset**

| Indicador                          | Resultado  |
| ---------------------------------- | ---------- |
| Registros totales                  | 23.998.699 |
| Posiciones muestreadas             | 4.096      |
| FEN diferentes                     | 3.898      |
| Registros redundantes              | 198        |
| Redundancia muestral               | 4,83 %     |
| Movimientos legales promedio       | 31,36      |
| Dimensiones PCA al 95 %            | 235        |
| Características one-hot originales | 832        |



capacity.json

capacity.json



### **Distribución de las posiciones por fase material**

Material elevado

2.290 posiciones

**55.9 %**

Material intermedio

1.063 posiciones

**26.0 %**

Material reducido

743 posiciones

**18.1 %**

Existe una concentración de posiciones con mucho material. No necesariamente son posiciones de apertura, porque el clasificador utiliza material y no el número de jugadas.

Esto podría favorecer el aprendizaje de situaciones de apertura y medio juego frente a los finales.

Antes de modificar el muestreo, analizaría si esta distribución afecta efectivamente la calidad de juego.

## **5. Mapa de entropía del tablero**

El programa también ha calculado la entropía estadística de cada una de las 64 casillas.

0,94 bits

1,91 bits

Entropía empírica de ocupación de cada casilla, en bits, calculada sobre las 4.096 posiciones reales.

La casilla de mayor entropía es **d4**, con 1,906 bits. La de menor entropía es g4, con aproximadamente 0,941 bits.&#x20;

capacity.json



Este mapa refleja, entre otras cosas, la importancia de las casillas centrales y la relativa estabilidad de algunas regiones periféricas.

La entropía media por casilla es:

\\[ \overline H=1,3942\text{ bits} \\]

La máxima entropía teórica para una casilla con 13 estados posibles es:

\\[ H\_{\max}=\log_2(13)=3,7004 \\]

En promedio, las casillas presentan aproximadamente el 37,7 % de esa entropía máxima.

Esto evidencia que la información del tablero posee una estructura estadística considerable. Una arquitectura que incorpore explícitamente conocimientos geométricos podría explotar esa estructura con menos parámetros.

## **6. Entropía condicional: una limitación de capacity.py**

El informe proporciona los siguientes resultados:

| Indicador                                        | Entropía     |
| ------------------------------------------------ | ------------ |
| FEN                                              | 11,8191 bits |
| Movimientos                                      | 9,3575 bits  |
| Movimiento condicionado al FEN                   | 0,0603 bits  |
| Movimiento condicionado, solamente FEN repetidos | 0,9497 bits  |

El valor de 0,0603 bits **no representa correctamente la incertidumbre real de elegir una jugada de ajedrez**.

La mayoría de los FEN aparecen una sola vez en la muestra. Para esas posiciones, el estimador empírico asigna probabilidad uno al único movimiento observado y, por lo tanto, entropía cero.

Matemáticamente:

\\[ \widehat H(Y\mid X)= \sum_x\widehat p(x)\widehat H(Y\mid X=x) \\]

Si solamente tenemos una observación para una posición, su contribución estimada es cero, aunque existan numerosas alternativas razonables.

De los 4.096 registros, solamente 260 pertenecen a FEN repetidos. El propio informe advierte sobre este sesgo.&#x20;

capacity.json

capacity.json



Para obtener una estimación más útil, ampliaría el análisis estadístico a 100.000 o incluso un millón de posiciones, independientemente de la cantidad utilizada para las sondas neuronales.

También incorporaría la distribución de frecuencia de aparición de los FEN. Esto permitiría distinguir entre posiciones comunes de apertura y posiciones prácticamente únicas.

## **7. Dimensionalidad intrínseca lineal**

El resultado PCA es particularmente interesante:

\\[ 832\longrightarrow235 \\]

Es decir, el 95 % de la varianza observada en la representación one-hot del tablero puede explicarse mediante 235 componentes principales.

Representación one-hot original

**832 dimensiones**

Componentes principales al 95 %

**235 dimensiones**

Reducción dimensional

# **71,75 %**

Factor de compresión dimensional

# **3,54×**

Esto convierte una dimensión Transformer de 256 o 384 en un candidato razonable para investigar.

Pero no demuestra que esa dimensión sea suficiente. El PCA mide la varianza de las entradas, no la complejidad de la función que transforma esas entradas en decisiones ajedrecísticas. Incluso una característica de baja varianza puede ser determinante para identificar un jaque mate.

Además, el PCA del tablero y las representaciones por token del Transformer corresponden a espacios matemáticos diferentes.

## **8. Rendimiento de la Intel Arc 140V**

Las mediciones proporcionan una primera referencia del coste computacional real.

| Magnitud                       | Resultado        |
| ------------------------------ | ---------------- |
| Parámetros                     | 88.571.904       |
| Pesos FP32                     | 337,88 MiB       |
| Memoria estructural AdamW FP32 | 1.351,50 MiB     |
| Pico medido forward/backward   | 697,23 MiB       |
| FLOPs aproximados por prefijo  | 12,96 GFLOPs     |
| Longitud media del prefijo     | 72,61 tokens     |
| Batch de inferencia            | 8                |
| Tiempo por batch               | 173,02 ms        |
| Throughput                     | 46,24 prefijos/s |

El rendimiento computacional efectivo aproximado es:

\\[ R=46,24\cdot12,96\cdot10^9 \\]

\\[ R\approx0,599\text{ TFLOPS} \\]

Se trata de una estimación del rendimiento efectivo del modelo en FP32, no de la potencia máxima de la GPU.

Tampoco significa que MiniMind pueda jugar 46 jugadas por segundo. La medición corresponde exclusivamente al procesamiento de prefijos, sin incluir la evaluación de todas las alternativas legales, la utilización del árbol de prefijos y los restantes pasos de inferencia UCI.&#x20;

capacity.json

capacity.json



## **9. Arquitecturas que investigaría a continuación**

A partir de estos resultados, considero conveniente separar dos experimentos: reducir la profundidad manteniendo el ancho y reducir el ancho manteniendo la profundidad.

**256 × 6**

5.04 M

5.7 % de los parámetros actuales

**384 × 8**

14.79 M

16.7 % de los parámetros actuales

**512 × 8**

26.80 M

30.3 % de los parámetros actuales

**512 × 12**

40.17 M

45.4 % de los parámetros actuales

**768 × 4**

29.58 M

33.4 % de los parámetros actuales

**768 × 8**

59.07 M

66.7 % de los parámetros actuales

**768 × 12**

88.57 M

100.0 % de los parámetros actuales

Las comparaciones más informativas serían:

| Experimento | Arquitecturas          | Variable investigada        |
| ----------- | ---------------------- | --------------------------- |
| A           | 768×4, 768×8, 768×12   | Profundidad                 |
| B           | 384×12, 512×12, 768×12 | Ancho                       |
| C           | 256×6, 384×8, 512×8    | Capacidad y coste conjuntos |

No entrenaría todavía ninguna de estas alternativas. Primero utilizaría el mismo `capacity.py`.

## **10. Próxima ejecución recomendada**

Desde `miniMind\tools\train`:

```
python capacity.py `
    --in ../../assets/lichess.jsonl `
    --sample 4096 `
    --probe-sample 1024 `
    --candidates 256x6,384x8,384x12,512x8,512x12,768x4,768x8,768x12 `
    --device xpu `
    --seed 42 `
    --out capacity_comparison.json
```

Mantendría la misma semilla y las restantes condiciones para obtener resultados comparables.

Una vez disponibles, calcularíamos para cada arquitectura:

\\[ \eta_R=\frac{r\_{\mathrm{eff}}}{d} \\]

\\[ \eta_P=\frac{r\_{\mathrm{eff}}}{P/10^6} \\]

La primera es la proporción de rango efectivo respecto del ancho. La segunda mide el rango efectivo obtenido por millón de parámetros.

Ambas son métricas heurísticas de eficiencia representacional, no métricas de calidad ajedrecística.

## **11. Mejoras que incorporaría en capacity.py v0.1.12**

El primer informe permite identificar varias extensiones útiles:

| Prioridad | Mejora                                                                        |
| --------- | ----------------------------------------------------------------------------- |
| Alta      | Análisis de múltiples semillas de inicialización.                             |
| Alta      | Rango efectivo absoluto y relativo para todos los candidatos.                 |
| Alta      | Incremento marginal del rango efectivo por bloque.                            |
| Alta      | Carga opcional de checkpoints entrenados para comparar con la inicialización. |
| Media     | Distribución de valores singulares y PCA neuronal al 95 %.                    |
| Media     | Separación de la precisión sobre origen, destino y EOS.                       |
| Media     | Estadísticas de repetición de FEN sobre muestras mayores.                     |
| Media     | Medición separada de forward y backward.                                      |
| Media     | Exportación CSV para comparar arquitecturas.                                  |
| Baja      | Análisis de similitud entre capas mediante CKA.                               |

La posibilidad de analizar un checkpoint entrenado sería particularmente valiosa para nuestra investigación. Permitiría determinar si el aprendizaje incrementa el rango efectivo, lo concentra o modifica sustancialmente la organización de las representaciones.

No he implementado estas modificaciones todavía.

## **12. Conclusión**

El primer experimento con `capacity.py` ha producido resultados útiles y abre una hipótesis de investigación concreta: **MiniMind podría conseguir una capacidad representacional comparable con una arquitectura de menor coste computacional.**

Pero debemos distinguir tres niveles de evidencia:

| Hipótesis                                                        | Estado                   |
| ---------------------------------------------------------------- | ------------------------ |
| La red tiene un rango efectivo inicial muy inferior a su ancho.  | Confirmada               |
| El rango efectivo se estabiliza después de los primeros bloques. | Confirmada               |
| Una red más pequeña podría aprender igual de bien.               | Plausible, no demostrada |
| Las 768 dimensiones son innecesarias.                            | No demostrada            |
| Las 12 capas son excesivas.                                      | No demostrada            |

Mi recomendación es finalizar el entrenamiento actual y, posteriormente, ejecutar el análisis comparativo de arquitecturas.

Si una red de 384×8 obtiene un rango efectivo próximo al de 768×12, mantiene un flujo de gradientes adecuado y reduce significativamente el coste de inferencia, habremos identificado un candidato experimental fundamentado, en lugar de elegido arbitrariamente.

Ese es precisamente el objetivo científico de `capacity.py`: **reducir el espacio de arquitecturas que debemos explorar mediante entrenamiento, sin confundir capacidad representacional inicial con capacidad de aprendizaje real.**

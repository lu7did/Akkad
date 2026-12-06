Disponemos de una ventaja importante: los 23.998.699 registros del JSONL actual constituyen un universo suficientemente grande para seleccionar posiciones representativas sin necesidad de obtener nuevas partidas.

Sin embargo, para MiniMind-RAG tenemos un coste adicional que no existía en el entrenamiento anterior: **cada posición seleccionada debe ser enriquecida mediante una consulta al agente externo**. Por lo tanto, el dimensionamiento del dataset debe considerar tanto el coste del entrenamiento neuronal como el coste de generación de las etiquetas.

Mi propuesta inicial sería trabajar con **100.000 posiciones diferentes**, comenzando con una prueba de 10.000 para comprobar que el mecanismo de aprendizaje funciona.

No existe evidencia suficiente para afirmar que 100.000 posiciones sean el volumen óptimo. Es un presupuesto inicial de ingeniería que debemos justificar y evaluar progresivamente.

## **1. Cantidad de posiciones necesarias**

El problema que queremos aprender ahora es diferente del anterior.

| Característica                        | MiniMind SFT                  | MiniMind-RAG                 |
| ------------------------------------- | ----------------------------- | ---------------------------- |
| Entrada                               | FEN                           | FEN + candidatos             |
| Espacio de decisión                   | Todos los movimientos legales | 5–10 candidatos              |
| Supervisor                            | Jugador humano                | Agente externo               |
| Tokens de decisión                    | 3–4                           | 1                            |
| Parámetros propuestos                 | 88,57 millones                | Aproximadamente 3,4 millones |
| Conocimiento externo durante el juego | No                            | Sí                           |
| Complejidad de selección              | Elevada                       | Potencialmente menor         |

Si tenemos cinco candidatos, la incertidumbre máxima de la decisión, suponiendo que sean equiprobables, es:

\\[ H\_{\max}(Y)=\log_2(5)=2,322\text{ bits} \\]

Con diez candidatos:

\\[ H\_{\max}(Y)=\log_2(10)=3,322\text{ bits} \\]

Para las aproximadamente 31,36 jugadas legales promedio que observamos mediante `capacity.py`, el espacio anterior era de aproximadamente 4,97 bits.

La reducción del espacio de decisión es real, pero **no implica necesariamente una reducción proporcional de la dificultad de encontrar la mejor jugada**. Si todos los candidatos son atractivos, distinguirlos puede resultar especialmente difícil.

## **2. Dimensionamiento progresivo del dataset**

Utilizaría cuatro escalas de entrenamiento, cada una condicionada al resultado de la anterior.

| Etapa         | Posiciones | TRAIN   | VALID   | TEST    |
| ------------- | ---------- | ------- | ------- | ------- |
| Viabilidad    | 10.000     | 8.000   | 1.000   | 1.000   |
| Prototipo     | 100.000    | 80.000  | 10.000  | 10.000  |
| Consolidación | 500.000    | 400.000 | 50.000  | 50.000  |
| Escalamiento  | 1.000.000  | 800.000 | 100.000 | 100.000 |

Estos volúmenes representan presupuestos acumulativos, no conjuntos que deban regenerarse desde cero en cada etapa. Las posiciones ya enriquecidas se conservan. La ampliación del conjunto de evaluación deberá preservar un núcleo fijo para garantizar comparabilidad.

Proporción del dataset maestro utilizada en cada escala

Viabilidad

**10.000**

0.042 % del total

Prototipo

**100.000**

0.417 % del total

Consolidación

**500.000**

2.083 % del total

Escalamiento

**1.000.000**

4.167 % del total

Dataset disponible

**23.998.699**

100.000 % del total

Incluso un millón de posiciones representa apenas el 4,17 % de los registros disponibles.

La primera prueba de 10.000 posiciones debería permitir verificar que la red aprende algo más que elegir aleatoriamente entre candidatos. No sería suficiente para demostrar una fuerza ajedrecística elevada.

## **3. Coste de generación del dataset RAG**

La generación del conocimiento externo podría convertirse en el principal cuello de botella.

Si Stockfish recibe un presupuesto de 100 ms por posición y devuelve cinco candidatos mediante MultiPV, el tiempo nominal necesario sería:

\\[ T=N\cdot t\_{\mathrm{retrieval}} \\]

### **Estimador del coste de preparación RAG**

Posiciones seleccionadas

Tiempo de análisis por posición

**100 ms**

Procesos de análisis simultáneos

**1**

Candidatos por posición

3510

Tiempo ideal de preparación

# **2.78 h**

Recomendaciones generadas

# **500.000**

CPU-horas nominales

# **2.78**

Consultas al agente

# **100.000**

Estimación ideal con procesos independientes de un hilo. No incluye indexación, latencia HTTP, inicialización, almacenamiento ni contención de recursos. El presupuesto temporal se considera por posición completa, no por candidato.

Esto justifica que `prepare_rag.py` tenga desde su primera versión persistencia de resultados, capacidad de reanudación y procesamiento paralelo configurable.

No deberíamos volver a consultar al agente por una posición cuyo análisis ya tenemos almacenado, salvo que cambiemos las características del proveedor.

## **4. Qué información tenemos realmente en el JSONL**

Nuestra representación actual contiene:

```
{"conversations":[
    {
        "role":"user",
        "content":"rnbqkbnrpppppppp................................PPPPPPPPRNBQKBNR w KQkq -"
    },
    {
        "role":"assistant",
        "content":"e2e4"
    }
]}
```

A partir de esta información podemos calcular muchas características ajedrecísticas sin utilizar ninguna red neuronal ni consultar Stockfish.

| Característica                 | Disponible o derivable |
| ------------------------------ | ---------------------- |
| Ubicación de las piezas        | Sí                     |
| Turno                          | Sí                     |
| Derechos de enroque            | Sí                     |
| Captura al paso                | Sí                     |
| Cantidad de material           | Sí                     |
| Desequilibrio material         | Sí                     |
| Movimientos legales            | Sí                     |
| Rey en jaque                   | Sí                     |
| Capturas disponibles           | Sí                     |
| Jaques disponibles             | Sí                     |
| Promociones posibles           | Sí                     |
| Número de jugada               | No                     |
| Historial de la partida        | No                     |
| Repeticiones de posición       | No                     |
| Regla de cincuenta movimientos | No                     |
| Evaluación posicional profunda | No                     |

Las funciones de `python-chess` permiten calcular directamente la legalidad, capturas, jaques y demás propiedades estructurales.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://python-chess.readthedocs.io\&sz=32)

python-chess 1.11.2 documentation+1



Por tanto, podemos realizar una estratificación bastante rica utilizando exclusivamente nuestro archivo actual.

## **5. Estratificación por fase material**

Utilizaría una variante del criterio habitual de *tapered evaluation* de los motores de ajedrez.

Asignamos a las piezas los siguientes factores de fase:

| Pieza   | Factor de fase |
| ------- | -------------- |
| Peón    | 0              |
| Caballo | 1              |
| Alfil   | 1              |
| Torre   | 2              |
| Dama    | 4              |
| Rey     | 0              |

La fase material resulta:

\\[ F=N_C+N_A+2N_T+4N_D \\]

Considerando las piezas de ambos colores.

En la posición inicial:

\\[ F\_{\max}=4+4+2(4)+4(2)=24 \\]

Esta ponderación se utiliza en distintas implementaciones de evaluación ajedrecística para distinguir fases de juego.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://deepwiki.com\&sz=32)

DeepWiki+1



Definimos una fase normalizada:

\\[ \phi=\frac{\min(F,24)}{24} \\]

Propondría inicialmente tres estratos:

| Estrato             | Factor | Interpretación                   |
| ------------------- | ------ | -------------------------------- |
| Material elevado    | 18–24  | Aperturas y medio juego temprano |
| Material intermedio | 7–17   | Medio juego y transiciones       |
| Material reducido   | 0–6    | Finales                          |

Los límites son heurísticos y configurables. No permiten identificar inequívocamente la fase cronológica de una partida.

### **Distribución observada mediante capacity.py**

Ya tenemos un antecedente empírico obtenido de 4.096 posiciones de nuestro dataset.

Material elevado

55.91%

Material intermedio

25.95%

Material reducido

18.14%

Clasificación material del informe capacity.json anterior. Los límites de la nueva clasificación podrían producir proporciones diferentes.

No utilizaría esa distribución automáticamente como distribución objetivo del entrenamiento. Podría provocar un déficit de ejemplos de finales.

Como punto de partida propondría 35 % de material elevado, 40 % intermedio y 25 % reducido.

## **6. Estratificación por estado de la posición**

La fase material no indica quién tiene ventaja.

Calcularíamos también el desequilibrio material desde la perspectiva del jugador que tiene el turno:

\\[ \Delta M=M\_{\mathrm{propio}}-M\_{\mathrm{oponente}} \\]

Utilizando los valores convencionales:

| Pieza   | Valor |
| ------- | ----- |
| Peón    | 100   |
| Caballo | 320   |
| Alfil   | 330   |
| Torre   | 500   |
| Dama    | 900   |

Establecería cinco categorías.

Gran desventaja

Desventaja

Equilibrio

Ventaja

Gran ventaja

−∞−300−100+100+300+∞

| Estado material     | Distribución inicial propuesta |
| ------------------- | ------------------------------ |
| Gran desventaja     | 10 %                           |
| Desventaja moderada | 15 %                           |
| Equilibrio          | 50 %                           |
| Ventaja moderada    | 15 %                           |
| Gran ventaja        | 10 %                           |

Los umbrales serían −300, −100, +100 y +300 centipeones de material.

Debemos ser rigurosos con la interpretación: esto **no es una evaluación posicional**. Una posición con desventaja material puede ser ganadora por razones tácticas.

Sin embargo, sirve para garantizar que la red reciba ejemplos de ataque, defensa, conversión de ventajas y situaciones difíciles, y no solamente posiciones materialmente equilibradas.

## **7. Estratificación por complejidad**

Este es el criterio más difícil.

No podemos determinar exactamente la complejidad táctica de una posición sin analizarla, pero podemos construir indicadores estructurales económicos.

Para una posición \\(s\\), definimos:

\\[ B(s)=|A\_{\mathrm{legal}}(s)| \\]

Cantidad de movimientos legales.

\\[ T(s)=|A\_{\mathrm{táctico}}(s)| \\]

Cantidad de movimientos legales que son capturas, jaques o promociones, contando cada movimiento una sola vez.

\\[ I(s)= \begin{cases} 1 & \text{si el rey está en jaque}\\\ 0 & \text{en otro caso} \end{cases} \\]

### **7.1. Complejidad combinatoria**

Baja

# **0–15**

Jugadas legales

Media

# **16–35**

Jugadas legales

Alta

# **36+**

Jugadas legales

Nuestro dataset presenta una media de 31,36 movimientos legales por posición, según el análisis anterior de `capacity.py`.

### **7.2. Densidad táctica**

Podemos calcular:

\\[ \rho_T(s)=\frac{T(s)}{\max(1,B(s))} \\]

Por ejemplo:

| Posición hipotética | Jugadas legales | Jugadas tácticas | Densidad |
| ------------------- | --------------- | ---------------- | -------- |
| A                   | 30              | 2                | 6,7 %    |
| B                   | 35              | 10               | 28,6 %   |
| C                   | 12              | 8                | 66,7 %   |

**Posición A**

2/30 jugadas tácticas

**Posición B**

10/35 jugadas tácticas

**Posición C**

8/12 jugadas tácticas

Tácticas

Restantes

Una posición con pocos movimientos legales puede ser extremadamente difícil. Por eso no debemos confundir movilidad con complejidad táctica.

### **7.3. Clasificación inicial**

Utilizaría las siguientes reglas, aplicadas en orden:

| Estrato      | Criterio                               |
| ------------ | -------------------------------------- |
| Forzado      | Rey en jaque o hasta 5 jugadas legales |
| Táctico      | Al menos 30 % de movimientos tácticos  |
| Combinatorio | Al menos 36 movimientos legales        |
| Tranquilo    | Resto de las posiciones                |

Las posiciones terminales quedarían excluidas del entrenamiento de selección porque no tienen una decisión de movimiento válida.

Estos criterios son proxies estructurales, no una medición demostrada de dificultad ajedrecística.

## **8. Estratificación tridimensional**

Podemos combinar los tres criterios:

\\[ E(s)=(F_s,M_s,C_s) \\]

Donde:

- \\(F_s\\): fase material.
- \\(M_s\\): estado material.
- \\(C_s\\): clase de complejidad.

Con tres fases, cinco estados y cuatro clases de complejidad obtenemos:

\\[ 3\times5\times4=60 \\]

estratos potenciales.

La ventaja consiste en evitar, por ejemplo, que todas las posiciones tácticas seleccionadas correspondan al medio juego o que todos los finales sean materialmente equilibrados.

No asignaría exactamente la misma cantidad a los 60 estratos. Algunos pueden ser extremadamente raros o poco representativos.

Para una muestra de 100.000 posiciones, propongo las siguientes cuotas marginales como punto de partida.

### **Distribución inicial del dataset estratificado**

Posiciones totales

**Fase material**

Elevado

35.000

35%

Intermedio

40.000

40%

Reducido

25.000

25%

**Estado material**

Gran desventaja

10.000

10%

Desventaja

15.000

15%

Equilibrio

50.000

50%

Ventaja

15.000

15%

Gran ventaja

10.000

10%

**Complejidad estructural**

Tranquilo

35.000

35%

Combinatorio

25.000

25%

Táctico

30.000

30%

Forzado

10.000

10%

Cuotas marginales propuestas. Los tres grupos clasifican las mismas posiciones; sus cantidades no deben sumarse entre sí.

Estos porcentajes no proceden de un estudio que demuestre que son óptimos. Constituyen una distribución inicial de ingeniería orientada a mejorar la cobertura.

## **9. Cómo realizar la selección sobre los 24 millones de registros**

No cargaría el archivo completo en memoria.

Tampoco consultaría Stockfish antes de seleccionar las posiciones.

Implementaría un proceso de selección en dos niveles.

**JSONL maestro**

# **23.998.699**

**Reservoir sampling**

# **1.000.000**

Premuestra aleatoria sin reemplazo

**Normalización y deduplicación de FEN**

Exclusión de posiciones inválidas y terminales

**Clasificación estructural**

Fase × material × complejidad

60 estratos potenciales

**Muestreo estratificado**

# **100.000**

**Consulta al agente RAG**

Solamente las posiciones seleccionadas

**rag.jsonl**

FEN + candidatos + respuesta objetivo

La premuestra de un millón de posiciones sería configurable.

Su ventaja es que reduce considerablemente el número de operaciones de generación de movimientos legales respecto de clasificar los 24 millones de registros.

Si algunos estratos quedan insuficientemente representados, se puede ampliar la premuestra o realizar una segunda pasada dirigida.

El algoritmo debería informar explícitamente las cuotas solicitadas, las disponibles y las finalmente obtenidas.

## **10. Implementación matemática de las cuotas**

Existen tres estrategias principales.

### **Muestreo proporcional**

Si un estrato contiene \\(N_h\\) posiciones de un universo de \\(N\\):

\\[ n_h=n\frac{N_h}{N} \\]

Conserva la distribución original del corpus, pero puede proporcionar muy pocos ejemplos de situaciones infrecuentes.

### **Muestreo uniforme por estrato**

Si existen \\(H\\) estratos:

\\[ n_h=\frac{n}{H} \\]

Mejora la cobertura, pero puede sobrerrepresentar posiciones artificialmente raras.

### **Muestreo híbrido**

Utilizaría como alternativa inicial:

\\[ n_h=n\left[ (1-\lambda)\frac{N_h}{N} +\lambda\frac{1}{H} \right] \\]

Donde \\(\lambda\\) controla cuánto nos alejamos de la distribución natural.

### **Efecto de la estratificación híbrida**

Factor de balance λ

**0.50**

Distribución naturalDistribución uniforme

Material elevado

**44.62 %**

Material intermedio

**29.64 %**

Material reducido

**25.74 %**

Ejemplo aplicado a las tres categorías materiales observadas en capacity.py. La implementación completa operaría sobre los estratos combinados no vacíos.

Este mecanismo es más flexible que imponer porcentajes arbitrarios.

Mi preferencia sería comenzar con \\(\lambda=0,5\\), como valor experimental configurable, limitando las cuotas a la disponibilidad real de posiciones únicas.

Si queremos imponer simultáneamente los porcentajes marginales de fase, material y complejidad anteriormente propuestos, necesitaríamos un mecanismo adicional de ajuste de cuotas multidimensionales.

## **11. Implementación básica del clasificador en Python**

La clasificación podría encapsularse en una función que no dependa de MiniMind, Stockfish ni PyTorch.

```
import chess


def classify_position(board):

    phase_weights = {
        chess.KNIGHT: 1,
        chess.BISHOP: 1,
        chess.ROOK: 2,
        chess.QUEEN: 4,
    }

    material_values = {
        chess.PAWN: 100,
        chess.KNIGHT: 320,
        chess.BISHOP: 330,
        chess.ROOK: 500,
        chess.QUEEN: 900,
    }

    phase = sum(
        weight * (
            len(board.pieces(piece, chess.WHITE))
            + len(board.pieces(piece, chess.BLACK))
        )
        for piece, weight in phase_weights.items()
    )

    phase = min(24, phase)

    if phase >= 18:
        material_phase = "high"
    elif phase >= 7:
        material_phase = "medium"
    else:
        material_phase = "low"

    imbalance = sum(
        value * (
            len(board.pieces(piece, board.turn))
            - len(board.pieces(piece, not board.turn))
        )
        for piece, value in material_values.items()
    )

    if imbalance <= -300:
        material_state = "losing"
    elif imbalance <= -100:
        material_state = "inferior"
    elif imbalance < 100:
        material_state = "balanced"
    elif imbalance < 300:
        material_state = "superior"
    else:
        material_state = "winning"

    moves = list(board.legal_moves)

    branching = len(moves)

    if branching == 0:
        return None

    tactical = sum(
        1 for move in moves
        if board.is_capture(move)
        or board.gives_check(move)
        or move.promotion is not None
    )

    density = tactical / branching

    if board.is_check() or branching <= 5:
        complexity = "forced"
    elif density >= 0.30:
        complexity = "tactical"
    elif branching >= 36:
        complexity = "combinatorial"
    else:
        complexity = "quiet"

    return {
        "phase": material_phase,
        "phase_factor": phase,
        "material_state": material_state,
        "material_delta": imbalance,
        "complexity": complexity,
        "legal_moves": branching,
        "tactical_moves": tactical,
        "tactical_density": density,
        "in_check": board.is_check(),
    }
```

Esta función es una propuesta de implementación, todavía no probada dentro de Akkad. Los nombres `winning` y `losing` se refieren exclusivamente al desequilibrio material, no al resultado probable de la partida.

## **12. Estratificación adicional después de consultar al agente**

Cuando disponemos de las recomendaciones externas, aparece una medida de dificultad que considero especialmente útil para MiniMind-RAG: la separación entre los mejores candidatos.

Si el agente proporciona evaluaciones comparables:

\\[ G(s)=Q_1(s)-Q_2(s) \\]

Donde \\(Q_1\\) y \\(Q_2\\) son las evaluaciones de las dos mejores jugadas.

**Decisión aparentemente fácil**

e2e4

150

d2d4

40

g1f3

30

c2c4

20

# **110 cp**

Separación entre primero y segundo

**Decisión aparentemente difícil**

e2e4

52

d2d4

49

g1f3

46

c2c4

41

# **3 cp**

Separación entre primero y segundo

Podemos establecer provisionalmente las siguientes categorías:

| Diferencia    | Clase de separación                     |
| ------------- | --------------------------------------- |
| Hasta 10 cp   | Alternativas prácticamente equivalentes |
| 11–30 cp      | Separación pequeña                      |
| 31–100 cp     | Separación moderada                     |
| Más de 100 cp | Separación grande                       |

No debe confundirse esta separación con dificultad táctica. Encontrar una única jugada salvadora puede ser muy difícil aunque su evaluación supere ampliamente a todas las demás.

También resulta importante porque penalizar a MiniMind por elegir una alternativa de +49 cp en lugar de una de +52 cp probablemente no sea adecuado si nuestro objetivo final es la calidad ajedrecística.

Esto justifica conservar las evaluaciones externas en el JSONL aunque inicialmente entrenemos mediante clasificación de una única jugada.

## **13. Representación propuesta del nuevo JSONL**

Cada registro debería almacenar tanto la información recuperada como su clasificación.

```
{
    "fen": "FEN expandido",
    "stratum": {
        "phase": "medium",
        "phase_factor": 12,
        "material_state": "balanced",
        "material_delta": 30,
        "complexity": "tactical",
        "legal_moves": 34,
        "tactical_moves": 12
    },
    "retrieval": {
        "source": "stockfish",
        "depth": 10,
        "candidates": [
            {"move": "e2e4", "cp": 52},
            {"move": "d2d4", "cp": 49},
            {"move": "g1f3", "cp": 46},
            {"move": "c2c4", "cp": 41}
        ]
    },
    "target": {
        "move": "e2e4"
    },
    "quality": {
        "candidate_gap_cp": 3
    }
}
```

Los datos de este ejemplo son ilustrativos.

La información de estratificación no tiene necesariamente que ingresar al Transformer. Inicialmente la utilizaría exclusivamente para seleccionar, organizar y auditar los datos.

Los candidatos se permutarían durante el entrenamiento, recalculando el identificador correspondiente al movimiento objetivo.

Además, si nuestro objetivo es que la red aprenda a identificar la preferencia externa sin conocerla explícitamente, los valores CP y el ranking quedarían fuera del contexto neuronal inicial.

## **14. Precauciones metodológicas**

Hay cuatro problemas que debemos evitar desde el principio.

| Riesgo                              | Prevención                                       |
| ----------------------------------- | ------------------------------------------------ |
| Memorizar posiciones de apertura    | Deduplicación y control de frecuencia de FEN.    |
| Aprender que C1 siempre es correcto | Permutación de candidatos.                       |
| Contaminación de VALID y TEST       | Partición estable por identidad de posición.     |
| Sobreentrenamiento                  | Early stopping y exposición a nuevas posiciones. |

Existe una limitación adicional: nuestro JSONL no conserva la identidad de la partida original. Por lo tanto, podemos impedir que un mismo FEN aparezca en TRAIN y TEST, pero no garantizar que posiciones consecutivas o muy similares de una misma partida queden en conjuntos diferentes.

Para una investigación más rigurosa, sería conveniente disponer posteriormente de un identificador de partida.

También mantendría dos conjuntos de evaluación: uno estratificado para medir el comportamiento en todos los tipos de posiciones y otro representativo de la distribución natural, para comprobar que el balance artificial del entrenamiento no perjudica el juego normal.

## **15. Cómo determinar cuántas posiciones son finalmente necesarias**

No utilizaría exclusivamente el loss para decidir si debemos aumentar el dataset.

Construiría una curva de aprendizaje basada en la capacidad efectiva de selección y en la calidad ajedrecística.

Aprendizaje favorable

Aprendizaje insuficiente

Curvas hipotéticas, no predicciones del rendimiento de MiniMind-RAG. Eje horizontal esquemático.

Para cinco candidatos, la referencia aleatoria es del 20 %, siempre que haya exactamente una etiqueta correcta.

Como criterios iniciales de decisión propondría:

| Precisión de selección | Interpretación preliminar                  |
| ---------------------- | ------------------------------------------ |
| 20 %                   | Equivalente al azar                        |
| 30 %                   | Aprendizaje limitado                       |
| 50 %                   | Evidencia importante de aprendizaje        |
| 70 %                   | Buena capacidad de reproducir preferencias |
| 90 %                   | Alta coincidencia con el agente            |

Estos niveles no constituyen garantías de fuerza Elo. También debemos comparar contra reglas sencillas que utilicen la misma información de entrada, medir la pérdida de centipeones y comprobar la estabilidad ante permutaciones de candidatos.

## **16. Configuración que utilizaría para el primer prototipo**

| Parámetro             | Valor propuesto             |
| --------------------- | --------------------------- |
| Dataset maestro       | `assets/lichess.jsonl`      |
| Premuestra            | 1.000.000 registros         |
| Subset configurable   | 100.000 posiciones          |
| Primera prueba        | 10.000 posiciones           |
| Estratos potenciales  | 60                          |
| Balance híbrido       | 0,5                         |
| Candidatos RAG        | 5                           |
| Agente inicial        | Stockfish local             |
| Arquitectura inicial  | MiniMind 256×4              |
| Entrenamiento         | SFT                         |
| Respuesta             | Identificador del candidato |
| Batch                 | 32                          |
| Learning rate inicial | 3e-4, sujeto a evaluación   |
| Epochs máximos        | 10                          |
| Early stopping        | Patience 2                  |
| Aleatorización        | Posiciones y candidatos     |
| GPU                   | Intel XPU                   |
| Persistencia RAG      | JSONL acumulativo           |
| Validación            | Conjunto fijo               |
| Auditoría             | Conjunto independiente      |

**Mi recomendación es implementar la estratificación dentro de&#x20;**`prepare_rag.py`**, con un modo&#x20;**`--dry-run`**&#x20;que produzca primero las estadísticas de los estratos sin consultar ningún agente externo.**

De esta manera podremos conocer la distribución real de las posiciones, ajustar los criterios y seleccionar los ejemplos antes de comenzar la etapa costosa de enriquecimiento.

A diferencia del entrenamiento anterior, no comenzaríamos con una inversión importante en procesamiento neuronal. Primero construiríamos 10.000 ejemplos completos, entrenaríamos el selector compacto y comprobaríamos su capacidad real de aprender. Solamente después decidiríamos si ampliar el dataset a 100.000, 500.000 o más posiciones.

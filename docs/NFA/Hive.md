# Hive: la inteligencia de la colmena

Un motor de ajedrez suele concebirse como un programa que recibe una posición, explora sus posibles continuaciones y elige la que considera más favorable. Durante décadas, el esfuerzo por mejorar estos programas se concentró en dos cuestiones: cómo examinar más posiciones en menos tiempo y cómo comprender mejor las posiciones examinadas. Hive propone una tercera: cómo organizar varios motores para que jueguen como uno solo.

La idea surgió de una característica del propio proyecto Akkad. A lo largo de su desarrollo fueron apareciendo motores con capacidades muy diferentes. Algunos se apoyan en algoritmos clásicos de búsqueda y evaluación; otros incorporan pequeñas redes neuronales; otros utilizan búsqueda de Monte Carlo y redes mucho más complejas. También son diferentes las máquinas sobre las cuales pueden ejecutarse. Una computadora con una GPU, una Raspberry Pi y un pequeño microcontrolador representan recursos computacionales de naturaleza muy distinta. ¿Por qué limitar la decisión de una jugada a uno solo de ellos?

Hive —colmena en inglés— es una estrategia para poner esos recursos a trabajar conjuntamente. No pretende enseñar a cada motor a jugar mejor al ajedrez, sino construir un motor compuesto que aproveche las capacidades de los que ya existen. La inteligencia de la colmena reside tanto en sus integrantes como en la forma en que se organiza su trabajo.

## Muchos motores, un solo jugador

Para quien juega contra Hive, la colmena es simplemente un adversario. Recibe la posición del tablero, dispone de un tiempo para pensar y devuelve una jugada. La interfaz es UCI, el protocolo habitual de comunicación entre los motores de ajedrez y los programas que los utilizan. Por eso puede ocupar el mismo lugar que Stockfish o cualquier otro motor compatible, sin que el programa que dirige la partida tenga que conocer su organización interna.

Dentro de Hive, sin embargo, no existe un único procedimiento de búsqueda. Hay un coordinador que conoce los motores disponibles, determina cómo distribuir el trabajo, pone en marcha las búsquedas y recoge los resultados. Cada motor conserva sus propios algoritmos, su representación del tablero, sus heurísticas y sus redes neuronales. Un motor no necesita saber qué están haciendo los demás ni cómo están implementados.

![Organización de la colmena](images/01-colmena.png)

*Figura 1. Un único jugador hacia el exterior; una organización de motores y computadoras hacia el interior.*

Esta separación permite utilizar simultáneamente motores que se ejecutan en la misma computadora y otros que residen en equipos conectados por la red. También permite incorporar otra colmena como recurso de cálculo. El coordinador principal le entrega una parte del problema y el Hive subordinado organiza a su vez los motores que tiene a disposición. Desde el punto de vista del primero, todo ese conjunto se comporta como un motor más.

El descubrimiento de estas colmenas puede realizarse automáticamente. Los nodos anuncian periódicamente su presencia y su capacidad mediante mensajes UDP. El maestro establece conexiones TCP para enviarles trabajo mediante UCI. Los nodos subordinados no se organizan espontáneamente entre sí: existe una jerarquía de coordinación, aunque el cálculo se encuentre distribuido. Una computadora puede aportar sus recursos durante una sesión y dejar de hacerlo posteriormente; la composición de la colmena no tiene por qué ser permanente.

Esta característica resulta especialmente atractiva en Akkad, donde conviven motores diseñados para computadoras convencionales y otros desarrollados para dispositivos de recursos muy limitados. Hive permite que todos participen en un mismo proceso de decisión sin exigir que todos se conviertan en el mismo programa.

## Dividir el problema

Imaginemos una posición con treinta movimientos legales. Un motor convencional tiene que decidir cómo emplear su tiempo entre esas treinta posibilidades. Explorar una puede revelar una combinación táctica; explorar otra puede descubrir una ventaja posicional que no era evidente al comienzo. El árbol de continuaciones que nace de cada movimiento constituye un problema de búsqueda en sí mismo.

Hive aprovecha esa estructura para distribuir el esfuerzo. En lugar de pedir a todos sus motores que resuelvan independientemente la posición completa, asigna a cada uno un conjunto de movimientos iniciales. Mientras un motor estudia ciertas alternativas, otro estudia las restantes. Todos trabajan simultáneamente y cada uno puede profundizar en sus ramas con sus propios procedimientos.

![División de los movimientos iniciales](images/02-reparto.png)

*Figura 2. Ejemplo de una posición con doce alternativas iniciales distribuidas entre tres recursos de cálculo. Cada recurso explora los árboles que nacen de sus movimientos.*

El reparto se realiza en la raíz del árbol. Mediante la orden UCI `searchmoves`, Hive indica a cada motor cuáles son las jugadas que debe considerar. Una vez dentro de la rama asignada, el motor conserva plena autonomía para explorar respuestas, refutaciones y nuevas continuaciones. No necesita enviar cada posición examinada al coordinador ni compartir continuamente sus estructuras de memoria.

Esta decisión de diseño mantiene reducido el tráfico entre computadoras. Se transmiten posiciones, listas de movimientos y resultados, mientras que el grueso del esfuerzo permanece en las máquinas que lo realizan. También simplifica la integración de motores cuyos algoritmos de búsqueda tienen poco en común. Stockfish puede recorrer un árbol utilizando poda alfa-beta, mientras AlphaZero desarrolla su búsqueda mediante Monte Carlo. Hive no necesita traducir los nodos de uno al lenguaje del otro.

El precio de esta autonomía es que el conocimiento adquirido por un motor durante la búsqueda no se convierte automáticamente en conocimiento de todos. Dos ramas pueden llegar a una misma posición mediante distinto orden de jugadas y repetir cálculos. Además, al distribuir las alternativas no es posible saber con certeza cuáles requerirán más esfuerzo: una rama aparentemente sencilla puede esconder una secuencia táctica extraordinariamente compleja. La distribución en la raíz es una forma práctica de paralelismo, no una división perfecta del trabajo.

## Dar a cada integrante un trabajo acorde con su capacidad

Si los motores fueran idénticos y sus computadoras igualmente rápidas, repartir las jugadas en cantidades semejantes sería una primera solución razonable. Pero esa no es la clase de colmena que Hive busca construir. Un motor muy veloz debería poder encargarse de más alternativas que otro que necesita diez veces más tiempo para resolver un problema equivalente.

Para estimar esas diferencias, Hive somete a los recursos a una prueba testigo: una posición conocida, un movimiento determinado y condiciones de búsqueda configurables. El dato fundamental es el tiempo que tarda en llegar una respuesta utilizable. Medir ese tiempo desde el coordinador permite tener en cuenta tanto la velocidad de cálculo como los costes de comunicación.

Supongamos que tres motores resuelven la prueba en 10, 20 y 40 milisegundos. Sus capacidades relativas pueden estimarse mediante la inversa de esos tiempos. El primero representa cuatro unidades de capacidad, el segundo dos y el tercero una. En ausencia de otras restricciones, el reparto sería de cuatro séptimos, dos séptimos y un séptimo del trabajo. Para una posición con 28 movimientos, eso significa asignar 16, 8 y 4 movimientos respectivamente.

Pero velocidad y calidad de juicio no son lo mismo. Puede interesar garantizar una participación a un motor experimental, aun cuando sea lento, o impedir que un motor particularmente rápido absorba casi todas las alternativas. Hive incorpora para ello dos coeficientes por recurso: Kmin y Kmax, que establecen la participación mínima y máxima en el reparto proporcional.

El algoritmo comienza reservando las participaciones mínimas. El esfuerzo restante se distribuye en proporción a la inversa de los tiempos de calibración. Si algún integrante alcanza su máximo, deja de recibir nuevas cuotas y el excedente se reparte entre los demás. Los límites deben ser coherentes: los mínimos no pueden sumar más del cien por ciento y los máximos deben permitir cubrirlo.

![Ponderación del esfuerzo computacional](images/03-capacidad.png)

*Figura 3. En una posición con 28 movimientos, la distribución según velocidad puede modificarse para reservar un 25 % del esfuerzo al tercer motor y limitar al primero al 50 %.*

Como las jugadas no pueden fraccionarse, las cuotas se convierten en cantidades enteras mediante el método de los mayores restos: primero se asignan las partes enteras y luego los movimientos sobrantes a las cuotas con mayores fracciones pendientes. Las jugadas se intercalan entre los motores para evitar concentrar en uno solo un bloque consecutivo de la lista. En posiciones con pocas alternativas, la indivisibilidad de las jugadas puede dejar incluso a un recurso con cuota positiva sin trabajo.

La calibración se renueva al cambiar la composición de la colmena y también periódicamente. Hive puede aprovechar momentos de inactividad para volver a medir los recursos, y dispone de un intervalo máximo de recalibración. En el caso de un Hive subordinado, el maestro utiliza la capacidad anunciada por ese nodo, que resume la de sus motores integrantes. De esta forma el reparto puede evolucionar con la disponibilidad y el rendimiento de las máquinas.

## La diversidad como recurso intelectual

Hasta aquí Hive podría entenderse solamente como una estrategia para disponer de más capacidad de cálculo. Pero hay otra motivación, quizá más interesante: los motores no tienen necesariamente la misma manera de interpretar el ajedrez.

Un algoritmo de búsqueda muy eficaz en el examen de combinaciones forzadas puede convivir con otro que utiliza una red neuronal para orientar su exploración hacia posiciones prometedoras. Dos motores pueden valorar de manera distinta la actividad de las piezas, la seguridad del rey o una compensación por material sacrificado. Incluso dos redes de arquitectura semejante, entrenadas con experiencias distintas, pueden producir evaluaciones diferentes.

Hive permite convertir esa diversidad en una propiedad explícita del motor. Además de asignar trabajos distintos a motores individuales, permite construir equipos de motores (*teams*) que estudian conjuntamente un mismo movimiento. El equipo se presenta al coordinador como un único recurso, pero internamente todos sus integrantes reciben la misma alternativa y elaboran en paralelo sus respectivas evaluaciones.

Se trata de dos formas complementarias de cooperación. En la primera, cada motor responde a una pregunta diferente: ¿qué sucede si juego esta alternativa? En la segunda, varios motores responden a la misma pregunta desde perspectivas distintas. Una amplía la cobertura del espacio de búsqueda; la otra procura enriquecer el juicio sobre una posibilidad concreta.

## Ponderar opiniones, no contar votos

Supongamos que un equipo formado por tres motores analiza un sacrificio de peón. El primero considera que la continuación proporciona una ventaja de 90 centipeones; el segundo encuentra una ventaja de 30; el tercero estima que la posición resultante es desfavorable en 20 centipeones. Si se confía en ellos por igual, la evaluación conjunta será aproximadamente 33 centipeones. Pero no existe ninguna obligación de considerar igualmente fiables sus opiniones.

Hive permite definir un coeficiente de confianza para cada integrante del equipo. Si se asignan valores de 0,50, 0,30 y 0,20 respectivamente, la evaluación conjunta resulta de multiplicar cada opinión por su confianza y sumar los resultados:

E = 0,50 × 90 + 0,30 × 30 + 0,20 × (−20) = 50 centipeones.

Los coeficientes suman uno. El resultado conserva la escala de evaluación y permite dar mayor influencia al motor cuyo criterio se considera más adecuado. La confianza es configurable: no tiene que coincidir con el peso computacional obtenido en la calibración. Un motor relativamente lento puede aportar una opinión muy valiosa.

![Combinación de perspectivas](images/04-perspectivas.png)

*Figura 4. Tres motores analizan la misma jugada. Sus evaluaciones se combinan utilizando coeficientes de confianza, para producir una única valoración colectiva.*

El equipo examina sucesivamente los movimientos que le asignaron, distribuyendo el tiempo restante entre ellos. Para cada movimiento, sus miembros trabajan simultáneamente. Hive exige una evaluación utilizable y sin cotas de todos los integrantes antes de calcular la media; no sustituye una opinión ausente por cero ni la confunde con una valoración neutral. Los anuncios de mate se convierten a una escala numérica para la comparación, pero una media de opiniones no se presenta como demostración de un mate forzado.

La diferencia entre capacidad y confianza es central. Los coeficientes K determinan cuánto trabajo recibe un recurso; los coeficientes de confianza determinan cuánto pesa una opinión dentro de un equipo. Uno organiza el esfuerzo y el otro organiza el juicio. Esta separación permite experimentar con distintas formas de inteligencia colectiva sin cambiar los algoritmos internos de los motores.

La comparación de evaluaciones exige, no obstante, cierto cuidado. Un centipeón no tiene necesariamente el mismo significado práctico en todos los motores. Algunos pueden ser más optimistas que otros, o expresar la ventaja en una escala distinta. Una media ponderada de opiniones mal calibradas puede resultar engañosa. Es una razón para estudiar las discrepancias, no para renunciar a la diversidad: conocer cuándo un motor acierta, cuándo falla y qué aporta respecto de los demás permitiría elegir mejores coeficientes de confianza.

## La decisión colectiva y sus controles

Al terminar las búsquedas, Hive reúne las evaluaciones de los movimientos recibidos. Cada recurso individual aporta sus propios resultados y cada equipo aporta los resultados de su fusión ponderada. El coordinador selecciona la alternativa con mayor valoración, dando preferencia a las puntuaciones que no están expresadas como cotas superiores o inferiores. No hay una elección por mayoría: el resultado es la mejor alternativa según las evaluaciones disponibles.

La decisión debe producirse dentro de las restricciones de una partida real. Hive administra el presupuesto de tiempo, los límites de profundidad y las órdenes de interrupción. Los motores que lo admiten también pueden recibir una profundidad de búsqueda de tranquilidad (QDepth). El coordinador controla que las respuestas correspondan a los movimientos asignados y que sean utilizables para la comparación.

Para evitar que distintas solicitudes interfieran entre sí, los recursos se reservan durante cada búsqueda. En los equipos locales es posible distribuir preferentemente los núcleos de CPU entre procesos y, cuando corresponde, crear nuevas instancias de motores. El objetivo es que la aparente multiplicación de motores no se traduzca simplemente en una competencia desordenada por los mismos procesadores.

Cuando un motor se detiene o pierde su conexión, Hive puede descartarlo y procurar reincorporarlo posteriormente. Una búsqueda en curso puede perder las alternativas que ese motor estaba examinando, mientras los resultados de los demás siguen disponibles. La colmena puede continuar con menos integrantes, aunque el fallo del maestro interrumpe la coordinación general. Si no existe ninguna evaluación válida, no hay una jugada analizada que pueda recomendarse.

La telemetría permite observar el funcionamiento de esta organización: qué motores están disponibles, cuánto tardan en la prueba testigo, cuántas jugadas reciben, qué puntuaciones producen, cuánto tiempo consumen y qué conexiones fallan. Esta información convierte a Hive en algo más que un jugador: permite estudiar experimentalmente cómo se comporta una comunidad de algoritmos sometida a una tarea común.

## Lo que se gana y lo que se sacrifica

La ventaja inmediata de Hive es que amplía el concepto de recurso disponible. El motor ya no queda necesariamente limitado por la computadora donde se inició. Puede aprovechar capacidad de cálculo dispersa, incorporar nuevos integrantes y combinar tecnologías que normalmente se emplearían por separado. También permite dar un papel concreto a motores pequeños o experimentales, sin exigirles que disputen por sí solos una partida completa contra los mejores motores existentes.

La segunda ventaja es la posibilidad de introducir diversidad en la decisión. Un equipo puede compensar determinados errores de un evaluador con información procedente de otro. La ponderación permite explorar qué combinaciones son complementarias, en lugar de reducir toda comparación a determinar cuál es el mejor motor individual.

Pero la cooperación tiene un coste. Si todos los motores comparten una CPU saturada, agregar procesos no crea nuevos recursos. Si una conexión es lenta, parte del tiempo disponible se pierde comunicando resultados. Si un equipo obliga a tres motores a analizar la misma alternativa, consume tres esfuerzos donde un motor individual consumiría uno. El beneficio intelectual de esa redundancia debe compensar la menor cobertura o profundidad que podría producir.

También existe el riesgo de que la alternativa decisiva quede asignada a un motor menos apto para descubrirla. El tiempo empleado en una prueba testigo no permite anticipar todas las dificultades de las posiciones futuras. Y una evaluación especialmente optimista puede ganar la comparación global incluso cuando otro motor habría encontrado una refutación. No basta con sumar computadoras: la distribución y la calidad de los criterios de selección importan tanto como la potencia agregada.

Estas tensiones hacen interesante la experimentación. Hive permite comparar un conjunto homogéneo de motores contra otro heterogéneo, modificar la participación de cada integrante, introducir equipos que combinen opiniones y estudiar el efecto de esas decisiones sobre la calidad de juego. A igualdad de tiempo y recursos, puede investigarse cuándo resulta preferible explorar más alternativas, profundizar más en menos de ellas o pedir una segunda opinión. No hay una respuesta universal a esas preguntas, y precisamente por eso vale la pena construir una herramienta capaz de formularlas experimentalmente.

## Una forma diferente de construir inteligencia

Hive desplaza el centro de atención desde el algoritmo individual hacia la organización del esfuerzo. En vez de exigir que un solo programa reúna todas las virtudes deseables, permite distribuirlas entre programas independientes y ensayar distintas maneras de hacerlas cooperar. Cada motor aporta su capacidad de cálculo, su experiencia incorporada en los pesos de una red o en una heurística y sus propias limitaciones.

La colmena no elimina esas limitaciones. Intenta organizar las capacidades de manera que el conjunto pueda aprovecharlas mejor. En ese sentido, la decisión de una jugada se convierte en un pequeño experimento de inteligencia distribuida: hay un problema común, recursos desiguales, perspectivas diferentes, mecanismos de coordinación y una decisión que debe adoptarse antes de que se agote el tiempo.

El ajedrez ofrece un escenario particularmente apropiado para esa experiencia porque obliga a transformar el conocimiento en acción. No alcanza con que los integrantes produzcan análisis interesantes; el sistema debe elegir una jugada y afrontar sus consecuencias. La calidad de la organización se manifiesta finalmente en el tablero.

Y, una vez más, nunca fue solamente ajedrez. La pregunta que plantea Hive es la misma que aparece en muchos sistemas humanos y tecnológicos: cómo conseguir que inteligencias diferentes, ninguna de ellas perfecta, puedan trabajar juntas para resolver un problema que las trasciende individualmente.

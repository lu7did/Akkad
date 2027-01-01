

<!-- ============================================================ -->
<!-- ESTILOS GENERALES DEL LIBRO                                  -->
<!-- ============================================================ -->

<style>

/* ============================================================ */
/* PORTADAS DE CAPITULOS                                        */
/* ============================================================ */

.chapter-cover {
    page-break-before: always;
    page-break-after: always;
    break-before: page;
    break-after: page;
    text-align: right;
    padding-top: 30px;
}

.chapter-number {
    font-family: Arial, sans-serif;
    font-size: 80pt;
    font-weight: bold;
    line-height: 1.1;
    color: #263746;
}

.chapter-rule {
    border: none;
    border-top: 4px solid #263746;
    margin-top: 15px;
    margin-bottom: 30px;
}

.chapter-title {
    font-family: Arial, sans-serif;
    font-size: 32pt;
    font-weight: bold;
    line-height: 1.2;
    color: #263746;
    margin-top: 20px;
}

.chapter-description {
    font-size: 14pt;
    color: #606060;
    margin-top: 20px;
    line-height: 1.5;
}

.chapter-image {
    text-align: center;
    margin-top: 35px;
    margin-bottom: 35px;
}

.chapter-image img {
    max-width: 75%;
    max-height: 280px;
    object-fit: contain;
}

.chapter-quote {
    font-family: Georgia, serif;
    font-size: 15pt;
    font-style: italic;
    color: #505050;
    line-height: 1.6;
    margin-top: 40px;
    margin-left: 20%;
}

.chapter-author {
    font-family: Georgia, serif;
    font-size: 12pt;
    color: #606060;
    margin-top: 15px;
}

.chapter-footer {
    border: none;
    border-top: 1px solid #909090;
    margin-top: 40px;
}

/* ============================================================ */
/* PORTADAS DE SECCIONES                                        */
/* ============================================================ */

.section-cover {
    page-break-before: always;
    page-break-after: always;
    break-before: page;
    break-after: page;
    text-align: center;
    padding-top: 40px;
}

.section-label {
    font-family: Arial, sans-serif;
    font-size: 24pt;
    font-weight: normal;
    letter-spacing: 10px;
    color: #263746;
}

.section-number {
    font-family: Arial, sans-serif;
    font-size: 110pt;
    font-weight: bold;
    line-height: 1.1;
    color: #263746;
    margin-top: 10px;
}

.section-rule {
    border: none;
    border-top: 5px solid #263746;
    width: 85%;
    margin: 25px auto;
}

.section-title {
    font-family: Arial, sans-serif;
    font-size: 38pt;
    font-weight: bold;
    line-height: 1.2;
    color: #263746;
    margin-top: 25px;
}

.section-description {
    font-family: Georgia, serif;
    font-size: 15pt;
    line-height: 1.5;
    color: #606060;
    margin: 25px 10%;
}

.section-image {
    text-align: center;
    margin-top: 35px;
    margin-bottom: 35px;
}

.section-image img {
    max-width: 85%;
    max-height: 280px;
    object-fit: contain;
}

.section-quote {
    font-family: Georgia, serif;
    font-size: 16pt;
    font-style: italic;
    line-height: 1.6;
    color: #505050;
    margin: 35px 12% 0 12%;
}

.section-author {
    font-family: Georgia, serif;
    font-size: 12pt;
    color: #606060;
    margin-top: 15px;
    text-align: right;
    margin-right: 12%;
}

.section-footer {
    border: none;
    border-top: 2px solid #263746;
    width: 85%;
    margin: 35px auto;
}

</style>

<!-- ============================================================ -->
<!-- FIN DE LOS ESTILOS GENERALES                                 -->
<!-- ============================================================ -->

$$
\newcommand{\operatorname}[1]{\text{#1}}
$$

![Portada NFA](images/NFA_Cover_tittle_Red.jpg)


<div style="page-break-after: always;"></div>

Published by  
**Dr. Pedro E. Colla**  
Buenos Aires - Argentina  
[pedro.colla@gmail.com](mailto:pedro.colla@gmail.com)

Copyright © 2026 by Dr. Pedro E. Colla 
Creative Commons BY-AS 4.0

No part of this publication may be reproduced, stored in a retrieval system or transmitted in any form or by any means, electronic, mechanical, photocopying, recording, scanning or otherwise, except as permitted under Sections 107 or 108 of the 1976 United States Copyright Act, without the prior written permission of the Publisher. Requests to the Publisher for permission should be addressed to the attached e-mal.

**LIMIT OF LIABILITY/DISCLAIMER OF WARRANTY:** WHILE THE PUBLISHER AND AUTHORS HAVE USED THEIR BEST EFFORTS IN PREPARING THIS WORK, THEY MAKE NO REPRESENTATIONS OR WARRANTIES WITH RESPECT TO THE ACCURACY OR COMPLETENESS OF THE CONTENTS OF THIS WORK AND SPECIFICALLY DISCLAIM ALL WARRANTIES, INCLUDING WITHOUT LIMITATION ANY IMPLIED WARRANTIES OF MERCHANTABILITY OR FITNESS FOR A PARTICULAR PURPOSE. NO WARRANTY MAY BE CREATED OR EXTENDED BY SALES REPRESENTATIVES, WRITTEN SALES MATERIALS OR PROMOTIONAL STATEMENTS FOR THIS WORK. THE FACT THAT AN ORGANIZATION, WEBSITE, OR PRODUCT IS REFERRED TO IN THIS WORK AS A CITATION AND/OR POTENTIAL SOURCE OF FURTHER INFORMATION DOES NOT MEAN THAT THE PUBLISHER AND AUTHORS ENDORSE THE INFORMATION OR SERVICES THE ORGANIZATION, WEBSITE, OR PRODUCT MAY PROVIDE OR RECOMMENDATIONS IT MAY MAKE. THIS WORK IS SOLD WITH THE UNDERSTANDING THAT THE PUBLISHER IS NOT ENGAGED IN RENDERING PROFESSIONAL SERVICES. THE ADVICE AND STRATEGIES CONTAINED HEREIN MAY NOT BE SUITABLE FOR YOUR SITUATION. YOU SHOULD CONSULT WITH A SPECIALIST WHERE APPROPRIATE. FURTHER, READERS SHOULD BE AWARE THAT WEBSITES LISTED IN THIS WORK MAY HAVE CHANGED OR DISAPPEARED BETWEEN WHEN THIS WORK WAS WRITTEN AND WHEN IT IS READ. NEITHER THE PUBLISHER NOR AUTHORS SHALL BE LIABLE FOR ANY LOSS OF PROFIT OR ANY OTHER COMMERCIAL DAMAGES, INCLUDING BUT NOT LIMITED TO SPECIAL, INCIDENTAL, CONSEQUENTIAL, OR OTHER DAMAGES.

ISBN 999-1-999-9999-9 (ebk)

### Publisher’s Acknowledgments
Some of the people who helped bring this book to market include the following:

<div style="page-break-after: always;"></div>

<!-- ============================================================ -->
<!-- SECTION 01  - INTRODUCCION                                 -->
<!-- ============================================================ -->

<div class="chapter-cover">

<div class="chapter-number">
Prólogo
</div>

<hr class="chapter-rule">

<h1 class="chapter-title" id="cap01">
Prólogo al borrador
</h1>

<div class="chapter-description">
Prólogo tentativo del libro.
</div>

<div class="chapter-image">
<img src="images/algoritmos_geneticos.png" alt="Algoritmos genéticos">
</div>

<div class="chapter-quote">
“Lorem ipsum dolor sit amet, consectetur adipiscing elit,
sed do eiusmod tempor incididunt ut labore et dolore magna aliqua.”
</div>

<div class="chapter-author">
Dr. Pedro E. Colla
</div>

<hr class="chapter-footer">

</div>

<!-- ============================================================ -->
<!-- FIN PORTADA CAP 01 - INTRODUCCION                   -->
<!-- ============================================================ -->
# Prólogo

El prólogo es una sección del libro donde se trata de describir quien es el autor y que intenta hacer con el libro.

Eso es un doble problema, encuentro dificultades para describirme a mi mismo y en realidad tampoco es un libro.

No se trata de un trabajo de ficción o una novela, no hay personajes, trama ni resultado. Tampoco de no-ficción o documental, pues no se trata de describir un nuevo hallazgo.

No se trata de un tutorial, pues no se trata de hacer las cosas particularmente fáciles para que alguien aprenda algo, 
y de hecho la secuencia es bastante errática, reflejando los giros en la linea de trabajo motivados por el aprendizaje
de la materia.

No se trata, tampoco, de un artículo de investigación. No hay hipótesis que sostener o falsificar y no hay hallazgo que aportar.

Se trata de una bitácora de trabajo reflejando un tiempo insumido en profundizar sobre un aspecto muy angosto del conocimiento sobre el cual tenía particular interés en construir un mejor entendimiento. El uso de instrumentos de inteligencia artificial en la solución de problemas.

Pero, no se me dá estudiar temas en abstracto, necesito poder visualizarlos en aplicaciones prácticas, poder comprobar si algo que parece una teoría bonita sobrevive la prueba práctica y, al revés, algo que por ahi no es tan elegante como se quisiera quizás tiene un buen desempeño práctico.

Usualmente utilizo el dominio de las telecomunicaciones o la electrónica para éste tipo de experimentos, pero ésta vez estaba destinado a ser distinto.

El avance de la inteligencia artificial es, al momento de la escritura de éste material a fines de 2026, un proceso imparable, irreversible y con una arrolladora consecuencia práctica.

Hemos pasado desde replicadores mecánicos con enormes dificultades para mantener un hilo de conversación a motores de generación de lenguaje (LLM Large Linguistic Models) virtualmente indistinguibles de una persona, una persona intelectualmente muy avanzada.

Hay pocos dominios donde estas plataformas no esten generando una revolución, y quizás no pasará demasiado tiempo antes que su performance supere al ser humano en prácticamente cualquier aspecto. Las consecuencias prácticas y filosóficas de éste estadío, llamado en ocasiones *Inteligencia Artificial General*, está fuera del alcance de éste trabajo. Ya correrán a su tiempo rios de tinta (rios de tinta digital, en todo caso) sobre el particular.

Pero hay dos eventos en el pasado que me conducen aqui.

El primero ocurrió en algún momento de la década del 80, por entonces un programa que corría en una computadora **TRS-80** de Radio-Shack, plataforma legendaria si las hubo,  llamado **Sargón** , me ganó limpia, clara y contundentemente tres veces seguidas a un juego de ajedrez. No es que fuera un gran jugador, era simplemente un aficionado entusiasta capaz de no hacer el ridículo en un torneo escolar, aunque tampoco ganarlo. Nunca medí mi *ELO* (veremos luego que es eso), pero posiblemente estuviera en el orden de 800, hoy sería bastante facil medirlo, bastaría con jugar una docena de partidas en algúna plataforma online como [lichess](http://www.lichess.org) o [FICS](http://freechess.org) para tener una buena idea del valor concreto. Quizás tampoco tengo tanto interés en conocerlo.

Era por entonces un profesional en ciernes de ciencias de computación y me intrigó profundamente como era posible tal maravilla. 
Un amigo, *Daniel Mischelejis*, mucho mejor jugador que yo podía batirlo con algún esfuerzo pero consistentemente. Tampoco se que *ELO* tendría Daniel por entonces, quizás arriba de 1000. Lei por entonces lo que se podía conseguir (era pre-Internet) y estando escrito en Assembler Z-80, del cual era un experto por entonces, fue como encontrar un manual detallado de como construir un cerebro, al menos uno especializado en ajedrez. 

Nunca prosperé como jugador de ajedrez, pero debo confesar que mantuve mi interés y algún que otro truco de juego derivado de pensar tácticamente como lo haría *Sargón*. Por eso en éste trabajo lo llamo *The Old Buddy* (el viejo compañero), un viejo amigo con el que nos conocemos desde hace casi 50 años y que aún, del que aprendí mucho y ,como veremos, puede aportar algún espacio para la sorpresa.

El segundo hito vino casi dos décadas despues, cuando en un evento con mucho de publicitario el entonces campeón mundial Garry Kaspárov tuvo una serie de encuentros con un nuevo y muy extraño oponente, [*Deep Blue*](https://es.wikipedia.org/wiki/Deep_Blue_(computadora)), un motor almacenado en una máquina de nueva generación con procesamiento paralelo, buque insignia de la transformación tecnológica de *IBM* hacia las tecnologías CMOS. La computadora jugaba con un motor basado en fuerza  bruta, luego veremos algunos detalles, y con acceso a gigantescas bases de información sobre las partidas registradas en la historia del ajedrez.

El primer encuentro (10 al 17 de febrero de 1996, Filadelfia): Deep Blue ganó la primera partida el 10 de febrero, pero Kaspárov ganó el match 4–2 (cerrando el 17 de febrero). Posteriormente en un segundo encuentro / revancha (mayo de 1997, Nueva York): Deep Blue ganó el match 3½–2½, con la sexta y última partida decisiva disputada el 11 de mayo de 1997. Garry, uno de los mejores jugadores de la historia hasta ese momento, tardó años en asimilar el golpe y aún hoy, retirado de los torneos profesionales, no puede evitar referirse al evento a menudo.

Para mi fue un antes y un después, trabajaba en *IBM* por entonces, así que las partidas tuvieron amplia difusión en el ambiente en que me movía. En mi ambiente de trabajo también teníamos acceso a una computadora de esa tecnología, un cubo negro que era capaz de ser mas potente que todas las máquinas de tecnologías anteriores que las rodeaban (en la escala de tiempos un servidor modesto actual posiblemente sea mas potente que esa máquina), por ese entonces era capaz de entregar *11,38* GFLOPS (decenas de miles de millones de operaciones de punto flotante por segundo). 

Como referencia, un computador doméstico potente (quizás como el que estoy usando para escribir éste manerial) puede entregar con sus 8 núcleos entre *400 y 1.000 GFLOPS* en precisión simple (FP32), mientras que una GPU moderna entrega entre *20.000 y más de 100.000 GFLOPS* (20 a 100+ TFLOPS), es decir la potencia actual es entre decenas de veces superior (CPU) a miles de veces superior (GPU) a la que por entonces detentaba *Deep Blue*.

Mas allá de esas consideraciones, tecnológicas si se quiere, el hito estaba desnudo sobre la mesa. Las computadoras habían alcanzado *superioridad* en un área estrecha, pero inabordable hasta ese momento, del conocimiento humano.

Nunca he jugado *Go*, juego que sistemácamente se atribuye ser mas complejo que el ajedrez, y fue cuando AlphaGo venció a Lee Sedol por 4–1 en marzo de 2016 utilizando un clúster distribuido con 48 TPUs de primera generación (junto con 1.202 a 1.920 CPUs), alcanzando una potencia de cómputo estimada en torno a 1.000 a 4.000 TFLOPS (millones de GFLOPS) para operaciones de redes neuronales, es decir no solo alcanzó supremacía, en un juego donde generalmente se estimaba que eso no sería posible sino que lo hizo por amplia mayoría compitiendo con el jugador mas grande de todos los tiempos. No solo se trataba de potencia enorme, también se trataba del germen para un algoritmo muy novedoso (Monte Carlo Tree Search) sobre el que además se aplicaban tecnologías de redes neuronales.

Hoy hay programas que superan rutinariamente a cualquier jugador humano, de hecho proveen una calibración sobre con que 
*ELO* se desea que jueguen para poder servir de entrenamiento para jugadores humanos de nivel similar que intentan aprender.
Muchos años después, en el presente, mi interés encontró la oportunidad para desarrollarse, no solo seguir con atención las generalidades de la tecnología que hacía esas cosas posibles. 

Y eso me embarcó en una aventura de exploración, mayormente con el espíritu del investigador, la formación de un profesional, la experiencia del académico y el tiempo de un hobbista. Ese hilo me llevó a recorrer la utilización de técnicas de *inteligencia artificial* y como las mismas podrían, y son, utilizadas para desarrollar jugadores autómatas (*motores*) de ajedrez.

Esa hoja de ruta, reflejada en éstos apuntes de estudio, empiezan por relevar lo mejor posible las caracteristicas del juego. Luego relevar los algoritmos dominantes utilizados para implementar jugadores. Repasar, con una cierta perspectiva histórica, que no deja de ser sorprendente al mirarla como una "película", la evolución de los motores y finalmente desarrollar una plataforma de evaluación para distintos experimentos que incluye un protocolo para determinar aproximadamente sus habilidades.

Mas allá del aprendizaje, valioso por si mismo, es dificil tener un objetivo de mejora del estado del arte, condimento necesario para todo esfuerzo de investigación, aunque sea un esfuerzo relajado de investigación. Solo basta empezar a explorar los algoritmos utilizados por los motores modernos, mayormente disponibles en modo source, para entender que son increiblemente sofisticados y que los recursos necesarios para hacerlos funcionar quedan fuera de escala de cualquier persona trabajando con recursos modestos de computación.

Para entrenar redes neurales de alta gama se requieren procesar millones de partidas, en procesadores capaces de entregar cantidades inimaginables de potencia de procesamiento, nada que tenga cerca.

El objetivo pasa entonces a cambiar sutilmente, estudiar los algoritmos para encontrar formas de implementarlos en plataformas muy pequeñas de procesamiento, con memoria y potencia de CPU severamente restringidas.

Una placa Raspberry Pi Pico 2 (0.6 GFLOPS) tiene un procesador de 220 MHz y una memoria RAM de unos cientos de KBytes y sin ninguna habilidad en particular para operaciones matemáticas y una placa Raspberry Pi 4 (10 a 13 GFLOPS en condiciones especiales) tiene un clock de 1.8 GHz y memoria RAM de 4 GBytes sin disponibilidad de GPU. Si se pudiera extraer un rendimiento aceptable de ellas,sería quizás un buen desafío de aplicación de los aprendizajes sobre los algoritmos, y quizás poder explorar algún aspecto no demasiado cubierto hasta el presente.  Y eso promete ser entretenido, porque después de todo **"Nunca fue ajedrez"**.



<!-- ============================================================ -->
<!-- ============================================================ -->
<!--                                                              -->
<!-- SECCION I - EL PROBLEMA                         -->
<!--                                                              -->
<!-- ============================================================ -->
<!-- ============================================================ -->

<div class="section-cover" id="section01">

<div class="section-label">
SECCIÓN
</div>

<div class="section-number">
I
</div>

<hr class="section-rule">

<h1 class="section-title">
El problema
</h1>

<div class="section-description">
Fundamentos, descripción del juego, estrategias y dificultades.
</div>

<div class="section-image">
<img src="images/seccion_02.jpg"
     alt="El ajedrez como contexto de uso">
</div>

<div class="section-quote">
“Los errores están todos ahí en el tablero, esperando ser cometidos. Savielly Tartakower.”
</div>

<div class="section-author">
Dr. Pedro E. Colla
</div>

<hr class="section-footer">

</div>

<!-- ============================================================ -->
<!-- FIN PORTADA SECCION II                                       -->
<!-- COMIENZO DE LOS CAPITULOS DE LA SECCION                       -->
<!-- ============================================================ -->



<!-- ============================================================ -->
<!-- CAP 01 - INTRODUCCION                                 -->
<!-- ============================================================ -->

<div class="chapter-cover">

<div class="chapter-number">
CAP 01
</div>

<hr class="chapter-rule">

<h1 class="chapter-title" id="cap01">
Introducción
</h1>

<div class="chapter-description">
Algunos conceptos preliminares
</div>

<div class="chapter-image">
<img src="images/CAP01B.jpg" alt="Conceptos preliminares">
</div>

<div class="chapter-quote">
"El tablero de ajedrez es el mundo, las piezas son los fenómenos del universo, y las reglas del juego son lo que llamamos las leyes de la Naturaleza." Thomas Henry Huxley (1868):
</div>

<div class="chapter-author">
Dr. Pedro E. Colla
</div>

<hr class="chapter-footer">

</div>

<!-- ============================================================ -->
<!-- FIN PORTADA CAP 01 - INTRODUCCION                   -->
<!-- ============================================================ -->
# CAP 01 Introducción

Para abordar el tema de explorar algoritmos y estrategias automáticas hay que, primero, 
entender las caracteristicas del juego. Su estructura, sus reglas, sus modos, sus convenciones y la infraestructura que rodea la forma de interpretar una partida.
El contexto de los motores de ajedrez ha evolucionado significativamente en la medida que aparecen plataformas mas veloces y algoritmos mas novedosos. O meramente algoritmos que eran impensables en una plataforma Z80 de 8 bits y pocos K de memoria RAM
son ahora triviales en un procesador de 64 bits con 32 GBytes de memoria y acceso a un procesador GPU de alta potencia, es una cuestión de perspectiva.

Pero en la esencia el problema no es, una vez actualizado, diferente a como lo planteo Claude Shannon, sigue habiendo dos tipos de algoritmos de juego

* la Tipo A (fuerza bruta, evaluar todas las jugadas posibles)
* la Tipo B (búsqueda selectiva, evaluar solo las mejores jugadas).

Y los dos tipos han evolucionado. Los de *Tipo A* se han rendido ante la evidencia de un juego que logra presentar el formidable desafío de $10^{130}$ combinaciones a explorar, imposible.

**Claude Shannon** lo formuló como una famosa analogía basada en sus conclusiones elementales: 
si convirtiéramos cada uno de los átomos del universo observable (aproximadamente $10^{80}$ ) en una supercomputadora —incluso en un computador cuántico operando a la máxima velocidad permitida por las leyes de la física y las pusiéramos a calcular combinaciones desde el Big Bang hasta hoy, apenas habrían analizado una fracción infinitesimal
del total.

Sin embargo el enfoque de fuerza bruta es abordable si se limita el *horizonte* dentro del cual se analizan las jugadas posibles; planteado de ésta forma el problema pasa a ser que tan lejos permite el algoritmo y la tecnología mover ese horizonte
hacia el futuro. 

**MicroChess** o **Sargon** , legendarias implementaciones ambas, hacen eso, aplican un método **minimax alpha/beta* para tratar de reducir el árbol de posibilidades
y, en un tiempo objetivo que se considere razonable examnar la mayor cantidad de jugadas posibles y elegir la mejor. Esos motores en sus ambientes de hardware originales no podían hacerlo mas que dos jugadas hacia adelante, hoy en hardware moderno el mismo
algoritmo puede analizar hasta 7 u 8 jugadas hacia adelante. Pero alli aparece la siguiente limitación, como evaluamos el posible valor de cada jugada comparada con otras. Aparecen los otros componentes de la estrategia, el valor de la i-esima
posición **Valor ($V_i$)** y la **Política ($P_i$o $\pi_{i}$ ), es decir que capacidad tiene una jugada para darme el mayor beneficio (usualmente tratar de ganar la partida) y entre las posibles cual es el criterio para elegir una movida en lugar de
otra.

**MicroChess** o **Sargon** tenían (*tienen*) analisis muy simplificados basado en una heurística determinada que asigna valor a las piezas, a la ocupación de ciertos sectores del tablero y a la chance que en la próxima jugada ocurra algo relevante (tal como
comer una pieza de mas valor o dar jaque mate). Pero como es de imaginar heurísticas de ese tipo son relativamente limitadas.

Básicamente capturan la **"ideología"** ajedrecistica de quien las formula, sus preferencias si se quiere. Pero ciertamente es dudoso que provengan de un experto jugador a nivel *Maestro* o *Gran Maestro*. Como resultado estas estrategias sorprenden a
un jugador casual, que quizás no realiza análisis de esa profundidad o con alguna heurística simple pero robusta, pero rara vez pueden sorprender, mucho menos ganar a un jugador de cierto nivel.

En la medida que la potencia de cálculo aumentó se desarrollan casi concurrentemente algoritmos sofisticados que permiten explorar mas posiciones o seleccionar aquellas posiciones mas prometedoras respecto a otras y al mismo tiempo algoritmos 
mas complejos para obtener el material para decidir que jugada es mejor que otra ($V_i$) y que jugada será mejor seleccionar
como movida propia $\pi_{i}$.

El epítome de fuerza bruta fue el programa *Deep Blue*, implementado en  una supercomputadora de ajedrez desarrollada por IBM que hizo historia al convertirse en el
primer sistema informático en derrotar a un campeón del mundo vigente,  Garry Kasparov, en un encuentro con ritmo de juego de torneo.
Su desarrollo comenzó a finales de los años 80 bajo el nombre de ChipTest y luego Deep Thought en la Universidad Carnegie Mellon, de la mano de los científicos Feng-hsiung Hsu y Murray Campbell, quienes posteriormente fueron reclutados por IBM para culminar el proyecto.
A diferencia de la Inteligencia Artificial moderna basada en redes neuronales y aprendizaje autónomo (como *AlphaZero*, al que veremos luego), Deep Blue funcionaba mediante fuerza bruta computacional combinada con reglas heurísticas.

* Poder de procesamiento masivo:
 Consistía en un superordenador masivamente paralelo compuesto por dos torres de dos metros de altura que  albergaban más de 500 procesadores y 216 chips aceleradores específicamente diseñados para calcular movimientos de ajedrez.
* Velocidad de cálculo:
 La versión de 1997 era capaz de analizar y evaluar hasta 200 millones de posiciones por segundo.
* Algoritmo de búsqueda (Minimax):
 Calculaba los árboles de decisiones explorando masivamente las opciones de jugadas hacia adelante (profundidad de cálculo) y seleccionaba la mejor opción asumiendo que el rival también elegiría su mejor jugada.
* Función de evaluación humana:
 Para decidir si una posición final en su cálculo era "buena" o "mala", utilizaba una función programada  con conocimientos conceptuales de ajedrez (valor de las piezas, seguridad del rey, estructura de peones, espacio).
 El equipo contó con la asesoría de Grandes Maestros de ajedrez para afinar esta base de datos y su libro de aperturas.

En esencia se trata de cantidades masivas de potencia de cálculo para explorar millones de jugadas por segundo, en cambio **Sargon** puede, en un día bueno, explorar algunos miles a 2 jugadas hacia adelante) pero usando el algoritmo *minimax* y una funcion
de ($V_i$) y  $\pi_{i}$ dada por una combinación de posiciones recordadas y comparadas de partidas pasadas y preferencias de los entrenadores. El programa nunca se hizo público y solo se dispone de descripciones superficiales de su funcionamiento.

Pero estaba claro que el enfoque de *Deep Blue* ponía el sendero de la fuerza bruta muy lejos de la disponibilidad habitual de experimentadores con menos recursos.

La evolución progresó hasta la disponibilidad moderna de programas como [*stockfish*](https://github.com/official-stockfish/stockfish) que puede mostrar niveles de juego que solo los grandes maestros puede batir, a veces.

Este programa, y algunos similares, pueden funcionar en computadores modernos, los que de por si son bastante mas poderosos que en la época de *Deep Blue* vs. Kasparov, con algoritmos muy especializados para reducir el espacio de exploración y con
heurísticas mas sofisticadas para evaluar las movidas. El resultado es que *stockfish* puede evaluar el equivalente a 20 o 30 jugadas hacia adelante en sus versiones mas extremas (las hay menos potentes). Recientemente, luego de la irrupción de
algoritmos como *AlphaZero* basado en redes neuronales *stockfish* también abraza el uso de técnicas de inteligencia artificial para mejorar sus capacidades de exploración y valoración de jugadas. 

Pero todos los métodos explorados, y algunos mas no mencionados, se caracterizan por ser pertenecientes a la familia de *fuerza bruta*

¿pero que hay de la otra familia los de *busqueda selectiva*?

Por cierto que tambien hay exponentes en ésta familia, algunos muy famosos.

<div align="center" style="break-inside: avoid;">
  <img src="images/Kasparov-DeepBlue.jpg" alt="Kasparov vs. DeepBlue" style="width: 400px; height: 300px; object-fit: contain;">
</div>

AlphaZero es un programa de Inteligencia Artificial desarrollado por Google DeepMind que revolucionó los juegos de mesa de estrategia (ajedrez, shogi y go) al aprender a dominarlos de forma completamente autónoma.
A diferencia de los motores tradicionales que dependen del conocimiento acumulado por humanos durante siglos, AlphaZero aprendió a jugar partiendo de cero, jugando millones de partidas contra sí mismo utilizando únicamente
las reglas básicas del juego.
AlphaZero nació a finales de 2017 en los laboratorios de Google DeepMind, la división de IA de Google. Es la evolución directa de AlphaGo (la IA que derrotó al campeón mundial del milenario juego de Go) y AlphaGo Zero.
El equipo de DeepMind, liderado por Demis Hassabis, adaptó este sistema para crear un algoritmo más generalizado y aplicable a múltiples juegos complejos, publicando un histórico artículo científico donde demostraron que, en pocas horas de autoaprendizaje, la IA podía destruir a los campeones mundiales informáticos de ajedrez (Stockfish) y shogi (Elmo).
AlphaZero no utiliza la "fuerza bruta" de los ordenadores tradicionales ni funciones de evaluación programadas por humanos. Se basa en dos pilares tecnológicos:
* Redes Neuronales Profundas
 Tiene una red que evalúa las posiciones del tablero y otra que predice cuáles son  las jugadas más prometedoras. 
 En lugar de calcular millones de variantes absurdas, AlphaZero utiliza una intuición artificial similar a la  humana para enfocarse solo en las mejores líneas.
* Aprendizaje por Refuerzo (Tabula Rasa): 
 El programa comenzó sabiendo únicamente las reglas del ajedrez.
 Jugó contra copias de sí mismo a una velocidad asombrosa. 
 Al principio hacía movimientos aleatorios, pero la red neuronal se iba actualizando tras cada partida, aprendiendo qué estrategias llevaban a la victoria y cuáles a la derrota.
 En solo 4 horas de autoentrenamiento en ajedrez, superó el nivel de Stockfish (en ese momento).
* Búsqueda de Árboles de Monte Carlo (MCTS):
 En vez del algoritmo clásico Minimax que analiza posiciones de forma simétrica a gran profundidad, AlphaZero utiliza *Monte Carlo Tree Search (MCTS)* para simular los resultados más probables, calculando "solo" unas 80,000 posiciones por segundo (frente a los 70 millones de Stockfish), pero con una precisión
 y calidad estratégica radicalmente superiores.

*AlphaZero* no es un software comercial ni de código abierto; fue un proyecto de investigación científica interna de Google y no está disponible para que el público general lo descargue o lo use en su computadora.
Sin embargo, el mundo del ajedrez no se quedó de brazos cruzados, el proyecto *Leela Chess Zero (Lc0)* resultó del esfuerzo de una comunidad de ajedrez y programadores la que creó este proyecto de código abierto para replicar primero 
el funcionamiento de AlphaZero y luego extenderlo.
*Lc0* se entrena gracias a la potencia comunitaria de miles de usuarios que prestan sus tarjetas gráficas (GPUs).
Cualquier aficionado puede descargar Lc0 de forma gratuita, conectarlo a una interfaz (como Arena o ChessBase) y usarlo en su propia PC para analizar partidas con el "estilo AlphaZero".
El estilo de AlphaZero cambió para siempre la teoría del ajedrez moderno debido a sus marcadas diferencias con los motores clásicos:

| Característica	| Motores Tradicionales (Ej. Stockfish clásico)	| AlphaZero / Motores de Red Neuronal|
|-----------------------|-----------------------------------------------|------------------------------------|
|Origen del conocimiento|	Heurísticas y conceptos de estrategia programados por Grandes Maestros humanos.| Aprendizaje autónomo absoluto jugando contra sí mismo|
|Velocidad de cálculo	|Brutal. Evalúa decenas o cientos de millones de posiciones por segundo.| Eficiente. Evalúa decenas de miles de posiciones por segundo, pero muy selectas.|
|Estilo de juego	|Ultra-calculador, materialista, defensivo y busca la perfección táctica concreta.|Profundamente posicional, intuitivo, dinámico y famoso por sacrificar piezas a largo plazo por iniciativa.|
|Hardware ideal		|Procesadores comunes (CPU).	|Tarjetas gráficas de alta potencia o procesadores de IA (GPU / TPU)|

El éxito de AlphaZero fue tan rotundo que obligó a los motores tradicionales a evolucionar y al menos en parte abrazar su tecnolocía, hoy en día, el propio Stockfish
ya no es puramente tradicional pues adoptó la tecnología de redes neuronales (llamada *NNUE*) fusionando lo mejor de la fuerza bruta clásica con la enorme comprensión estratégica inspirada por AlphaZero.

Se explorarán algunos de los algoritmos involucrados en la medida que se discutan implementaciones concretas, pero lo cierto es que claramente define una posible estrategia para un recorrido de aprendizaje y comprensión.

Carece de sentido tratar de emular o superar a *stockfish* (o por caso a *AlphaZero*), es un esfuerzo de muchas personas, con enormes recursos materiales, de tiempo y tecnológicos por lo que tratar de conseguir algo distinto es un desafío que requiere calibrar los recursos disponibles.

<div align="center" style="break-inside: avoid;">
  <img src="images/stockfish.png" alt="Stockfish image" style="width: 400px; height: 300px; object-fit: contain;">
</div>

El epítome actual de los motores está representado por *stockfish*, y eso lleva a preguntarse si hay espacio para que otro proyecto, sin replicarlo, realice alguna
contribución al estado del arte.

La respuesta no es lineal ni simple, siquiera quizás robusta. 

En realidad, se trata de aprender, explorar, comprender y eventualmente aplicar técnicas conocidas para familiarizarse con ellas, y quizás encontrar estrategias que permitan aplicarlas en computadores mas simples y de mucha menos potencia en forma efectiva,
microcontroladores, problema de optimización de performance. O quizás solo haber disfrutado el camino de aprendizaje.

# Planteo conceptual

El planteo conceptual del esfuerzo es determinar que componentes, sub-sistemas o módulos, tendrá la implementación para permitir ayudar en los objetivos y luego definir como se conectarán entre si aplicando que convenciones.

Los objetivos van mutando con el aprendizaje, por lo tanto es mas facil contarlos 
cuando el proyecto esté terminado que al comenzar. 
Pero si se puede describir el punto de partida y la idea general.

* Explorar los distintos algoritmos.
* Entender las interacciones entre ellos.
* Experimentar el problema de ajedrez como compuesto de dos partes:
  * Explorar el valor de las jugadas que son factibles.
  * Evaluar que criterios se pueden usar para determinar la mejor.
* Probar que combinación da una performance razonable en ambientes muy pequeños.
* Desarrollar un protocolo de evaluación de los distintos enfoques propuestos.

Uno de los aprendizajes mas tempranos consiste en comprender como es el ciclo de vida
de un determinado esquema de juego, el que podría resumirse en algunos pasos que
se repiten:

* Se parte de una idea o estrategia para medir $V_i$ y $\pi_{i}$
* Implementarlo.
* Encontrar la forma de calibrarlo o entrenarlo.
* Probar el funcionamiento básico (**dry run**).
* Entender la performance y la capacidad de exploración que tiene.
* Calibrar la potencia relativa de cada algoritmo respecto a los restantes.
* Tomar alguna medida objetiva del potencial *"ajedrecistico"* que tiene.
* Optimizar la performance.
* Mover a las distintas plataformas, repetir la evaluación.
* .... tomar el siguiente 

Finalmente, 

¿como evaluar si una estrategia es "*suficientemente buena*" para declararla exitosa?

Esta determinación está plagada de intangibles, pero a los efectos de éste proyecto se tomará el criterio de *fortaleza competitiva recíproca* 

'''
Una combinación de algoritmos de evaluación y juego será mejor que otra cuando en competencia recíproca muestre tener un ELO relativo superior.
'''

Y un criterio de *aceptabilidad*

'''
Un motor será aceptable a los efectos de la experimentación cuando tenga un ELO superior al de un algoritmo Sargón histórico.
'''

Se verá mas adelante los mecanismos de medición de fortaleza ajedrecistica relativa,
en particular el sistema ELO.

Pero, para poder progresar, es necesario entender que es el ajedrez primero.


## Antecedentes

### Los inicios teóricos y mecánicos (1912 - 1950)

#### El Ajedrecista (1912):

 Construído por el ingeniero español Leonardo Torres y Quevedo, fue un autómata electromecánico capaz de jugar de forma totalmente automática un final de torre
 y rey contra el rey de un oponente humano. Se considera el primer juego de ajedrez automatizado de la historia.

#### Turochamp (1948):

Desarrollado en papel por Alan Turing junto a David Champernowne. Era un algoritmo con un sistema de puntuación heurístico que calculaba
dos jugadas en el futuro. Al no existir computadoras capaces de ejecutarlo, Turing tuvo que simular el código a mano (tardando unos 30 minutos por movimiento)
en una partida jugada en 1952.

#### El artículo de Claude Shannon (1950):

El matemático Claude Shannon publicó "Programming a Computer for Playing Chess" [LINK], el texto fundacional que definió las dos estrategias básicas
 de búsqueda para las computadoras de ajedrez:

* la Tipo A (fuerza bruta, evaluar todas las jugadas posibles)
* la Tipo B (búsqueda selectiva, evaluar solo las mejores jugadas).


### Las primeras ejecuciones en computadoras (1951 - 1959)

#### El programa de Dietrich Prinz (1951):
El primer programa de ajedrez real ejecutado por una computadora digital. Fue escrito para la Ferranti Mark 1 en la Universidad de Mánchester.
No jugaba partidas completas, pero era capaz de resolver problemas de **"jaque mate en dos jugadas"**.

#### El Ajedrez de Los Alamos (1956):
Desarrollado en la computadora MANIAC I por un equipo del Laboratorio Científico de Los Álamos (incluido Stanislaw Ulam).
Debido a las limitaciones de memoria, redujeron el tablero a 6x6 (sin alfiles ni peones dobles).
Fue el primer programa en jugar una partida completa y derrotar a un contrincante humano (un principiante que recibió ventaja).

#### El programa de Alex Bernstein (1957):
Creado en una IBM 704, fue el primer programa capaz de jugar una partida completa en un tablero estándar de 8x8.
Utilizaba una estrategia Tipo B (selectiva), analizando las 7 mejores jugadas posibles en cada posición.

### La era académica y los primeros torneos (1960 - 1977)

#### El programa Kotok-McCarthy (1962):

<div align="center" style="break-inside: avoid;">
  <img src="images/McCarthy.jpg" alt="Kotoc vs. McCarthy" style="width: 400px; height: 300px; object-fit: contain;">
</div>

Desarrollado en el MIT bajo la tutela de John McCarthy. En 1966 protagonizó el primer match de ajedrez entre computadoras de la historia, enfrentándose vía telégrafo
al programa del Instituto de Física Teórica y Experimental (ITEP) de la Unión Soviética. El programa soviético ganó el encuentro 3-1.

#### Mac Hack Six (1966-1967):
Escrito por Richard Greenblatt en el MIT para la computadora PDP-6. Fue un punto de inflexión absoluto: incorporó amplios conocimientos de aperturas y heurísticas de ajedrez.
Se convirtió en el primer programa en competir contra humanos en torneos oficiales, logrando la primera victoria computacional contra un jugador federado y obteniendo un
rating ELO de unos 1200 o 1400 puntos.

#### La serie "Chess" de Northwestern University (1970 - 1977):
Creado por Larry Atkin, David Slate y Keith Gorlen. Sus versiones (Chess 3.0, Chess 4.0, etc.) dominaron por completo los primeros Campeonatos de Ajedrez de Computadoras de la ACM.
En 1977, Chess 4.6 ganó el segundo Campeonato Mundial de Ajedrez por Computadora y logró vencer por primera vez a un Gran Maestro (Michael Stean) en una partida de ajedrez rápido.

## El Fenómeno Histórico de Microchess (1976)

Microchess es el primer programa de ajedrez comercialmente exitoso para microcomputadoras en la historia de la informática.
Diseñado originalmente en 1976 por Peter R. Jennings para el microcomputador hobbista KIM-1 de MOS Technology, demostró al mundo que una máquina extremadamente
limitada podía ejecutar una simulación interactiva inteligente, ayudando a cimentar el mercado del software comercial independiente.

Fuentes
[1](https://chessprogramming.org/Peter_Jennings),
[2](https://en.wikipedia.org/wiki/Microchess),
[3](https://es.wikipedia.org/wiki/Microchess),
[4](https://wiki.texto-plano.xyz/microchess),
[5](https://www.microsiervos.com/archivo/ordenadores/historia-microchess-juego-ajedrez-1k-primer-software-comercial-historia.html),
[6](https://www.schach-computer.info/wiki/index.php?title=Jennings,_Peter_En)

### Mas cercano en el tiempo

<div align="center" style="break-inside: avoid;">
  <img src="images/microChess-KIM1.jpg" alt="microChess en KIM-1" style="width: 400px; height: 300px; object-fit: contain;">
</div>

En el año 1976, las computadoras domésticas daban sus primeros pasos. El KIM-1 de MOS Technology no era una computadora convencional, 
se trataba de una placa de circuito impreso sin caja, provista de un microprocesador MOS 6502 a 1 MHz, un teclado hexadecimal de 24 teclas, un display de 7 segmentos
de 6 dígitos y la asombrosa cantidad de 1 Kilobyte (1024 bytes) de memoria RAM.

[1](https://benlo.com/microchess/), 
[2](https://es.wikipedia.org/wiki/Microchess)

Peter Jennings, un recién graduado universitario, se propuso el desafío de meter un juego de ajedrez completo en ese espacio.
El 18 de diciembre de 1976 nació *Microchess*.

[1](https://www.computerhistory.org/chess/early-microcomputer-chess/), 
[2](https://www.schach-computer.info/wiki/index.php?title=Jennings,_Peter_En), 
[3](https://es.wikipedia.org/wiki/Microchess), 
[4](https://benlo.com/microchess/)

Inicialmente, Jennings vendía el programa por $10 dólares enviando un manual físico que contenía el código fuente completo en lenguaje ensamblador.
Los compradores debían teclear línea por línea los códigos hexadecimales en sus computadoras.
Más adelante, cofundó Personal Software y comenzó a distribuirlo en casete, vendiendo decenas de miles de copias (y eventualmente millones con sus posteriores
versiones gráficas para Apple II, TRS-80 y Commodore PET).
Curiosamente, las regalías generadas por Microchess sirvieron para financiar el desarrollo y lanzamiento de VisiCalc, la primera hoja de cálculo de la historia.

[1](https://www.schach-computer.info/wiki/index.php?title=Jennings,_Peter_En),
[2](https://es.wikipedia.org/wiki/Microchess), 
[3](https://www.microsiervos.com/archivo/ordenadores/historia-microchess-juego-ajedrez-1k-primer-software-comercial-historia.html),
[4](https://www.computerhistory.org/chess/early-microcomputer-chess/), 
[5](https://translate.google.com/translate?u=https://en.wikipedia.org/wiki/Microchess&hl=es&sl=en&tl=es&client=sge)

#### Filosofía de Diseño

La filosofía detrás de Microchess no era vencer a Grandes Maestros, sino lograr lo aparentemente imposible, la compresión absoluta y la optimización radical de un desarrollo de software dentro de recursos inimaginablemente reducidos.
En lugar de un árbol de búsqueda masivo, Jennings se enfocó en:

[1](https://www.schach-computer.info/wiki/index.php?title=Jennings,_Peter_En)
[1](https://translate.google.com/translate?u=https://en.wikipedia.org/wiki/Microchess&hl=es&sl=en&tl=es&client=sge)
[3](https://www.schach-computer.info/wiki/index.php?title=Jennings,_Peter_En),
[4](https://translate.google.com/translate?u=https://en.wikipedia.org/wiki/Microchess&hl=es&sl=en&tl=es&client=sge)

* Accesibilidad y entretenimiento
   El creador afirmaba que parte de su éxito comercial radicaba en que el programa cometía errores humanos,
    lo que hacía divertido jugar contra él y ganarle.

* Demostración técnica
  Servir como una "analogía del mundo real" para mostrar a familiares y amigos de qué era capaz un microordenador, rompiendo la percepción
    de que estas máquinas eran meros juguetes de luces parpadeantes.

* Heurística simplificada
 Basarse en conceptos estratégicos del famoso libro *My System* de Aron Nimzowitsch para tomar decisiones sin sobrecargar la memoria.

[1](https://benlo.com/microchess/)

#### Implementación Técnica

El programa original de Microchess ocupaba exactamente 924 bytes de memoria. En ese espacio diminuto se incluyó el generador de movimientos, la lógica de validación,
la función de evaluación, la interfaz de entrada/salida y las variables del juego. 
[1](https://www.schach-computer.info/wiki/index.php?title=Jennings,_Peter_En)

* Lenguaje: Código máquina / Ensamblador puro del MOS 6502. [1](https://es.wikipedia.org/wiki/Microchess)
* Interfaz de Usuario Básica: Sin gráficos. El jugador introducía su movimiento en formato numérico (por ejemplo, anotando las coordenadas de origen y destino por número
 de casilla) usando las teclas de la placa KIM-1, y el display de 7 segmentos respondía mostrando la jugada de la máquina. [1](https://www.computerhistory.org/chess/early-microcomputer-chess/), [2](https://translate.google.com/translate?u=https://en.wikipedia.org/wiki/Microchess&hl=es&sl=en&tl=es&client=sge)
* Estructura de Datos Ultra-Comprimida: En lugar de mapear un tablero clásico de 64 casillas completas (que consumiría demasiada memoria para la época),
 utilizaba una matriz compacta orientada al conteo y posición de piezas activas de cada bando. [1](https://chessprogramming.org/MicroChess)

#### Características Principales

* Modo de Juego Humano vs. CPU: Permitía jugar partidas completas contra el computador.
* Velocidades de ejecución configurables: Las versiones iniciales podían responder al instante, tomar de 5 a 10 segundos o calcular de forma más profunda para una
partida de aproximadamente una hora en total.
* Niveles de dificultad: Dependiendo de la versión, ofrecía desde 3 niveles (Microchess 1.5) hasta 8 niveles de juego en versiones posteriores.
* Herramienta de práctica: Era ideal para aprender aperturas estándar y practicar mates sencillos. [1](https://www.ecured.cu/Microchess), [2](https://translate.google.com/translate?u=https://en.wikipedia.org/wiki/Microchess&hl=es&sl=en&tl=es&client=sge)

#### Estrategia de juego

Para operar en menos de 1 KB de RAM sin desbordar la pila de llamadas (stack) del procesador 6502, Jennings ideó un algoritmo simplificado basado en variaciones
de Minimax con poda Alpha-Beta rudimentaria: 
[1](https://fvcalderan.github.io/myworks/articles/minimax_chess_engine.pdf), 
[2](https://chessprogramming.org/MicroChess)

En un Árbol de Búsqueda (Búsqueda por Plies), Microchess calculaba usualmente hasta 3 plies de profundidad (3 medios movimientos: Jugada CPU $\rightarrow$ Respuesta Humana $\rightarrow$ Réplica CPU).
[1](https://en.wikipedia.org/wiki/Microchess)
[2](https://translate.google.com/translate?u=https://en.wikipedia.org/wiki/Microchess&hl=es&sl=en&tl=es&client=sge)

* Generación de movimientos: El motor barría las piezas secuencialmente para encontrar movimientos legales.
* Inversión de Tablero (Board Reversing): Para ahorrar código de evaluación duplicado para blancas y negras, el programa "espejaba" o invertía internamente el tablero para
que el bando que estuviera calculando siempre fuera evaluado desde la misma perspectiva algorítmica. [1] (https://chessprogramming.org/MicroChess)

Se utilizaba una función de *Evaluación Estática* de manera que cuando el motor alcanzaba el límite de profundidad, ejecutaba una asignación de puntos preinicializada de 16 bytes que tasaba el valor de las piezas en unidades de medio peón:


|Pieza|	Valor en Microchess (Medios Peones)|
| :---: | :---------------------------------: |
|Rey	|11|
|Reina	|10|
|Torre	|6|
|Alfil	|4|
|Caballo|	4|
|Peón	|2|

A este valor material estático se le sumaban sutiles bonificaciones posicionales basadas en la movilidad (cuántas casillas libres tenía una pieza para moverse)
y la ocupación del centro del tablero. El movimiento con la puntuación final ponderada más alta (Minimax) era el seleccionado. [1](https://benlo.com/microchess/)

#### Evaluación Comparativa de Potencia Ajedrecística

Microchess debe ser juzgado bajo el prisma de su contexto técnico:

|Criterio                    |	Microchess (1976)            |	Sargon (1978) / Sargon II (1979) |	Motores Modernos (Ej. Stockfish) |
| :-------------------------: | :---------------------------:| :-------------------------------: | :-----------------------------------: |
|Fuerza Estimada (Elo)	     |~1100 Elo (Nivel Principiante) |~1500 - 1800 Elo (Nivel Club)      |	>3500 Elo (Superhumano)          |
|Profundidad de Búsqueda     |Hasta 3 plies                  |	4 - 6 plies habitualmente        |	>30 plies con facilidad          |
|Consumo de Memoria	     |< 1 KB RAM                     |~8 KB - 16 KB RAM	                 |  Gigabytes de Tablas de Transposición |
|Reglas Soportadas	     |Básicas (algunas omisiones)    |	Ajedrez Completo                 | 	Ajedrez Completo e IA            |

Daría la impresión, desde ésta perspectiva que MicroChess no es mucho mas que una bonita referencia histórica, sin embargo hay un aspecto que no ha podido ser batido,
con esa arquitectura moderna era (*¿es?*) capaz de aportar aproximadamente un punto ELO por bit, Sargón aporta aprox. 0.09 puntos ELO por bit y Stockfish, con todo lo
impresionante que es, aporta 0.0000035 puntos ELO por bit. 
El sistema ELO, del cual nos ocuparemos en detalle mas adelante, es de naturaleza logaritmica, pero aún asi la performance de MicroChess es impresionante cuando 
se tienen en cuenta los recursos limitados que disponía.
Algunas ideas generales han sido utilizadas posteriormente por otros motores y serán
ocasionalmente rescatadas en éste trabajo.


#### Desempeño y Limitaciones

A nivel de juego puro, la crítica de la época y los historiadores posteriores (como Tim Harding) llegaron a catalogar el juego de Microchess como "terrible" en comparación con lo que vendría después. El motor cometía despistes graves y tácticos debido a su corta profundidad de cálculo y a que omitía cálculos complejos de finales. [1](https://translate.google.com/translate?u=https://en.wikipedia.org/wiki/Microchess&hl=es&sl=en&tl=es&client=sge)
Sin embargo, su potencia radicaba en la eficiencia. Mientras que competidores posteriores como Sargon requerían máquinas mucho más caras con al menos 8K o 16K de memoria, Microchess demostró que la optimización de código extrema podía suplir la falta de hardware, convirtiéndose en una leyenda irrepetible de la ingeniería informática. 
[1](https://www.schach-computer.info/wiki/index.php?title=Jennings,_Peter_En), [2](https://translate.google.com/translate?u=https://en.wikipedia.org/wiki/Microchess&hl=es&sl=en&tl=es&client=sge)

Sería interesante estudiar en mas detalle un fragmento de su código fuente en ensamblador 6502, ver cómo resolvía problemas específicos como el enroque o la promoción o
incluso  saber más sobre el duelo histórico entre Bobby Fischer y el Commodore ChessMate basado en este software?
Pero dejamos las cuestiones técnicas para mas adelante, cuando las analizaremos con algún detalle.


## Sargon: the old buddy (1978/1979)

<div align="center" style="break-inside: avoid;">
  <img src="images/sargon.jpg" alt="sargon.jpg" style="width: 400px; height: 300px; object-fit: contain;">
</div>

Sargón fue el primer motor de juego para ajedrez automático relativamente completo comercialmente accesible, si bien existieron esfuerzos anteriores estaban normalmente
implementados en grandes plataformas de cómputos (mainframe, VAX y otras) que tenían escasas opciones de accederlas. 
**Sargon** fue desarrollado por **Dan y Kathe Spracklen** y presentado en 1978. Ese año ganó las cinco partidas del torneo de ajedrez para microcomputadoras
celebrado en la **West Coast Computer Faire**, uno de los primeros hitos competitivos del ajedrez en computadoras personales.
Su importancia no radica en haber inventado la búsqueda ajedrecística, sino en demostrar que una microcomputadora de 8 bits, con memoria y potencia muy limitadas, podía
ejecutar un jugador competitivo para su época. También contribuyó a popularizar el ajedrez informático entre aficionados y programadores.
Sargon fue escrito en **lenguaje ensamblador Z80**. Según la descripción de sus autores, ocupaba aproximadamente **8 KB de RAM**, distribuidos en unos 4 KB de lógica de juego,
2 KB de datos y 2 KB de interfaz gráfica.

Sus principales componentes eran:

- Representación del tablero y generación de movimientos:** rutinas especializadas por pieza, con comprobaciones de legalidad, jaques, enroque y captura al paso.
- **Búsqueda:** exploración en profundidad de un árbol de movimientos mediante **poda alfa-beta**, para descartar ramas que no podían mejorar la decisión.
- **Evaluación:** puntuación heurística de las posiciones, basada en material y consideraciones ajedrecísticas; incluía análisis de intercambios para reducir errores tácticos con un costo computacional contenido.
- **Interfaz:** visualización del tablero e interacción con el usuario, adaptadas a las capacidades de los equipos de la época.

No utilizaba redes neuronales ni aprendizaje automático: sus decisiones procedían de reglas, búsqueda y evaluación diseñadas explícitamente.
Sargon ayudó a consolidar el ajedrez como demostración práctica de **búsqueda heurística en hardware restringido**.
El libro *Sargon: A Computer Chess Program* (1978)[LINK], que incluía su código fuente comentado, facilitó el estudio, la adaptación y la enseñanza de técnicas de programación
de motores de ajedrez.
La familia Sargon tuvo posteriores versiones y adaptaciones para diversas computadoras personales.
Su legado resulta especialmente relevante para proyectos contemporáneos que combinan motores clásicos y evaluadores neuronales: permite observar qué aporta
la búsqueda y qué aporta el mecanismo de evaluación, dos componentes conceptualmente separables. En algún sentido es el punto de partida para muchas de las iniciativas que
se describen en el resto de éste material y de hecho se constituye en la "referencia" al momento de hacer evaluaciones preliminares de la fuerza ajedrecística de un enfoque.

### Fuentes

- Computer History Museum, [*Sargon: A Computer Chess Program*](https://www.computerhistory.org/chess/sft-431614f63c4c4/).
- Dan y Kathe Spracklen, [*Sargon: A Computer Chess Program* (1978), texto y listado histórico](https://chessforeva.bitbucket.io/govs/Oldies/Sargon.htm).
- Computer History Museum, [Dan y Kathe Spracklen en el campeonato ACM de 1978](https://www.computerhistory.org/chess/stl-431f4cc14ba4b/).

<!-- ============================================================ -->
<!-- CAP 02 - LAS REGLAS DEL AJEDREZ                              -->
<!-- ============================================================ -->

<div class="chapter-cover">

<div class="chapter-number">
CAP 02
</div>

<hr class="chapter-rule">

<h1 class="chapter-title" id="cap02">
Las reglas del ajedrez
</h1>

<div class="chapter-description">
Las reglas del ajedrez.
</div>

<div class="chapter-image">
<img src="images/CAP01.jpg" alt="Las reglas del ajedrez">
</div>

<div class="chapter-quote">
"En el tablero de ajedrez luchan las mentiras y la hipocresía, pero solo sobreviven por un instante bajo el rigor de sus reglas" Lasker, 1925
</div>

<div class="chapter-author">
Dr. Pedro E. Colla
</div>

<hr class="chapter-footer">

</div>

<!-- ============================================================ -->
<!-- FIN PORTADA CAP 02 - REGLAS DEL AJEDREZ                   -->
<!-- ============================================================ -->
# CAP 02 Las reglas del ajedrez

Para poder adentrarse en el desarrollo de un motor es claro que debe asegurarse que los algoritmos (*motores*) utilizados cumplan algunas reglas del ajedrez en cuanto a como conducir las partidas y como realizar el movimiento de las piezas.

El ajedrez es un juego de estrategia para dos jugadores (blancas y negras) cuyo objetivo principal es dar jaque mate al rey adversario.
A continuación, tienes un resumen claro y estructurado de sus componentes y reglas fundamentales basadas en el reglamento oficial de la Federación Internacional de Ajedrez (FIDE):

## El Tablero (El Casillero)

El tablero de ajedrez es una cuadrícula perfecta de 8x8 casillas, alternadas en colores claros y oscuros, sumando un total de 64 casillas.
• Orientación: Se coloca de forma que cada jugador tenga una casilla clara (blanca) en su esquina inferior derecha ("blanca a la derecha").
• Columnas: Las líneas verticales se identifican con letras de la a a la h.
• Filas: Las líneas horizontales se identifican con números del 1 al 8.

## ♟️ Cantidad y Tipo de Piezas

Cada jugador comienza la partida con un ejército de 16 piezas (32 piezas en total sobre el tablero).

|Pieza		|Cantidad por jugador	|Valor sugerido (en puntos)|
| :------------: | :--------------------: | :-----------------------: |
|Peón		|8			|1	                   |
|Caballo	|2			|3                         |
|Alfil		|2         		|3                         |
|Torre		|2			|5		           |
|Dama (Reina)	|1			|9                         |
|Rey		|1			|Infinito (Invalorable)    |

El valor sugerido de las piezas es un factor que tiene que tomarse, como mucho, ligeramente. El real valor de una
pieza es su fuerza táctica en un contexto de juego determinado. Cada pieza tiene bondades y debilidades estratégicas
pero su valor depende del contexto. Por ejemplo, un peon a un paso de *coronar* no vale 1, aunque todavía no vale 
tanto como una Dama.


## Movimiento de las Piezas

Ninguna pieza puede saltar sobre otra, a excepción del caballo. Tampoco pueden ocupar una casilla donde ya haya una pieza de su propio color.

* ♟️ Peón: Avanza una casilla hacia adelante por turno. En su primer movimiento de la partida, tiene la opción de avanzar dos casillas. Captura en diagonal, avanzando una casilla hacia la izquierda o derecha. Nunca puede retroceder.
* ♞ Caballo: Se mueve en forma de "L" (dos casillas en una dirección y luego una en perpendicular). Es la única pieza que puede saltar sobre otras piezas.
* ♝ Alfil: Se mueve en línea recta por las diagonales tantas casillas como quiera. Cada jugador tiene un alfil para casillas claras y otro para oscuras.
* ♜ Torre: Se mueve en línea recta por las filas y columnas (horizontal y vertical) tantas casillas como desee.
* ♛ Dama: Es la pieza más poderosa. Puede moverse cualquier número de casillas en cualquier dirección: horizontal, vertical o diagonal.
* ♚ Rey: Se mueve solo una casilla en cualquier dirección. Es la pieza que se debe proteger a toda costa.


## Condiciones de Terminación de la Partida

Una partida de ajedrez termina cuando ocurre alguna de las siguientes situaciones:

* Victoria (Ganar la partida)

	* Jaque Mate: El rey de un jugador está bajo ataque directo (en jaque) y no tiene ningún movimiento legal para escapar, cubrirse o capturar a la pieza atacante.
	* Abandono: Un jugador decide rendirse de forma voluntaria al ver que su posición es indefendible.
	* Por tiempo: En partidas con reloj, si a un jugador se le agota el tiempo asignado, pierde automáticamente (siempre que el rival tenga material suficiente para dar mate).

* Tablas (Empate)

	* Ahogado: Es el turno de un jugador cuyo rey no está en jaque, pero no puede realizar ningún movimiento legal con ninguna de sus piezas en el tablero.
	* Insuficiencia de material: Ninguno de los dos bandos tiene piezas suficientes para forzar un jaque mate (por ejemplo: Rey contra Rey, o Rey y Caballo contra Rey).
	* Triple repetición: La misma posición exacta del tablero se repite tres veces durante la partida.
	* Regla de los 50 movimientos: Pasan 50 jugadas consecutivas de cada jugador sin que se haya movido un solo peón ni se haya capturado ninguna pieza.
	* Mutuo acuerdo: Ambos jugadores deciden y acuerdan que la partida es un empate.

## Modalidades de juego

Las modalidades en el ajedrez se definen principalmente por el control de tiempo asignado a cada jugador para toda la partida. Cuanto menos tiempo hay, el juego pasa de ser puramente estratégico y profundo a volverse un ejercicio de reflejos, intuición y pura táctica.
De acuerdo con el reglamento oficial de la FIDE y las principales plataformas en línea (como Chess.com y Lichess), las modalidades se dividen de la siguiente manera:

### ⏱️ Modalidades Oficiales de Ritmo Corto/Medio

* Ajedrez Clásico (Pensado): Es el formato tradicional de los torneos de élite. Cada jugador suele tener 90 minutos o más para las primeras 40 jugadas, muchas veces con un "incremento" (segundos extra que se añaden al reloj tras cada movimiento). Las partidas pueden durar entre 3 y 7 horas, priorizando la máxima precisión y profundidad estratégica.
* Ajedrez Rápido (Rapid): Un punto medio ideal. El tiempo asignado es de más de 10 minutos pero menos de 60 minutos por jugador. Es un ritmo muy popular en torneos híbridos porque exige calcular rápido sin perder por completo la calidad de las jugadas.
* Blitz (Relámpago): Una de las modalidades más populares y frenéticas. El tiempo total es de 10 minutos o menos por jugador (el estándar más común es 3 minutos con 2 segundos de incremento, o 5 minutos limpios). Aquí los errores tácticos son frecuentes y el manejo del reloj es vital.

### 🚀 Modalidades Ultra Rápidas y En Línea

* Bullet (Bala): El tiempo es extremadamente escaso, usualmente menos de 3 minutos para toda la partida (el ritmo rey es 1 minuto por jugador). No hay tiempo para pensar; se juega por puro instinto, memoria muscular y velocidad con el ratón o la pantalla táctil.
* Hyperbullet / Ultrabullet: Modalidades exclusivas de internet donde el tiempo es de 30 o 15 segundos en total por jugador. Ganar por tiempo ("relojear" al rival) es casi más importante que dar jaque mate.

### 📆 Modalidades de Ritmo Extendido o Asincrónico

* Ajedrez por Correspondencia: El extremo opuesto al Bullet. Los jugadores tienen días o semanas para hacer un solo movimiento. Antiguamente se jugaba por correo postal; hoy se realiza mediante servidores web. Permite un análisis profundo, científico y casi perfecto de la posición.

### 🎭 Variantes Populares del Juego (Cambios de Reglas)

Además del tiempo, existen modalidades donde cambias las reglas o la configuración inicial del tablero:

* Ajedrez 960 (Fischer Random): Creado por el campeón mundial Bobby Fischer. Las reglas de movimiento son las mismas, pero la posición de las piezas en la primera fila se sortea aleatoriamente antes de empezar (manteniendo los peones al frente). Existen 960 combinaciones posibles. Su objetivo es anular la memorización de aperturas teóricas.
* Pasapiezas (Bughouse): Se juega en parejas (dos tableros contiguos). Cuando capturas una pieza del rival, se la pasas a tu compañero, quien en su turno puede elegir entre mover una de sus piezas o "soltar" la pieza capturada en cualquier casilla vacía de su propio tablero.
* Ajedrez a la Ciega (Blindfold): Los jugadores disputan la partida sin ver el tablero ni tocar las piezas. Deben llevar la posición en su mente y cantar sus jugadas utilizando la notación algebraica (ej. "e4", "Cc3").

## Fortalezas y debilidades 

Desde el punto de vista táctico, cada pieza tiene una "personalidad" única definida por su geometría de movimiento. Entender sus ventajas y limitaciones te permite coordinarlas mejor en el tablero:

* ♟️ El Peón

	* Fortalezas: Son el "alma del ajedrez". Sirven como un escudo protector para tu propio rey, son excelentes para reclamar y controlar espacio en el centro, y son ideales para crear cadenas defensivas difíciles de romper. Su mayor fortaleza táctica es la promoción: si un peón llega al final, se transforma en Dama.
	* Debilidades: Son las piezas menos móviles y nunca pueden retroceder. Cada vez que avanzas un peón, dejas casillas débiles ("huecos") detrás de él que jamás podrá volver a defender.

* ♞ El Caballo

	* Fortalezas: Su movimiento en "L" le permite saltar sobre otras piezas, lo que lo convierte en el rey de las posiciones cerradas o bloqueadas. Es letal ejecutando dobletes (atacar dos piezas a la vez sin que ninguna pueda bloquear el ataque) y puede ubicarse en casillas fuertes del campo enemigo donde los peones rivales ya no lo puedan expulsar.
	* Debilidades: Tienen un alcance muy corto y tardan varios turnos en trasladarse de un lado al otro del tablero. En los bordes o esquinas pierden hasta el 75% de su potencia defensiva y de ataque.

* ♝ El Alfil

	* Fortalezas: Tienen un gran alcance a larga distancia y brillan en posiciones abiertas donde no hay peones estorbando. Son excelentes para clavar piezas enemigas y pueden cortar el tablero por la mitad controlando diagonales enteras desde la distancia.
	* Debilidades: Están limitados a la mitad del tablero, ya que un alfil que empieza en casillas claras jamás podrá tocar o defender una casilla oscura. Si la estructura de peones bloquea sus diagonales, se convierte en un "alfil malo", atrapado detrás de sus propias líneas.

* ♜ La Torre

	* Fortalezas: Tienen una enorme potencia en el final de la partida. Su objetivo táctico es dominar columnas abiertas (líneas verticales sin peones) para infiltrarse en la séptima u octava fila enemiga, donde suelen arrasar con los peones rezagados del rival.
	* Debilidades: Al inicio de la partida suelen estar atrapadas y desconectadas en las esquinas. Necesitan que el tablero se vacíe un poco o que los peones se muevan para poder activar su tremendo poder a larga distancia.

* ♛ La Dama

	* Fortalezas: Combina la fuerza de la Torre y el Alfil, lo que la convierte en la fuerza ofensiva más destructiva del juego. Su versatilidad la hace perfecta para crear ataques dobles, dar jaques continuos y castigar instantáneamente cualquier error de cálculo o casilla desprotegida del rival.
	* Debilidades: Es tan valiosa que no puede exponerse temprano en la partida. Si la sacas antes de tiempo, las piezas menores del rival (caballos y alfiles) la atacarán constantemente para ganar turnos de desarrollo mientras tú te ves obligado a moverla para salvarla.

* ♚ El Rey

	* Fortalezas: En la fase inicial y media es una pieza puramente defensiva, pero en el final de la partida se transforma en un atacante activo. Al quedar pocas piezas, el rey debe centralizarse para escoltar a sus propios peones hacia la promoción o frenar el avance de los peones rivales.
	* Debilidades: Su vulnerabilidad es absoluta durante la mayor parte del juego. Al moverse solo una casilla, es fácil de arrinconar o rodear si no cuenta con un enroque seguro o un escudo sólido de peones.


## Notaciones

<div align="center" style="break-inside: avoid;">
  <img src="images/chessboard.jpg" alt="Tablero con Referencia" style="width: 400px; height: 300px; object-fit: contain;">
</div>

Las notaciones en el ajedrez son los sistemas de escritura utilizados para registrar los movimientos de una partida. Esto permite recrear juegos históricos, estudiar teoría, publicar libros y permitir que las computadoras procesen el juego.
A lo largo de la historia han existido varios sistemas, pero hoy en día la Notación Algebraica es el estándar internacional oficial de la FIDE.
A continuación, te presento una descripción detallada con ejemplos de los métodos de notación más importantes.

### Notación Algebraica (El Estándar Moderno)

Este sistema trata al tablero como un plano cartesiano. Es el único sistema legal en torneos oficiales.

La Geometría del Tablero:

* Columnas (verticales): Se nombran con letras de la a a la h (de izquierda a derecha desde la perspectiva de las blancas).
* Filas (horizontales): Se nombran con números del 1 al 8 (desde la primera fila blanca hasta la octava fila negra).
* Casillas: Cada una tiene una dirección única uniendo su letra y número (ej. e4, c6, h8).

Identificación de las Piezas (en español):

Se utiliza la letra inicial mayúscula de la pieza. Los peones ♟️ no tienen letra; si solo se escribe la casilla, se entiende que se movió un peón.

* ♚ R = Rey
* ♛ D = Dama
* ♜ T = Torre
* ♝ A = Alfil
* ♞ C = Caballo

### Reglas de Escritura y Símbolos Especiales:

* Movimiento simple: Letra de la pieza + casilla de destino. (Ej: Cf3 significa "Caballo a la casilla f3").
* Movimiento de peón: Solo la casilla de destino. (Ej: e4 significa "Peón a la casilla e4").
* Captura: Se intercala una x entre la pieza y la casilla de destino. (Ej: Axb5 significa "Alfil captura en b5").
* Captura de peón: Se indica la columna de origen del peón, la x, y la casilla de destino. (Ej: exd5 significa "Peón de la columna e captura en d5").
* Jaque: Se añade un signo de más (+) al final de la jugada. (Ej: Dh5+).
* Jaque Mate: Se añade un signo de almohadilla o doble más (# o ++). (Ej: Dh7#).
* Enroque corto (flanco de rey): Se escribe 0-0.
* Enroque largo (flanco de dama): Se escribe 0-0-0.
* Promoción de peón: Se escribe la casilla de destino y la inicial de la pieza elegida. (Ej: e8=D).

### ⚠️ Resolución de Ambigüedades:

Si dos piezas idénticas (como dos caballos) pueden ir a la misma casilla, se debe especificar de dónde venía el que se movió, añadiendo su columna o fila de origen.
• Ejemplo: Si tienes caballos en f3 y d2, y ambos pueden ir a e4: si mueves el de f3, escribes Cfe4. Si estuvieran en la misma columna (ej. d2 y d4) y van a e4, escribes C2e4.

### Formato PGN (Portable Game Notation)

Es el estándar digital derivado de la notación algebraica. Es el formato de texto plano que leen páginas como Chess.com, Lichess o programas como ChessBase para guardar bases de datos de partidas.
Utiliza la notación algebraica pero siempre con las iniciales de las piezas en inglés (K=King, Q=Queen, R=Rook, B=Bishop, N=Knight) para que sea universal. Además, agrupa los metadatos de la partida entre corchetes antes de las jugadas.

Ejemplo real de un archivo PGN (El famoso "Mate del Pastor"):

<div>
[Event "Partida Amistosa"]
[Site "Mar del Plata, ARG"]
[Date "2026.10.31"]
[White "Jugador Blanco"]
[Black "Jugador Negro"]
[Result "1-0"]

 e4 e5 2. Ac4 Cc6 3. Dh5 Cf6 4. Dxf7# 1-0
</div>

### Notación Descriptiva (El Sistema Antiguo)

Fue el sistema dominante en los países de habla hispana e inglesa hasta la década de 1980. Si abres un libro de ajedrez viejo, estará escrito así. Es mucho más complejo porque las casillas cambian de nombre según quién esté jugando.

Reglas principales:

* Las columnas no se llaman de la 'a' a la 'h', sino por el nombre de la pieza que la ocupa al inicio: TD (Torre Dama), CD (Caballo Dama), AD (Alfil Dama), D (Dama), R (Rey), AR (Alfil Rey), CR (Caballo Rey), TR (Torre Rey).
* Las filas se cuentan del 1 al 8 desde el punto de vista del jugador que mueve. Por lo tanto, la fila 4 de las blancas es la fila 5 de las negras.
* Se describe el origen y el destino.

Ejemplo de comparación (Algebraica vs Descriptiva):

Imagina el primer movimiento típico del peón de rey:
• En Algebraica:  e4 (Fácil, la casilla e4 es fija para ambos).
• En Descriptiva:  P4R (Significa: "Peón a la cuarta casilla del Rey"). Si las negras responden avanzando su peón equivalentemente, en descriptiva también se escribe  ... P4R (porque para el negro, es su propia cuarta fila). En algebraica, ese movimiento negro sería 1. ... e5.

### Notación FEN (Forsyth-Edwards Notation)

No registra los movimientos, sino que es un método de notación para describir una posición exacta del tablero en una sola línea de texto. Es una "fotografía" que las computadoras usan para guardar partidas suspendidas o puzzles tácticos.
* Lee el tablero fila por fila, desde la fila 8 hasta la fila 1 (de izquierda a derecha).
* Las piezas blancas van en Mayúsculas (P, N, B, R, Q, K) y las negras en minúsculas (p, n, b, r, q, k).
* Los números representan las casillas vacías consecutivas.
* Las filas se separan con una barra diagonal /.

Ejemplo:

La posición inicial del ajedrez en formato FEN se escribe así:

```
rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1
```

<img src="images/CAP02-FIG1_Tablero.jpg" style="width: 400px; height: 300px; object-fit: contain;" alt="Tablero">

Donde la w indica que juegan blancas, y KQkq indica que ambos bandos aún pueden enrocar en ambos lados.

## Notación EPD (Extended Position Description)

La notación **EPD** (*Extended Position Description* o Descripción Extendida de Posición) es un estándar basado en texto utilizado en el ajedrez por computadora para describir una única posición en el tablero, acompañada de instrucciones adicionales o metadatos para los motores de análisis.

Fue creada a principios de la década de 1990 por **Steven J. Edwards** (también creador del formato PGN) junto con **John Stanback**. Surgió como una evolución de la notación FEN (*Forsyth-Edwards Notation*) para facilitar las pruebas de rendimiento, la creación de libros de aperturas y el intercambio de posiciones de estudio entre motores de ajedrez.

Una línea en formato EPD consta de **cuatro campos obligatorios** seguidos de **operaciones opcionales** separadas por punto y coma (`;`):

* 1️⃣ **Colocación de piezas:** Fila por fila desde la 8 hasta la 1 (mayúsculas para blancas, minúsculas para negras y números para casillas vacías).
* 2️⃣ **Turno activo:** `w` (juegan blancas) o `b` (juegan negras).
* 3️⃣ **Disponibilidad de enroque:** `KQkq` (o `-` si ninguno está disponible).
* 4️⃣ **Casilla de captura al paso (*en passant*):** En notación algebraica (o `-` si no aplica).
* 5️⃣ **Operaciones (Opcionales):** Comandos específicos compuestos por un código de operación (*opcode*) y uno o más operandos, terminados en `;`.

> **Nota:** A diferencia de la notación FEN, el formato EPD **omite** los contadores de medios movimientos y del número de jugada total, ya que se enfoca en posiciones independientes y no en el historial de una partida.

### Posición inicial estándar (sin operaciones)
```text
rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq -
```

### Posición de prueba táctica (con operaciones)
En este ejemplo se indica la mejor jugada (`bm`) y un identificador de prueba (`id`):
```text
1r1q1rk1/2p2ppp/p1p5/4P3/2P5/1P3N2/P4PPP/3R1RK1 w - - bm Rxd8; id "Tactica 01";
```
* **`bm Rxd8;`** (*Best Move*): Indica que la mejor jugada para las blancas es Torre por Dama.
* **`id "Tactica 01";`**: Etiqueta el nombre de la posición dentro de una base de datos.

### Posición con evaluación de motor y comentario
```text
r1bqkbnr/pppp1ppp/2n5/4p3/4P3/5N2/PPPP1PPP/RNBQKB1R w KQkq - ce +25; c0 "Apertura Española o Italiana";
```
* **`ce +25;`** (*Centipawn Evaluation*): Indica una ventaja de +0.25 peones para el bando que juega.
* **`c0 "...";`**: Añade un comentario descriptivo.

## Sistema ELO

La utilización del sistema ELO es central para poder realizar comparaciones objetivas
sobre la potencia ajedrecística entre dos algoritmos, o entre el mismo algoritmo 
corriendo en plataformas diferentes donde la velocidad de procesamiento o las 
restricciones de memoria disponible determinan la profundidad alcanzable del 
análisis en determinados tiempos.

El Sistema de Puntuación ELO es un método matemático utilizado para calcular la habilidad relativa de los jugadores en juegos de suma cero, principalmente en el ajedrez.
Fue inventado por el físico estadounidense de origen húngaro Arpad Elo para reemplazar los imprecisos sistemas de clasificación previos y fue adoptado oficialmente por la Federación Internacional de Ajedrez (FIDE) en 1970. No es un acrónimo; lleva ese nombre en honor a su creador.

Es importante entender que el sistema ELO es de naturaleza logarítmica (o si se lo
prefiere, exponencial) de manera que una diferencia relativamente pequeña en los
puntajes entre dos jugadores cambia profundamente las probabilidades de éxito
cuando compiten.


### 🎯 ¿Para qué se usa?

* Medir el nivel real: Permite saber con precisión matemática qué tan fuerte es un jugador en comparación con toda la población activa.
* Emparejamiento (Matchmaking): En plataformas digitales como Chess.com o Lichess, se usa para emparejarte automáticamente con rivales de tu misma fuerza.
* Otorgar Títulos: La FIDE exige alcanzar ciertos umbrales de Elo (junto con otros requisitos) para otorgar títulos vitalicios:
	* Maestro FIDE (FM): 2300 puntos.
	* Maestro Internacional (IM): 2400 puntos.
	* Gran Maestro (GM): 2500 puntos.

### 📊 Cómo calcular la probabilidad de victoria basada en el Elo

Antes de actualizar los puntos de un jugador, el sistema necesita calcular la expectativa de puntuación (probabilidad de victoria) de un Jugador A frente a un Jugador B.
Un resultado de 1 representa una victoria, 0.5 un empate y 0 una derrota. La fórmula matemática para hallar la expectativa del Jugador A ($E_{A}$) es:

$$E_{A}=\frac{1}{1+10^{\frac{R_{B}-R_{A}}{400}}}$$

Donde:
* $R_{A}$: Elo actual del Jugador A.
* $R_{B}$: Elo actual del Jugador B.
* El número 400 es un factor de escala estándar: una diferencia de 400 puntos de Elo significa que el jugador superior tiene aproximadamente un 91% de probabilidad de ganar.

📝 Ejemplo de Probabilidad:

Imagina una partida entre Jugador A (Elo 1800) y Jugador B (Elo 1600). La diferencia es de 200 puntos.
* 1️⃣ Aplicamos la fórmula: $E_A = \frac{1}{1 + 10^{\frac{1600 - 1800}{400}}} = \frac{1}{1 + 10^{-0.5}}$
* 2️⃣ $10^{-0.5} \approx 0.3162$
* 3️⃣ $E_A = \frac{1}{1 + 0.3162} \approx 0.76$
Resultado: El Jugador A tiene una expectativa del 76% (0.76 puntos esperados). Esto significa que si juegan 10 partidas, se espera matemáticamente que el Jugador A sume 7.6 puntos (por ejemplo, 7 victorias, 1 empate y 2 derrotas). Por consiguiente, la expectativa del Jugador B ($E_{B}$) es el complemento: $1 - 0.76 = 0.24$(24%).

### 🧮 Cómo se calcula el intercambio de Elo tras una partida

Cuando dos jugadores terminan una partida, sus puntuaciones se actualizan según la diferencia entre el resultado real y el resultado esperado. La fórmula es:

$$R_{A}^{\prime }=R_{A}+K\times (S_{A}-E_{A})$$

Donde:
* $R_{A}^{\prime }$: El nuevo Elo del Jugador A.
* $R_{A}$: El Elo anterior del Jugador A.
* $S_{A}$: El resultado real de la partida (1 si ganó, 0.5 si empató, 0 si perdió).
* $E_{A}$: La expectativa de puntuación calculada en el paso anterior.
* $K$(Factor K): Es una constante que determina el impacto de la partida. Varía según el jugador para dar estabilidad al sistema:
	* K = 40: Para nuevos jugadores (primeras 30 partidas) o menores de 18 años. El Elo sube y baja muy rápido.
	* K = 20: Para la mayoría de los jugadores de club y torneos estándar.
	* K = 10: Para jugadores de élite que han alcanzado un Elo de 2400 o más (evita fluctuaciones drásticas).

📝 Ejemplo de Cálculo de Intercambio (K = 20):

Siguiendo el caso anterior donde Jugador A (1800) 

$$E_{A} = 0.76$$ 

juega contra Jugador B (1600) 

$$E_{B} = 0.24$$


* Escenario 1: Gana el Jugador A (el favorito).
	* Nuevo Elo de A: $1800 + 20 \times (1 - 0.76) = 1800 + 20 \times (0.24) = \mathbf{1804.8}$(+4.8 puntos).
	* Nuevo Elo de B: $1600 + 20 \times (0 - 0.24) = 1600 - 4.8 = \mathbf{1595.2}$(-4.8 puntos).
	* Nota: Como el favorito ganó, el cambio de puntos es pequeño.
* Escenario 2: Sorpresa, gana el Jugador B (el menos fuerte).
	* Nuevo Elo de A: $1800 + 20 \times (0 - 0.76) = 1800 - 15.2 = \mathbf{1784.8}$(-15.2 puntos).
	* Nuevo Elo de B: $1600 + 20 \times (1 - 0.24) = 1600 + 15.2 = \mathbf{1615.2}$(+15.2 puntos).
	* Nota: Las sorpresas se premian y castigan con muchos más puntos.

### 📈 Cómo calcular la diferencia de Elo basada en la proporción de partidas ganadas

Si dos jugadores disputan un bloque o match largo de muchas partidas (lo suficientemente grande para mitigar la varianza), podemos usar la proporción de puntos obtenidos para calcular la diferencia exacta de Elo ($\Delta R$) que existe entre ellos.
La fórmula matemática para despejar la diferencia de Elo a partir del porcentaje de puntos ganados o proporción ($P$) es la inversa de la fórmula logística:

$$\Delta{R}=400\times \log _{10}\left(\frac{P}{1-P}\right)$$

Donde $P$ es la proporción de puntos obtenidos (Puntos ganados / Puntos totales disputados).

📝 Ejemplo Basado en Proporción:

Dos amigos juegan un match de 20 partidas. El Jugador A obtiene 15 puntos (combinando victorias y empates) y el Jugador B obtiene 5 puntos.







* 1️⃣ Calculamos la proporción de A: 
   $P = \frac{15}{20} = 0.75$ (75% de los puntos).
* 2️⃣ Aplicamos la fórmula inversa: 
   $\Delta R = 400 \times \log_{10}\left(\frac{0.75}{1 - 0.75}\right)$
   $\Delta{R} = 400 \times \log_{10}\left(\frac{0.75}{0.25}\right) = 400 \times \log_{10}(3)$
* 3️⃣ Como $\log_{10}(3) \approx 0.4771$:
* 4️⃣ $\Delta{R} = 400 \times 0.4771 \approx \mathbf{190.8}$

Resultado: Basado puramente en el desempeño de este match, el rendimiento del Jugador A estuvo 191 puntos de Elo por encima del Jugador B. Si el Jugador B tuviera un Elo estimado de 1500, el Jugador A jugó al nivel de un Elo de 1691.

### ELO aplicado a algoritmos

En el ajedrez computarizado y las plataformas en línea, el sistema Elo se aplica de forma idéntica en su matemática básica tanto para humanos como para bots, pero difiere drásticamente en cómo se gestionan sus ecosistemas y la velocidad de sus fluctuaciones. Mientras que el Elo de un jugador humano evoluciona lentamente a lo largo de los años debido a limitaciones físicas, fatiga y un número reducido de partidas, los motores de ajedrez (bots) pueden disputar miles de partidas en cuestión de horas. Esto permite que plataformas de evaluación especializadas, como la CCRL (Computer Chess Rating Lists), utilicen factores de escala extremadamente precisos y calibraciones constantes para medir diferencias milimétricas de rendimiento entre versiones de un mismo programa.
El mayor desafío radica en que las poblaciones de humanos y bots rara vez comparten el mismo ecosistema cerrado, lo que genera una inflación o deflación del Elo relativo. Un bot de Chess.com con un Elo asignado de 2000 no necesariamente juega con la misma fuerza que un ser humano con 2000 de Elo en la FIDE, ya que los puntos Elo solo miden la habilidad en relación con los demás integrantes de ese grupo específico. Además, a diferencia de los humanos, los bots de competencia pura no sufren de inconsistencia psicológica: sus funciones de evaluación son deterministas, lo que significa que ante una misma ventaja táctica siempre rendirán igual, obligando a los desarrolladores a introducir algoritmos artificiales de "reducción de fuerza" o "errores programados" cuando se diseñan bots destinados a jugar de forma realista contra aficionados humanos.
Comparar el Elo de los mejores humanos con el de las computadoras actuales demuestra que la brecha
entre la inteligencia humana y los motores de ajedrez es absoluta e insalvable.
Mientras que los humanos medimos el progreso en pequeños márgenes, las máquinas han entrado en una escala
de fuerza completamente diferente. 

[1](https://www.quora.com/What-kind-of-ELO-rating-would-a-computer-bot-like-Stockfish-need-to-beat-Magnus-Carlson-everytime), 
[2](https://vocal.media/education/can-a-human-beat-the-best-chess-computer), 
[3](https://mychessplan.com/stockfish-vs-leela-chess-zero-adult-improver-engine-audit-2026/)

A continuación, se detalla la comparativa entre los picos humanos y las versiones más recientes de los motores dominantes (con datos actualizados a octubre de 2026):

#### 🧠 El Techo Humano: [Magnus Carlsen](https://www.google.com/search?kgmid=%2Fm%2F0291j3&q=Magnus+Carlsen)

* Elo Máximo Histórico (Ritmo Clásico): 2882 puntos (alcanzado por [Magnus Carlsen](https://www.google.com/search?kgmid=%2Fm%2F0291j3&q=Magnus+Carlsen) en mayo de 2014 y replicado en agosto de 2019). 
[1](https://www.guinnessworldrecords.es/world-records/68289-highest-chess-rating-men)

* Contexto: Este es el Elo oficial de la FIDE más alto jamás registrado en la historia del ajedrez (superando el pico de 2851 de Garry Kasparov). 
Ningún ser humano ha logrado romper la barrera de los 2900 puntos en ajedrez clásico presencial. 
[1](https://en.wikipedia.org/wiki/Magnus_Carlsen), 
[2](https://www.facebook.com/100088946902343/posts/did-you-know-that-magnus-carlsen-holds-the-record-for-the-highest-peak-classical/988116074163280/), 
[3](https://www.chess.com/forum/view/chess-players/magnus-carlsen-70)

Aunque Carlsen ha rozado los 3340 puntos de Elo en plataformas de internet para ritmos ultra rápidos (Blitz), ese es un ecosistema cerrado inflado y no comparable con el Elo de torneo internacional. 

[1](https://www.youtube.com/watch?v=4YzYk0shhn0&t=447)

#### 💻 Las Bestias de Silicio: Motores Actuales

Para medir a los motores se utilizan listas de clasificación de computadoras especializadas, siendo la más famosa la CCRL (Computer Chess Rating Lists). A diferencia de los humanos, el Elo de los motores varía según la potencia del procesador (CPU) o la tarjeta gráfica (GPU) donde se ejecuten. 

[1](https://computerchess.org.uk/ccrl/4040/rating_list_all.html), 
[2](https://ramachess.com/stockfish-chess/elo/), 
[3](https://ramachess.com/topchessengines/e/lczero.html), 
[4](https://chess.stackexchange.com/questions/42730/why-is-leela-chess-zero-rated-low-on-ccrl-leaderboards)

#### Stockfish 19 (El Rey Absoluto)

* Elo Estimado: ~3650 - 3690 puntos (en el control de tiempo estándar de torneo 40/15).
* Versión actual: Stockfish 19 (lanzado en septiembre de 2026).
* En las versiones mas recientes utiliza redes neuronales eficientemente actualizables (NNUE) combinadas con un cálculo bruto masivo que analiza millones de jugadas por segundo. 
En listas de Blitz informáticos con hardware de múltiples núcleos, llega a superar los 3800 puntos de Elo. 

[1](https://www.facebook.com/c24live/posts/stockfish-is-simply-a-monster/1562998360427947/), 
[2](https://chessnextmove.ai/blog/stockfish-19), 
[3](https://www.uscfsales.com/blogs/chess-technology/the-best-chess-engine-in-the-world), 
[4](https://ramachess.com/stockfish-chess/elo/)

#### Leela Chess Zero / Lc0 (La Red Neuronal Pura)

* Elo Estimado: ~3580 - 3670 puntos (corriendo en hardware óptimo con GPU dedicada).
* Inspirada en AlphaZero de DeepMind, Leela desarrolla sus habilidades jugando millones de partidas contra sí misma.
Su estilo es famoso por tener una "intuición posicional" más parecida a la humana, aunque respaldada por una fuerza de cálculo perfecta. 

[1](https://checkmatex.app/blog/stockfish-vs-leela-vs-komodo-best-chess-engine-2026), 
[2](https://chessnextmove.ai/blog/stockfish-18), 
[3](https://mychessplan.com/stockfish-vs-leela-chess-zero-adult-improver-engine-audit-2026/), 
[4](https://www.rankred.com/chess-engines/)

#### 📊 Comparativa Directa de Datos
|Competidor	Tipo	|Elo Máximo / Actual (Normalizado)	|Diferencia Magnus Carlsen|
|-------------------|-----------------------------------|-------------------------|
|Humano         	| 2882	                            |Base (0) |
|Leela Chess Zero	Motor (Red Neuronal / GPU)|	~3620	|+738 puntos|
|Stockfish 19	    Motor (Fuerza Bruta + NNUE)	|~3650	|+768 puntos|

[1](https://www.google.com/search?kgmid=%2Fm%2F0291j3&q=Magnus+Carlsen)

#### 📉 ¿Qué pasaría en un enfrentamiento real? (Análisis Táctico)

La diferencia de más de 750 puntos de Elo entre [Magnus Carlsen](https://www.google.com/search?kgmid=%2Fm%2F0291j3&q=Magnus+Carlsen) y Stockfish 19 se traduce, matemáticamente,
en una disparidad abismal utilizando la fórmula de expectativa de Arpad Elo: 
[1](https://chessnextmove.ai/blog/stockfish-18)

* Probabilidad de victoria: La probabilidad de que [Magnus Carlsen](https://www.google.com/search?kgmid=%2Fm%2F0291j3&q=Magnus+Carlsen) le gane una sola partida a Stockfish 19 es prácticamente del 0%. 
[1](https://www.quora.com/What-kind-of-ELO-rating-would-a-computer-bot-like-Stockfish-need-to-beat-Magnus-Carlson-everytime)

* Un Match de 100 partidas: Si Carlsen jugara un match a 100 partidas contra el Stockfish actual, el resultado
más probable sería de 95 a 98 derrotas para el humano y apenas 2 o 4 empates (tablas). [Carlsen](https://www.google.com/search?kgmid=%2Fm%2F0291j3&q=Carlsen) no ganaría un solo juego. Las únicas tablas ocurrirían si el motor entra de forma forzada en una línea teórica donde el juego esté matemáticamente simplificado ("muerto") desde la apertura. 
[1](https://www.quora.com/What-kind-of-ELO-rating-would-a-computer-bot-like-Stockfish-need-to-beat-Magnus-Carlson-everytime)

* Ventajas insalvables: Las computadoras no cometen errores tácticos de un solo movimiento, tienen acceso a "tablabases" de finales (saben perfectamente cómo ganar o empatar cualquier posición si quedan 7 piezas o menos en el tablero) y no sufren de cansancio, nervios ni presión psicológica. 
[1](https://vocal.media/education/can-a-human-beat-the-best-chess-computer)
En el ajedrez moderno, la IA ya no compite contra el ser humano; los grandes maestros humanos ahora
utilizan a Stockfish y Leela simplemente como "oráculos" o herramientas de entrenamiento para intentar
 comprender la profundidad de un juego que las máquinas ya dominan por completo. 
[1](https://checkmatex.app/blog/stockfish-vs-leela-vs-komodo-best-chess-engine-2026)

## Correcciones al método de medición de ELO cibernético

Para normalizar el rendimiento de distintos motores de ajedrez que corren en plataformas de hardware radicalmente diferentes, no podemos basarnos en variables teóricas aisladas (como la velocidad del reloj en GHz), ya que la arquitectura de un chip moderno o el uso de hilos (threads) no escalan de forma lineal.
En ciencias de la computación y ajedrez informático, la métrica reina para medir el rendimiento puro es la velocidad de nodos por segundo (NPS). Los "nodos" representan la cantidad de posiciones que el motor analiza y evalúa cada segundo.
Dado que la utilización del ELO es central en la estrategia de éste proyecto se 
utilizará un algoritmo de normalización matemática llamado *Algoritmo de Elo Corregido por Eficiencia de Silicio (ECES)*.

🧪 El Algoritmo: Elo Corregido por Eficiencia de Silicio (ECES)

El objetivo del algoritmo es calcular un Elo Base de Software ($Elo_{Base}$). Este indicador representa la fuerza táctica intrínseca del código del motor si todos compitieran exactamente sobre la misma máquina de referencia.

* Paso 1️⃣: Obtener el Factor de Rendimiento Bruto (NPS)

En lugar de multiplicar GHz por RAM por núcleos, dejamos que el motor corra en su máquina objetivo un set estandarizado de posiciones complejas (por ejemplo, el test suite *Colditz* o *Arasan*) durante 3 minutos y extraemos el NPS promedio reportado por el motor mediante el protocolo UCI.
  * Para motores tradicionales (CPU): El NPS mide posiciones tradicionales evaluadas por segundo.
    * Para motores de redes neuronales puras (GPU como Lc0): El NPS suele medir "Nodos de Búsqueda" o evaluaciones de la red por segundo.

* Paso 2️⃣: Calcular el Factor de Penalización/Bonificación por Hardware ($F_{H}$)

Definimos una Máquina de Referencia Estándar (por ejemplo: 1 CPU de 4 núcleos a 3.0 GHz, sin GPU, 8 GB RAM). 
Esta máquina produce un número de nodos de referencia conocido como $NPS_{Ref}$ para un motor base.
Calculamos el coeficiente de ventaja de hardware ($F_{H}$mediante la siguiente 
fórmula logarítmica (el logaritmo es crucial porque en ajedrez, duplicar la velocidad del hardware no duplica
la fuerza, sino que ofrece retornos decrecientes):

$$F_{H}=\log _{2}(\frac{NPS_{Motor}}{NPS_{Ref}}$$

Si un motor corre en una supercomputadora y genera 16 veces más NPS que la máquina de referencia, su

$$F_{H}$$

será 

$$\log_{2}(16) = 4$$

* Paso 3️⃣: Aplicar la Equivalencia de Elo por Duplicación de Velocidad 

$$\Delta Elo_{NPS}$$

Históricamente, en el desarrollo de motores como Stockfish, se ha demostrado una regla empírica constante: Duplicar la velocidad de cálculo (nodos por segundo) equivale a un aumento de aproximadamente entre 50 y 70 puntos de Elo reales (utilizaremos el estándar de la industria de 60 puntos de Elo).
El factor de corrección por hardware en puntos de Elo $C_{Elo}$es:

$$C_{Elo}=F_{H}\times 60$$

* Paso 4️⃣: Calcular el Elo Neto de Software ($Elo_{Base}$)

Finalmente, tomamos el Elo observado en las partidas del torneo $Elo_{Medido}$y le restamos la ventaja otorgada por la potencia de su computadora:

$$Elo_{Base}=Elo_{Medido}-C_{Elo}$$

📝 Ejemplo Práctico de Aplicación

Imaginemos que ponemos a competir a dos motores en un torneo en línea y obtenemos sus Elos medidos tras 100 partidas. Queremos saber cuál software es mejor si corrieran en igualdad de condiciones.
* Establecemos el $NPS_{Ref}$ de la comunidad: 1,000,000 nodos por segundo (1 MNPS).

Caso Motor A: Stockfish (Corriendo en una Laptop Modesta)

* Hardware: CPU 4 núcleos, 2.5 GHz, 8 GB RAM.
* Rendimiento: Genera 2,000,000 de nodos por segundo (2 MNPS).
* Elo Medido en el torneo: 3300.
  
	*  $F_H = \log_{2}(2,000,000 / 1,000,000) = \log_{2}(2) = 1$
	*  $C_{Elo} = 1 \times 60 = 60$ puntos de ventaja por hardware.
	*  $Elo_{Base} = 3300 - 60 = \mathbf{3240}$

Caso Motor B: Leela Chess Zero (Corriendo en una PC Gamer de Gama Alta)

* Hardware: CPU 16 núcleos, 5.0 GHz, 64 GB RAM, Tarjeta Gráfica dedicada (GPU RTX 4090).
* Rendimiento: Gracias a su potente GPU, su equivalencia de procesamiento alcanza los 16,000,000 de nodos por segundo (16 MNPS).
* Elo Medido en el torneo: 3450 (Ganó el torneo).
  
	*  $F_H = \log_{2}(16,000,000 / 1,000,000) = \log_{2}(16) = 4$
	*  $C_{Elo} = 4 \times 60 = 240$ puntos de ventaja por hardware.
	*  $Elo_{Base} = 3450 - 240 = \mathbf{3210}$

🏆 Conclusión del Algoritmo

Aunque el Motor B ganó el torneo en la práctica con un Elo de 3450 frente a los 3300 del Motor A, el algoritmo ECES demuestra que en nivel de igualdad de condiciones (Elo Base), el código del Motor A es superior (3240 vs 3210). Si mudáramos el Motor A a la computadora del Motor B, el Motor A alcanzaría un Elo real estimado de 3240 + 240 = 3480, aplastando al Motor B.
¿Te gustaría que adaptemos este algoritmo para incluir una penalización por la gestión de la Memoria RAM (*Tablas de Hash*), las cuales reducen drásticamente el NPS necesario en los finales de partida?

Para integrar la gestión de la memoria RAM en el algoritmo, debemos entender cómo la utiliza un motor de ajedrez. Los motores no usan la RAM de forma pasiva; la destinan principalmente a las Tablas de Hash (Transposition Tables).
Estas tablas actúan como una memoria caché de cortísimo plazo: si el motor ya calculó una posición en una línea profunda, guarda el resultado en la RAM. Si vuelve a encontrarse con esa misma posición por otro orden de jugadas (transposición), no la vuelve a calcular; lee la respuesta directamente de la memoria.
Tener mucha RAM ahorra millones de cálculos, lo que significa que un motor con una tabla de hash gigante tiene una ventaja invisible que el indicador de Nodos por Segundo (NPS) no siempre llega a reflejar en su totalidad.
A continuación, actualizamos el algoritmo para transformarlo en el Algoritmo ECES-H (Elo Corregido por Eficiencia de Silicio y Hash).

🧮 El Algoritmo Actualizado: ECES-H

Añadiremos un nuevo factor independiente de penalización por el tamaño de las tablas de Hash asignadas en la memoria RAM.

* Paso 1️⃣: Definir los Parámetros de la RAM de Referencia

Establecemos un tamaño estándar de Tablas de Hash en RAM para la comunidad informática como base neutra:

$$Hash_{Ref} = 1024 \text{ MB}$$

 (1 GB asignado exclusivamente al motor).

* Paso 2️⃣: Calcular el Coeficiente de Ventaja por Hash $F_{Hash}$

De acuerdo con las pruebas empíricas acumuladas en torneos informáticos como el TCEC (Top Chess Engine Championship), duplicar de forma constante el tamaño del Hash ofrece un retorno decreciente que equivale a un aumento de entre 8 y 12 puntos de Elo (fijaremos el estándar de la industria en 10 puntos de Elo por cada duplicación).
Calculamos el factor logarítmico de ventaja por memoria:


$$F_{Hash}=\log _{2}(\frac{Hash_{Motor}}{Hash_{Ref}})$$

El factor de corrección por RAM en puntos de Elo ($C_{RAM}$) es:

$$C_{RAM}=F_{Hash}\times 10$$

* Paso 3️⃣: Combinar los Factores en la Fórmula Final de Elo Base

Ahora, el cálculo del Elo Neto de Software $Elo_{Base}$ restará tanto la potencia bruta de procesamiento $C_{Elo}$ calculada previamente, como la ventaja táctica de memoria caché $C_{RAM}$:

$$Elo_{Base}=Elo_{Medido}-C_{Elo}-C_{RAM}$$

Donde (recordando el paso anterior):

$$C_{Elo} = \log_{2}\left(\frac{NPS_{Motor}}{NPS_{Ref}}\right) \times 60$$

📝 Ejemplo Práctico con Corrección de RAM

Ponemos a competir a dos versiones del mismo motor en dos servidores diferentes:
* Máquina de Referencia Común: $NPS_{Ref} = 1 \text{ MNPS}$ |  $Hash_{Ref} = 1024 \text{ MB}$(1 GB).

Caso Motor A: (Poco Procesamiento, pero mucha RAM)

* Rendimiento Bruto: Genera 2,000,000 de nodos por segundo (2 MNPS).
* Memoria Asignada: 16,384 MB (16 GB de Hash).
* Elo Medido en el torneo: 3200.
	1. Corrección por CPU $C_{Elo}$:
		* $F_H = \log_{2}(2 / 1) = 1$
		* $C_{Elo} = 1 \times 60 = \mathbf{60}$
	2. Corrección por RAM $C_{RAM}$:
		* $F_{Hash} = \log_{2}(16384 / 1024) = \log_{2}(16) = 4$(Ha duplicado 4 veces la RAM de referencia)
		* $C_{RAM} = 4 \times 10 = \mathbf{40}$
	3. Resultado Elo Base:
		* $Elo_{Base} = 3200 - 60 - 40 = \mathbf{3100}$

Caso Motor B: (Mucho Procesamiento, pero "ahogado" en RAM)

* Rendimiento Bruto: Genera 8,000,000 de nodos por segundo (8 MNPS).
* Memoria Asignada: Solo 1,024 MB (1 GB de Hash, igual al de referencia).
* Elo Medido en el torneo: 3210.
	1. Corrección por CPU $C_{Elo}$:
		* $F_H = \log_{2}(8 / 1) = 3$(Ha duplicado 3 veces los nodos por segundo)
		* $C_{Elo} = 3 \times 60 = \mathbf{180}$
	2. Corrección por RAM ($C_{RAM}$):
		* $F_{Hash} = \log_{2}(1024 / 1024) = \log_{2}(1) = 0$
		* $C_{RAM} = 0 \times 10 = \mathbf{0}$
	3. Resultado Elo Base:
		* $Elo_{Base} = 3210 - 180 - 0 = \mathbf{3030}$

🏆 Conclusión del Análisis de Eficiencia

Al introducir la RAM, vemos un comportamiento sumamente realista: el Motor B tiene mucha potencia bruta de CPU, pero su baja memoria RAM le impidió sacarle el máximo provecho, perdiendo eficiencia.
Aun así, al limpiar el ruido del hardware, el Motor A demuestra tener un código más eficiente $3100$vs $3030$. Si al Motor A le diéramos la misma velocidad de procesamiento que al B, su ventaja en las Tablas de Hash lo haría destrozar por completo la competencia.
Este modelo ya cubre CPU, GPU (mediante el mapeo de nodos equivalentes), hilos y RAM. ¿Te gustaría que incluyéramos la última frontera de optimización de hardware: el uso de las Syzygy Tablebases (discos de estado sólido SSD / NVMe que almacenan finales perfectos resueltos)?



## Análisis de una partida

🔎 ¿Qué significa analizar una partida?

En ajedrez, analizar una partida significa desarmar el juego jugada por jugada después de haberlo terminado. Consiste en una autopsia crítica para descubrir la verdad oculta de la posición: qué se hizo bien, qué se hizo mal, qué oportunidades se dejaron pasar y cuáles eran los planes correctos que ninguno de los dos jugadores logró ver mientras corría el reloj.
Antiguamente, el análisis se hacía de forma puramente humana (moviendo las piezas sobre el tablero junto al rival o un entrenador). Hoy en día es un proceso híbrido: el jugador intenta comprender sus propios pensamientos y luego contrasta sus conclusiones con el veredicto infalible de un motor de ajedrez (como Stockfish).

📉 Ejemplos prácticos de un análisis

Durante un análisis, las jugadas se evalúan y se clasifican mediante símbolos universales. Aquí tienes cómo se vería un fragmento de análisis:
* Identificar el Error Grave (*Blunder*):
	* Ejemplo: "En la jugada 14, moví 14. Tfe1??. No me di cuenta de que al quitar la torre de f1, desprotegí el peón de f2. El motor me muestra que mi rival tenía la jugada táctica 14... Cg4!, atacando f2 y ganando la partida de inmediato."
* Descubrir la Jugada Brillante (*Brilliant*):
	* Ejemplo: "Mi rival sacrificó su dama con 22... Dxf3!!. En el momento pensé que se había equivocado, pero analizando la línea completa descubrí que tras mi captura 23. gxf3, sus alfiles coordinaban un jaque mate inevitable en tres movimientos. Fue un sacrificio profundamente calculado."
* Encontrar "La Jugada Profiláctica" (Prevención):
	* Ejemplo: "Antes de lanzar mi ataque en el flanco de dama, debí jugar 18. h3!. El análisis me demuestra que esa jugada silenciosa evitaba que el caballo enemigo saltara a g4 y arruinara mis planes ofensivos."

🏆 ¿Qué se obtiene al analizar?

Analizar tus propias partidas es el método número uno en el mundo para mejorar tu nivel de ajedrez. De este proceso obtienes:
* Detección de patrones de error: Descubres si tiendes a perder por errores tácticos (colgadas de piezas), por una mala gestión del tiempo o por no saber cómo jugar los finales de partida.
* Ampliación del repertorio: Entiendes en qué jugada exacta te desviaste de la teoría de aperturas y qué debiste haber respondido ante la sorpresa del rival.
* Pensamiento autocrítico: Rompes la ilusión de que "jugaste perfecto y perdiste por mala suerte". El análisis destruye el ego y te muestra la realidad matemática de tus decisiones.

🏷️ ¿Por qué determinadas partidas o jugadas tienen nombres?

En el ajedrez, los nombres no se asignan de forma automática; nacen de la historia, la geografía y el impacto cultural. Existen tres categorías principales de nombres:

### Aperturas y Defensas (Los primeros movimientos)

Tienen nombre para que los jugadores no tengan que memorizar secuencias numéricas largas, sino conceptos estratégicos.
* Por origen geográfico: Se nombran según el lugar donde se jugaron por primera vez o donde se popularizó su estudio.
	* Ejemplo: *La Apertura Española* (1. e4 e5 2. Cf3 Cc6 3. Ab5) o la Defensa Siciliana (1. e4 c5).
* Por el apellido del jugador: En honor al ajedrecista que la descubrió o la llevó a la élite.
	* Ejemplo: *La Defensa Alekhine* (1. e4 Cf6), nombrada por el campeón mundial Alexander Alekhine.

### Partidas Históricas por su belleza o contexto

Cuando una partida alcanza un nivel de genialidad artística o drama político inigualable, la comunidad internacional le otorga un nombre propio.
* La *Partida Inmortal* (1851): También conocida como *evergreen* donde Adolf Anderssen sacrificó casi todas sus piezas mayores (sus dos torres y la dama) para dar un jaque mate espectacular con sus tres piezas menores restantes. Se le llamó así porque su belleza vivirá para siempre.
* La *Partida del Siglo* (1956): Un joven Bobby Fischer de solo 13 años derrotó al maestro Donald Byrne realizando un sacrificio de dama alucinante que revolucionó el ajedrez mundial.

### Patrones Tácticos y de Mate

Ciertas configuraciones de piezas que se repiten constantemente reciben nombres visuales o históricos para facilitar su reconocimiento rápido durante el juego.
* El *Mate del Pastor*: El clásico mate en 4 jugadas que aprovecha la debilidad del peón en f7.
* El *Mate del Pasillo*: Ocurre cuando un rey queda atrapado detrás de su propia barrera de peones y una torre o dama enemiga lo ataca en la octava fila.
* La *Clavada / El Tenedor*: Nombres descriptivos de recursos tácticos (un "tenedor" es cuando un caballo ataca a dos piezas importantes a la vez, como si las pinchara juntas).


## Test de Bratko-Kopec

El Test de Bratko-Kopec es un conjunto de problemas de ajedrez diseñado para evaluar y comparar la fuerza de juego de los programas de computadora y de los jugadores humanos.
Fue creado en 1982 por el científico de la computación esloveno Ivan Bratko y el maestro internacional de ajedrez y académico estadounidense Danny Kopec.
Se utiliza para:
• Evaluar motores de ajedrez: Medir la capacidad táctica y posicional de los programas de ajedrez.
• Establecer correlaciones de Elo: Ayudar a estimar el sistema de puntuación Elo de un jugador o máquina según el tiempo y la cantidad de respuestas correctas.
• Analizar la toma de decisiones: Comparar cómo resuelven problemas los humanos frente a las computadoras.

El test consiste en 24 posiciones de ajedrez cuidadosamente seleccionadas que el sujeto o programa debe resolver.
• División temátiica: Las posiciones están divididas equitativamente en dos tipos de desafíos:
	• 12 problemas tácticos: Requieren el cálculo preciso de variantes combinatorias y combinaciones de mate o ganancia de material.
	• 12 problemas posicionales: Requieren comprensión del juego a largo plazo, como la estructura de peones, el espacio o la colocación de piezas.
• Dinámica: Para cada posición, se debe encontrar la mejor jugada. Originalmente, se asignaba un límite de tiempo por posición para evaluar la velocidad de procesamiento y la intuición.
El test otorga al evaluado un tiempo máximo de 2 minutos por posición. Durante ese tiempo, se permite seleccionar hasta 4 opciones de jugada en orden de preferencia o prioridad. [1](http://www.kopecchess.com/Kopec_Chess_Services/Bratko_Kopec_Test.html)
El sistema de puntuación funciona de la siguiente manera: [1](http://www.kopecchess.com/Kopec_Chess_Services/Bratko_Kopec_Test.html)
• Si la primera opción elegida es la jugada correcta, se obtienen 1.00 punto.
• Si es la segunda opción, se asignan 0.50 puntos.
• Si es la tercera opción, se asignan 0.33 puntos.
• Si es la cuarta opción, se asignan 0.25 puntos. 

[1](http://www.kopecchess.com/Kopec_Chess_Services/Bratko_Kopec_Test.html)

Dado que el test cuenta con un total de 24 posiciones, la puntuación máxima absoluta es de 24 puntos. 

[1](https://chessprogramming.org/Bratko-Kopec_Test), [2](http://www.kopecchess.com/Kopec_Chess_Services/Bratko_Kopec_Test.html)

### Tabla de equivalencia de ELO estimado

La puntuación acumulada se correlaciona de forma directa con un nivel de fuerza de juego o Elo estimado aproximado: 

[1](https://www.sci.brooklyn.cuny.edu/~kopec/Publications/THE%20BRATKO-KOPEC%20TEST%20RECALIBRATED.htm), [2](http://www.kopecchess.com/Kopec_Chess_Services/Bratko_Kopec_Test.html)

Puntuación final	Nivel de juego / Rango de Elo estimado
| Rango           |   Nivel                | Rango ELO                |
| --------------- | ---------------------- | ------------------------ |
|0 a 4 puntos	  |Novato / Aficionado bajo| (< 1300 a 1599 Elo)      |
|5 a 6 puntos	  |Jugador de club / Clase B o C | (1600 - 1799 Elo)  |
|7 a 8 puntos	  |Experto / Clase A | (1800 - 1999 Elo)              |
|9 a 12 puntos	  |Candidato a Maestro | (2000 - 2199 Elo)            |
|13 a 16 puntos	  |Maestro Nacional / Maestro FIDE | (2200 - 2399 Elo)|
|17 a 24 puntos	  |Maestro Internacional / Gran Maestro | (2400+ Elo) |




### Posiciones más famosas del test

Aunque el test completo está codificado en formato EPD (Extended Position Description) para computadoras, hay dos tipos de posiciones emblemáticas que definen la esencia del Bratko-Kopec 

[1](https://webdocs.cs.ualberta.ca/~tony/OldPapers/Workshop-BK-1989.pdf)
[2](https://chessprogramming.org/Bratko-Kopec_Test)
[3](https://www.sci.brooklyn.cuny.edu/~kopec/Publications/THE%20BRATKO-KOPEC%20TEST%20RECALIBRATED.htm)

1. La posición de ruptura posicional (Posición "Lever" o Palanca):
Varias de las 12 posiciones estratégicas obligan al evaluado a identificar rupturas de peones muy precisas. Son situaciones donde no hay un mate inmediato ni una ganancia material obvia, sino que se mide si el motor o el humano comprende cuándo y dónde abrir la posición para activar sus piezas a largo plazo. 

[1](https://www.chess.com/es/blog/Nicator65/evaluacion-de-posiciones-parte-i-nivel-aficionado)
[2](https://www.sci.brooklyn.cuny.edu/~kopec/Publications/THE%20BRATKO-KOPEC%20TEST%20RECALIBRATED.htm)
[3](https://webdocs.cs.ualberta.ca/~tony/OldPapers/Workshop-BK-1989.pdf)

2. El sacrificio táctico profundo (Posiciones de combinación):
Dentro del bloque táctico, existen posiciones clásicas donde la mejor jugada es un sacrificio intuitivo de pieza para destruir el enroque enemigo. Para los primeros motores de ajedrez de los años 80 y 90, estas posiciones eran un dolor de cabeza, ya que requerían calcular muchas líneas secundarias antes de ver la recompensa material o el mate. 
[1](https://www.sci.brooklyn.cuny.edu/~kopec/Publications/THE%20BRATKO-KOPEC%20TEST%20RECALIBRATED.htm)

Si quieres profundizar, puedo explicarte la fórmula matemática adicional (el factor B) que usaban Bratko y Kopec para medir si un jugador tiende a ser más táctico o más posicional. ¿Te gustaría conocerla?


El factor B (o perfil de estilo) es un índice matemático diseñado por Ivan Bratko y Danny Kopec para determinar de forma cuantitativa el estilo dominante de un jugador (o programa informático). 
[1](https://www.sci.brooklyn.cuny.edu/~kopec/Publications/THE%20BRATKO-KOPEC%20TEST%20RECALIBRATED.htm)

Sirve para medir si un ajedrecista se inclina marcadamente hacia la táctica (cálculo y combinaciones) o hacia lo posicional (estrategia y estructuras de peones). 

[1](https://www.chess.com/blog/B1ZMARK/bratko-kopec-test)
[2](https://www.sci.brooklyn.cuny.edu/~kopec/Publications/THE%20BRATKO-KOPEC%20TEST%20RECALIBRATED.htm)

La fórmula matemática exacta se define como: 

[1](https://www.sci.brooklyn.cuny.edu/~kopec/Publications/THE%20BRATKO-KOPEC%20TEST%20RECALIBRATED.htm)

$$B=\frac{12\times (T-L)}{S}$$

Los componentes de la fórmula son:

* $T$: Puntuación obtenida exclusivamente en las 12 posiciones tácticas.
* $L$: Puntuación obtenida exclusivamente en las 12 posiciones posicionales (denominadas Lever o "palanca" de peones).
* $S$: Puntuación total acumulada en el test ($T + L$).
* $12$: Un factor constante multiplicador para normalizar y escalar el resultado final. 

[1](https://www.chess.com/blog/B1ZMARK/bratko-kopec-test)
[2](https://www.sci.brooklyn.cuny.edu/~kopec/Publications/THE%20BRATKO-KOPEC%20TEST%20RECALIBRATED.htm)

¿Cómo se interpretan los resultados?

Para interpretar los resultados se toma el valor del factor $$B$$  que oscilará generalmente en un rango numérico que revela el "perfil psicológico y técnico" en el tablero: 

[1](https://www.sci.brooklyn.cuny.edu/~kopec/Publications/THE%20BRATKO-KOPEC%20TEST%20RECALIBRATED.htm)

* Factor $B$ significativamente positivo ($B > 0$): Indica un perfil netamente táctico. El evaluado resuelve mucho mejor los problemas de cálculo, mates y combinaciones forzadas que los de comprensión posicional profunda. 

[1](https://www.chess.com/blog/B1ZMARK/bratko-kopec-test)
[2](https://www.sci.brooklyn.cuny.edu/~kopec/Publications/THE%20BRATKO-KOPEC%20TEST%20RECALIBRATED.htm)

* Factor $B$ significativamente negativo $(B < 0)$: Indica un perfil netamente posicional / estratégico. El evaluado muestra una fuerte intuición para mejorar sus piezas y comprender las estructuras de peones, pero flaquea bajo presión combinatoria. 

[1](https://www.chess.com/blog/B1ZMARK/bratko-kopec-test)
[2](https://www.sci.brooklyn.cuny.edu/~kopec/Publications/THE%20BRATKO-KOPEC%20TEST%20RECALIBRATED.htm)

Factor $B$ cercano a cero ($B \approx 0$) indicará un perfil equilibrado (universal). Las habilidades de cálculo y los conceptos estratégicos se encuentran al mismo nivel, que es el rasgo ideal de los jugadores de élite modernos.

Si se obtienen 7 puntos en el bloque táctico $(T = 7)$ y 4 puntos en el bloque posicional $(L = 4)$, tu puntuación total será de *11 puntos* $(S = 11)$. Aplicando la fórmula:

$$B=\frac{12\times (7-4)}{11}=\frac{12\times 3}{11}=\frac{36}{11}\approx +3.27$$

Al arrojar un resultado de *+3.27*, el test concluye que posees un estilo de juego predominantemente táctico y que tu principal área de mejora radica en la estrategia posicional. 

[1](https://www.chess.com/blog/B1ZMARK/bratko-kopec-test)
[2](https://www.sci.brooklyn.cuny.edu/~kopec/Publications/THE%20BRATKO-KOPEC%20TEST%20RECALIBRATED.htm)


Cuando [Ivan Bratko](https://www.google.com/search?kgmid=%2Fm%2F02vnx7k&q=Ivan+Bratko) y [Danny Kopec](https://www.google.com/search?kgmid=%2Fm%2F04954d&q=Danny+Kopec) aplicaron el test y calcularon el factor B en las computadoras de los años 80, confirmaron numéricamente lo que la comunidad ajedrecística sospechaba: las máquinas de esa época tenían un factor B fuertemente positivo. Esto revelaba un perfil extremadamente desequilibrado que sufría de graves deficiencias estructurales.

[1](https://www.sci.brooklyn.cuny.edu/~kopec/Publications/THE%20BRATKO-KOPEC%20TEST%20RECALIBRATED.htm)

Los tipos de debilidades específicas que el factor B dejó al descubierto en los motores de los 80 incluyen:

1️⃣ El "Efecto Horizonte" posicional

Las computadoras de los 80 dependían casi exclusivamente de la "fuerza bruta" (calcular millones de jugadas por segundo en un árbol de variantes continuo). 

[1](https://pages.mini.pw.edu.pl/~mandziukj/2015-01-13.pdf)
[2](https://www.sci.brooklyn.cuny.edu/~kopec/Publications/THE%20BRATKO-KOPEC%20TEST%20RECALIBRATED.htm)

• La debilidad: En las posiciones posicionales (bloque Lever), la solución requería maniobras lentas o mantener la tensión de peones sin ganancias inmediatas.
• Debido a que el beneficio estratégico real se encontraba más allá del número de jugadas que la máquina podía calcular (su "horizonte"), el motor no detectaba ninguna ventaja a corto plazo y descartaba la jugada correcta.

2️⃣ Sesgo extremo hacia las capturas (Codicia algorítmica)

Para optimizar el tiempo de procesamiento, los programadores ordenaban las listas de jugadas candidatas priorizando los intercambios materiales. 

[1](https://www.sci.brooklyn.cuny.edu/~kopec/Publications/THE%20BRATKO-KOPEC%20TEST%20RECALIBRATED.htm)

* La debilidad: Esto generaba una ansiedad por capturar piezas (eagerness for capture). El factor B penalizaba esto con dureza porque, en las posiciones estratégicas del test, la mejor jugada solía ser mantener la tensión o realizar una sutil jugada de profilaxis. Las computadoras preferían capturar inmediatamente o iniciar líneas tácticas estériles solo porque ganaban un peón temporalmente, destruyendo su propia estructura en el proceso. 

[1](https://www.sci.brooklyn.cuny.edu/~kopec/Publications/THE%20BRATKO-KOPEC%20TEST%20RECALIBRATED.htm)

3️⃣ Incapacidad para evaluar planes a largo plazo

Las funciones de evaluación de los años 80 asignaban valores numéricos rígidos (ej. un peón vale 1, un caballo 3, etc.) combinados con reglas geométricas básicas (como duplicar torres en una columna abierta).

* La debilidad: Las máquinas eran incapaces de entender conceptos abstractos como "mayoría de peones en el flanco de dama" o "restricción de espacio a largo plazo". El bloque de problemas posicionales demostró que, aunque un motor pudiera calcular a gran profundidad táctica, su capacidad para valorar la posición final resultante era defectuosa, inclinándose sistemáticamente por la opción incorrecta si no había amenazas directas de mate o pérdida de material.

4️⃣ Vulnerabilidad ante sacrificios intuitivos humanos

El test demostró que las máquinas fallaban en resolver ciertas posiciones de ataque donde el bando fuerte sacrificaba una pieza sin una variante forzada de mate a la vista. Un humano maestro encontraba la jugada de sacrificio por intuición y conceptos tácticos generales. La computadora, al no ver un mate en 5 o 6 jugadas forzadas, asumía erróneamente que perder material la dejaba en desventaja y decidía no sacrificar, perdiendo la oportunidad de ganar la partida.

Gracias a los hallazgos del factor B en el set de Bratko-Kopec, la informática de los años 90 dio un vuelco. Los programadores entendieron que no bastaba con hacer procesadores más rápidos; tenían que reescribir las funciones de evaluación para enseñarle "conceptos estratégicos" a las computadoras, logrando eventualmente que el factor B de las máquinas bajara hasta un nivel equilibrado y universal $(B \approx 0)$, tal como juegan los motores modernos hoy en día. 

[1](https://chessprogramming.org/Bratko-Kopec_Test)


## Métodos de aprendizaje

Aprender ajedrez de forma eficiente es un viaje que va desde el control muscular básico (mover las piezas sin tirarlas) hasta el desarrollo de una mente estratégica capaz de predecir el futuro. Un humano no aprende acumulando datos, sino automatizando patrones.
Es útil entender la hoja de ruta descriptiva de los pasos que hay que dar para 
lograrlo. El desarrollo de métodos automatizados tiene similitudes notables con el 
mismo proceso hecho por humanos, quizás con otros tiempos.
La hoja de ruta puede ser dividida en 4 etapas lógicas para dominar el juego, diseñada para transformar a un principiante absoluto en un jugador competitivo de club.

🗺️ Hoja de Ruta para Aprender Ajedrez

* 1️⃣ Alfabetización 
* 2️⃣ El Despertar Táctico 
* 3️⃣ Pensamiento Estratégico
* 4️⃣ Competencia

### Etapa 1️⃣: La Alfabetización Visual y Reglas (Elo 0 - 600)

El objetivo en esta fase es acostumbrar al ojo a la geometría del tablero y no cometer ilegalidades.

* Paso 1: Mecánica del tablero. Aprender las reglas básicas, los movimientos y los movimientos especiales (enroque, captura al paso y promoción).
* Paso 2: Fluidez de la Notación. Aprender a leer y escribir en notación algebraica de forma fluida. Si no puedes "hablar" el idioma del ajedrez, no podrás leer libros ni entender análisis.
* Paso 3: Evitar la "ceguera de piezas". Jugar partidas amistosas con un único objetivo táctico: no regalar piezas en una sola jugada (comúnmente llamado colgarse una pieza). Antes de mover, el cerebro debe hacerse la "pregunta de seguridad": ¿A qué casillas ataca la pieza que voy a mover y qué casillas deja de defender?

### Etapa 2️⃣: El Despertar Táctico (Elo 600 - 1200)

En el ajedrez amateur, el 99% de las partidas se deciden por táctica (errores de cálculo inmediatos). Aquí aprendes a usar la fuerza bruta calculada.

* Paso 1: Patrones de Mate Esenciales. Estudiar los mates básicos que terminan la partida rápidamente (Mate del pasillo, mate del beso de la dama, mate con dos torres, rey y torre contra rey).
* Paso 2: Resolución masiva de "Puzzles" (Problemas). Dedicar el 70% del tiempo de estudio a resolver problemas de táctica de 1 o 2 jugadas. El cerebro humano aprende esto por reconocimiento de formas. Debes automatizar los conceptos de:

	* El Tenedor / Ataque doble: Una pieza ataca dos objetivos.
	* La Clavada: Inmovilizar una pieza enemiga porque detrás hay una más valiosa.
	* La Enfilada: Un ataque en línea recta a una pieza valiosa que, al moverse, expone a la que está detrás.

* Paso 3: Construir un "Repertorio de Aperturas" minimalista. No memorizar líneas profundas. Aprender los Principios de la Apertura: controlar el centro con los peones, desarrollar los caballos y alfiles rápidamente, y poner el rey a salvo mediante el enroque. Elegir una sola apertura con Blancas (ej. Apertura Italiana) y una defensa sólida con Negras (ej. Defensa Karo-Kann o e5).

### Etapa 3️⃣: Pensamiento Estratégico y Posicional (Elo 1200 - 1600)

Aquí el jugador descubre que no siempre hay un golpe táctico disponible. Se aprende a formular planes a largo plazo cuando el tablero está en calma.

* Paso 1: Estructura de peones y casillas. Aprender que los peones dictan los planes. Identificar peones doblados, peones aislados y peones pasados. Aprender a identificar "casillas fuertes" (debilidades en el campo rival donde puedes meter un caballo de forma permanente).
* Paso 2: El Método de Análisis Post-Partida. Aplicar obligatoriamente la regla de oro: revisar cada partida jugada. El humano progresa cuando encuentra el momento exacto donde su plan estratégico falló y busca la alternativa correcta utilizando el motor como asistente.
* Paso 3: Introducción a los Finales. Estudiar la teoría de finales básicos. El ajedrez se aprende al revés: es más fácil entender el poder de tres piezas en un tablero vacío que el de 32 piezas al inicio. Dominar los finales de peones (regla del cuadrado, la oposición del rey) y finales básicos de torres.

### Etapa 4️⃣: Especialización y Competición (Elo 1600+)

El juego se vuelve un deporte psicológico y de resistencia. El entrenamiento se asemeja al de un atleta.

* Paso 1: Gestión del tiempo y psicología. Aprender a jugar bajo la presión del reloj, gestionar los nervios tras un error y aprender a "recular" o defender posiciones inferiores (resiliencia en el tablero).
* Paso 2: Estudio de Clásicos. Analizar partidas de los Campeones Mundiales (Capablanca para la sencillez posicional, Alekhine o Kasparov para el ataque dinámico, Carlsen para los finales). El cerebro absorbe la "intuición" de los maestros.
* Paso 3: Transición al Ajedrez Presencial (Over the Board). Jugar torneos oficiales con relojes físicos y piezas reales. El salto del tablero bidimensional de la pantalla al tablero tridimensional real requiere una adaptación visual y espacial crucial.

Para elevar tu nivel de juego más allá del conocimiento básico de las reglas, la clave reside en aplicar un protocolo de pensamiento sistemático basado en la evaluación posicional, la detección de motivos tácticos y la ejecución de planes a largo plazo.

El detallar un enfoque metodológico que cubra todos los aspectos del juego escapa largamente al objetivo de éste trabajo, pero se puede articular un resumen sobre  una metodología estructurada en cuatro fases secuenciales para aplicar en cada turno durante el medio juego.

### 1️⃣ Diagnóstico de Seguridad y Táctica Inmediata (El "Escáner" de Corto Plazo)

Antes de pensar en grandes estrategias, hay que garantizar la supervivencia y buscar golpes tácticos inmediatos. La táctica siempre tiene prioridad sobre la estrategia.

* Seguridad de los Reyes: Evalúa la exposición de ambos monarcas. Revisa el escudo de peones, columnas abiertas cercanas y diagonales peligrosas.
* Detección de Amenazas del Rival: Pregúntate siempre: ¿Qué pretende mi oponente con su última jugada? Identifica piezas atacadas, piezas sin defensa ("en el aire") y amenazas de mate.
* Búsqueda de Motivos Tácticos (Jaque, Captura, Amenaza): Analiza las jugadas forzadas en ese orden estricto. Busca patrones clásicos:
	* Clavadas (absolutas y relativas).
	* Ataques dobles o tenedores.
	* Ataques a la descubierta y jaques dobles.
	* Desviación y atracción de piezas defensoras.
	* Rayos X y sobrecarga de piezas.

### 2️⃣ Evaluación Estratégica (Los Pilares de Steinitz)

Si no existen golpes tácticos inmediatos, debes diagnosticar la posición utilizando los factores estratégicos permanentes y temporales para determinar quién tiene ventaja y dónde reside.

* Factor Estratégico	
  * Qué debes observar en el tablero	
    * Impacto en el juego
    * Material	
    * Conteo de piezas y calidad (ej. Torre por Alfil + Peón).
    * Determina si conviene simplificar (cambiar piezas) o complicar.
  * Estructura de Peones
    * Peones doblados, aislados, retrasados, pasados o cadenas de peones.
    * Define las rutas de ataque, las casillas débiles y el plan para el final.
  * Actividad de Piezas	Piezas bien ubicadas (puestos avanzados) vs. piezas pasivas o encerradas.
    * Quien tiene más piezas activas suele dominar la iniciativa.
  * Control del Centro y Espacio
    * Dominio de las casillas e4, d4, e5, d5 y territorio ganado por los peones.
    * Más espacio facilita trasladar piezas de un flanco a otro rápidamente.
  * Debilidades de Casillas	Casillas que ya no pueden ser defendidas por peones (ej. complejos de color).
    * Son puntos de anclaje ideales para caballos o infiltración de damas.


### 3️⃣ Formulación del Plan de Medio Juego

Con el diagnóstico hecho, el siguiente paso es elegir una dirección concreta. Un mal plan es mejor que jugar sin plan.

1. Selección del Sector de Juego

La estructura de peones dicta dónde debes atacar:

* Centro cerrado: Ataca en los flancos (siguiendo la dirección hacia donde apuntan tus cadenas de peones).
* Centro abierto: Prioriza el desarrollo rápido, el control de columnas abiertas y el juego activo de piezas en el centro.
* Flancos opuestos (enroques heterogéneos): Lanza una "tormenta de peones" contra el enroque rival; aquí prima la velocidad sobre el material.

2. Maniobras Típicas de Medio Juego

* Mejorar la peor pieza: Identifica tu pieza menos activa y traza una ruta de 2 o 3 jugadas para llevarla a una casilla óptima.
* Rupturas de peones: Prepara el avance de un peón para abrir líneas (columnas o diagonales) a favor de tus torres y alfiles.
* Profilaxis: Antecípate al plan del rival y neutralízalo antes de ejecutar el tuyo (ej. hacer una jugada de espera útil o controlar una casilla clave de ruptura del oponente).
* Intercambio favorable: Cambia tu "alfil malo" (bloqueado por tus propios peones) por el "alfil bueno" o el caballo activo del rival.

### 4️⃣ Proceso de Cálculo y Toma de Decisiones (Árbol de Variantes)

Una vez definido el objetivo estratégico, debes traducirlo en jugadas concretas sin caer en errores de cálculo.

1. Selección de Jugadas Candidatas: Elige entre 2 y 3 movimientos posibles que respondan a tu plan o a las necesidades tácticas de la posición.
2. Cálculo Secuencial: Analiza cada jugada candidata profundizando en las respuestas más fuertes del rival (no asumas que el oponente jugará mal).
3. Visualización de la Posición Final: Al terminar de calcular una variante, detente mentalmente y evalúa la posición resultante usando nuevamente la Fase 1 (asegurándote de no dejar una pieza indefensa al final de la secuencia).
4. Verificación Anti-Blunder (Control de Calidad): Antes de soltar la pieza o confirmar el movimiento, haz un último chequeo visual rápido sobre las piezas de tu oponente para descartar errores graves de un solo movimiento.

### Resumen Operativo por Turno

Para aplicarlo en partida real, sigue este bucle mental:

1. ¿Qué amenaza el rival? (Defensa/Profilaxis)
2. ¿Tengo algún golpe táctico? (Jaques, capturas, amenazas)
3. ¿Cuál es la debilidad principal de la posición? (Evaluación posicional)
4. ¿Cómo mejoro mi peor pieza o ejecuto mi ruptura? (Planificación)
5. Calculo variantes y verifico seguridad. (Ejecución)



<!-- ============================================================ -->
<!-- ============================================================ -->
<!--                                                              -->
<!-- SECCION II - Los algoritmos                                  -->
<!--                                                              -->
<!-- ============================================================ -->
<!-- ============================================================ -->

<div class="section-cover" id="section02">

<div class="section-label">
SECCIÓN
</div>

<div class="section-number">
II
</div>

<hr class="section-rule">

<h1 class="section-title">
Los algoritmos
</h1>

<div class="section-description">
Retrospectiva sobre los distintos enfoques algoritmicos para resolver problemas de ajedrez 
</div>

<div class="section-image">
<img src="images/seccion_02B.jpg" alt="Los algoritmos">
</div>

<div class="section-quote">
"Si uno pudiera explicar con absoluta claridad en qué consiste una 'buena jugada' o una 'buena posición', programar una computadora para jugar al ajedrez sería trivial; el problema es que ni siquiera los maestros saben exactamente cómo lo hacen." Alan Turing (1948)
</div>

<div class="section-author">
Dr. Pedro E. Colla
</div>

<hr class="section-footer">

</div>

<!-- ============================================================ -->
<!-- FIN PORTADA SECCION II                                       -->
<!-- COMIENZO DE LOS CAPITULOS DE LA SECCION                       -->
<!-- ============================================================ -->



<!-- ============================================================ -->
<!-- CAP 03 - ALGORITMO MINIMAX                                 -->
<!-- ============================================================ -->

<div class="chapter-cover">

<div class="chapter-number">
CAP 03
</div>

<hr class="chapter-rule">

<h1 class="chapter-title" id="cap03">
El algoritmo MiniMax
</h1>

<div class="chapter-description">
El algoritmo de búsqueda consistente e implacable.
</div>

<div class="chapter-image">
<img src="images/CAP03.jpg" alt="Minimax Alpha-Beta">
</div>

<div class="chapter-quote">
"Cuando encuentras una refutación clara a una jugada, dejas de analizarla." John McCarthy (1956)

</div>

<div class="chapter-author">
Dr. Pedro E. Colla
</div>

<hr class="chapter-footer">

</div>

<!-- ============================================================ -->
<!-- FIN PORTADA CAP 03 - EL ALGORITMO MINIMAX                   -->
<!-- ============================================================ -->
# CAP 03 El algoritmo MiniMax

Se abordó previamente en forma superficial que para que un algoritmo pueda jugar al
ajedrez, dejando de lado cuestiones de conectividad e infraestructura, es necesario
que en una determinada posición de piezas pueda evaluar el valor ($V_{i}$) de una acción
en comparación a otra para luego decidir la jugada en función de una política $\pi_{i}$
que trate de maximizar las posibilidades propias de ganar, o lo que es lo mismo, las
posibilidades del oponente de perder.
Con el tiempo han evolucionado distintas familias de algoritmos para éste propósito.

El algoritmo Minimax con poda Alfa-Beta (*Alpha-Beta Pruning*) es uno de los fundamentos clásicos de la inteligencia artificial aplicada a juegos de estrategia de dos jugadores, particularmente el ajedrez.

Su objetivo consiste en determinar la mejor decisión posible para un jugador, suponiendo que su adversario también tomará decisiones óptimas. Para ello, construye y explora un árbol de posibles jugadas y respuestas, evaluando las consecuencias de cada alternativa.

El algoritmo combina dos conceptos:

- Minimax: establece cómo seleccionar una jugada considerando que ambos jugadores intentan optimizar resultados opuestos.
- Poda Alfa-Beta: permite descartar partes del árbol de búsqueda que matemáticamente no pueden modificar la decisión final.

La característica fundamental de Alfa-Beta es que produce el mismo resultado que Minimax completo, para la misma profundidad, función de evaluación y orden legal de jugadas, siempre que la búsqueda se implemente correctamente y no se introduzcan aproximaciones adicionales.

La ventaja consiste en reducir considerablemente la cantidad de posiciones que es necesario analizar, permitiendo alcanzar mayores profundidades con los mismos recursos computacionales.

## Espacio de estados

Un juego de ajedrez puede modelarse mediante un conjunto de estados:

$$S=\{s_0,s_1,s_2,\ldots\}$$

Cada estado $s$contiene toda la información necesaria para representar una posición y determinar las jugadas
legales, incluyendo:

- Distribución de las piezas sobre el tablero.
- Jugador al que corresponde mover.
- Derechos de enroque.
- Posibilidad de captura al paso.
- Contador de movimientos para la regla de los cincuenta movimientos.
- Información histórica necesaria para detectar repeticiones de posiciones.

Una posición de ajedrez no queda necesariamente determinada por la ubicación de las piezas: dos tableros visualmente idénticos pueden permitir distintas jugadas legales o tener diferentes condiciones de tablas.

Definimos:

$$A(s)={a_1,a_2,\ldots,a_n}$$

como el conjunto de jugadas legales disponibles en el estado $s$.

Una función de transición:

$$T:S\times A\rightarrow S $$

representa el resultado de ejecutar una jugada:

$$s'=T(s,a) $$

Por ejemplo, desde la posición inicial, una de las transiciones posibles es:

$$s_1=T(s_0,\text{e2e4}) $$

La posición resultante tendrá un peón blanco en e4, corresponderá mover a las negras y se actualizarán los demás componentes del estado.

## Naturaleza adversarial del problema

El ajedrez es un juego:

* 1️⃣ De dos jugadores.
* 2️⃣ De información perfecta: ambos conocen la posición completa.
* 3️⃣ Determinista: una jugada legal tiene un resultado definido.
* 4️⃣ De suma cero, si se modelan los resultados como ganancia de un jugador y pérdida equivalente del otro.

Podemos definir una utilidad terminal desde la perspectiva de las blancas:

$$U(s)= \begin{cases} +1 & \text{si ganan las blancas}\\  0 & \text{si la partida termina en tablas}\\ -1 & \text{si ganan las negras} \end{cases}$$

Por lo tanto, si $U_B(s)$ representa la utilidad para las blancas y $U_N(s)$ la de las negras:

$$U_N(s)=-U_B(s)$$

Esto permite representar las decisiones de ambos jugadores mediante una única función de valor.

## El árbol de juego

Desde cada posición se generan sus posibles movimientos, formando un árbol de búsqueda.

Ejemplo simplificado desde la posición inicial

```
                     Posición inicial
                       BLANCAS
                           │
             ┌─────────────┼─────────────┐
             │             │             │
           1.e4          1.d4          1.Nf3
             │             │             │
           NEGRAS        NEGRAS        NEGRAS
          ┌──┴──┐       ┌──┴──┐       ┌──┴──┐
          │     │       │     │       │     │
        ...e5  ...c5   ...d5  ...Nf6 ...d5 ...Nf6
          │     │       │     │       │     │
          ▼     ▼       ▼     ▼       ▼     ▼
        Nuevas posiciones para evaluar
```

Cada nivel del árbol corresponde a una jugada individual, denominada ply.

Una profundidad de búsqueda de $d=6$significa que se examinan seis medias jugadas desde la posición inicial de análisis: tres movimientos de las blancas y tres de las negras, si las jugadas alternan normalmente.

## Complejidad del espacio de búsqueda

Si una posición tiene, en promedio, $b$movimientos legales y analizamos una profundidad $d$, el número aproximado de posiciones terminales del árbol es:

$$N(d)\approx b^d$$

Para un factor de ramificación típico:

$$b=35$$

obtenemos:

| Profundidad (ply) | Posiciones hoja aproximadas |
| :---------------: | :-------------------------: |
| 1                 | 35                          |
| 2                 | 1.225                       |
| 3                 | 42.875                      |
| 4                 | 1.500.625                   |
| 5                 | 52.521.875                  |
| 6                 | 1.838.265.625               |
| 8                 | 2,25 × 10¹²                 |

Lo que muestra claramente el crecimiento exponencial de las posiciones (hojas) a explorar, este crecimiento exponencial constituye el principal problema computacional de Minimax.

La cantidad exacta de posiciones varía según la posición y las jugadas legales disponibles. Además de las jugadas legales en una posición concreta pueden existir transposiciones, posiciones terminales anticipadas y otras condiciones que hacen que el árbol no sea uniforme.

## Fundamento matemático de Minimax

El algoritmo utiliza dos tipos de nodos:

* MAX: corresponde al jugador que intenta maximizar la utilidad.
* MIN: corresponde al adversario que intenta minimizarla.

Si definimos que MAX representa las blancas y MIN las negras, una puntuación positiva representa una posición favorable para las blancas.

Para un estado terminal:

$$V(s)=U(s)$$

Para un estado no terminal en el que mueve MAX:

$$\boxed{ V(s)=\max_{a\in A(s)} V(T(s,a)) } $$

Para un estado no terminal en el que mueve MIN:

$$\boxed{ V(s)=\min_{a\in A(s)} V(T(s,a)) } $$

Estas ecuaciones constituyen el núcleo del algoritmo.

La decisión óptima para MAX se define mediante:

$$\boxed{ a^*=\arg\max_{a\in A(s)}V(T(s,a)) } $$

Si corresponde jugar a MIN, se utiliza `argmin` en lugar de `argmax`.

La hipótesis esencial es que el adversario no coopera con nuestro plan, sino que selecciona la respuesta más perjudicial para nuestros intereses.

A modo de ejemplo consideremos un árbol con tres jugadas posibles para MAX: A, B y C.

Cada jugada conduce a una posición donde MIN dispone de dos respuestas. Los números representan las evaluaciones obtenidas luego de esas respuestas.

Árbol Minimax de profundidad 2. MAX elige la alternativa C, porque garantiza la mayor evaluación frente a las mejores respuestas de MIN.

Para la alternativa A:

$$V(A)=\min(3,5)=3 $$

Para la alternativa B:

$$V(B)=\min(2,9)=2 $$

Para la alternativa C:

$$V(C)=\min(4,6)=4 $$

En la raíz, MAX selecciona:

$$V(s)=\max(3,2,4)=4 $$

Por lo tanto:

$$\boxed{a^*=C} $$

Aunque B ofrece la posibilidad de obtener una puntuación de 9, MAX no puede suponer que su adversario elegirá
voluntariamente esa respuesta. MIN escogerá la respuesta que limita el resultado a 2.

Esta es una distinción fundamental entre la evaluación optimista de una jugada y su evaluación *Minimax*.

## Minimax con profundidad limitada

En ajedrez real, el árbol completo de la partida resulta demasiado grande para explorarlo exhaustivamente, por lo tanto, los motores utilizan una profundidad máxima de búsqueda:

$$d_{max} $$

Al alcanzar esa profundidad, en lugar de conocer el resultado definitivo de la partida, se aplica una función heurística de evaluación:

$$E(s) $$

De este modo:

$$V(s,d)= \begin{cases} U(s) & \text{si }s\text{ es terminal}\\ E(s) & \text{si }d=0\\ \max\limits_{a\in A(s)}V(T(s,a),d-1) & \text{si mueve MAX}\\ \min\limits_{a\in A(s)}V(T(s,a),d-1) & \text{si mueve MIN} \end{cases}$$

Esto convierte Minimax en una búsqueda heurística de horizonte finito.

La conclusión importante es que el algoritmo ya no determina necesariamente la mejor jugada de toda la partida, sino la mejor jugada según la función de evaluación y la profundidad de búsqueda elegidas.

## Función de evaluación en ajedrez

Una evaluación clásica puede construirse mediante una combinación ponderada de características de la posición:

$$E(s)=w_m M(s)+w_p P(s)+w_k K(s)+w_c C(s)+w_t T(s)$$

Donde:

- $M(s)$: diferencia de material.
- $P(s)$: estructura de peones.
- $K(s)$: seguridad de los reyes.
- $C(s)$: control del centro y actividad de las piezas.
- $T(s)$: factores tácticos o posicionales adicionales.

Los coeficientes $w_i$ determinan la importancia relativa de cada característica y deben elegirse de acuerdo con la escala de cada término.

Una aproximación tradicional al valor material, expresada en centipeones, es:

| Pieza    | Valor aproximado                       |
| :------: | :------------------------------------: |
| Peón     | 100                                    |
| Caballo  | 320                                    |
| Alfil    | 330                                    |
| Torre    | 500                                    |
| Dama     | 900                                    |
| Rey      | No tiene valor material intercambiable |

Por ejemplo, si las blancas disponen de una torre y las negras de un alfil como únicas piezas no reales, aparte de los peones, la diferencia de material se calcula sumando los valores de todas las piezas de ambos bandos.

En general:

$$M(s)=\sum_{p\in B}v(p)-\sum_{p\in N}v(p)$$

La evaluación material aislada no contempla situaciones como clavadas, ataques descubiertos, amenazas de mate o piezas atrapadas, por lo que necesita complementarse con otros criterios.

## Alternativas de evaluación

Las funciones de evaluación son heurísticas que corresponden a una determinada *ideología* de juego, pero están disenadas manualmente para tratar de capturar el valor ($V_{i}$) de una determinada posición.
Pero el algoritmo Minimax no exige una función de evaluación diseñada manualmente, simplemente algún método que con algún criterio devuelva el valor estimado de la posición. 
Un criterio crecientemente utilizado, y posteriormente desarrollado es ntonces reemplazarla por una red neuronal, mecanismo que será crucial en algunos algoritmos a desarrollar posteriormente.

$$E_\theta(s)=f_\theta(\phi(s))$$

Donde:

- $\phi(s)$ representa la codificación de la posición.
- $\theta$ contiene los parámetros entrenados.
- $f_{\theta}$ produce una valoración de la posición.

En motores que utilizan redes del tipo *NNUE (Efficiently Updatable Neural Network)* donde la red actúa como evaluador de las hojas del árbol, frecuentemente con mecanismos de actualización incremental de características.

Por lo tanto, búsqueda y evaluación cumplen funciones complementarias:

$\text{Minimax / Alfa-Beta} \longrightarrow \text{exploración de consecuencias}]$

$\text{Evaluador clásico o NNUE} \longrightarrow \text{estimación del valor de posiciones}$

Una red neuronal más precisa puede mejorar la decisión sin cambiar la estructura fundamental del algoritmo de búsqueda.

## La poda (prunning) Alfa-Beta

Minimax examina todas las alternativas hasta la profundidad establecida, incluso cuando algunas de ellas ya no pueden influir en la selección final.
La observación fundamental de *Alfa-Beta* es que no siempre necesitamos conocer el valor exacto de una rama.
En determinadas circunstancias basta con saber que su resultado será necesariamente peor que otra alternativa que ya conocemos.

Supongamos que analizamos dos jugadas, A y B.

Ya hemos determinado que A garantiza una evaluación de:

$$V(A)=+300$$

es decir, aproximadamente tres peones de ventaja para MAX.

Durante el análisis de B descubrimos que el adversario puede responder de manera que el valor de B no supere:

$$V(B)\leq +100$$

Por lo tanto:

$$V(B)<V(A)$$

No resulta necesario continuar explorando B, independientemente de las demás respuestas posibles, MAX nunca preferirá esa jugada frente a A.

La poda Alfa-Beta formaliza matemáticamente este razonamiento. Para implementarlo se mantienen dos parámetros:

* $\alpha$

Es el mejor valor que MAX puede garantizar hasta ese momento, considerando las alternativas ya examinadas en el contexto de la búsqueda y actúa como una cota inferior.

* $\beta$

Es el mejor límite superior impuesto por MIN en el contexto de los nodos ancestros y actúa como una cota superior.

Inicialmente se establece:

$$\alpha=-\infty$$

$$\beta=+\infty$$

Durante el recorrido del árbol:

- En nodos MAX, el valor de $\alpha$puede aumentar.
- En nodos MIN, el valor de $\beta$puede disminuir.
- Los límites heredados de los ancestros restringen lo que todavía es relevante explorar.

La condición fundamental de poda es:

$$\boxed{\alpha\geq\beta}$$

Cuando se cumple, los nodos restantes de la rama actual pueden descartarse sin alterar el resultado Minimax de la raíz.
Es importante distinguir las cotas del valor exacto de una posición. Alfa y Beta no representan necesariamente la evaluación definitiva del nodo: describen el intervalo de valores que todavía puede ser relevante para sus ancestros.

## Actualización de Alfa en nodos MAX

En un nodo MAX, cada hijo aporta un valor $v_i$. El mejor valor local después de examinar $k$hijos es:

$$v_{\text{MAX}}^{(k)}=\max_{1\leq i\leq k}v_i$$

La cota alfa se actualiza:

$$\boxed{\alpha\leftarrow\max(\alpha,v_i)}$$

Al incorporar más hijos, el máximo parcial nunca disminuye:

$$v_{\text{MAX}}^{(k+1)}\geq v_{\text{MAX}}^{(k)}$$

Esto permite comprender por qué es seguro interrumpir el análisis cuando el valor ya es demasiado alto para un ancestro MIN.

## Actualización de Beta en nodos MIN

En un nodo MIN, la situación es simétrica, el valor local después de examinar
 $k$ hijos es:

$$v_{\text{MIN}}^{(k)}=\min_{1\leq i\leq k}v_i$$

La cota beta se actualiza:

$$\boxed{\beta\leftarrow\min(\beta,v_i)}$$

Al examinar más alternativas, el mínimo parcial nunca aumenta:

$$v_{\text{MIN}}^{(k+1)}\leq v_{\text{MIN}}^{(k)}$$

Por eso, si MIN ya encontró una respuesta suficientemente mala para MAX, las demás respuestas pueden resultar irrelevantes para la decisión de un MAX ancestro.

Por ejemplo, retomemos el árbol anterior, con tres alternativas A, B y C.

Supondremos que las ramas se exploran de izquierda a derecha.

La rama B se interrumpe después de examinar la hoja de valor 2. La hoja de valor 9 se representa únicamente para mostrar lo que contiene el árbol completo.

Al examinar la alternativa A MAX inicia con:

$$\alpha=-\infty,\qquad\beta=+\infty$$

La alternativa A conduce a un nodo MIN con dos respuestas evaluadas en 3 y 5.

Primera respuesta:

$$\beta_A=\min(+\infty,3)=3$$

Segunda respuesta:

$$\beta_A=\min(3,5)=3$$

Se obtiene:

$$V(A)=3$$

Al regresar a la raíz MAX:

$$\alpha=\max(-\infty,3)=3$$

A partir de este instante, MAX sabe que dispone de una jugada capaz de garantizar una puntuación de al menos 3.

Entramos entonces en el nodo MIN correspondiente a B, el que recibe los límites:

$$\alpha=3,\qquad\beta=+\infty$$

Su primera respuesta tiene evaluación 2.

Por lo tanto:

$$\beta_B=\min(+\infty,2)=2$$

Comprobamos:

$$\alpha\geq\beta_B$$

$$3\geq2$$

La condición de poda se cumple.

Esto significa que MIN ya dispone de una respuesta que limita B a un resultado de 2.

Aunque existieran otras respuestas, no podrían aumentar el mínimo:

$$V(B)=\min(2,v_2,v_3,\ldots)\leq 2$$

Y, dado que:

$$2<3$$

MAX no seleccionará B mientras conserve A como alternativa.

La segunda hoja de B no necesita examinarse.

Obsérvese que no afirmamos haber calculado exactamente $V(B)$. Sabemos únicamente que:

$$V(B)\leq 2$$

Esta información resulta suficiente para descartarla.

El nodo MIN correspondiente a C recibe:

$$\alpha=3,\qquad\beta=+\infty$$

Su primera respuesta produce un valor de 4:

$$\beta_C=\min(+\infty,4)=4$$

Como:

$$3<4$$

no puede realizarse la poda. La segunda respuesta tiene valor 6:

$$\beta_C=\min(4,6)=4$$

Por lo tanto:

$$V(C)=4$$

De regreso en MAX:

$$\alpha=\max(3,4)=4$$


La decisión final hecha con la información disponible es:

$$V(A)=3$$

$$V(B)\leq 2$$

$$V(C)=4$$

Por lo tanto:

$$\boxed{V(s)=4,\qquad a^*=C}$$

El resultado es idéntico al obtenido con Minimax completo, pero una hoja no fue evaluada.

Este ahorro es pequeño porque el árbol es deliberadamente reducido. En árboles con millones de posiciones, la misma propiedad permite evitar la exploración de subárboles enteros.

### Dos tipos de corte

Tradicionalmente se distinguen dos situaciones simétricas:

*Corte Alfa* (Alpha Cutoff): ocurre en un nodo MIN cuando su valor parcial resulta menor o igual que el alfa heredado. MAX ya dispone de una alternativa mejor en un ancestro.

*Corte Beta* (Beta Cutoff): ocurre en un nodo MAX cuando su valor parcial alcanza o supera el beta heredado. MIN ya dispone de una alternativa preferible en un ancestro.

En ambas situaciones se aplica la condición general:

$$\alpha\geq\beta$$

La diferencia consiste en cuál de los límites provoca el corte.

## Justificación matemática de la corrección de Alfa-Beta

La poda Alfa-Beta puede justificarse mediante el carácter monótono de los operadores mínimo y máximo. Para tener en cuenta la propiedad de los nodos MIN consideremos un nodo MIN con hijos:

$$v_1,v_2,\ldots,v_n$$

Su valor exacto es:

$$V_{\text{MIN}}=\min(v_1,v_2,\ldots,v_n)$$

Después de examinar únicamente los primeros $k$hijos:

$$m_k=\min(v_1,\ldots,v_k)$$

Necesariamente:

$$V_{\text{MIN}}\leq m_k$$

porque incorporar nuevos valores a un mínimo nunca puede aumentarlo.

Si un ancestro MAX ya dispone de un valor garantizado $\alpha$y:

$$m_k\leq\alpha$$

entonces:

$$V_{\text{MIN}}\leq m_k\leq\alpha$$

En consecuencia, ese nodo MIN nunca permitirá mejorar la alternativa que MAX ya conoce.

Los hijos restantes son irrelevantes para la decisión de ese ancestro.

Por su parte para un nodo MAX:

$$V_{\text{MAX}}=\max(v_1,v_2,\ldots,v_n)$$

Después de analizar $k$hijos:

$$M_k=\max(v_1,\ldots,v_k)$$

Necesariamente:

$$V_{\text{MAX}}\geq M_k$$

Si el nodo MAX está subordinado a un ancestro MIN con límite superior $\beta$ y:

$$M_k\geq\beta$$

entonces:

$$V_{\text{MAX}}\geq M_k\geq\beta$$

MIN dispone de otra alternativa que no supera $\beta$ , de modo que nunca necesitará elegir esta rama para mejorar su decisión.

Los demás hijos del nodo MAX pueden descartarse.

## Invariante de búsqueda

Durante una ejecución correcta de Alfa-Beta se preserva el siguiente principio:

> Toda rama descartada es incapaz de modificar la decisión óptima de alguno de los ancestros que
> determina el resultado de la búsqueda.

Por inducción sobre la profundidad del árbol, los nodos no podados conservan las operaciones mínimo y máximo
correspondientes. Los nodos podados se reemplazan por información de cotas que es suficiente para sus ancestros.

Por ello, al ejecutar una búsqueda exacta dentro del horizonte elegido:

$$\boxed{ V_{\text{Alfa-Beta}}(s,d)=V_{\text{Minimax}}(s,d) }$$

para la raíz de la búsqueda realizada con una ventana inicial completa.

Esta igualdad supone una función de evaluación determinista, un modelo de estados correcto y las mismas reglas
de profundidad y terminalidad. La poda, por sí sola, no introduce pérdida de calidad en la decisión pero puede
reducir significativamente el espacio de búsqueda.

## Implementación de Minimax

Una implementación recursiva convencional puede escribirse en pseudocódigo.

```
def minimax(position, depth, maximizing):
        for move in moves:
            child = make_move(position, move)
            score = minimax(child,depth - 1,False)
            best = max(best, score)
            return best
        else:
            best = +INF
            for move in moves:
                child = make_move(position, move)
                score = minimax(child,depth - 1,True)
                best = min(best, score)
                return best
```

Esta implementación refleja directamente la formulación matemática, aunque presupone que

`evaluate()` y `terminal_score()` utilizan una escala fija favorable a 

MAX.

Sus principales limitaciones son:

- Recorre todas las ramas.
- No aprovecha información de las alternativas ya examinadas.
- Repite el análisis de posiciones que pueden alcanzarse por diferentes secuencias.
- No contempla mecanismos especiales para capturas, amenazas o inestabilidad táctica.

La primera mejora fundamental consiste en incorporar los límites Alfa y Beta.

Una implementación básica, con búsqueda de raíz incluida, es la siguiente:

```
INF = 10**12     # Suficientemente parecido a infinito
def alphabeta(position, depth, alpha, beta, maximizing):
    if is_terminal(position):
       return terminal_score(position)
    if depth == 0:
       return evaluate(position)
    moves = generate_legal_moves(position)
    if maximizing:
        best = -INF
        for move in moves:
            child = make_move(position, move)
            score = alphabeta(child,depth - 1,alpha,beta,False)
            best = max(best, score)
            alpha = max(alpha, best)
            if alpha >= beta:
                break  # Corte Beta
        return best
    else:
        best = +INF
        for move in moves:
            child = make_move(position, move)
            score = alphabeta(child,depth - 1,alpha,beta,True)
            best = min(best, score)
            beta = min(beta, best)
            if alpha >= beta:
                break  # Corte Alfa
        return best
def find_best_move(position, depth):
    maximizing = white_to_move(position)
    alpha = -INF
    beta = +INF
    best_score = -INF
 if maximizing else +INF
    best_move = None
    for move in generate_legal_moves(position):
        child = make_move(position, move)
        score = alphabeta(child,depth - 1,alpha,beta,not maximizing)
        if maximizing:
            if score > best_score:
                best_score = score
                best_move = move
            alpha = max(alpha, best_score)
        else:
            if score < best_score:
                best_score = score
                best_move = move
            beta = min(beta, best_score)
    return best_move, best_score
```

El código es una referencia conceptual. Para funcionar como motor de ajedrez necesita implementaciones correctas
de generación de jugadas legales, evaluación, transición de estados y detección de resultados terminales.

Los retornos de algunos nodos podados pueden representar cotas y no valores Minimax exactos del subárbol.

## Tratamiento de posiciones terminales

En ajedrez, la evaluación terminal debe distinguir:

- Jaque mate.
- Ahogado.
- Tablas por material insuficiente.
- Tablas automáticas aplicables.
- Tablas reclamables cuando corresponda, según las reglas y el modelo de búsqueda.

Una escala habitual asigna un valor $M$, muy superior a cualquier evaluación posicional normal, al jaque mate.

Por ejemplo:

$$M=100000$$

Desde una perspectiva fija de las blancas:

$$U(s)= \begin{cases} +M & \text{mate favorable a blancas}\\ -M & \text{mate favorable a negras}\\ 0 & \text{tablas} \end{cases}$$

Para priorizar los mates más rápidos y retrasar las derrotas inevitables, puede incorporarse la distancia al mate en medias jugadas:

$$U(s)= \begin{cases} M-p & \text{mate de las blancas}\\ -M+p & \text{mate de las negras}\\ 0 & \text{tablas} \end{cases}$$

donde $p$ es la distancia desde la raíz hasta el estado terminal.

Así, una victoria por mate en menos jugadas recibe una puntuación mayor, y una derrota más lejana recibe una puntuación menos negativa.

Debe existir una distinción entre los valores devueltos al protocolo UCI como *centipeones* (`score cp`) y las puntuaciones de mate (`score mate`), ya que no tienen el mismo significado.

>Un centipeón (o centipawn en inglés) es una unidad de medida utilizada en el ajedrez por computadora para evaluar la ventaja o desventaja de una posición, equivalente a la centésima parte del valor de un peón (0.01 peones).

## Análisis de una posición concreta

Consideremos la siguiente posición, expresada en notación FEN:

```
6k1/5ppp/8/8/8/5q2/5PPP/6KQ w - - 0 1

```

Esta posición se traduce en la siguiente disposición de piezas en el tablero:
<img src="images/CAP03-FIG1_Tablero.jpg" style="width: 400px; height: 300px; object-fit: contain;" alt="Tablero">

Posición de ejemplo: juegan las blancas

Las blancas tienen el turno. La dama negra en f3 amenaza al rey blanco, por lo que la búsqueda debe considerar únicamente respuestas legales.

En esta posición, la dama negra ataca al peón de g2 y condiciona severamente la libertad del rey blanco.
Una búsqueda Minimax no puede limitarse a comparar material: debe verificar el jaque, las posibles capturas y las consecuencias forzadas.

La secuencia lógica del motor es:

1. Identificar el jugador al que corresponde mover.
2. Generar las jugadas legales, descartando cualquier movimiento que deje al rey en jaque.
3. Aplicar temporalmente cada movimiento y calcular la posición resultante.
4. Generar las mejores respuestas negras, suponiendo un adversario óptimo.
5. Continuar alternando maximización y minimización hasta la profundidad establecida.
6. Evaluar las posiciones hoja o detectar resultados terminales.
7. Propagar hacia la raíz los valores Minimax.
8. Seleccionar la jugada que proporcione la mejor puntuación garantizada.

El ejemplo ilustra por qué la generación de jugadas legales y la detección de amenazas forman parte indispensable del motor. No basta con producir movimientos geométricamente posibles.

Supongamos que un motor analiza una posición más equilibrada y considera las siguientes jugadas candidatas:


| Jugada | Evaluación (cp)  |
| :----: | :--------------: |
| g2f3   |    +776          |
| h2h3   |      +2          |
| h2h4   |      +1          |
| g2g3   |      +0          |
| g2g4   |    -386          |
| g1f1   |     -M1          |


Es esencial interpretar correctamente el resultado: el motor no asegura que una jugada gane la partida, ni que sea la mejor jugada en términos absolutos. 
Afirma que, dentro de su horizonte de búsqueda y según su evaluador, **g3f3** resulta preferible a las demás alternativas. El algoritmo del motor debería
elegir la jugada mas adecuada para la vista que evalúa o la mas negativa para el oponente. En éste ejemplo, trivial si se quiere, **g2f3** prácticamente
elimina las chances de las negras de ganar al perder su dama, mientras que **g1f1** es catastrófica para las blancas pues significa jaque mate en una jugada.

## Negamax: una formulación más eficiente

Debido a que el ajedrez es un juego de suma cero, *Minimax* puede simplificarse mediante la formulación *Negamax*.
En lugar de implementar alternativamente nodos MAX y MIN, se define la evaluación desde la perspectiva del jugador
al que corresponde mover.

Sea:

$$V(s,d)$$

la utilidad de la posición para el jugador activo.

Entonces:

$$\boxed{ V(s,d)=\max_{a\in A(s)} \left[-V(T(s,a),d-1)\right] }$$

La negación aparece porque la evaluación del hijo está expresada desde la perspectiva del adversario.

Una ventaja para el oponente equivale a una desventaja propia.

En el caso de aplicar poda Alfa-Beta la implementación recursiva es considerablemente más compacta:

```
def negamax(position, depth, alpha, beta):
    if is_terminal(position):
        return terminal_score_for_side_to_move(position)
    if depth == 0:
        return evaluate_for_side_to_move(position)
    best = -INF
    moves = generate_legal_moves(position)
    for move in moves:
        child = make_move(position, move)
        score = -negamax(child,depth - 1,-beta,-alpha)
        best = max(best, score)
        alpha = max(alpha, score)
        if alpha >= beta:
            break
    return best
```

Obsérvese el cambio de límites en la llamada recursiva:

$$\boxed{ (\alpha,\beta)\rightarrow(-\beta,-\alpha) }$$

Esta transformación resulta de cambiar la perspectiva del jugador activo.

Si un valor $v$pertenece al intervalo:

$$\alpha<v<\beta$$

entonces:

$$-\beta<-v<-\alpha$$

Por eso, al negar los valores también deben intercambiarse y negarse las cotas.

Negamax es especialmente conveniente en implementaciones de motores de ajedrez porque evita mantener dos implementaciones distintas para los jugadores MAX y MIN.

## Eficiencia de Alfa-Beta

En el peor caso si las jugadas se examinan en un orden desfavorable, Alfa-Beta puede realizar prácticamente el mismo trabajo que Minimax completo.

Su complejidad temporal en el peor caso sigue siendo:

$$\boxed{O(b^d)}$$

donde:

- $b$: factor medio de ramificación.
- $d$: profundidad de búsqueda.

Por lo tanto, Alfa-Beta no elimina el carácter exponencial del problema.

En el mejor caso en un árbol uniforme, con ordenación perfecta de movimientos y condiciones ideales de búsqueda,
Alfa-Beta puede reducir el número de hojas examinadas a un orden de:

$$\boxed{O(b^{d/2})}$$

Una forma habitual de expresar esta mejora es que la búsqueda puede alcanzar aproximadamente el doble de profundidad
con un presupuesto comparable de evaluación de hojas, respecto de Minimax sin poda.

La cantidad exacta de hojas depende de la paridad de la profundidad y de las características del árbol, pero el comportamiento asintótico es el indicado.

Si:

$$b=35,\qquad d=6$$

Minimax completo examinaría aproximadamente:

$$N_{\text{Minimax}}=35^6$$

$$N_{\text{Minimax}}=1.838.265.625$$

En un caso idealizado de Alfa-Beta:

$$N_{\text{AB}}\sim35^3$$

$$N_{\text{AB}}\sim42.875$$

Evaluaciones de hojas: modelo teórico

Comparación en escala de millones para b=35 y d=6; Alfa-Beta representa el orden de magnitud del mejor caso idealizado.
El número de nodos internos también contribuye al tiempo total, no solamente las hojas.

## Complejidad espacial

En una búsqueda recursiva en profundidad, la memoria necesaria para mantener la pila de llamadas es proporcional a:

$$O(d)$$

si la generación y exploración de movimientos se realiza de forma incremental y el almacenamiento por nivel es acotado.

Si se materializan y almacenan explícitamente hasta $b$movimientos en cada nivel, la memoria auxiliar puede aproximarse por:

$$O(bd)$$

Esto es muy inferior a almacenar el árbol completo, que requeriría memoria exponencial.

Una propiedad extraordinariamente importante de Alfa-Beta es que su eficiencia depende del orden en que se examinan los movimientos.

Considérese un nodo MIN con valores:

$$[2,9,6,5]$$

y un alfa heredado de:

$$\alpha=3$$

Si examinamos primero el valor 2:

$$\beta=2$$

Como:

$$\beta\leq\alpha$$

podamos inmediatamente las otras tres ramas.

En cambio, si examinamos:

$$[9,6,5,2]$$

necesitamos recorrer las cuatro respuestas para descubrir que el nodo puede reducirse a 2.
El resultado Minimax es idéntico, pero el esfuerzo de búsqueda es diferente.
Los motores modernos utilizan diversas estrategias para intentar examinar primero las jugadas más prometedoras:

| Heurística        | Principio                                                             |
| :---------------: | --------------------------------------------------------------------- |
| PV Move           | Priorizar la jugada de la variante principal anterior.                |
| TT Move           | Priorizar la jugada registrada en una tabla de transposiciones.       |
| MVV-LVA           | Priorizar determinadas capturas según víctima y atacante.             |
| Killer Moves      | Recordar movimientos no capturantes que produjeron cortes anteriores. |
| History Heuristic | Utilizar estadísticas de efectividad de jugadas en búsquedas previas. |
| SEE               | Estimar el balance de intercambios en una casilla.                    |

Una ordenación frecuente coloca primero el movimiento sugerido por la tabla de transposiciones, luego capturas favorables y otras jugadas tácticamente importantes, y finalmente los movimientos restantes según heurísticas históricas.

La mejor ordenación no puede conocerse de antemano sin resolver previamente el problema de búsqueda, por lo que estas técnicas son aproximaciones prácticas.

## Iterative deepening

Una optimización central de los motores de ajedrez consiste en ejecutar búsquedas sucesivas con profundidad creciente.

En lugar de comenzar directamente con profundidad 8:

$$d=8$$

se realizan búsquedas:

$$d=1,2,3,\ldots,8$$

Este procedimiento se denomina Iterative Deepening.

```
Profundidad 1
    │
    ▼
Mejor jugada provisional
    │
    ▼
Profundidad 2
    │
    ▼
Mejor variante principal
    │
    ▼
Profundidad 3
    │
    ▼
Actualización de ordenamiento
    │
    ▼
        ...
    │
    ▼
Profundidad N
```

A primera vista, repetir las búsquedas parece desperdiciar tiempo. Sin embargo, existen beneficios significativos:

1. La mejor jugada encontrada en profundidad $d-1$sirve para ordenar la búsqueda de profundidad $d$.
2. Las tablas de transposiciones conservan resultados aprovechables.
3. El motor puede finalizar al alcanzar un límite de tiempo.
4. Siempre dispone de una mejor jugada provisional procedente de una iteración completada.

En particular, el ordenamiento mejorado puede producir suficientes podas adicionales para compensar una parte sustancial del costo de las búsquedas anteriores.

## Ventanas de aspiración

Si en profundidad $d-1$se obtuvo una evaluación $v$, puede intentarse la siguiente búsqueda con una ventana estrecha:

$$\alpha=v-\delta$$

$$\beta=v+\delta$$

Por ejemplo:

$$v=+45,\qquad\delta=30$$

resulta:

$$\alpha=15,\qquad\beta=75$$

Una ventana estrecha puede aumentar las posibilidades de poda.
Sin embargo, si el valor verdadero queda fuera de la ventana, la búsqueda produce un resultado de tipo fail-low o fail-high y normalmente debe repetirse con límites más amplios.
Por lo tanto, las ventanas de aspiración intercambian un mayor potencial de poda por el riesgo de repetir parte del trabajo.

## Tablas de transposiciones

También conocido como el problema de los estados repetidos, donde distintas secuencias de jugadas pueden conducir a una misma posición.

Por ejemplo, determinados órdenes de desarrollo de piezas pueden producir el mismo estado final.

Si el motor no conserva información de búsquedas anteriores, examinará nuevamente esa posición aunque ya la haya analizado (e incluso desechado). Las tablas de transposiciones (TT) permiten registrar resultados asociados a posiciones previamente exploradas.

Generalmente se utiliza una clave hash, habitualmente de tipo *Zobrist*, para representar el estado.

Una entrada puede contener:

```
Hash de posición
Profundidad de búsqueda
Valor obtenido
Tipo de cota
Mejor jugada
Generación o antigüedad
```

Una tabla de transposiciones debe distinguir entre valores exactos y cotas.

| Tipo       | Interpretación                                                    |
| :--------: | ----------------------------------------------------------------- |
| EXACT      | Valor Minimax calculado exactamente al horizonte correspondiente. |
| LOWERBOUND | El valor verdadero es mayor o igual que el valor almacenado.      |
| UPPERBOUND | El valor verdadero es menor o igual que el valor almacenado.      |

Esta distinción resulta necesaria porque los cortes Alfa-Beta pueden devolver información parcial.

Por ejemplo, un resultado de tipo LOWERBOUND:

$$V(s) \geq 120$$

no significa necesariamente:

$$V(s)=120$$

Usarlo como valor exacto podría producir decisiones incorrectas.

Conceptualmente:

```
entry = transposition_table.lookup(position)
if entry is not None and entry.depth >= depth:
    if entry.type == EXACT:
        return entry.score
    if entry.type == LOWERBOUND:
        alpha = max(alpha, entry.score)
    if entry.type == UPPERBOUND:
        beta = min(beta, entry.score)
    if alpha >= beta:
        return entry.score
```

Esta lógica representa una consulta simplificada. Una implementación de producción también debe administrar correctamente las puntuaciones de mate relativas a la distancia, las colisiones de hash, la validez del estado y el almacenamiento de nuevas entradas.

Además, la historia de repeticiones y las reglas de tablas requieren atención especial: dos posiciones con las mismas piezas no siempre son equivalentes respecto de todos los resultados posibles de la partida.

## El problema del horizonte

Una limitación importante de Minimax con profundidad fija es el denominado *Horizon Effect*.

Supongamos que un motor evalúa una posición en la que una dama puede ser capturada en la siguiente jugada.

Si la búsqueda finaliza justo antes de la captura, el evaluador puede asignar una puntuación artificialmente favorable porque la pérdida material todavía no se produjo.

El problema no es estrictamente un error de Minimax: es una consecuencia de sustituir la resolución completa de la partida por una evaluación heurística a profundidad limitada.

Para reducir este problema se utiliza la *búsqueda de quiescencia*, o *Quiescence Search*.

Al alcanzar la profundidad nominal, en lugar de aplicar inmediatamente la evaluación estática, el motor continúa explorando una selección de jugadas tácticamente relevantes.

Habitualmente se consideran capturas, ciertas promociones y, según la implementación, otras amenazas forzantes.

La formulación básica desde Negamax puede expresarse mediante:

$$q(s,\alpha,\beta)$$

En una posición tranquila, donde no es obligatorio responder a un jaque, se calcula primero la evaluación estática:

$$v_0=E(s)$$

Si:

$$v_0\geq\beta$$

puede producirse un corte.

En caso contrario:

$$\alpha\leftarrow\max(\alpha,v_0)$$

y se exploran los movimientos tácticos seleccionados:

$$v_a=-q(T(s,a),-\beta,-\alpha)$$

actualizando:

$$\alpha\leftarrow\max(\alpha,v_a)$$

La búsqueda continúa hasta alcanzar una posición suficientemente estable o algún límite de seguridad establecido por el motor.

Cuando el rey se encuentra en jaque, no es válido utilizar simplemente la evaluación estática como alternativa a responder: deben considerarse las evasiones legales, ya que no existe la opción de permanecer en jaque.

La búsqueda de quiescencia es especialmente relevante cuando se usan evaluadores basados en material o redes NNUE, porque permite que la evaluación se aplique a posiciones menos inestables tácticamente.

## Alfa-Beta en motores modernos de ajedrez

Un motor competitivo raramente utiliza Alfa-Beta aislado.

Normalmente implementa una arquitectura de búsqueda con varios componentes complementarios.

Arquitectura conceptual simplificada de un motor de ajedrez basado en Alfa-Beta. 

La interacción real entre los componentes es recursiva, y no estrictamente secuencial.

## Otras optimizaciones frecuentes

Además de las técnicas ya presentadas, pueden utilizarse:

* *Principal Variation Search (PVS)*. Parte de la hipótesis de que el primer movimiento, después de una buena ordenación, probablemente sea el mejor. Los movimientos posteriores se examinan inicialmente con ventanas estrechas, y se reexaminan cuando es necesario.

* *Null Move Pruning*. Permite estimar si una posición parece suficientemente favorable incluso concediendo ficticiamente un turno al adversario. Puede producir cortes eficientes, pero requiere precauciones importantes, especialmente en posiciones de zugzwang.

* *Late Move Reductions (LMR)*. Reduce inicialmente la profundidad para algunos movimientos tardíos y considerados menos prometedores. Cuando una búsqueda reducida indica que podrían ser importantes, puede requerirse una búsqueda de verificación más profunda.

* *Futility Pruning*. Descarta ciertas ramas próximas al horizonte cuando una cota basada en evaluación estática y márgenes de seguridad indica que probablemente no mejorarán alfa.

* *Extensiones selectivas*. Incrementan la profundidad ante situaciones especialmente relevantes, como determinados jaques o secuencias forzadas.

Debe destacarse una diferencia conceptual: mientras que la poda Alfa-Beta clásica conserva el resultado Minimax exacto al horizonte elegido, algunas de estas optimizaciones introducen aproximaciones heurísticas. Por tanto, al
incorporar LMR, Null Move Pruning o Futility Pruning, ya no puede garantizarse en general la igualdad exacta con una búsqueda Minimax exhaustiva de profundidad fija.

Es importante diferenciar tres conceptos.

* Mejor jugada según el evaluador

Es aquella que maximiza el valor calculado por el motor a una determinada profundidad:

$$a^*=\arg\max_a V(T(s,a),d-1)$$

No implica necesariamente que la posición sea ganadora.

* Mejor jugada según el resultado teórico

Es la jugada que maximiza el resultado de la partida bajo juego perfecto, considerando la búsqueda hasta
estados terminales.

Si la posición es teóricamente tablas, una jugada óptima puede simplemente preservar esas tablas.

* Mejor jugada práctica

En determinadas circunstancias competitivas, un jugador puede preferir una jugada objetivamente
inferior porque complica la posición y aumenta las posibilidades de error del adversario.

Esa decisión incorpora factores probabilísticos o psicológicos que no están presentes en el Minimax tradicional
de adversario perfecto.

Así, Minimax responde fundamentalmente a la pregunta:

> ¿Qué jugada ofrece el mejor resultado bajo el supuesto de que el adversario siempre seleccionará la mejor respuesta disponible, según el modelo de valoración utilizado?

No responde directamente:

> ¿Qué jugada tiene mayor probabilidad de hacer cometer un error a este adversario en particular?

Para abordar la segunda pregunta se necesitaría un modelo adicional del comportamiento del oponente.

## Relación entre profundidad, evaluación y calidad de juego

La calidad de un motor basado en Alfa-Beta depende de varias dimensiones:

$$Q\approx F(d,E,O,R)$$

donde:

- $d$: profundidad de búsqueda alcanzada.
- $E$: calidad de la función de evaluación.
- $O$: eficacia del ordenamiento de movimientos.
- $R$: calidad y corrección de las reglas, reducciones y extensiones.

Esta expresión es conceptual, no una fórmula empírica que permita evaluar la "*fuerza ajedrecística*" de un determinado algoritmo o motor.

De hecho el evaluarlo no es un problema resuelto, por lo que debe desarrollarse un protocolo de evaluación que permita obtener cierta introspectiva estadística sobre el comportamiento de un motor frente a otros, de manera de poder evaluar su fuerza relativa.

Dos motores con idéntico evaluador pueden ofrecer resultados distintos si uno alcanza mayor profundidad o consigue ordenar mejor sus movimientos. Por eso dos motores iguales con diferente potencia de procesamiento pueden obtener diferencias vastas de resultados, aunque objetivamente usen el mismo algoritmo.

Sin embargo, no existe una relación simple que garantice que duplicar la profundidad o reducir a la mitad el error de evaluación produzca una determinada mejora de Elo.

## Consideraciones sobre redes NNUE pequeñas

Ya se mencionó la posibilidad de utilizar redes neuronales pequenas en sistemas con recursos computacionales limitados, el costo de evaluar una posición puede resultar decisivo.

Supongamos dos evaluadores:

| Característica                             | Evaluador A | Evaluador B |
| ------------------------------------------ | :---------: | :---------: |
| Tiempo por evaluación                      | 10 μs       | 100 μs      |
| Precisión heurística                       | Moderada    | Mayor       |
| Evaluaciones por segundo, sin otros costos | 100.000     | 10.000      |

El evaluador B es hipotéticamente más preciso, pero diez veces más costoso.

Al usar Alfa-Beta, la decisión no puede tomarse solamente comparando la calidad estática de las evaluaciones.

Debe medirse el rendimiento completo:

$$NPS=\frac{N_{\text{nodos}}}{t_{\text{segundos}}}$$

y también:

$$D(t)=\text{profundidad alcanzada en tiempo }t$$

Una red pequeña y eficiente puede permitir búsquedas más profundas; una red más grande puede proporcionar evaluaciones más precisas pero reducir la profundidad alcanzable.

La combinación óptima depende de la arquitectura del procesador, el costo de generación de movimientos, el ordenamiento, la posibilidad de actualizar incrementalmente la red y la calidad efectiva del evaluador.

Un motor que implementa búsqueda Alfa-Beta puede reportar su progreso mediante el protocolo *UCI*.

Un ejemplo ilustrativo es:

```
info depth 4 score cp 18 nodes 12500 time 120 nps 104166 pv e2e4 e7e5 g1f3 b8c6
info depth 5 score cp 32 nodes 58000 time 510 nps 113725 pv e2e4 c7c5 g1f3 d7d6
info depth 6 score cp 25 nodes 210000 time 1780 nps 117977 pv e2e4 e7e5 g1f3 b8c6 f1b5 a7a6
bestmove e2e4
```

La telemetría contiene:

| Campo      | Significado                                                       |
| ---------- | ----------------------------------------------------------------- |
| `depth`    | Profundidad nominal alcanzada, expresada en medias jugadas.       |
| `score cp` | Evaluación en centipeones, desde la perspectiva definida por UCI. |
| `nodes`    | Nodos visitados durante la búsqueda según el contador del motor.  |
| `time`     | Tiempo acumulado de búsqueda en milisegundos.                     |
| `nps`      | Nodos procesados por segundo.                                     |
| `pv`       | Principal Variation: secuencia principal de jugadas encontrada.   |
| `bestmove` | Mejor movimiento seleccionado.                                    |

La puntuación puede cambiar entre profundidades porque el motor descubre nuevas consecuencias.

Una posición inicialmente evaluada en +32 cp puede pasar a +25 cp cuando se detecta una defensa que no era visible en la búsqueda anterior.

La variante principal también puede cambiar completamente al aumentar la profundidad.

Esto no significa necesariamente que el motor esté funcionando mal; refleja el carácter aproximado de una búsqueda de horizonte limitado.

## Limitaciones fundamentales

Aunque Minimax con Alfa-Beta es muy eficiente en comparación con Minimax completo, conserva varias limitaciones estructurales.

El algoritmo tiene dependencia del evaluador pues utiliza los valores que recibe del evaluador.
Si la función de evaluación considera favorable una posición que en realidad contiene una amenaza táctica decisiva, Alfa-Beta puede propagar correctamente una valoración equivocada.
La corrección matemática del algoritmo de búsqueda no garantiza la corrección estratégica del evaluador.
Tambien búsqueda de profundidad limitada puede no detectar combinaciones cuyo desenlace aparece más allá del horizonte.
Extensiones, quiescencia y búsqueda selectiva reducen ciertos problemas, pero no eliminan esta limitación general.

Incluso con poda eficaz, el crecimiento del árbol continúa siendo un desafío.

El mejor caso idealizado:

$$O(b^{d/2})$$

sigue siendo exponencial respecto de la profundidad.
Un ordenamiento deficiente reduce las oportunidades de poda y puede producir diferencias importantes en el número de nodos examinados.
Los errores en generación de movimientos, detección de jaques, tratamiento del enroque, captura al paso, promociones o tablas pueden invalidar todo el análisis.
Por ello, en un motor real, la verificación de la legalidad y de la consistencia del estado debe considerarse anterior a las optimizaciones de rendimiento.

## Conclusiones

Minimax con poda Alfa-Beta constituye un ejemplo fundamental de cómo el razonamiento matemático puede transformar un problema de búsqueda computacionalmente costoso en uno considerablemente más eficiente.

Minimax modela el comportamiento adversarial mediante operaciones alternadas de máximo y mínimo:

$$V_{\text{MAX}}(s)=\max_{a\in A(s)}V(T(s,a))$$

$$V_{\text{MIN}}(s)=\min_{a\in A(s)}V(T(s,a))$$

La poda Alfa-Beta incorpora información sobre los límites de utilidad relevantes:

$$\alpha=\text{cota inferior relevante para MAX}$$
$$\beta=\text{cota superior relevante impuesta por MIN}$$

y descarta ramas cuando:

$$\boxed{\alpha\geq\beta}$$

La importancia de este mecanismo reside en que evita cálculos cuyo resultado no puede alterar la decisión de los ancestros.

Bajo las condiciones de una búsqueda exacta a profundidad fija, Alfa-Beta no modifica la respuesta de Minimax: solamente reduce el esfuerzo necesario para obtenerla.

En el ajedrez, esta técnica se combina con evaluación heurística o neuronal, búsqueda iterativa, tablas de transposiciones, ordenamiento de movimientos y búsqueda de quiescencia.

El resultado es una arquitectura capaz de explorar millones de posiciones y seleccionar jugadas mediante el análisis de sus consecuencias, incluso cuando no resulta posible resolver completamente el árbol de la partida.

La idea central es que un motor de ajedrez no necesita examinar todas las continuaciones posibles para descartar una jugada: necesita demostrar que esa jugada no puede superar a otra alternativa ya conocida.

Esta distinción entre conocer el valor exacto de una alternativa y conocer lo suficiente para descartarla es el fundamento matemático y computacional de la poda Alfa-Beta.

1. Knuth, D. E., & Moore, R. W. (1975). An Analysis of Alpha-Beta Pruning. Artificial Intelligence, 6(4), 293–326.
2. Pearl, J. (1984). Heuristics: Intelligent Search Strategies for Computer Problem Solving. Addison-Wesley.
3. Russell, S., & Norvig, P. Artificial Intelligence: A Modern Approach. Secciones de búsqueda adversarial y juegos.
4. Shannon, C. E. (1950). Programming a Computer for Playing Chess. Philosophical Magazine, 41(314), 256–275.
5. Marsland, T. A. (1986). A Review of Game-Tree Pruning. ICCA Journal, 9(1), 3–19.
6. [Chessprogramming Wiki — Alpha-Beta](https://www.chessprogramming.org/Alpha-Beta?utm_source=chatgpt.com). Recurso técnico sobre los fundamentos, las variantes y las técnicas de implementación de Alfa-Beta.
7. [Chessprogramming Wiki — Negamax](https://www.chessprogramming.org/Negamax?utm_source=chatgpt.com). Formulación Negamax y relación con la búsqueda Alfa-Beta.

<!-- ============================================================ -->
<!-- CAP 04 - APRENDIZAJE PROFUNDO, LA ECUACION DE BELLMAN        -->
<!-- ============================================================ -->

<div class="chapter-cover">

<div class="chapter-number">
CAP 04
</div>

<hr class="chapter-rule">

<h1 class="chapter-title" id="cap04">
Aprendizaje profundo, la ecuación de Bellman
</h1>

<div class="chapter-description">
El aprendizaje por refuerzos como estrategia de adquisición de un dominio
</div>

<div class="chapter-image">
<img src="images/BELLMAN.jpg" alt="Ecuación de Bellman">
</div>

<div class="chapter-quote">
«La búsqueda hacia adelante de varios pasos de AlphaZero es, en esencia, un paso de iteración de valores sobre la ecuación de Bellman utilizando una red neuronal como aproximación del costo terminal» Dimitri Bertsekas 2021
</div>

<div class="chapter-author">
Dr. Pedro E. Colla
</div>

<hr class="chapter-footer">

</div>

<!-- ============================================================ -->
<!-- FIN PORTADA CAP 04 - APRENDIZAJE PROFUNDO, ECUACION DE BELLMAN   -->
<!-- ============================================================ -->
# CAP 04 Aprendizaje profundo, la ecuación de Bellman

La ecuación de Bellman constituye uno de los fundamentos matemáticos de la programación dinámica, la teoría de decisiones secuenciales y el aprendizaje por refuerzo (*Reinforcement Learning, RL*).

Su importancia reside en una idea aparentemente sencilla:

> El valor de una decisión puede expresarse mediante la recompensa inmediata que produce y el valor esperado de las decisiones futuras que quedan disponibles después de ejecutarla.

Esta propiedad, conocida como principio de optimalidad de Bellman, permite descomponer problemas de decisión de largo plazo en relaciones recursivas entre estados sucesivos.

En el ajedrez, el objetivo consiste en determinar qué movimientos conducen al mejor resultado posible de una partida, considerando que ambos jugadores persiguen objetivos opuestos.

En principio, si fuera posible asignar correctamente un valor a todas las posiciones de ajedrez, elegir una jugada se reduciría a comparar los valores de las posiciones que produce.

El problema es que esos valores son desconocidos para prácticamente todas las posiciones y el espacio de estados es demasiado grande para calcularlos de manera exhaustiva.

El aprendizaje profundo ofrece una alternativa: aproximar la función de valor mediante una red neuronal y aprender simultáneamente una política que asigne probabilidades o preferencias a las jugadas disponibles.

En este enfoque, la ecuación de Bellman no es una arquitectura neuronal ni un algoritmo de entrenamiento por sí misma. Es una relación matemática que caracteriza cómo deberían ser los valores coherentes de estados sucesivos. El aprendizaje profundo proporciona un mecanismo aproximado para intentar satisfacer esa relación a partir de la experiencia.

Examinaremos una arquitectura en la cual un agente aprende a jugar ajedrez mediante partidas contra sí mismo, utilizando:

- Una función de valor $V_{\theta}(s)$, que estima el resultado esperado de una posición.
- Una función de acción-valor $Q_{\theta}(s,a)$, que estima el mérito de ejecutar una jugada.
- Una política $\pi_\phi(a\mid s)$, que determina la selección de movimientos.
- La ecuación de Bellman, que relaciona las valoraciones de posiciones sucesivas.
- Un procedimiento de aprendizaje por diferencias temporales o por resultados finales.
- Opcionalmente, un mecanismo de búsqueda que mejore las decisiones y produzca objetivos de entrenamiento más informativos.

El objetivo es estudiar qué podría aprender un sistema de estas características, cómo lo aprendería y qué dificultades aparecen al aplicarlo al ajedrez.

## Formulación matemática del ajedrez como problema de decisión

Sea el *estado*:

$$s_t\in S$$

el estado del juego en el instante $t$.

El estado debe incluir suficiente información para que las transiciones futuras dependan únicamente de él y de las acciones que se ejecuten.

Para el ajedrez, una representación completa debe contemplar:

$$s_t=(B_t,c_t,C_t,e_t,h_t,H_t)$$

donde:

- $B_t$: distribución de las piezas.
- $c_t$: jugador al que corresponde mover.
- $C_t$: derechos de enroque.
- $e_t$: situación de captura al paso.
- $h_t$: contador relevante para las reglas de movimientos sin capturas ni movimientos de peones.
- $H_t$: información histórica necesaria para determinar repeticiones y otras condiciones dependientes de la historia.

La inclusión de información histórica es importante. Una representación limitada únicamente al tablero y al turno puede no satisfacer completamente la propiedad de Markov, porque la posibilidad de reclamar tablas por repetición depende de acontecimientos anteriores.

En términos de un proceso de decisión de Markov:

$$P(s_{t+1}\mid s_0,a_0,\ldots,s_t,a_t) = P(s_{t+1}\mid s_t,a_t)$$

La igualdad significa que, conocido el estado actual completo y la acción seleccionada, la historia anterior ya no aporta información adicional para determinar la transición siguiente.

Se define el *espacio de acciones* como:

$$A(s)={a_1,a_2,\ldots,a_n\\}$$

como el conjunto de movimientos legales en la posición $s$.

La cantidad de movimientos disponibles cambia de una posición a otra.

Desde la posición inicial existen 20 jugadas legales. En posiciones posteriores pueden existir muchas más, y en un estado terminal no quedan jugadas que permitan continuar la partida.

El agente debe elegir exclusivamente entre acciones legales:

$$a_t\in A(s_t)$$

Esto constituye una restricción fundamental para las redes neuronales de política, porque una red puede producir una salida para un conjunto fijo de movimientos posibles, pero no todos serán legales en una posición determinada.

El ajedrez es determinista respecto de las jugadas:

$$s_{t+1}=T(s_t,a_t)$$

Una vez conocido el estado y la jugada legal, el estado siguiente está determinado.

No existe incertidumbre física sobre el resultado de ejecutar una acción, a diferencia de otros problemas de aprendizaje por refuerzo, como el control de robots sometidos a perturbaciones o el comportamiento de sistemas con transiciones probabilísticas.

La incertidumbre del ajedrez aparece principalmente porque no conocemos qué jugadas elegirá el adversario y porque no es posible evaluar exhaustivamente todas las consecuencias futuras.

Una formulación posible es utilizar las recompensas únicamente al finalizar la partida.

Desde la perspectiva de las blancas:

$$z= \begin{cases} +1 & \text{victoria de las blancas}\\ 0 & \text{tablas}\\ -1 & \text{victoria de las negras} \end{cases}$$

Para las negras, el resultado tiene signo opuesto:

$$z_N=-z_B$$

La recompensa inmediata puede definirse como:

$$r_t= \begin{cases} 0 & \text{si la jugada no finaliza la partida}\\\ z & \text{si la jugada finaliza la partida} \end{cases}$$

La escala anterior es un ejemplo de recompensa escasa (sparse reward).

Durante la mayor parte de la partida, el sistema no recibe ninguna señal inmediata de éxito o fracaso. Solamente al finalizar obtiene una indicación del resultado alcanzado.

Esta característica tendrá consecuencias importantes sobre la velocidad y la estabilidad del aprendizaje.

## La ecuación de Bellman en su formulación tradicional

En un problema de aprendizaje por refuerzo, el retorno desde un instante $t$se define como:

$$\boxed{ G_t=\sum_{k=0}^{T-t-1}\gamma^k r_{t+k+1} }$$

donde:

- $T$ representa el instante terminal.
- $r_{t+k+1}$ es la recompensa recibida después de una acción.
- $\gamma\in[0,1]$ es el factor de descuento.

El factor de descuento permite dar menor peso a recompensas alejadas temporalmente.

En un problema de control económico, por ejemplo, puede ser razonable que una recompensa obtenida hoy tenga mayor valor que una obtenida dentro de varios años.

En el ajedrez, la interpretación es distinta.

Si el objetivo consiste exclusivamente en ganar, empatar o perder, puede elegirse:

$$\boxed{\gamma=1}$$

De ese modo, una victoria no pierde valor solamente por requerir más movimientos.

Si se selecciona $(\gamma<1$, se introduce una preferencia temporal: bajo una formulación apropiada, las victorias cercanas resultan más valiosas y las derrotas lejanas pueden resultar menos perjudiciales.

Esto modifica el objetivo de optimización.

Para determinar la función de valor de una política

Sea:

$$\pi(a\mid s)$$

la probabilidad de seleccionar la acción $a$cuando el agente se encuentra en $s$.

La función de valor de una política se define como:

$$\boxed{ V^\pi(s)= E_\pi[G_t\mid s_t=s] }$$

Representa el retorno esperado si el agente comienza en el estado $s$y posteriormente sigue la política $\pi$.

La ecuación de Bellman de evaluación de una política es:

$$\boxed{ V^\pi(s)= \sum_{a\in A(s)} \pi(a\mid s) \sum_{s'} P(s'\mid s,a) \left[ r(s,a,s')+\gamma V^\pi(s') \right] }$$

Esta relación se obtiene separando la primera recompensa del retorno restante:

$$G_t=r_{t+1}+\gamma G_{t+1}$$

Tomando esperanza condicional:

$$V^\pi(s_t) = E_\pi \left[ r_{t+1}+\gamma V^\pi(s_{t+1}) \mid s_t \right]$$

La ecuación es recursiva: el valor de una posición está determinado por las recompensas inmediatas y los valores de las posiciones que pueden alcanzarse desde ella.

Como el ajedrez tiene transiciones deterministas, para cada acción legal existe un único sucesor:

$$s'=T(s,a)$$

Por lo tanto:

$$P(s'\mid s,a)= \begin{cases} 1 & s'=T(s,a)\\\ 0 & \text{en otro caso} \end{cases}$$

La ecuación se simplifica a:

$$\boxed{ V^\pi(s)= \sum_{a\in A(s)} \pi(a\mid s) \left[ r(s,a)+\gamma V^\pi(T(s,a)) \right] }$$

Pero aquí aparece una particularidad esencial: en el ajedrez los jugadores tienen intereses opuestos.

No puede aplicarse la ecuación de optimalidad de un único agente que maximiza el retorno en todos los turnos, porque eso equivaldría a suponer que ambos jugadores colaboran para mejorar la misma utilidad.

## Formulación con una perspectiva fija

Dado que el ajedrez es un juego adversarial de suma cero (lo que gana un jugador lo pierde el otro), definamos:

$$V(s)$$

como el valor de una posición desde la perspectiva de las blancas.

Cuando mueven las blancas, buscan maximizar ese valor:

$$\boxed{ V^*(s)= \max_{a\in A(s)} \left[ r_B(s,a)+\gamma V^*(T(s,a)) \right] }$$

Cuando mueven las negras, buscan minimizar el valor de las blancas:

$$\boxed{ V^*(s)= \min_{a\in A(s)} \left[ r_B(s,a)+\gamma V^*(T(s,a)) \right] }$$

Por lo tanto:

$$\boxed{ V^*(s)= \begin{cases} \max\limits_{a\in A(s)} [r_B(s,a)+\gamma V^*(T(s,a))] & \text{turno blanco}\\[6pt] \min\limits_{a\in A(s)} [r_B(s,a)+\gamma V^*(T(s,a))] & \text{turno negro} \end{cases} }$$

Esta es la versión adversarial de la ecuación de optimalidad.

Cuando $\gamma=1$ y las recompensas no terminales son nulas, la formulación coincide con la recurrencia básica de Minimax:

$$V^*(s)= \begin{cases} \max_a V^*(T(s,a)) & \text{blancas}\\ \min_a V^*(T(s,a)) & \text{negras} \end{cases}$$

Así, Minimax y Bellman no son principios incompatibles.

Minimax representa precisamente una forma de programación dinámica adversarial sobre el árbol de juego.

La diferencia está en cómo se obtiene el valor de las posiciones. Minimax con búsqueda lo calcula retrospectivamente a partir de hojas evaluadas, mientras que el aprendizaje por refuerzo intenta aprender una aproximación reutilizable del valor a partir de numerosas experiencias.

Para trabajar con una sola red neuronal es conveniente definir:

$$V(s)$$

como el valor de la posición desde la perspectiva del jugador al que corresponde mover.

En ese caso, después de ejecutar una jugada, el turno cambia y la evaluación debe cambiar de signo.

Si todas las recompensas intermedias son cero:

$$\boxed{ V^*(s)= \max_{a\in A(s)} \left[ -\gamma V^*(T(s,a)) \right] }$$

para transiciones no terminales, con:

$$V^*(s_T)=z_T$$

en estados terminales evaluados desde la perspectiva que se haya definido para ellos.

Una formulación especialmente clara utiliza:

$$Q^*(s,a)=r(s,a)-\gamma V^*(s')$$

para una transición no terminal, y la recompensa final directamente cuando la acción termina la partida.

Entonces:

$$\boxed{ V^*(s)=\max_{a\in A(s)}Q^*(s,a) }$$

Esta expresión muestra que el agente no necesita distinguir explícitamente entre blancas y negras en su regla de selección: ambos jugadores maximizan su propio valor, cambiando el signo del valor adversario.

Si se conoce $Q^*(s,a)$, la política óptima determinista puede establecerse mediante:

$$\boxed{ \pi^*(s)=\arg\max_{a\in A(s)}Q^*(s,a) }$$

La función $Q^*$ proporciona una valoración de las acciones.

La política determina cuál de ellas ejecutar.

Esta distinción será fundamental cuando incorporemos redes neuronales.

Supongamos una posición en la cual juegan las blancas y existen tres movimientos relevantes:

$$A(s)={a_1,a_2,a_3}$$

Los movimientos conducen a posiciones donde corresponde jugar a las negras.

Una red neuronal devuelve las siguientes estimaciones desde la perspectiva del jugador activo en cada posición sucesora:


| Movimiento blanco   | Valor de la posición para las negras   |
| :-----------------: | :------------------------------------: |
| $a_1$               | $-0,40$                                |
| $a_2$               | $+0,25$                                |
| $a_3$               | $-0,10$                                |

Tomemos:

$$\gamma=1$$

y recompensas intermedias nulas.

Aplicando Bellman con cambio de perspectiva:

$$Q(s,a_1)=-(-0,40)=+0,40$$

$$Q(s,a_2)=-(+0,25)=-0,25$$

$$Q(s,a_3)=-(-0,10)=+0,10$$

La política codiciosa seleccionará:

$$a^*=\arg\max(0,40,-0,25,0,10)$$

$$\boxed{a^*=a_1}$$

Valor de las acciones desde la perspectiva blanca obtenidos cambiando el signo de las evaluaciones de los estados sucesores.

$$-0.3 -0.1 +0.1 +0.3 +0.5 a_{1} a_{2} ... a_{n}$$

La interpretación importante es que $a_1$no se selecciona por ser visualmente atractiva ni por obtener una ventaja material inmediata, sino porque conduce a una posición que, según el evaluador, resulta desfavorable para el adversario.

No obstante, los valores son estimaciones. Si la red se equivoca al asignar $-0,40$ a la primera posición sucesora, la selección también puede ser equivocada.

El mecanismo de aprendizaje intentará corregir precisamente esas estimaciones.

La formulación anterior presupone que conocemos $V^*(s)$, lo que en realidad constituye el problema que deseamos resolver.

El espacio de posiciones de ajedrez es demasiado grande para almacenar explícitamente el valor de cada estado.

Por lo tanto, se propone utilizar una red neuronal parametrizada:

$$\boxed{ V_{\theta}(s)\approx V^\*(s) }$$

donde:

$$\theta={W_1,b_1,W_2,b_2,\ldots,W_L,b_L}$$

representa los pesos y sesgos de una red de $L$capas.

La red recibe una representación de la posición y produce una estimación escalar de su valor.

## Representación de entrada

Para trasladar la formulación al juego mismo hay que definir la representación de la entrada, es decir de la posición
de juego en un momento dado, ana posibilidad consiste en representar el tablero mediante planos binarios.

Para las seis clases de piezas de cada jugador:

$$6\times2=12$$

se utilizan doce matrices de dimensión $8\times8$.

Cada elemento indica la presencia o ausencia de una determinada pieza en una casilla.

Por ejemplo, el plano correspondiente a los peones blancos puede representarse como:

$$X_{\text{peones blancos}}\in{0,1}^{8\times8}$$

donde:

$$X_{ij}= \begin{cases} 1 & \text{si existe un peón blanco en }(i,j) \\ 0 & \text{en otro caso} \end{cases}$$

La representación básica tiene:

$$12\times8\times8=768$$

características binarias.

Sin embargo, esto no es suficiente para representar completamente el estado del juego.

Se necesitan características adicionales para identificar, entre otras cosas, el turno, los derechos de enroque, las posibilidades de captura al paso y la información relevante para las reglas de tablas.

Puede construirse un tensor más amplio:

$$X(s)\in R^{C\times8\times8}$$

donde $C$ representa la cantidad total de canales.

También es posible representar las piezas desde la perspectiva del jugador activo, intercambiando los colores y orientando el tablero de manera canónica.

Esa decisión reduce ciertas simetrías que la red tendría que aprender, pero exige transformar coherentemente la codificación de jugadas y las características históricas.

## Arquitectura de la red de valor

Una red simple completamente conectada puede expresarse mediante:

$$h_1=\sigma(W_1x+b_1)$$

$$h_2=\sigma(W_2h_1+b_2)$$

$$\vdots$$

$$h_L=\sigma(W_Lh_{L-1}+b_L)$$

por lo tanto 

$$\boxed{ V_\theta(s)=\tanh(w_v^\top h_L+b_v) }$$

La función tangente hiperbólica limita la salida al intervalo:

$$V_\theta(s)\in[-1,1]$$

Esto resulta coherente con el objetivo de aprender resultados de victoria, tablas o derrota.

Por ejemplo:

$$V_\theta(s)=+0,70$$

significa que la red estima una posición favorable para el jugador activo, de acuerdo con la escala de entrenamiento.

No debe interpretarse automáticamente como un 70 % de probabilidad de victoria.

Si se utiliza la codificación $+1,0,-1$, la esperanza del resultado es:

$$V(s)=P(W\mid s)-P(L\mid s)$$

porque las tablas tienen contribución nula.

Y como:

$$P(W\mid s)+P(D\mid s)+P(L\mid s)=1$$

un único valor escalar no permite reconstruir por separado las tres probabilidades.

Para obtener probabilidades de victoria, tablas y derrota resulta más apropiado utilizar una cabeza de salida WDL (Win–Draw–Loss):

$$\mathbf p_\theta(s)= \begin{bmatrix} P_\theta(W\mid s)\\\ P_\theta(D\mid s)\\\ P_\theta(L\mid s) \end{bmatrix}$$

mediante una función *Softmax*.

Entonces, el valor esperado puede obtenerse como:

$$\boxed{ V_\theta(s)=P_\theta(W\mid s)-P_\theta(L\mid s) }$$

Esta representación conserva más información que un único escalar.

## ¿Cómo se aprende la función de valor?

El problema fundamental es determinar los parámetros:

$$\theta^*$$

que permitan aproximar correctamente el valor de las posiciones.

Existen varias formas de generar los objetivos de entrenamiento.

* Aprendizaje a partir del resultado final

Consideremos una partida completa:

$$s_0,a_0,s_1,a_1,\ldots,s_T$$

Al terminar, conocemos el resultado:

$$z\in{-1,0,+1}$$

Si $z$se expresa desde la perspectiva de las blancas y la red evalúa desde el jugador activo, el objetivo de cada posición será:

$$z_t= \begin{cases} z & \text{si mueven las blancas en }s_t\\\ -z & \text{si mueven las negras en }s_t \end{cases}$$

Se intenta minimizar:

$$\boxed{ L_V(\theta)= \frac{1}{N} \sum_{i=1}^{N} \left[ V_\theta(s_i)-z_i \right]^2 }$$

La función de pérdida mide el error cuadrático entre la predicción neuronal y el resultado observado.

El entrenamiento ajusta los pesos mediante descenso por gradiente:

$$\boxed{ \theta_{k+1} = \theta_k-\eta\nabla_\theta L_V(\theta_k) }$$

donde $\eta$ es la tasa de aprendizaje.

Este mecanismo es una forma de aprendizaje Monte Carlo a partir de retornos completos.

Tiene una ventaja importante: los objetivos se obtienen de resultados efectivamente observados, sin depender de una estimación neuronal del estado siguiente.

Pero también presenta una dificultad: una posición muy favorable puede terminar en derrota porque el jugador cometió errores posteriores.

Por consiguiente, el resultado final es una muestra del retorno de la política que produjo la partida, no necesariamente del valor óptimo de la posición.

## Aprendizaje por diferencias temporales

La ecuación de Bellman permite aprender sin esperar necesariamente el final de la partida.

Este mecanismo se denomina *Temporal Difference Learning (TD)*.

Para una transición no terminal:

$$s_t\xrightarrow{a_t}s_{t+1}$$

desde la perspectiva alternada de los jugadores, se define el objetivo:

$$\boxed{ y_t=r_t-\gamma V_{\bar\theta}(s_{t+1}) }$$

donde $\bar\theta$ son los parámetros de una red de referencia, que puede mantenerse temporalmente fija.

El signo negativo aparece porque después del movimiento corresponde jugar al adversario.

Si la acción termina la partida, se utiliza simplemente la recompensa terminal desde la perspectiva del jugador que ejecutó la acción:

$$y_t=r_t$$

Así, una expresión completa es:

$$\boxed{ y_t= \begin{cases} r_t & \text{si }s_{t+1}\text{ es terminal}\\ r_t-\gamma V_{\bar\theta}(s_{t+1}) & \text{en otro caso} \end{cases} }$$

El error TD es:

$$\boxed{ \delta_t=y_t-V_\theta(s_t) }$$

El objetivo de aprendizaje consiste en reducir ese error:

$$L_{\text{TD}}(\theta)= \frac12 \left[ V_\theta(s_t)-y_t \right]^2$$

Para una actualización TD semigradiente, manteniendo fijo el objetivo $y_t$durante el paso de entrenamiento:

$$\boxed{ \theta_{t+1} = \theta_t+ \eta\delta_t\nabla_\theta V_\theta(s_t) }$$

Esta ecuación es fundamental.

El agente modifica los parámetros de la red para hacer que el valor predicho en una posición se aproxime al valor respaldado por la posición sucesora y la recompensa observada.

Supongamos una posición en la que juegan las blancas.

La red estima:

$$V_\theta(s_t)=0,20$$

Las blancas realizan una jugada no terminal, y la red de referencia evalúa la nueva posición desde la perspectiva negra:

$$V_{\bar\theta}(s_{t+1})=-0,50$$

Con:

$$r_t=0,\qquad\gamma=1$$

el objetivo TD es:

$$y_t=0-(-0,50)=+0,50$$

El error:

$$\delta_t=0,50-0,20$$

$$\boxed{\delta_t=+0,30}$$

La red había asignado a la posición inicial un valor de $0,20$, pero la evaluación posterior sugiere que debería acercarse a $0,50$.

El entrenamiento ajusta sus parámetros para aumentar la predicción, localmente, en la dirección del gradiente.

La actualización no garantiza que el nuevo valor sea correcto. Solamente reduce la discrepancia con el objetivo generado.

Esta observación conduce a una dificultad central del aprendizaje mediante Bellman: el objetivo también puede estar equivocado.

## Propagación retrospectiva del resultado de una partida

La importancia del aprendizaje temporal se comprende mejor observando cómo una recompensa final puede propagarse hacia posiciones anteriores.

Supongamos que un agente comienza sin conocimiento y asigna valor cero a todas las posiciones:

$$V_\theta(s)=0$$

Luego juega una partida que termina en victoria de las blancas.

Esquema conceptual: la recompensa observada al terminar la partida puede modificar las estimaciones de posiciones anteriores a través de aprendizaje retrospectivo o actualizaciones TD repetidas.

Para simplificar la explicación, utilizaremos inicialmente un valor definido desde una perspectiva fija, sin alternar signos.

Supongamos que:

$$s_0\rightarrow s_1\rightarrow s_2\rightarrow s_3\rightarrow s_T$$

y que la última transición produce:

$$r=+1$$

Con una actualización tabular TD(0), tasa de aprendizaje:

$\eta=0,5$

y valor inicial cero, la transición final produce:

$$V_{\text{nuevo}}(s_3) = V(s_3)+\eta[1-V(s_3)]$$

$$V_{\text{nuevo}}(s_3)=0,5$$

En una revisión posterior de la transición anterior:

$$V_{\text{nuevo}}(s_2) = 0+0,5[0,5-0]$$

$$V_{\text{nuevo}}(s_2)=0,25$$

Continuando retrospectivamente:

$$V_{\text{nuevo}}(s_1)=0,125$$

$$V_{\text{nuevo}}(s_0)=0,0625$$

Los valores obtenidos son:

<div style="text-align: center;">
| Estado    | Valor después del ejemplo de actualización |
| :---------: | :------------------------------------------: |
| $s_0$| 0,0625                                     |
| $s_1$| 0,125                                      |
| $s_2$| 0,2500                                     |
| $s_3$| 0,5000                                     |
| Final     | 1,0000                                     |
</div>


Esta demostración supone actualizaciones tabulares retrospectivas, con $\gamma=1$ , y no representa directamente el resultado de una sola pasada TD(0) en orden cronológico.

En una red neuronal, modificar los pesos para mejorar un estado también puede alterar los valores de otros estados, debido a la generalización entre posiciones.

Si se utiliza una evaluación desde el jugador activo, los signos deben alternarse según el turno.

## Problema de propagación lenta

El mecanismo TD(0) propaga información mediante transiciones individuales.

Si una recompensa aparece después de 80 medias jugadas, pueden necesitarse múltiples actualizaciones para que su influencia alcance las primeras posiciones.

Una forma de acelerar ese proceso consiste en utilizar retornos de varios pasos.

Para una transición de $n$medias jugadas, y suponiendo que ninguna finaliza la partida antes del último estado, un objetivo consistente con la perspectiva alternada es:

$$\boxed{ G_t^{(n)} = \sum_{k=0}^{n-1} (-\gamma)^k r_{t+k} + (-\gamma)^n V_{\bar\theta}(s_{t+n}) }$$

Aquí cada recompensa $r_{t+k}$ está expresada desde la perspectiva del jugador que actúa en ese paso.

El factor $(-1)^k$ permite trasladar las recompensas sucesivas a la perspectiva del jugador inicial.

En una implementación que utilice una perspectiva fija para un jugador, resulta más sencillo emplear las ecuaciones habituales de retornos descontados sin alternancia de signos, siempre que todas las recompensas y valores se expresen en esa misma perspectiva.

También pueden utilizarse métodos TD$(\lambda)$ o trazas de elegibilidad, que combinan información de varios horizontes.

## Aprender el valor de las acciones: Deep Q-Learning

Hasta aquí hemos considerado una red que estima:

$$V_\theta(s)$$

Pero también puede entrenarse una red que evalúe directamente cada par estado-acción:

$$\boxed{ Q_\theta(s,a) }$$

En este caso, el agente intenta aprender el valor de ejecutar la jugada $a$en la posición $s$, seguido de decisiones posteriores.

La principal ventaja es que una política puede derivarse directamente de:

$$\boxed{ \pi_\theta(s)= \arg\max_{a\in A(s)}Q_\theta(s,a) }$$

sin necesitar evaluar por separado todas las posiciones sucesoras con una red de valor de estados.

En ajedrez, usando valores desde la perspectiva del jugador activo, definimos:

$$Q^*(s,a)= \begin{cases} 
r(s,a) & \text{si la transición es terminal} \\4pt] 
r(s,a)-\gamma\max\limits_{a'\in A(s')} Q^*(s',a') & \text{si no es terminal} 
\end{cases}$$


donde:

$$s'=T(s,a)$$

Por lo tanto:

$$\boxed{ Q^*(s,a)= r(s,a)-\gamma\max_{a'}Q^*(s',a') }$$

para una transición no terminal.

Obsérvese que esta expresión difiere del Q-Learning convencional de un único agente por el signo negativo.

En un agente convencional se maximiza el valor del estado siguiente porque se supone que el mismo agente continúa controlando las decisiones.

En ajedrez, después de la jugada corresponde decidir al oponente.

Si se utilizara incorrectamente:

$$r+\gamma\max Q(s',a')$$

sin controlar la perspectiva, el agente podría aprender a seleccionar posiciones favorables para su adversario.

## Objetivo de entrenamiento de Deep Q-Learning

Definimos:

$$y_t= \begin{cases} r_t & \text{si termina la partida}\\\$4pt] r_t-\gamma\max\limits_{a'\in A(s_{t+1})} Q_{\bar\theta}(s_{t+1},a') & \text{en otro caso} \end{cases}$$

La pérdida puede calcularse como:

$$\boxed{ L_Q(\theta)=  E_{(s,a,r,s')\sim D} \left[ \left( Q_\theta(s,a)-y \right)^2 \right] }$$

donde $D$es un conjunto de experiencias anteriores.

En la práctica, puede preferirse una pérdida Huber para reducir la sensibilidad a errores elevados.

## Experience Replay

Las experiencias pueden almacenarse en una memoria:

$$D={(s_t,a_t,r_t,s_{t+1},d_t)}$$

donde $d_t$ indica si el episodio terminó.

Durante el entrenamiento se seleccionan lotes aleatorios de experiencias almacenadas.

Esto permite:

- Reutilizar experiencias anteriores.
- Reducir la correlación entre ejemplos consecutivos.
- Mejorar la eficiencia de datos.
- Evitar entrenar exclusivamente con las posiciones más recientes.

Sin embargo, almacenar experiencias generadas por políticas anteriores introduce un problema: las distribuciones de datos pueden diferir de las producidas por la política actual.

## Target Network

Otra técnica consiste en utilizar dos redes:

$$Q_\theta$$

y:

$$Q_{\bar\theta}$$

La primera es la red que se entrena.

La segunda se mantiene relativamente estable y se utiliza para calcular los objetivos Bellman.

Cada cierto número de pasos, sus parámetros se actualizan mediante:

$$\bar\theta\leftarrow\theta$$

O bien mediante una actualización gradual:

$$\boxed{ \bar\theta\leftarrow \tau\theta+(1-\tau)\bar\theta }$$

con:

$0<\tau\ll1$

Esto reduce parcialmente el problema de perseguir un objetivo que cambia simultáneamente con los parámetros que se están optimizando.

## Aprendizaje de la política mediante una red neuronal

La función de valor permite estimar qué tan favorable es una posición. La política representa algo distinto: cómo seleccionar las jugadas.

Una política estocástica se define mediante:

$$\boxed{ \pi_\phi(a\mid s) = P(a_t=a\mid s_t=s;\phi) }$$

donde $\phi$representa los parámetros de una red neuronal.

La política debe satisfacer:

$$\sum_{a\in A(s)}\pi_\phi(a\mid s)=1$$

y:

$$\pi_\phi(a\mid s)\geq0$$

En ajedrez, la red puede producir preferencias para todas las acciones representables, aunque solamente las legales deberán participar en la normalización.

Supongamos que la red produce una puntuación o logit para cada acción:

$$\ell_\phi(s,a)$$

Entonces:

$$\boxed{ \pi_\phi(a\mid s)= \frac{ \exp(\ell_\phi(s,a)/\tau) }{ \sum_{b\in A(s)} \exp(\ell_\phi(s,b)/\tau) } }$$

donde $\tau>0$ es un parámetro de temperatura.

Si $\tau$ es grande, la distribución tiende a ser más uniforme.

Si $\tau$ es pequeña, se concentra alrededor de las jugadas con mayor puntuación.

Para una política determinista de evaluación, puede seleccionarse:

$$a^*=\arg\max_a\pi_\phi(a\mid s)$$

En entrenamiento, elegir movimientos mediante muestreo favorece la exploración.

Supongamos que la red produce las siguientes probabilidades entre cuatro jugadas legales:


| Movimiento | Probabilidad |
| :----------: | :------------: |
| e2e4       | 0,55         |
| d2d4       | 0,25         |
| g1f3       | 0,15         |
| c2c4       | 0,05         |

Distribución de una política neuronal

La política considera que e2e4 es la alternativa preferida, pero no elimina completamente las otras opciones.

Durante el autojuego, esta característica permite experimentar con jugadas distintas de las consideradas mejores hasta ese momento.

El resultado posterior de las partidas permitirá modificar las probabilidades.

Una política neuronal no es necesariamente una representación exacta de los valores de las jugadas. Puede aprender preferencias de acción mediante sus propios objetivos, que no tienen por qué coincidir perfectamente con el orden inducido por la red de valor.

## Cómo aprender simultáneamente valor y política

Existen distintas posibilidades para combinar ambos componentes.

Una arquitectura especialmente interesante utiliza una red neuronal compartida con dos salidas.

Matemáticamente:

$$h=f_{\theta_s}(s)$$

$$\boxed{ (\mathbf p,v)=f_{\theta_s,\phi,\theta_v}(s) }$$

donde:

- $\theta_s$: parámetros compartidos.
- $\phi$: parámetros de la cabeza de política.
- $\theta_v$: parámetros de la cabeza de valor.

La ventaja es que la red puede compartir características útiles para ambas tareas.

Por ejemplo, reconocer una estructura de peones favorable puede contribuir tanto a determinar el valor de la posición como a priorizar jugadas que preserven esa estructura.

Pero el aprendizaje simultáneo también puede producir interferencias entre objetivos, porque los gradientes de valor y política no siempre apuntan hacia modificaciones compatibles de la representación interna.

## Aprendizaje Actor-Critic

Una posibilidad es utilizar una arquitectura Actor-Critic.

El componente Actor aprende la política:

$$\pi_\phi(a\mid s)$$

El componente Critic estima el valor:

$$V_\theta(s)$$

La función de valor permite evaluar si las decisiones tomadas por el actor producen resultados mejores o peores que los esperados.

Para estudiar la ventaja de una acción definimos:

$$\boxed{ A^\pi(s,a)=Q^\pi(s,a)-V^\pi(s) }$$

Esta magnitud se denomina Advantage.

Si:

$$A^\pi(s,a)>0$$

la acción tiene un valor superior al promedio esperado bajo la política considerada.

Si:

$$A^\pi(s,a)<0$$

su resultado esperado es inferior al valor de referencia.

El Actor puede aprender a aumentar la probabilidad de acciones con ventaja positiva y reducirla para acciones con ventaja negativa.

## Aproximación de la ventaja mediante TD

Utilizando la perspectiva del jugador activo:

$$\boxed{ \hat A_t= r_t-\gamma V_{\bar\theta}(s_{t+1})-V_\theta(s_t) }$$

para transiciones no terminales.

En estados terminales:

$$\hat A_t=r_t-V_\theta(s_t)$$

Esto coincide con el error TD definido anteriormente.

La coincidencia no es accidental: el error de predicción de valor puede utilizarse como una señal de mejora relativa para la política.

El gradiente de política tiene la forma:

$$\boxed{ \nabla_\phi J(\phi) =  E \left[ \nabla_\phi\log\pi_\phi(a_t\mid s_t) A^\pi(s_t,a_t) \right] }$$

Esta expresión corresponde al marco de gradientes de política, bajo los supuestos apropiados sobre la distribución de trayectorias y el retorno.

Para minimizar una pérdida:

$$\boxed{ L_{\text{Actor}}(\phi)= - E \left[ \log\pi_\phi(a_t\mid s_t) \hat A_t \right] }$$

Cuando la ventaja es positiva, el entrenamiento tiende a aumentar la probabilidad de la acción ejecutada.

Cuando es negativa, tiende a disminuirla.

El evaluador intenta reducir el error de predicción:

$$\boxed{ L_{\text{Critic}}(\theta)= \frac12  E \left[ V_\theta(s_t)-y_t \right]^2 }$$

Una función objetivo combinada puede ser:

$$\boxed{ L= L_{\text{Actor}} + \lambda_v L_{\text{Critic}} - \lambda_H H(\pi) }$$

donde:

$$H(\pi)= -\sum_{a\in A(s)} \pi(a\mid s)\log\pi(a\mid s)$$

es la entropía de la política.

El término de entropía favorece que la política no se concentre demasiado pronto en unas pocas acciones.

Los coeficientes:

$$\lambda_v,\lambda_H$$

controlan la influencia relativa de los distintos objetivos.

Supongamos que el Actor asigna:

$$\pi_\phi(a_1\mid s)=0,20$$

El Critic estima:

$$V_\theta(s)=+0,10$$

Después de ejecutar la jugada, la estimación respaldada por la transición es:

$$y=+0,45$$

La ventaja estimada es:

$$\hat A=0,45-0,10$$

$$\boxed{\hat A=+0,35}$$

La jugada fue mejor de lo esperado por el Critic.

El entrenamiento del Actor tenderá a aumentar su probabilidad en situaciones similares.

Simultáneamente, el Critic ajustará su estimación del valor de la posición.

Pero existe una advertencia importante: el objetivo $+0,45$es una estimación, no una verdad demostrada. Si el Critic sobreestima la posición sucesora, ambos componentes pueden reforzar una jugada objetivamente mala.

## Iteración de políticas y ecuación de Bellman

La relación entre valor y política puede entenderse mediante Policy Iteration.

El procedimiento ideal contiene dos etapas.

Para realizar una evaluación dada una política:

$$\pi_k$$

se calcula su función de valor:

$$V^{\pi_k}(s)$$

mediante la ecuación de Bellman correspondiente.

En un juego de suma cero, esta evaluación debe considerar las políticas de ambos jugadores.

Si ambos utilizan la misma política expresada desde la perspectiva del jugador activo, el valor describe el resultado esperado del enfrentamiento entre esas políticas, no necesariamente el resultado contra un adversario óptimo.

Una vez conocida la función de valor, puede construirse una política mejorada.

Idealmente:

$$\boxed{ \pi_{k+1}(s) = \arg\max_{a\in A(s)} \left[ r(s,a)-\gamma V^{\pi_k}(T(s,a)) \right] }$$

con la convención terminal correspondiente.

El procedimiento conceptual es:

```
            Política inicial π₀
                   │
                   ▼
           Evaluar V(π₀)
                   │
                   ▼
        Mejorar usando Bellman
                   │
                   ▼
             Nueva política π₁
                   │
                   ▼
           Evaluar V(π₁)
                   │
                   ▼
                ...
```

En programación dinámica tabular exacta, existen resultados de convergencia bajo determinados supuestos.

Pero trasladar esas garantías directamente al ajedrez con redes profundas sería incorrecto.

En aprendizaje profundo, la función de valor es aproximada, el muestreo es parcial, los adversarios cambian y las actualizaciones pueden ser inestables.

Por lo tanto, la iteración de políticas proporciona una estructura conceptual, no una garantía automática de convergencia.

## Autojuego como mecanismo de generación de experiencia

Una característica especialmente atractiva del ajedrez es que el entorno no requiere un simulador probabilístico complejo.

Las reglas son conocidas y permiten generar una cantidad ilimitada de partidas sintéticas, condicionada solamente por los recursos computacionales disponibles.

El agente puede jugar contra sí mismo:

$$\pi_{\phi_k}\quad\text{versus}\quad\pi_{\phi_k}$$

Cada partida produce una trayectoria:

$$\tau_i= (s_0,a_0,s_1,a_1,\ldots,s_T,z)$$

Las trayectorias se almacenan y se utilizan para entrenar la función de valor y la política.

El entrenamiento puede comenzar con una política inicial completamente aleatoria sobre las jugadas legales.

Sin embargo, ese comienzo presenta dificultades importantes.

Un agente aleatorio no tiene conocimientos básicos de desarrollo, material, seguridad del rey ni coordinación de piezas.

Por lo tanto, las primeras partidas pueden contener secuencias prácticamente irrelevantes para aprender juego estratégico.

Una alternativa es comenzar con una política entrenada mediante partidas existentes, un evaluador convencional o un agente anterior.

Esto no contradice el uso de Bellman: modifica la inicialización y la distribución inicial de experiencias.

Para evitar que el sistema repita exclusivamente las jugadas consideradas mejores, puede utilizarse una política $\varepsilon$ -greedy:

$$\pi_\varepsilon(a \mid s) = \begin{cases} 
\text{acción óptima estimada} & \text{con probabilidad } 1-\varepsilon \\ 
\text{acción legal aleatoria} & \text{con probabilidad } \varepsilon 
\end{cases}$$

En caso de empates entre acciones, puede establecerse una regla de desempate aleatoria.

También pueden utilizarse políticas Softmax, muestreo con temperatura o ruido introducido en las preferencias.

La exploración es necesaria porque una política que nunca prueba alternativas puede quedar atrapada en comportamientos mediocres.

Pero explorar durante una partida competitiva también implica ejecutar jugadas que el propio sistema considera inferiores.

Por eso conviene separar el comportamiento de entrenamiento del comportamiento de evaluación.

Consideremos una posición hipotética donde el agente dispone de tres acciones:

$$a_1,a_2,a_3$$

Inicialmente, la política asigna:

$$\pi(a_1\mid s)=0,40$$

$$\pi(a_2\mid s)=0,35$$

$$\pi(a_3\mid s)=0,25$$

La función de valor estima:

$$V_\theta(s)=0,10$$

El agente ejecuta $a_2$.

Después de esa jugada, el valor de la posición sucesora desde la perspectiva adversaria es:

$$V_{\bar\theta}(s')=-0,50$$

Con recompensa inmediata nula y $\gamma=1$:

$$y=0-(-0,50)=0,50$$

La ventaja estimada es:

$$\hat A=0,50-0,10=0,40$$

Como la ventaja es positiva, el Actor aumenta la preferencia por $a_2$.

Supongamos que después de numerosas actualizaciones se obtiene:

$$\pi_{\text{nueva}}(a_1\mid s)=0,25$$

$$\pi_{\text{nueva}}(a_2\mid s)=0,60$$

$$\pi_{\text{nueva}}(a_3\mid s)=0,15$$

La política ha modificado su comportamiento:

Antes del aprendizaje

$$a_1 = 40%$$

$$a_2 = 35%$$

$$a_3 = 25%$$

Después del aprendizaje

$$a_1 = 25%$$

$$a_2 = 60%$$

$$a_3 = 15%$$

Los números son ilustrativos y no implican una regla fija de actualización entre ventaja y probabilidades.

El ejemplo muestra la lógica del entrenamiento: una experiencia evaluada favorablemente modifica la distribución de acciones para aumentar la frecuencia de movimientos similares.

Pero el sistema todavía necesita resolver un problema crítico.

¿La jugada $a_2$ es realmente buena o simplemente el evaluador se equivoca al considerar mala la posición del adversario?

Para responder, necesitamos utilizar información más sólida que una única predicción de la red.

## Combinación de Bellman con búsqueda de movimientos

Una posibilidad particularmente interesante consiste en combinar la red neuronal con un procedimiento de búsqueda.

La red produce estimaciones de valor y probabilidades iniciales de jugadas, mientras que la búsqueda examina posibles consecuencias y corrige parcialmente esas estimaciones.

Este es el principio general de los sistemas que combinan redes de política y valor con Monte Carlo Tree Search (MCTS), como AlphaZero. Conviene precisar que AlphaZero no es simplemente un sistema de Deep Q-Learning ni utiliza como objetivo principal el residuo Bellman TD(0): su entrenamiento publicado utiliza resultados finales de partidas y distribuciones de acciones obtenidas de la búsqueda.

La red calcula:

$$\boxed{ (\mathbf p,v)=f_\theta(s) }$$

donde:

$$p_a=\pi_\theta(a\mid s)$$

es la probabilidad previa asignada a cada movimiento y:

$$v=V_\theta(s)$$

es la estimación de valor.

La búsqueda utiliza estas dos salidas para decidir qué ramas explorar.

En una implementación de MCTS puede mantenerse, para cada acción:

- $N(s,a)$ : cantidad de visitas.
- $W(s,a)$ : suma de valores acumulados.
- $Q(s,a)=W(s,a)/N(s,a)$ : valor medio estimado.
- $P(s,a)$ : probabilidad previa neuronal.

Una regla frecuente, denominada PUCT, selecciona movimientos utilizando:

$$\boxed{ a^*=\arg\max_{a\in A(s)} \left[ Q(s,a)+U(s,a) \right] }$$

donde un término de exploración puede ser:

$$\boxed{ U(s,a)= c{\text{puct}} P(s,a) \frac{ \sqrt{\sum_b N(s,b)} }{ 1+N(s,a) } }$$

El término $Q$ favorece movimientos que han obtenido evaluaciones elevadas.

El término $U$ promueve movimientos con probabilidad previa significativa y pocas visitas.

Esta expresión presupone que $Q$ está representado desde la perspectiva del jugador que selecciona la acción en $s$.

Supongamos que una simulación alcanza una posición hoja:

$$s_L$$

La red devuelve:

$$v_L=V_\theta(s_L)$$

Ese valor se propaga hacia los nodos anteriores.

Como los jugadores alternan, debe cambiarse el signo al atravesar cada media jugada.

Para una trayectoria:

$$s_0\rightarrow s_1\rightarrow \cdots\rightarrow s_L$$

con recompensas intermedias cero y $\gamma=1$, el valor de la hoja desde la perspectiva del jugador activo en $s_t$ es:

$$\boxed{ v_t=(-1)^{L-t}v_L }$$

La búsqueda puede acumular esos valores en las aristas de su árbol.

Cada vez que una arista $s,a)$recibe una nueva observación $v$:

$N(s,a)\leftarrow N(s,a)+1$

$W(s,a)\leftarrow W(s,a)+v$

$Q(s,a)=\frac{W(s,a)}{N(s,a)}$

De esta manera, los valores iniciales de la red se combinan con información obtenida mediante exploración de continuaciones.

Esto no garantiza eliminar los errores de evaluación, pero permite contrastar las preferencias iniciales con consecuencias de varios movimientos.

Después de realizar $K$simulaciones, puede obtenerse una nueva distribución de política a partir de los conteos de visitas:

$$\boxed{ \pi_{\text{MCTS}}(a\mid s)= \frac{ N(s,a)^{1/\tau} }{ \sum_b N(s,b)^{1/\tau} } }$$

Esta distribución puede servir para seleccionar la jugada ejecutada y también como objetivo para entrenar la cabeza de política de la red.

Una función de pérdida inspirada en el procedimiento publicado para AlphaZero es:

$$\boxed{ L(\theta)= (z-V_\theta(s))^2 - \sum_a \pi_{\text{MCTS}}(a\mid s) \log p_\theta(a\mid s) + \lambda\\|\theta\\|_2^2 }$$

El primer término entrena el valor frente al resultado final.

El segundo entrena la política para aproximar la distribución de visitas producida por MCTS.

El tercero introduce regularización.

De esta forma, la red intenta aprender a reproducir parte del comportamiento de una búsqueda mucho más costosa, permitiendo orientar mejor búsquedas futuras

Existen tres estrategias que conviene distinguir:

| Estrategia   | Objetivo de valor                                | Obtención de la política               |
| ------------ | ------------------------------------------------ | -------------------------------------- |
| TD / Bellman | Valor del estado sucesor y recompensa            | Greedy, Actor-Critic o derivada de Q   |
| Monte Carlo  | Resultado final observado                        | Gradiente de política o supervisión    |
| Red + MCTS   | Resultado final, valor de búsqueda o combinación | Distribución de visitas de la búsqueda |

Las tres pueden considerarse dentro de una familia más amplia de aprendizaje por refuerzo.

Pero no son equivalentes desde el punto de vista de las funciones de pérdida, la estabilidad o el costo computacional.

## Una propuesta de aprendizaje profundo basado en Bellman

Podemos construir ahora una arquitectura que utilice directamente la ecuación de Bellman para mejorar tanto el valor como la política.

La idea consiste en utilizar una red de doble salida y entrenarla mediante un procedimiento de autojuego, con objetivos Bellman respaldados por una red de referencia.

Definimos:

$$f_\theta(s)= \left( V_\theta(s),\pi_\theta(\cdot\mid s) \right)$$

Para cada estado $s$, se generan sus movimientos legales:

$$A(s)$$

Después de aplicar cada jugada:

$$s'_a=T(s,a)$$

calculamos un valor aproximado de acción:

$$\boxed{ \hat Q(s,a)= \begin{cases} 
r(s,a) & \text{si la jugada termina la partida} \\4pt] 
r(s,a)-\gamma V_{\bar\theta}(s'_a) & \text{en otro caso} 
\end{cases} }$$


Esta expresión genera una estimación del valor de cada jugada sin realizar una búsqueda extensa.

Podemos construir un objetivo de optimalidad Bellman:

$$\boxed{ y_V(s)= \max_{a\in A(s)}\hat Q(s,a) }$$

La pérdida de valor será:

$$\boxed{ L_V= \left[ V_\theta(s)-\text{stopgrad}(y_V(s)) \right]^2 }$$

La operación $\text{stopgrad}$ indica que el objetivo se considera constante durante la actualización.

Con ello se evita propagar el gradiente a través del propio cálculo del objetivo Bellman.

Esta estrategia constituye una forma de aproximación de valor óptimo de un paso, en la que se evalúan todos los sucesores legales con la red de referencia.

No debe confundirse con TD sobre la jugada realmente ejecutada: en el objetivo anterior se realiza una maximización sobre las jugadas disponibles.

Para la política puede utilizarse una distribución derivada de los valores de acción:

$$\boxed{ \pi_B(a\mid s)= \frac{ \exp(\hat Q(s,a)/\tau) }{ \sum_{b\in A(s)} \exp(\hat Q(s,b)/\tau) } }$$

La distribución $\pi_B$ constituye una política mejorada aproximadamente por Bellman.

A temperaturas bajas, se concentra en los movimientos con mayor valor estimado.

A temperaturas altas, conserva mayor diversidad.

La red de política se entrena para aproximar esa distribución mediante entropía cruzada:

$$\boxed{ L_\pi= -\sum_{a\in A(s)} \pi_B(a\mid s) \log\pi_\theta(a\mid s) }$$

La función de pérdida combinada puede escribirse:

$$\boxed{ L(\theta)= \lambda_V L_V+ \lambda_\pi L_\pi+ \lambda_R\\|\theta\\|_2^2 }$$

El objetivo es que la cabeza de valor aprenda a estimar el valor Bellman de las posiciones y que la cabeza de política aprenda a seleccionar las acciones que maximizan esos valores.

La arquitectura intenta aproximar simultáneamente dos relaciones.

Consistencia de valor:

$$\boxed{ V_\theta(s)\approx \max_{a\in A(s)} \left[ r(s,a)-\gamma V_{\bar\theta}(T(s,a)) \right] }$$

con tratamiento terminal especial.

Consistencia de política:

$$\boxed{ \pi_\theta(a\mid s)\approx \text{Softmax} \left( \hat Q(s,a)/\tau \right) }$$

La primera relación busca que el valor de una posición sea coherente con las consecuencias de sus jugadas.

La segunda busca que la probabilidad de seleccionar una jugada sea coherente con su valor estimado.

En términos conceptuales, ambas cabezas aprenden aproximaciones diferentes de una misma estructura de decisión.

Una implementación conceptual puede utilizar el siguiente esquema:

```
initialize network(theta)
initialize target_network(theta_target)
initialize replay_buffer()
for iteration in range(max_iterations):
    # 1. Generar partidas
        games = self_play(        network=theta,        exploration=True    )    replay_buffer.add(games)    # 2. Seleccionar posiciones    batch = replay_buffer.sample_batch()    value_targets = []    policy_targets = []    for position in batch.positions:        legal_moves = generate_legal_moves(position)        action_values = []        # 3. Evaluar cada sucesor legal        for move in legal_moves:            child = make_move(position, move)            if is_terminal(child):                q = terminal_reward_for_mover(child)
        else:                q = -gamma * target_network.value(child)
```

El pseudocódigo describe la estructura del método y omite detalles como el tratamiento de posiciones terminales ya presentes en el lote, las máscaras legales, los límites de partidas, la gestión de gradientes y la evaluación de nuevos modelos.

Si el entrenamiento funcionara idealmente, la red aprendería una función:

$$V_\theta(s)$$

que satisficiera aproximadamente:

$$V_\theta(s)\approx T V_\theta(s)$$

donde $T$es el operador de optimalidad Bellman adversarial.

En el caso de recompensas finales y transiciones no terminales:

$$( T V)(s)= \max_{a\in A(s)} \left[-\gamma V(T(s,a))\right]$$

con las condiciones terminales correspondientes.

Un punto fijo del operador satisface:

$$\boxed{ V= T V }$$

En un juego finito adecuadamente formulado, la función óptima cumple esa relación.

La red intenta aproximar ese punto fijo mediante gradientes y experiencia parcial, sin enumerar todo el espacio de estados.

Este es el aspecto matemáticamente más atractivo de la propuesta.

También es el origen de varias de sus dificultades.

## ¿Qué resultado puede obtenerse?

Es importante distinguir entre el objetivo matemático ideal y el resultado que razonablemente puede esperarse de una implementación real.

En el límite ideal, si se dispusiera de:

- Representación completa de los estados.
- Exploración suficiente.
- Aproximación exacta de la función de valor.
- Actualizaciones estables.
- Condiciones terminales correctas.
- Recursos computacionales suficientes.

podría obtenerse una aproximación arbitrariamente precisa al valor óptimo de las posiciones relevantes, bajo los supuestos matemáticos correspondientes.

Para una formulación tabular exacta de un juego finito de suma cero, los valores óptimos determinan estrategias que preservan el resultado de juego perfecto.

En un juego como el ajedrez, si el valor exacto de todas las posiciones fuera conocido, una política podría seleccionar movimientos que preservaran el mejor resultado teórico disponible.

Con utilidad terminal:

$$z\in{-1,0,+1}$$

la función de valor óptimo tendría, para estados deterministas completamente resueltos, valores correspondientes a victoria, tablas o derrota bajo juego perfecto.

En tal escenario:

$$V^\*(s)\in\\{-1,0,+1\\}$$

cuando el estado incluye toda la información relevante y el juego se resuelve con reglas terminales bien definidas.

Esto no debe confundirse con el valor de una política estocástica aprendida, que puede tomar valores intermedios porque representa expectativas sobre múltiples continuaciones.

En la práctica, la red podría producir:

1. Una estimación continua del resultado esperado de una posición.
2. Una distribución de probabilidades sobre jugadas legales.
3. Una política capaz de seleccionar movimientos sin búsqueda extensa.
4. Una representación interna de patrones posicionales y tácticos aprendidos.
5. Un evaluador reutilizable dentro de un motor con Minimax, Alfa-Beta o MCTS.

Sin embargo, el aprendizaje no garantiza obtener juego óptimo, ni siquiera una mejora monotónica de la fuerza del agente.

La calidad final dependerá de la arquitectura, la cantidad y diversidad de experiencias, los objetivos de entrenamiento, los adversarios utilizados y el presupuesto computacional.

## Principales problemas del enfoque

La utilización directa de la ecuación de Bellman con redes neuronales para aprender a jugar ajedrez resulta matemáticamente razonable, pero enfrenta dificultades importantes.

Algunas son problemas generales del aprendizaje por refuerzo profundo; otras aparecen específicamente por la naturaleza adversarial del ajedrez.

El primer problema es que el resultado relevante de una partida aparece normalmente después de numerosas decisiones.

Una partida puede contener decenas o cientos de medias jugadas, pero solamente proporciona una recompensa final:

$$r_T\in{-1,0,+1}$$

Durante el resto de la partida:

$$r_t=0$$

Esto dificulta determinar qué decisiones fueron responsables del resultado.

Por ejemplo, una derrota puede deberse a un error cometido 30 movimientos antes del final.

Un mecanismo TD de un paso no identifica directamente esa responsabilidad. La información debe propagarse mediante sucesivas actualizaciones.

El problema recibe el nombre de *credit assignment*.

Como consecuencia el aprendizaje puede requerir grandes cantidades de partidas para descubrir relaciones que una búsqueda táctica relativamente superficial podría identificar directamente.

Una alternativa sería introducir recompensas intermedias por capturar material, mejorar la seguridad del rey o controlar el centro.

Sin embargo, esto altera el objetivo original. Un agente podría aprender a maximizar capturas de peones aun cuando ello perjudicara sus posibilidades de ganar.

Si se incorpora reward shaping, debe diseñarse cuidadosamente para evitar que el agente optimice una medida auxiliar en lugar del resultado real de la partida.

En el aprendizaje por refuerzo convencional, suele suponerse que las propiedades del entorno permanecen estables.

En el autojuego, el adversario también está aprendiendo.

Por lo tanto:

$$\pi_{\text{oponente}}^{(k)} \neq \pi_{\text{oponente}}^{(k+1)}$$

La distribución de experiencias cambia a lo largo del entrenamiento.

Una estrategia eficaz contra una versión anterior del agente puede ser completamente ineficaz contra una versión posterior.

Esto produce un problema de no estacionariedad.

Además, una política puede aprender a explotar debilidades específicas de sí misma sin adquirir necesariamente una capacidad general para enfrentar adversarios diferentes.

Por ejemplo, si ambos agentes desarrollan una tendencia a no proteger determinadas piezas, pueden aprender patrones que funcionan dentro de su población de autojuego pero fracasan frente a un adversario externo.

Una solución parcial consiste en entrenar contra una población de versiones anteriores, políticas de distinta fuerza o adversarios de diferentes estilos.

Este es uno de los problemas más importantes de un enfoque Bellman directo.

Supongamos que la red asigna incorrectamente a una posición:

$$V_\theta(s')=-0,80$$

El agente que puede conducir a esa posición calcula:

$$Q(s,a)=-V_\theta(s')=+0,80$$

y considera que la jugada es excelente.

La cabeza de política incrementa su probabilidad.

El agente comienza a ejecutar esa jugada con mayor frecuencia.

Si los ejemplos posteriores tampoco revelan adecuadamente el error, el sistema puede reforzar una creencia equivocada.

Se produce un ciclo:

```
Evaluación equivocada
        ↓
Preferencia por una mala jugada
        ↓
Más experiencias asociadas
        ↓
Objetivos Bellman contaminados
        ↓
Refuerzo de la evaluación equivocada
```

El problema no consiste en que Bellman sea matemáticamente incorrecto.

Consiste en que las aproximaciones neuronales utilizadas en ambos lados de la ecuación pueden contener errores correlacionados.

Las redes de referencia, la búsqueda adicional y los resultados finales ayudan a mitigar este problema, pero no lo eliminan de manera general.

En Deep Q-Learning aparece una dificultad conocida como la tríada mortal del aprendizaje por refuerzo:

1. Aproximación de funciones.
2. Aprendizaje fuera de política (off-policy).
3. Objetivos construidos mediante bootstrapping.

Estas tres características pueden generar divergencia o inestabilidad.

El problema surge porque los valores objetivo dependen de estimaciones realizadas por una red cuyos parámetros también están cambiando.

En particular:

$$y=r-\gamma\max_{a'}Q_{\bar\theta}(s',a')$$

puede variar considerablemente cuando se modifican los pesos de la red.

Además, el operador de maximización puede amplificar errores de estimación.

Es importante distinguir que la presencia de bootstrapping y aproximación neuronal no implica automáticamente divergencia; el riesgo depende del algoritmo y de las condiciones de entrenamiento.

Las redes objetivo, el replay buffer y las variantes de Double Q-Learning pueden mejorar la estabilidad, pero no proporcionan una garantía general de convergencia en el ajedrez profundo.

## Espacio del problema 

El espacio de posiciones de ajedrez es extraordinariamente grande.

La red solamente observa una fracción diminuta de ese espacio durante el entrenamiento.

Por lo tanto, debe generalizar hacia posiciones que nunca vio.

Esto puede funcionar para patrones frecuentes, como el desarrollo de piezas o determinadas estructuras de peones.

Sin embargo, en ajedrez existen posiciones muy poco frecuentes donde pequeños detalles cambian radicalmente el resultado.

Un peón desplazado una sola casilla, una posibilidad de captura al paso o la pérdida de un derecho de enroque pueden modificar completamente el valor estratégico.

La generalización neuronal no garantiza conservar esas diferencias críticas.

Una red puede aprender que una posición parece favorable, pero eso no significa que haya identificado todas las combinaciones forzadas.

Por ejemplo, una combinación de sacrificio puede requerir diez medias jugadas para mostrar sus consecuencias.

Una evaluación directa:

$$V_\theta(s)$$

debe inferir esas consecuencias sin explorarlas explícitamente.

Esto puede exigir una capacidad de representación y un volumen de entrenamiento considerablemente mayores que los necesarios para reconocer patrones posicionales generales.

La búsqueda, en cambio, puede verificar concretamente una secuencia de movimientos.

Por ello, una arquitectura puramente neuronal sin búsqueda tiene una limitación importante cuando se enfrenta a problemas tácticos que requieren razonamiento combinatorio preciso.

La existencia de sistemas eficaces que combinan redes de valor y política con búsqueda ofrece evidencia de la utilidad de esta complementariedad, pero no demuestra que toda arquitectura híbrida supere a cualquier sistema neuronal directo.

El ajedrez presenta una dificultad adicional: muchas posiciones permiten obtener tablas mediante juego correcto.

La recompensa:

$$z=0$$

es idéntica tanto para una posición completamente equilibrada como para una posición materialmente desfavorable en la que existe una defensa forzada que preserva las tablas.

Desde el punto de vista del resultado teórico, ambas pueden tener el mismo valor.

Pero desde una perspectiva práctica, las posiciones pueden ser muy diferentes.

Además, si el autojuego contiene muchas partidas que terminan en tablas, la red puede recibir una gran cantidad de objetivos cercanos a cero.

Esto puede dificultar la discriminación de ventajas pequeñas y reducir la presión de aprendizaje para encontrar estrategias ganadoras.

Una cabeza WDL permite distinguir probabilidades de victoria, tablas y derrota, pero no resuelve automáticamente la falta de información sobre la calidad táctica de una posición.

En muchas aplicaciones de aprendizaje por refuerzo se utiliza:

$$0<\gamma<1$$

porque ese descuento proporciona propiedades matemáticas convenientes.

Para operadores Bellman estándar, el descuento puede hacer que el operador sea contractivo en la norma supremo:

$$| TV- TW|_\infty \leq \gamma|V-W|_\infty$$

En particular, si:

$$\gamma<1$$

la contracción facilita ciertos resultados de existencia, unicidad y convergencia en formulaciones tabulares exactas.

La propiedad puede extenderse al operador adversarial de máximo y mínimo bajo supuestos adecuados.

Pero en ajedrez suele interesar:

$$\gamma=1$$

porque el objetivo es ganar, independientemente del tiempo que requiera conseguirlo.

Con $$\gamma=1$$, ya no se dispone de la contracción estricta basada únicamente en el descuento.

En juegos episódicos finitos o adecuadamente terminantes pueden existir otros argumentos que garanticen una solución, pero no deben confundirse con la contracción descontada.

En particular, si se permiten ciclos sin condiciones terminales adecuadas, la formulación puede resultar incompleta.

Este es un compromiso matemático real: elegir un descuento puede facilitar el tratamiento numérico, pero introduce preferencias temporales que no estaban presentes en el objetivo original.

Este problema merece especial atención.

Supongamos que una red obtiene un residuo Bellman pequeño:

$$\epsilon_B(s)= V_\theta(s)-( TV_\theta)(s)$$

y que:

$$|\epsilon_B(s)|\approx0$$

para las posiciones observadas durante el entrenamiento.

Esto indica consistencia local con las predicciones utilizadas.

Pero no demuestra que:

$$V_\theta(s)\approx V^*(s)$$

para todas las posiciones relevantes.

Con $$\gamma<1$$, en un modelo tabular exacto y cuando el residuo está acotado uniformemente sobre todo el espacio de estados, puede obtenerse una relación del tipo:

$$\boxed{ |V-V^*|_\infty \leq \frac{|V- TV|_\infty }{ 1-\gamma } }$$

Esta cota requiere las hipótesis de contracción y control uniforme del residuo.

No puede aplicarse directamente al error medio observado en un pequeño conjunto de posiciones de entrenamiento.

Cuando $\gamma=1$, la cota anterior deja de ser útil, porque el denominador se anula.

Por lo tanto, un error Bellman pequeño medido sobre partidas de autojuego no certifica por sí mismo que la política aprendida juegue bien al ajedrez.

En la propuesta de Bellman de un paso, para obtener:

$$y_V(s)=\max_a\hat Q(s,a)$$

es necesario evaluar los estados sucesores de todas las jugadas legales.

Si una posición dispone de $b$movimientos:

$$N_{\text{eval}}\approx b$$

por cada posición de entrenamiento.

Si se procesan $N$posiciones:

$$N_{\text{eval,total}}\approx Nb$$

Para:

$$N=10^7,\qquad b=35$$

se necesitarían aproximadamente:

$$3,5\times10^8$$

evaluaciones de posiciones sucesoras.

Esto no incluye el costo de generar partidas, calcular gradientes, almacenar experiencias ni evaluar nuevos modelos.

Por lo tanto, aun sin búsqueda profunda, el entrenamiento puede ser costoso.

Una política que evalúa directamente todos los movimientos en una única pasada puede reducir parte de ese costo, pero también cambia las características del modelo y de sus objetivos de aprendizaje.

## Comparación con otros enfoques de aprendizaje y búsqueda

| Enfoque                        | Principal ventaja                                                    | Principal dificultad                                      |
| ------------------------------ | -------------------------------------------------------------------- | --------------------------------------------------------- |
| Bellman + red de valor         | Aprende una estimación reutilizable de posiciones                    | Objetivos autoestimados y propagación de errores          |
| Deep Q-Learning                | Aprende valores directamente para acciones                           | Estabilidad, espacio de acciones y cambio de perspectiva  |
| Actor-Critic                   | Aprende conjuntamente política y valor                               | Varianza, errores del Critic y no estacionariedad         |
| Monte Carlo desde partidas     | Utiliza resultados finales observados                                | Recompensas escasas y alta varianza                       |
| Red + MCTS                     | Combina aprendizaje y exploración de consecuencias                   | Alto costo de búsqueda y entrenamiento                    |
| Alfa-Beta + evaluador neuronal | Verifica tácticamente consecuencias y utiliza un evaluador aprendido | Necesita una búsqueda eficiente y una evaluación adecuada |

No existe una superioridad universal entre estas alternativas.

El resultado depende de los recursos disponibles, la arquitectura de la red, las características del hardware, el costo de evaluación y los objetivos de investigación.

Un aspecto especialmente interesante es que la red Bellman puede utilizarse como evaluador de otro algoritmo de búsqueda.

No resulta obligatorio elegir entre aprender una función de valor y ejecutar Minimax.

Por ejemplo:

$$V_\theta(s)$$

puede actuar como evaluación de hoja de un árbol Alfa-Beta.

La búsqueda puede corregir algunas decisiones tácticamente equivocadas que la red tomaría de forma aislada.

También es posible emplear los valores Bellman para entrenar una política que ordene las jugadas antes de la búsqueda.

Esta combinación permite separar dos problemas:

- Aprender patrones generales de valoración.
- Verificar consecuencias concretas de movimientos.

Para investigar seriamente la viabilidad de utilizar Bellman en ajedrez, hay diseñar una implementación con controles que permitan distinguir la mejora real del aprendizaje de los efectos provocados por una búsqueda adicional.

Una comparación razonable utilizaría cuatro agentes:

| Agente | Arquitectura |
|:----: | :--------------------------------:|
| A      | Red de valor entrenada mediante Bellman TD                          |
| B      | Red de política y valor entrenada mediante Actor-Critic             |
| C      | Red de política y valor entrenada con resultados finales y búsqueda |
| D      | Alfa-Beta con evaluador clásico de referencia                       |

También convendría incluir un agente aleatorio legal como control inicial.

Para una comparación equilibrada, los agentes neuronales deberían utilizar capacidades semejantes y, cuando sea posible, presupuestos de entrenamiento comparables.

No sería suficiente medir solamente la pérdida de entrenamiento.

Se deberían registrar:

Error de valor:

$$MSE= \frac1N \sum_{i=1}^N (V_\theta(s_i)-z_i)^2$$

Error Bellman:

$$BE= \frac1N \sum_{i=1}^N \left[ V_\theta(s_i)-( TV_{\bar\theta})(s_i) \right]^2$$

Calidad de política: porcentaje de coincidencia con jugadas de referencia, cuando existan, o medidas de concordancia entre distribuciones de política.

Rendimiento competitivo: resultados de partidas contra adversarios fijos y variados, con colores alternados y controles de tiempo definidos.

Eficiencia computacional: tiempo de entrenamiento, inferencias por segundo, memoria utilizada y costo por jugada.

Generalización: desempeño sobre posiciones no observadas durante el entrenamiento y problemas tácticos seleccionados.

Los resultados de autojuego contra la misma versión del agente no serían suficientes para demostrar una mejora general de fuerza.

Una comparación particularmente informativa consistiría en evaluar el mismo modelo neuronal bajo tres condiciones:

1. Selección directa de la jugada con la política aprendida.
2. Evaluación Bellman de un paso sobre todos los sucesores legales.
3. Búsqueda Alfa-Beta de profundidad fija utilizando la misma red de valor.

Así podría determinarse hasta qué punto la capacidad adquirida reside en la red y hasta qué punto depende de la búsqueda.

También permitiría medir la relación entre el costo de realizar más inferencias neuronales y el beneficio obtenido por explorar más profundamente.

## Conclusión

La ecuación de Bellman ofrece una formulación rigurosa para describir cómo debería relacionarse el valor de una posición de ajedrez con los valores de las posiciones que pueden alcanzarse mediante sus jugadas legales.

Desde la perspectiva del jugador activo, su formulación adversarial fundamental es:

$$\boxed{ V^*(s)= \max_{a\in A(s)} \left[ -\gamma V^*(T(s,a)) \right]}$$

para movimientos no terminales con recompensa inmediata nula, utilizando las condiciones de frontera apropiadas para los resultados finales.

El aprendizaje profundo propone aproximar esa función mediante:

$$\boxed{ V_\theta(s)\approx V^*(s) }$$

y aprender una política:

$$\boxed{ \pi_\phi(a\mid s) }$$

capaz de seleccionar las jugadas con mayor valor estimado.

El entrenamiento ajusta los parámetros neuronales utilizando errores de predicción, relaciones Bellman, resultados finales de partidas y eventualmente información producida por una búsqueda.

En términos conceptuales, el aprendizaje intenta trasladar parte del trabajo de exploración hacia una función de evaluación generalizable: en lugar de resolver nuevamente desde cero cada posición, la red aprende regularidades a partir de experiencias anteriores.

Sin embargo, esta transferencia plantea una dificultad fundamental.

La ecuación de Bellman proporciona una condición de consistencia entre valores, pero no proporciona por sí misma valores correctos ni garantiza que una red neuronal entrenada con experiencias parciales converja al juego óptimo.

En ajedrez, los principales obstáculos son la escasez de recompensas, los enormes espacios de estados y acciones, la no estacionariedad del autojuego, los errores que se retroalimentan mediante bootstrapping y la necesidad de detectar secuencias tácticas precisas.

Por estas razones, una arquitectura neuronal que aplique Bellman de manera directa puede constituir una línea de investigación valiosa, aunque no deba suponerse que necesariamente superará a los métodos basados en búsqueda.

La recomendación metodológica más sólida es separar experimentalmente tres capacidades: aprender el valor de las posiciones, aprender una política de movimientos y mejorar las decisiones mediante búsqueda.

Esa separación permitiría determinar qué conocimiento adquirió realmente la red neuronal, cuáles son las limitaciones de la ecuación de Bellman aproximada y cuánto contribuye cada componente a la fuerza ajedrecística del sistema.

1. Bellman, R. (1957). Dynamic Programming. Princeton University Press.
2. Sutton, R. S., & Barto, A. G. (2018). Reinforcement Learning: An Introduction. MIT Press. Especialmente los capítulos sobre programación dinámica, aprendizaje por diferencias temporales, aproximación de funciones y métodos de gradiente de política.
3. Watkins, C. J. C. H., & Dayan, P. (1992). Q-learning. Machine Learning, 8, 279–292.
4. Mnih, V., et al. (2015). Human-level control through deep reinforcement learning. Nature, 518, 529–533.
5. Silver, D., et al. (2018). [A general reinforcement learning algorithm that masters chess, shogi, and Go through self-play](https://doi.org/10.1126/science.aar6404?utm_source=chatgpt.com). Science, 362, 1140–1144.
6. Schrittwieser, J., et al. (2020). Mastering Atari, Go, Chess and Shogi by Planning with a Learned Model. Nature, 588, 604–609.
7. van Hasselt, H., Guez, A., & Silver, D. (2016). Deep Reinforcement Learning with Double Q-learning. Proceedings of AAAI.
8. Schulman, J., et al. (2017). Proximal Policy Optimization Algorithms. arXiv:1707.06347.
9. [Acquisition of chess knowledge in AlphaZero](https://pmc.ncbi.nlm.nih.gov/articles/PMC9704706/?utm_source=chatgpt.com). Estudio sobre el conocimiento ajedrecístico adquirido mediante redes de valor y política entrenadas con autojuego.

<!-- ============================================================ -->
<!-- CAP 05 - REDES NEURONALES                        -->
<!-- ============================================================ -->

<div class="chapter-cover">

<div class="chapter-number">
CAP 05
</div>

<hr class="chapter-rule">

<h1 class="chapter-title" id="cap05">
Redes neuronales
</h1>

<div class="chapter-description">
Arquitecturas y configuraciones de redes neuronales útiles en ajedrez.
</div>

<div class="chapter-image">
<img src="images/CAP05.jpg" alt="Redes Neuronales">
</div>

<div class="chapter-quote">
"El ajedrez es un problema de reconocimiento de patrones tanto como de cálculo; las redes neuronales permiten capturar esa intuición posicional sin depender de características diseñadas a mano por humanos" Matthew Lai (creador de Giraffe, 2015 — pionero de redes neuronales profundas en ajedrez)
</div>

<div class="chapter-author">
Dr. Pedro E. Colla
</div>

<hr class="chapter-footer">

</div>

<!-- ============================================================ -->
<!-- FIN PORTADA CAP 05 - REDES NEURONALES                   -->
<!-- ============================================================ -->

# CAP 05 Redes Neuronales

Las redes neuronales artificiales constituyen una familia de modelos matemáticos capaces de aprender relaciones entre variables a partir de ejemplos, experiencias o señales de realimentación.

Su característica principal es que, en lugar de programar explícitamente todas las reglas que permiten resolver un problema, se define una estructura de operaciones parametrizadas y un procedimiento que ajusta sus parámetros para aproximar el comportamiento deseado.

En términos generales, una red neuronal implementa una función:

$$\boxed{\hat y=f_\theta(x)}$$

donde:

- $x$ representa los datos de entrada.
- $\hat y$ representa la salida calculada.
- $f$ es una composición de transformaciones matemáticas.
- $\theta$ es el conjunto de parámetros ajustables, principalmente pesos y sesgos.

El aprendizaje consiste en determinar:

$$\boxed{\theta^*=\arg\min_\theta \mathcal L(\theta)}$$

donde $\mathcal L$ mide la discrepancia entre lo que produce la red y el comportamiento esperado.

La simplicidad de esta formulación es engañosa. En las redes modernas, $\theta$puede contener desde algunos cientos hasta miles de millones de parámetros. Además, la función $f_\theta$puede incluir operaciones lineales, no linealidades, convoluciones, mecanismos de atención, normalización, conexiones residuales y múltiples salidas especializadas.

En el ajedrez, las redes neuronales pueden desempeñar tres funciones diferentes:

1. Evaluación: estimar la calidad de una posición.
2. Política: asignar preferencias o probabilidades a las jugadas legales.
3. Representación: aprender características internas del tablero que permitan reconocer relaciones materiales, posicionales y tácticas.

Es importante distinguir la red del algoritmo de búsqueda. Una red puede evaluar posiciones sin elegir movimientos. Un motor de búsqueda puede seleccionar jugadas utilizando un evaluador neuronal, o puede utilizar una red que produzca directamente una política de juego.

El desarrollo histórico de las redes neuronales explica cómo se llegó a estas arquitecturas y por qué las técnicas modernas de entrenamiento son tan importantes como el diseño de las propias redes.


## Primeros antecedentes: McCulloch y Pitts (1943)

Uno de los primeros modelos matemáticos de neurona artificial fue propuesto por Warren McCulloch y Walter Pitts en 1943.

Su modelo representaba una neurona mediante una función lógica de umbral.

Sean las entradas:

$$x_1,x_2,\ldots,x_n$$

y los pesos asociados:

$$w_1,w_2,\ldots,w_n$$

La activación podía representarse conceptualmente mediante:

$$y= \begin{cases} 1 & \sum_i w_ix_i\geq\vartheta\\ 0 & \sum_i w_ix_i<\vartheta \end{cases}$$

donde $\vartheta$ es un umbral.

Este modelo permitió demostrar que combinaciones de neuronas formales podían representar operaciones lógicas.

Su principal limitación era que los parámetros no se aprendían automáticamente mediante un procedimiento general de entrenamiento. El modelo se utilizaba fundamentalmente para estudiar capacidades de cómputo y organización lógica.

## Donald Hebb y el aprendizaje asociativo (1949)

En 1949, Donald Hebb propuso una teoría de modificación de conexiones neuronales basada en la actividad conjunta.

Una versión matemática simplificada de la regla hebbiana es:

$$\boxed{\Delta w_{ij}=\eta x_i y_j}$$

donde:

- $x_i$ es la actividad presináptica.
- $y_j$ es la actividad postsináptica.
- $\eta$ es un coeficiente de aprendizaje.

La idea es que la correlación entre las actividades de dos unidades puede fortalecer su conexión.

El aprendizaje hebbiano no es equivalente al entrenamiento moderno mediante descenso por gradiente. No requiere necesariamente una función de pérdida global ni propaga errores desde la salida hacia capas anteriores.

Sin embargo, introdujo un principio fundamental: las conexiones pueden modificarse como consecuencia de la experiencia.

## El perceptrón de Rosenblatt (1957–1958)

<div style="text-align: center;">
  <img src="images/perceptron.jpeg" alt="Perceptron de Rosenblatt" style="width: 400px; max-width: 100%;">
</div>

Frank Rosenblatt desarrolló el perceptrón, uno de los primeros modelos de clasificación con aprendizaje automático.

El perceptrón calcula:

$$z=w^\top x+b$$

y produce una clasificación binaria:

$$\hat y= \begin{cases} 1 & z\geq0\\\ 0 & z<0 \end{cases}$$

Su aprendizaje ajusta los pesos cuando se produce un error de clasificación:

$$\boxed{ w\leftarrow w+\eta(y-\hat y)x }$$

$$b\leftarrow b+\eta(y-\hat y)$$

El perceptrón tiene una propiedad matemática importante: si los ejemplos son linealmente separables y se cumplen las condiciones del algoritmo, el procedimiento converge a una solución separadora en un número finito de actualizaciones.

No obstante, su capacidad representacional es limitada.

Ejemplo: el problema XOR

Los puntos del XOR pertenecen a clases que no pueden separarse mediante una sola recta.

<div style="display: flex; justify-content: center;">

| $x_1$ | $x_2$ | XOR |
| :---: | :---: | :-: |
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

</div>

Dos clases aparecen en esquinas opuestas del espacio de entrada.

Para resolver XOR se necesita introducir una transformación no lineal, por ejemplo mediante una capa oculta.

La crítica a las limitaciones de los perceptrones de una sola capa se hizo especialmente conocida mediante el libro Perceptrons, publicado por Marvin Minsky y Seymour Papert en 1969.

El problema no era que las redes neuronales multicapa no pudieran resolver XOR, sino que faltaba un mecanismo general, eficiente y suficientemente difundido para aprender automáticamente sus representaciones internas.

## Redes multicapa y antecedentes del aprendizaje profundo

Durante las décadas de 1960 y 1970 se investigaron redes con varias capas, métodos de control óptimo y procedimientos de diferenciación automática.

Alexey Ivakhnenko y sus colaboradores desarrollaron sistemas de aprendizaje de múltiples capas basados en métodos inductivos, considerados antecedentes importantes del aprendizaje profundo.

Sin embargo, el entrenamiento de redes con múltiples capas ocultas seguía siendo difícil.

Los problemas principales eran:

- Ausencia de algoritmos de entrenamiento ampliamente difundidos.
- Capacidad computacional limitada.
- Escasez de grandes conjuntos de datos digitales.
- Dificultad para determinar cómo modificar los pesos de capas internas.
- Problemas numéricos derivados de funciones de activación y redes profundas.

La evolución posterior estuvo estrechamente relacionada con el desarrollo de la diferenciación automática en modo inverso, que se convertiría en el fundamento computacional de propagación reversa o *backpropagation*.

## Backpropagation

La historia de backpropagation requiere distinguir varios aportes que frecuentemente se atribuyen incorrectamente a un único inventor.

Principales hitos del método

1. Décadas de 1950–1960: control óptimo y cálculo de derivadas

   Investigaciones sobre condiciones de optimalidad, métodos adjuntos y aplicación de la regla de la cadena a sistemas de múltiples etapas.
2. 1970: Seppo Linnainmaa

   Desarrolló una formulación eficiente de diferenciación automática en modo inverso para secuencias de operaciones computacionales, sin presentarla originalmente como entrenamiento de redes neuronales.
3. 1974 y 1982: Paul Werbos

   Estudió la aplicación del cálculo de derivadas a sistemas adaptativos y desarrolló aplicaciones explícitas del procedimiento al entrenamiento de redes neuronales.
4. 1985: David Parker y Yann LeCun

   Desarrollaron independientemente trabajos relacionados con el aprendizaje mediante propagación de gradientes en redes multicapa.
5. 1986: David Rumelhart, Geoffrey Hinton y Ronald Williams

   Publicaron *Learning representations by back-propagating errors*, que demostró y popularizó la capacidad de aprender representaciones internas útiles mediante propagación de errores.

La publicación de 1986 fue decisiva para la difusión del procedimiento, pero no constituyó su primera formulación matemática. Sus antecedentes en diferenciación automática y entrenamiento de sistemas adaptativos son anteriores.


## Conceptos y tipos de redes

Una red neuronal artificial es un modelo computacional parametrizado que transforma datos de entrada en representaciones intermedias y resultados de salida. Su comportamiento no queda determinado solamente por el número de neuronas o capas, sino por la conectividad entre ellas, las operaciones que realizan, la representación de los datos y el criterio empleado durante el aprendizaje.

La figura de referencia presenta ocho familias: redes densas de propagación hacia adelante (MLP), redes convolucionales (CNN), redes recurrentes (RNN), redes de memoria de largo y corto plazo (LSTM), unidades recurrentes con compuertas (GRU), autoencoders, redes generativas antagónicas (GAN) y Transformers. La figura es un esquema ilustrativo, no una especificación completa: las dimensiones y valores numéricos que contiene corresponden a ejemplos particulares. Las ecuaciones, aplicaciones y criterios de entrenamiento de este documento amplían esa figura con la formulación estándar de cada familia.

<div style="text-align: center;">
  <img src="images/NN_Arquitecturas.png" alt="Arquitecturas típicas de redes neurales" style="width: 400px; max-width: 100%;">
</div>

Esta clasificación persigue un enfoque práctico con cierta pérdida de rigor. LSTM y GRU son clases de RNN; un autoencoder puede construirse con MLP, CNN o Transformers; y una GAN puede utilizar CNN en su generador y discriminador. El Transformer, además, contiene bloques de redes densas. 

En lineas generales una neurona recibe un vector $x\in\mathbb{R}^{d}$, aplica una transformación afín y luego una función de activación:

$$
z=\sum_{i=1}^{d}w_ix_i+b=w^Tx+b,\qquad a=\phi(z).
$$

Los pesos $w$ y el sesgo $b$ son parámetros aprendibles. La activación $\phi$ introduce, habitualmente, una no linealidad. Para una capa completa con $m$ neuronas:

$$
a=\phi(Wx+b),\qquad W\in\mathbb{R}^{m\times d},\quad b\in\mathbb{R}^{m}.
$$

Algunas funciones frecuentes son:

| Función | Expresión | Uso típico |
|---|---|---|
| Identidad | $\phi(z)=z$ | Salida de regresión |
| ReLU | $\max(0,z)$ | Capas ocultas de MLP y CNN |
| Sigmoide | $\sigma(z)=1/(1+e^{-z})$ | Probabilidades binarias y compuertas |
| Tangente hiperbólica | $\tanh(z)$ | Estados recurrentes y candidatos de memoria |
| GELU | $z\Phi(z)$, con $\Phi$ la CDF normal estándar | Bloques densos de Transformers |
| Softmax | $p_i=e^{z_i}/\sum_j e^{z_j}$ | Distribución sobre clases mutuamente excluyentes |

La composición de capas lineales sin activaciones no lineales equivale a una sola transformación afín; aumentar la profundidad en ese caso no incrementa la clase de funciones representables.

#### Función de pérdida y optimización

Sea $f_\theta$ una red con parámetros $\theta$ y un conjunto de entrenamiento $\mathcal D=\{(x_i,y_i)\}_{i=1}^N$. En aprendizaje supervisado, el problema usual es:

$$
\theta^*=\arg\min_\theta\left[\frac{1}{N}\sum_{i=1}^N\ell(f_\theta(x_i),y_i)+\lambda R(\theta)\right].
$$

$\ell$ cuantifica la discrepancia entre predicción y objetivo; $R$ representa una penalización opcional. En aprendizaje autosupervisado los objetivos se construyen a partir de los datos; en una GAN existen dos objetivos acoplados, y no una única pérdida convencional minimizada por ambos participantes.

| Pérdida | Formulación (por ejemplo o conjunto indicado) | Aplicación |
|---|---|---|
| MSE | $\frac{1}{N}\sum_i(y_i-\hat y_i)^2$ | Regresión, reconstrucción continua |
| MAE | $\frac{1}{N}\sum_i\lvert y_i-\hat y_i\rvert$ | Regresión, mayor robustez frente a errores extremos que MSE |
| Entropía cruzada categórica | $-\sum_{k=1}^K y_k\log p_k$ | Clasificación multiclase, predicción de tokens |
| Entropía cruzada binaria | $-[y\log p+(1-y)\log(1-p)]$ | Clasificación binaria, discriminadores |
| Huber | $\frac12 e^2$ si $\lvert e\rvert\le\delta$; $\delta(\lvert e\rvert-\delta/2)$ en otro caso | Regresión robusta, con $e=\hat y-y$ |

Una métrica de evaluación no tiene por qué coincidir con la pérdida utilizada para optimizar. Por ejemplo, se puede entrenar un clasificador con entropía cruzada y medir exactitud, o entrenar una red de evaluación con MSE y reportar MAE en centipeones.

#### Retropropagación y ciclo de entrenamiento

La retropropagación (*backpropagation*) calcula las derivadas parciales de la pérdida mediante la regla de la cadena. Con descenso por gradiente, una actualización elemental es:

$$
\theta_{k+1}=\theta_k-\eta\nabla_\theta\mathcal L_{\mathcal B_k}(\theta_k),
$$

donde $\eta$ es la tasa de aprendizaje y $\mathcal B_k$ es el minibatch del paso $k$. Adam y AdamW utilizan estimaciones de momentos de los gradientes para adaptar las actualizaciones; AdamW incorpora decaimiento desacoplado de los pesos.

El ciclo incluye inicialización, propagación hacia adelante, cálculo de pérdida, retropropagación, actualización, validación y repetición. Una época corresponde a una pasada por el conjunto de entrenamiento (según el esquema de muestreo definido). Un checkpoint útil para reanudar entrenamiento incluye pesos, estado del optimizador, scheduler, contador de pasos y, cuando corresponda, estado de muestreo y generadores aleatorios.

La disminución de la pérdida de entrenamiento no garantiza generalización: deben utilizarse conjuntos independientes y evitar contaminación entre entrenamiento y evaluación. El criterio de parada puede combinar presupuesto de cómputo, pérdida de validación y métricas específicas del problema.


### Feedforward Neural Network / Multilayer Perceptron (MLP)

La red de propagación hacia adelante (*feedforward*) procesa los datos mediante un grafo dirigido sin ciclos. Un MLP convencional está formado por capas densas, en las que cada unidad recibe todas las salidas de la capa anterior. No posee memoria recurrente intrínseca ni un mecanismo específico para aprovechar la proximidad espacial de las entradas.

La figura muestra una entrada, dos capas ocultas densas y una salida, con ReLU en las capas intermedias y softmax en la salida. Esta última es apropiada para clasificación, pero no es una propiedad obligatoria de un MLP.

```text
Entrada x → Capa densa → Activación → Capa densa → Activación → Salida
```

Para $L$ capas, con $h^{(0)}=x$:

$$
z^{(l)}=W^{(l)}h^{(l-1)}+b^{(l)},\qquad
h^{(l)}=\phi_l(z^{(l)}),\quad l=1,\ldots,L.
$$

La predicción es $\hat y=h^{(L)}$. En clasificación multiclase suele aplicarse softmax a los logits de salida; en regresión se puede utilizar una salida lineal.

La cantidad de parámetros de una arquitectura con tamaños $n_0,\ldots,n_L$ es:

$$
P=\sum_{l=1}^{L}(n_{l-1}n_l+n_l).
$$

Por ejemplo, una red $768\rightarrow128\rightarrow1$ posee $768\cdot128+128+128+1=98\,561$ parámetros. El coste de una inferencia densa es del orden de $\sum_l n_{l-1}n_l$ operaciones de multiplicación y acumulación, sin contar activaciones.

El entrenamiento tiene en cuenta los siguientes factores

- Clasificación: entropía cruzada, con etiquetas de clase como objetivos.
- Regresión: MSE, MAE o Huber, según la distribución de errores y el objetivo físico.
- Optimización: SGD, Adam o AdamW con backpropagation convencional.
- Regularización: weight decay, dropout, normalización cuando sea apropiada y selección de capacidad basada en validación.

Para una red densa, las derivadas locales de una capa pueden expresarse como $\partial\mathcal L/\partial W^{(l)}=\delta^{(l)}(h^{(l-1)})^T$, donde $\delta^{(l)}=\partial\mathcal L/\partial z^{(l)}$. Esto permite calcular eficientemente los gradientes mediante multiplicaciones matriciales.

### Aplicaciones

Predicción de variables continuas, clasificación de datos tabulares, aproximación de funciones físicas, estimación de estados de sistemas, reconocimiento simple de patrones y evaluación de posiciones de ajedrez representadas mediante características numéricas.

Es una arquitectura sencilla, paralelizable y adecuada para despliegue en hardware limitado cuando se dimensiona correctamente. Puede aproximar funciones continuas sobre dominios compactos bajo las hipótesis del teorema de aproximación universal; ese resultado de existencia no garantiza que una red pequeña pueda aprender cualquier función ni que generalice.

El número de parámetros puede crecer rápidamente con la dimensión de entrada. En imágenes o secuencias largas, una red densa no explota por sí sola estructura espacial o temporal y puede requerir más datos que una arquitectura con sesgos inductivos adecuados.

En PyTorch, sus componentes básicos son `nn.Linear`, `nn.ReLU` y `nn.Sequential`.


### Convolutional Neural Network (CNN)

Una CNN aplica filtros aprendibles a regiones locales de una entrada estructurada. En una imagen, los filtros se desplazan sobre posiciones espaciales y producen mapas de características. La misma colección de pesos se reutiliza en todas las posiciones, como indica la figura con el filtro compartido de $3\times3$ aplicado sobre una entrada de $5\times5$.

```text
Imagen → Convolución → Activación → [Pooling] → Más bloques → Cabezal de salida
```

El pooling es opcional; también se pueden usar convoluciones con stride para reducir resolución. Las primeras capas suelen aprender patrones locales, mientras capas sucesivas combinan esos patrones en representaciones de mayor campo receptivo.

Para una entrada $X\in\mathbb R^{C_{in}\times H\times W}$ y filtros $K\in\mathbb R^{C_{out}\times C_{in}\times k_h\times k_w}$, la operación convencional de las bibliotecas de deep learning es una correlación cruzada (denominada convolución):

$$
Y_{o,i,j}=b_o+\sum_{c=1}^{C_{in}}\sum_{u=0}^{k_h-1}\sum_{v=0}^{k_w-1}
K_{o,c,u,v}X_{c,\,is_h+ud_h-p_h,\,js_w+vd_w-p_w}.
$$

Aquí $s$ es el stride, $p$ el padding, $d$ la dilatación y se supone padding con ceros fuera del dominio. La altura de salida es:

$$
H_{out}=\left\lfloor\frac{H+2p_h-d_h(k_h-1)-1}{s_h}+1\right\rfloor.
$$

El ancho se calcula análogamente. Para una entrada $5\times5$, filtro $3\times3$, stride 1, dilatación 1 y sin padding se obtiene una salida $3\times3$.

Una capa convolucional convencional tiene:

$$
P=C_{out}(C_{in}k_hk_w+1)
$$

parámetros, con un sesgo por filtro. Por ejemplo, una capa de 32 filtros $3\times3$ sobre una imagen RGB tiene $32(3\cdot9+1)=896$ parámetros, independientemente del tamaño espacial de la imagen. Su coste aproximado es $H_{out}W_{out}C_{out}C_{in}k_hk_w$ multiplicaciones y acumulaciones.

Un filtro como el de la figura,

$$
K=\begin{bmatrix}1&0&-1\\1&0&-1\\1&0&-1\end{bmatrix},
$$

responde a diferencias de intensidad entre las columnas izquierda y derecha de una región. Si el parche de entrada es

$$
X=\begin{bmatrix}1&1&0\\1&1&0\\1&1&0\end{bmatrix},
$$

el producto elemento a elemento seguido de la suma da $3$. Un filtro aprendido no necesita tener coeficientes enteros ni corresponder a un detector de bordes interpretable.

#### Entrenamiento

El gradiente de cada filtro acumula las contribuciones de todas las posiciones donde se utilizó. Las pérdidas dependen de la tarea: entropía cruzada para clasificación, combinación de clasificación y localización para detección de objetos, Dice o entropía cruzada por píxel para segmentación, y MAE/MSE para regresión o reconstrucción.

La ampliación de datos (*data augmentation*) permite incorporar variaciones compatibles con la semántica del problema, como traslaciones, recortes o rotaciones. No todas las transformaciones preservan la etiqueta de todas las tareas.

#### Aplicaciones y limitaciones

Visión artificial, diagnóstico por imágenes, detección de objetos, reconocimiento de audio sobre espectrogramas, procesamiento de señales unidimensionales y evaluación de tableros de ajedrez. La localidad y reutilización de filtros constituyen sesgos inductivos útiles para entradas con estructura espacial.

Las convoluciones presentan equivarianza a traslaciones bajo condiciones apropiadas de stride y bordes; esto no implica invariancia general de toda la red. Las relaciones globales pueden requerir numerosas capas, dilatación, pooling o atención. Variantes como convoluciones separables en profundidad permiten reducir cómputo.

En PyTorch: `nn.Conv1d`, `nn.Conv2d`, `nn.MaxPool2d` y módulos de normalización. Véase [2].


### Recurrent Neural Network (RNN)

Una RNN incorpora un estado que se propaga a través del tiempo o del orden de una secuencia. La salida depende de la entrada actual y de una representación de las entradas anteriores. La figura muestra una misma celda desplegada en tres instantes, con pesos compartidos: no son tres redes independientes.

```text
h0 ──→ [Celda] ──h1──→ [Celda] ──h2──→ [Celda] ──→ h3
          ↑                 ↑                 ↑
          x1                x2                x3
```

Sea $x_t\in\mathbb R^d$ la entrada, $h_t\in\mathbb R^h$ el estado oculto y $o_t$ la salida en el instante $t$:

$$
h_t=\tanh(W_{xh}x_t+W_{hh}h_{t-1}+b_h),
$$

$$
o_t=W_{hy}h_t+b_y,\qquad \hat y_t=g(o_t).
$$

El estado inicial $h_0$ puede fijarse a cero, aprenderse o provenir de una secuencia anterior si la aplicación lo permite. Una celda con un único vector de sesgos tiene $h(d+h+1)$ parámetros, sin contar el cabezal de salida.

Según el problema se puede emitir una predicción por instante (*many-to-many*) o utilizar solamente el estado final para clasificar una secuencia (*many-to-one*).

#### Entrenamiento: BPTT

La retropropagación a través del tiempo (*Backpropagation Through Time*, BPTT) despliega la recurrencia para calcular las contribuciones a los gradientes de los parámetros compartidos:

$$
\mathcal L=\sum_{t=1}^{T}\ell(\hat y_t,y_t).
$$

Las dependencias temporales incluyen productos de jacobianos:

$$
\frac{\partial h_t}{\partial h_k}=\prod_{j=t}^{k+1}\left[\operatorname{diag}(1-h_j^2)W_{hh}\right],\qquad t>k,
$$

con los factores ordenados desde $j=t$ hasta $k+1$. Si sus normas son persistentemente menores que uno, los gradientes pueden desvanecerse; si crecen, pueden explotar. El clipping de gradientes ayuda a controlar la explosión, pero no resuelve el desvanecimiento.

El BPTT truncado limita el número de pasos retropropagados, reduciendo memoria y cómputo a costa de restringir el alcance del gradiente.

#### Aplicaciones y limitaciones

Procesamiento de series temporales, predicción secuencial, reconocimiento de voz, análisis de señales y modelos históricos de lenguaje. Una RNN causal puede procesar cada nuevo dato sin volver a computar toda la secuencia, manteniendo un estado de tamaño fijo. Sin embargo, los pasos temporales dependen unos de otros y no pueden paralelizarse completamente.

La dificultad para aprender relaciones distantes motivó arquitecturas recurrentes con compuertas, como LSTM y GRU. Una RNN bidireccional utiliza contexto en ambos sentidos y es adecuada para secuencias completas, pero no para predicción causal en tiempo real si requiere observaciones futuras.

En PyTorch: `nn.RNN`.


### Long Short-Term Memory (LSTM)

LSTM es una arquitectura recurrente introducida para facilitar el aprendizaje de dependencias temporales extendidas [3]. Su formulación moderna utiliza un estado de memoria $c_t$, un estado oculto $h_t$ y tres compuertas que controlan qué se olvida, qué se incorpora y qué se expone a la salida. La compuerta de olvido de las variantes modernas se añadió después de la propuesta original de 1997.

La figura ilustra la actualización aditiva de la memoria: una parte del estado anterior se conserva mediante una multiplicación y se suma información nueva. Las compuertas no son decisiones binarias, sino vectores de valores continuos entre 0 y 1.

Con $[x_t;h_{t-1}]$ como concatenación de entrada y estado anterior, una celda LSTM convencional sin conexiones peephole se define mediante:

$$
f_t=\sigma(W_f[x_t;h_{t-1}]+b_f),
$$

$$
i_t=\sigma(W_i[x_t;h_{t-1}]+b_i),
$$

$$
\tilde c_t=\tanh(W_c[x_t;h_{t-1}]+b_c),
$$

$$
o_t=\sigma(W_o[x_t;h_{t-1}]+b_o),
$$

$$
c_t=f_t\odot c_{t-1}+i_t\odot\tilde c_t,
$$

$$
h_t=o_t\odot\tanh(c_t).
$$

$\odot$ representa multiplicación elemento a elemento. Los vectores de compuertas y memoria tienen dimensión $h$.

| Componente | Función |
|---|---|
| $f_t$ (*forget gate*) | Determina cuánto conservar de la memoria anterior |
| $i_t$ (*input gate*) | Regula cuánto incorporar del candidato |
| $\tilde c_t$ | Información nueva candidata |
| $c_t$ | Memoria interna acumulada |
| $o_t$ (*output gate*) | Regula la exposición de la memoria al estado oculto |
| $h_t$ | Estado visible y recurrente |

Por ejemplo, si $c_{t-1}=1.17$, $f_t=0.66$, $i_t=0.43$ y $\tilde c_t=-0.48$, como sugiere el esquema de la imagen, resulta $c_t=0.66(1.17)+0.43(-0.48)=0.5658$. Con $o_t=0.45$, $h_t\approx0.2305$. Los valores son un ejemplo escalar, no una LSTM completa.

#### Memoria y gradientes

A lo largo del camino directo de la memoria, manteniendo fijas las compuertas en la derivación local:

$$
\left.\frac{\partial c_t}{\partial c_{t-1}}\right|_{\mathrm{directo}}=\operatorname{diag}(f_t).
$$

Cuando $f_t$ se aproxima a uno, el gradiente por ese camino puede conservarse durante muchos pasos. Esto facilita, pero no garantiza, el aprendizaje de dependencias largas. Existen también caminos indirectos a través del estado oculto y las compuertas.

Con un único vector de sesgos por transformación, una celda tiene $4h(d+h+1)$ parámetros. Implementaciones con sesgos separados para entrada y recurrencia, como PyTorch, poseen $4h(d+h+2)$ parámetros por dirección y capa sin proyecciones.

#### Entrenamiento y aplicaciones

Se utiliza BPTT, con pérdidas determinadas por la tarea: MSE/MAE para pronóstico, entropía cruzada para clasificación de secuencias o predicción de tokens, etc. Son frecuentes Adam, clipping de gradientes y regularización. Debe definirse de manera explícita cuándo reiniciar el estado entre secuencias.

Aplicaciones: series temporales industriales y meteorológicas, reconocimiento de voz, sensores, detección de anomalías y modelado de secuencias. En un sistema financiero puede estimar retornos o características futuras, pero no garantiza una capacidad de predicción útil; la evaluación debe ser temporal y fuera de muestra.

Las LSTM son más costosas que las RNN simples y requieren mantener dos estados. Conservan la restricción de cálculo secuencial. En PyTorch: `nn.LSTM`.


### Gated Recurrent Unit (GRU)


Una GRU es una unidad recurrente con compuertas, introducida en 2014 en el contexto de traducción automática [4]. Simplifica el mecanismo de LSTM al utilizar un único estado recurrente y dos compuertas: actualización y reinicio. No tiene un estado de celda separado ni una compuerta de salida independiente.

Una convención habitual, compatible con la mezcla de estados de la figura, es:

$$
z_t=\sigma(W_zx_t+U_zh_{t-1}+b_z),
$$

$$
r_t=\sigma(W_rx_t+U_rh_{t-1}+b_r),
$$

$$
\tilde h_t=\tanh(W_nx_t+U_n(r_t\odot h_{t-1})+b_n),
$$

$$
h_t=z_t\odot h_{t-1}+(1-z_t)\odot\tilde h_t.
$$

La compuerta $r_t$ controla la influencia del pasado sobre el estado candidato. La compuerta $z_t$ mezcla el estado previo con el nuevo candidato. Con esta convención, $z_t\approx1$ favorece conservar el estado anterior.

En la figura, para un ejemplo escalar con $h_{t-1}=0.32$, $z_t=0.41$ y $\tilde h_t=0.85$, la mezcla produce $0.41\cdot0.32+0.59\cdot0.85=0.6327$. Algunas referencias definen la compuerta de actualización con la convención complementaria. PyTorch también modifica la ubicación de la compuerta de reinicio dentro de la transformación recurrente del candidato; no deben confundirse estas variantes al transferir pesos entre implementaciones.

#### Comparación de parámetros

Con dimensión de entrada $d$ y estado oculto $h$, bajo la convención de un sesgo por transformación:

$$
P_{RNN}=h(d+h+1),\quad P_{GRU}=3h(d+h+1),\quad P_{LSTM}=4h(d+h+1).
$$

Para $d=64$, $h=128$, sin cabezales:

| Celda | Parámetros |
|---|---:|
| RNN | 24 704 |
| GRU | 74 112 |
| LSTM | 98 816 |

La GRU tiene un 25 % menos parámetros de celda que la LSTM en esta comparación, no necesariamente un 25 % menos de latencia real. El hardware y los kernels disponibles también determinan el rendimiento.

#### Entrenamiento, aplicaciones y limitaciones

BPTT, optimizadores adaptativos, clipping y pérdidas específicas de la tarea. Es atractiva para modelos de señales y secuencias en dispositivos con recursos limitados, predicción temporal y procesamiento en streaming. Su menor complejidad puede mejorar la eficiencia, pero no establece una superioridad universal sobre LSTM; ambas deben compararse empíricamente con presupuestos de parámetros y datos equivalentes.

En PyTorch: `nn.GRU` [5].


### Autoencoder (AE)

Un autoencoder aprende a codificar una entrada en una representación latente y reconstruirla. Consta de un codificador (*encoder*) y un decodificador (*decoder*). En la figura aparece un cuello de botella de dos dimensiones y una reconstrucción de la entrada, junto con un valor de MSE.

```text
Entrada x → Encoder → Código latente z → Decoder → Reconstrucción x̂
```

Un cuello de botella de dimensión reducida es una manera de impedir una copia trivial. Otras variantes utilizan restricciones de esparsidad, corrupción de la entrada o regularización probabilística. La red puede estar construida mediante capas densas, convoluciones, recurrencia o atención.

$$
z=f_\theta(x),\qquad \hat x=g_\psi(z),
$$

$$
(\theta^*,\psi^*)=\arg\min_{\theta,\psi}\frac1N\sum_{i=1}^N\ell(x_i,g_\psi(f_\theta(x_i))).
$$

Si la entrada posee $d$ componentes continuas, una pérdida de reconstrucción común es:

$$
\ell_{rec}(x,\hat x)=\frac1d\sum_{j=1}^d(x_j-\hat x_j)^2.
$$

Una arquitectura $784\rightarrow128\rightarrow32\rightarrow128\rightarrow784$ aprende una representación de 32 componentes para vectores de 784 dimensiones. Esto reduce la dimensión por un factor de $24.5$, pero no necesariamente reduce el almacenamiento en esa misma proporción: depende de los tipos numéricos y de si se considera el coste del decodificador.

#### Criterio de entrenamiento y variantes

El objetivo se obtiene de los propios datos, sin etiquetas externas. MSE es apropiado para determinadas reconstrucciones continuas; MAE o pérdidas perceptuales pueden resultar más apropiadas en otras tareas. Para un *denoising autoencoder*, se genera una entrada corrupta $\tilde x$ y se intenta recuperar la entrada limpia $x$:

$$
\mathcal L_{DAE}=\mathbb E_{x,\tilde x}[\ell(x,g_\psi(f_\theta(\tilde x)))].
$$

Un autoencoder variacional (VAE) modela una distribución latente $q_\theta(z|x)$ y un decodificador probabilístico $p_\psi(x|z)$. Su objetivo estándar minimiza la ELBO negativa:

$$
\mathcal L_{VAE}=-\mathbb E_{q_\theta(z|x)}[\log p_\psi(x|z)]
+D_{KL}(q_\theta(z|x)\Vert p(z)).
$$

El primer término penaliza la reconstrucción improbable y el segundo aproxima la distribución posterior a un prior, frecuentemente $\mathcal N(0,I)$. A diferencia de un AE ordinario, esto proporciona un mecanismo explícito para muestrear códigos desde el prior y generar nuevas muestras.

#### Aplicaciones y limitaciones

Reducción de dimensionalidad, compresión con pérdida, eliminación de ruido, extracción de características, aprendizaje de representaciones y detección de anomalías. En esta última, se puede entrenar sobre ejemplos normales y utilizar el error de reconstrucción como score de anomalía; el umbral requiere calibración, y algunas anomalías pueden reconstruirse bien.

Una reconstrucción de alta calidad no garantiza que el espacio latente represente variables semánticas relevantes. Un modelo excesivamente capaz puede aprender una identidad poco útil. Un autoencoder lineal subcompleto con MSE puede recuperar un subespacio principal bajo hipótesis apropiadas, aunque sus coordenadas latentes no tienen por qué coincidir con los componentes individuales de PCA.

En PyTorch se implementa con dos módulos `nn.Module` (encoder y decoder) y una pérdida como `nn.MSELoss`. Véase [1], capítulo 14.

### Generative Adversarial Network (GAN)

Una GAN es un sistema de aprendizaje generativo en el cual dos redes compiten: el generador $G$ produce muestras artificiales y el discriminador $D$ intenta distinguirlas de muestras reales. El generador aprende indirectamente a través de la señal de error del discriminador. Esta formulación fue presentada en 2014 [6].

```text
Ruido z → Generador G → Muestra artificial ┐
                                           ├→ Discriminador D → Real / artificial
Datos reales ──────────────────────────────┘
```

La figura muestra específicamente una fase de entrenamiento del generador con el discriminador fijo, es decir, sin actualizar los parámetros de este último. Aun así, el gradiente debe atravesar sus operaciones para llegar al generador.

Sea $x\sim p_{data}$ una muestra real, $z\sim p_z$ un vector de ruido y $G_\theta(z)$ una muestra generada. El objetivo original es un problema minimax:

$$
\min_G\max_D V(D,G)=\mathbb E_{x\sim p_{data}}[\log D(x)]
+\mathbb E_{z\sim p_z}[\log(1-D(G(z)))].
$$

Aquí $D(x)$ representa la probabilidad de que la entrada sea real en la GAN clásica. En el caso ideal de capacidad suficiente, para un generador fijo, el discriminador óptimo es:

$$
D^*(x)=\frac{p_{data}(x)}{p_{data}(x)+p_g(x)},
$$

donde $p_g$ es la distribución inducida por el generador. En el equilibrio ideal $p_g=p_{data}$, y $D^*(x)=1/2$ donde esas distribuciones tienen densidad positiva. Una salida de 0.5 por sí sola no demuestra que una GAN haya aprendido correctamente.

### Entrenamiento alternado

En la práctica se suele minimizar la pérdida del discriminador:

$$
\mathcal L_D=-\mathbb E_x[\log D(x)]-\mathbb E_z[\log(1-D(G(z)))],
$$

y una pérdida no saturante para el generador:

$$
\mathcal L_G=-\mathbb E_z[\log D(G(z))].
$$

Se alternan actualizaciones de $D$ con muestras reales y generadas (estas últimas desacopladas del gradiente de $G$), y actualizaciones de $G$ mediante el discriminador con sus parámetros fijos. Se usan habitualmente dos optimizadores y se monitoriza el equilibrio entre ambas redes. En implementaciones numéricas es preferible trabajar con logits y pérdidas estables como `BCEWithLogitsLoss` cuando corresponda.

### Aplicaciones y limitaciones

Generación de imágenes y señales, traducción imagen a imagen, superresolución, simulación de datos sintéticos y tareas de restauración. Las GAN condicionales agregan una variable de control, por ejemplo una clase o una imagen de entrada.

Su entrenamiento puede ser inestable y experimentar *mode collapse*, donde el generador produce poca diversidad a pesar de engañar al discriminador. No basta con reportar la pérdida de entrenamiento; se necesitan métricas de calidad y diversidad (por ejemplo FID para imágenes, con sus propias limitaciones), inspección de muestras y controles de memorización.

Las GAN no representan necesariamente una densidad explícita evaluable. Variantes como Wasserstein GAN reformulan la señal de entrenamiento. Los modelos de difusión son otra familia generativa, no una subclase de GAN.

En PyTorch se suelen definir dos módulos `nn.Module`, con optimizadores independientes.

### Transformer

El Transformer, presentado en 2017 [7], utiliza atención para calcular relaciones entre elementos de una secuencia sin recurrencia temporal convencional. La figura muestra un encoder simplificado de una cabeza: embeddings con posición, atención, conexiones residuales y LayerNorm, seguidos de una red feedforward compartida entre posiciones.

Existen tres configuraciones principales: **encoder-only** (representaciones contextuales, clasificación y extracción), **decoder-only** (generación autoregresiva, como GPT) y **encoder-decoder** (transformación de una secuencia en otra, por ejemplo traducción). En un decoder-only la autoatención se enmascara causalmente; el encoder de la figura no representa por sí mismo esa arquitectura generativa.

Una secuencia se transforma en $T$ tokens. Cada token se mapea a un vector de dimensión $d_{model}$ mediante una tabla de embeddings $E$:

$$
x_t=E[s_t]+p_t,
$$

donde $s_t$ es el identificador del token y $p_t$ una representación posicional aditiva. Existen alternativas que incorporan la posición directamente en la atención, como RoPE, por lo que la suma anterior no es universal.

La entrada del bloque es $X\in\mathbb R^{T\times d_{model}}$.

#### Autoatención: Query, Key y Value

Se calculan tres proyecciones lineales:

$$
Q=XW_Q,\qquad K=XW_K,\qquad V=XW_V.
$$

$Q$ representa las consultas, $K$ las claves que se comparan con ellas y $V$ la información que se agrega. Si $Q,K\in\mathbb R^{T\times d_k}$ y $V\in\mathbb R^{T\times d_v}$, la atención escalada es:

$$
A=\operatorname{softmax}_{\mathrm{fila}}\left(\frac{QK^T}{\sqrt{d_k}}+M\right),\qquad
\operatorname{Attention}(Q,K,V)=AV.
$$

$M$ es una máscara opcional. En un decoder causal, $M_{ij}=-\infty$ si $j>i$, y cero en las posiciones permitidas. Así ningún token puede consultar tokens futuros. El divisor $\sqrt{d_k}$ modera la escala de los productos internos.

Ejemplo: una fila de logits $[2,1,0]$ produce pesos softmax aproximadamente $[0.665,0.245,0.090]$. La salida de esa posición es la suma ponderada $0.665v_1+0.245v_2+0.090v_3$. Los pesos de atención no constituyen por sí solos una explicación causal de las decisiones de la red.

#### Atención multicabeza y red feedforward

Con $H$ cabezas, cada una utiliza proyecciones propias:

$$
\operatorname{MHA}(X)=\operatorname{Concat}(head_1,\ldots,head_H)W_O.
$$

Las cabezas permiten realizar diferentes combinaciones de la información. Una red feedforward aplicada independientemente a cada posición transforma sus características:

$$
\operatorname{FFN}(x)=W_2\phi(W_1x+b_1)+b_2.
$$

La arquitectura original usa conexiones residuales y normalización posterior (*post-norm*), como ilustra la figura:

$$
Y=\operatorname{LayerNorm}(X+\operatorname{MHA}(X)),
$$

$$
Z=\operatorname{LayerNorm}(Y+\operatorname{FFN}(Y)).
$$

Muchos modelos modernos utilizan pre-norm, RMSNorm, activaciones con compuertas y otras variantes. No todos los Transformers son idénticos al diseño original.

#### Entrenamiento de un modelo de lenguaje

Un decoder autoregresivo modela la distribución de una secuencia de tokens $s_1,\ldots,s_T$ mediante:

$$
p_\theta(s_1,\ldots,s_T)=\prod_{t=1}^{T}p_\theta(s_t|s_{<t}).
$$

El modelo se entrena habitualmente mediante predicción del próximo token, con entropía cruzada:

$$
\mathcal L=-\frac1N\sum_{t\in\mathcal I}\log p_\theta(s_t|s_{<t}),
$$

con $\mathcal I$ las posiciones objetivo válidas y $N=|\mathcal I|$. En entrenamiento, se conocen las secuencias de referencia y se pueden calcular muchas posiciones en paralelo con máscara causal (*teacher forcing*). Durante generación, se utiliza la distribución de salida para elegir un token, incorporarlo al contexto y repetir el procedimiento.

Si la pérdida es entropía cruzada promedio por token en nats, la perplejidad es:

$$
\operatorname{PPL}=e^{\mathcal L}.
$$

Una pérdida de 0.40 corresponde a una perplejidad de aproximadamente 1.492, siempre bajo esa definición. La comparación de perplejidad exige tokenización y protocolos compatibles; no equivale a exactitud ni mide directamente la corrección factual.

Un LLM puede entrenarse mediante preentrenamiento autosupervisado y ajustarse mediante SFT (*supervised fine-tuning*) sobre pares entrada-respuesta; en este último caso puede calcularse la pérdida solamente sobre los tokens de respuesta. Son etapas y objetivos de entrenamiento, no arquitecturas nuevas.

#### Coste computacional y parámetros

Para atención densa convencional, las operaciones que forman y aplican la matriz de atención escalan como $O(T^2d_{model})$ por capa. Las proyecciones escalan como $O(Td_{model}^2)$; la FFN como $O(Td_{model}d_{ff})$. Una implementación ingenua almacena una matriz de atención de tamaño $T^2$ por cabeza, aunque kernels eficientes pueden evitar materializarla completa.

Con proyecciones de atención de dimensión total $d=d_{model}$ y FFN convencional de ancho $d_{ff}$, los pesos principales por bloque son aproximadamente:

$$
P_{bloque}\approx 4d^2+2dd_{ff}.
$$

Por ejemplo, para $d=768$, $d_{ff}=3072$, son $7\,077\,888$ pesos por bloque, aproximadamente 84.9 millones para 12 bloques, sin contar embeddings, sesgos, normalizaciones ni cabezal final. Cambiar la FFN o el esquema de atención modifica este cálculo.

Durante inferencia autoregresiva, una caché de claves y valores (KV cache) evita recalcular las proyecciones de los tokens anteriores. Reduce cómputo redundante, pero consume memoria creciente con el contexto y no elimina la dependencia secuencial entre tokens generados.

#### Aplicaciones, entrenamiento y limitaciones

LLM, traducción automática, síntesis y comprensión de texto, visión (Vision Transformer), audio, series temporales, modelos multimodales y aprendizaje de secuencias de acciones. Las pérdidas se adaptan a cada objetivo: predicción causal, predicción de tokens enmascarados, clasificación, regresión, etc. AdamW, schedulers, warmup y clipping son herramientas comunes, no requisitos universales.

Sus principales limitaciones son el coste asociado a contextos largos, la necesidad de datos y recursos suficientes, y la dificultad de garantizar consistencia factual o restricciones simbólicas. En un modelo generador de jugadas de ajedrez, por ejemplo, una distribución de tokens plausible no garantiza una jugada legal ni óptima; son necesarias validación de legalidad y evaluación específica.

En PyTorch: `nn.MultiheadAttention`, `nn.TransformerEncoderLayer`, `nn.TransformerDecoderLayer` y módulos personalizados.

###  Comparación entre las diferentes familias

| Familia | Mecanismo principal | Tipo de entrada habitual | Estado persistente en inferencia | Objetivo típico | Problema característico |
|---|---|---|---|---|---|
| MLP | Transformaciones densas | Vectores de características | No intrínseco | Clasificar o estimar | Muchos parámetros para entradas de gran dimensión |
| CNN | Filtros locales compartidos | Imágenes, señales, tableros | No intrínseco | Reconocer patrones, reconstruir | Campo receptivo y relaciones globales |
| RNN | Recurrencia simple | Secuencias | Estado oculto | Predicción temporal | Gradientes que se desvanecen o explotan |
| LSTM | Recurrencia con memoria y tres compuertas | Secuencias | Estado oculto y de celda | Predicción con dependencias largas | Coste de celda y secuencialidad |
| GRU | Recurrencia con dos compuertas | Secuencias | Estado oculto | Predicción con memoria | Secuencialidad y capacidad dependiente de la tarea |
| Autoencoder | Codificación y reconstrucción | Vectores, imágenes, secuencias | Depende de su arquitectura interna | Aprender representación latente | Copia trivial o representación poco útil |
| GAN | Competencia generador-discriminador | Muestras y ruido latente | Depende de sus componentes | Generar muestras | Inestabilidad, falta de diversidad |
| Transformer | Atención y bloques densos | Secuencias de tokens o parches | KV cache opcional en generación | Modelar relaciones contextuales | Coste de atención y recursos |

Las diferencias de costo computacional y grado de paralelismo pueden verse en el siguiente cuadro

| Familia | Coste dominante aproximado por ejemplo | Paralelismo |
|---|---|---|
| MLP | $O(\sum_l n_{l-1}n_l)$ | Alto dentro de capas y minibatches |
| CNN | $O(H_oW_oC_oC_ik_hk_w)$ por capa | Alto sobre posiciones y canales |
| RNN / LSTM / GRU | $O(T h(d+h))$ por capa; factores aproximados 1, 4 y 3 | Limitado a través del tiempo; alto dentro de cada paso |
| Autoencoder | Coste del encoder más decoder | Depende de los componentes |
| GAN | Coste de G y D; entrenamiento requiere actualizaciones alternadas | Depende de los componentes |
| Transformer | $O(T^2d+Td^2+Tdd_{ff})$ por bloque de atención densa | Alto en entrenamiento; generación autoregresiva secuencial |

Estas expresiones omiten constantes, activaciones y coste de transferencia de memoria; no sustituyen mediciones de latencia, throughput ni consumo real en el hardware objetivo.

Las redes presentan un factor que se denomina **sesgo inductivo**

El sesgo inductivo es el conjunto de hipótesis estructurales que favorecen determinadas soluciones. Una MLP densa presupone poca estructura específica; una CNN favorece patrones locales reutilizables; una RNN presupone un orden y una representación recurrente del pasado; un Transformer facilita interacciones entre posiciones del contexto. El autoencoder introduce un objetivo de reconstrucción y las GAN un juego adversarial. Elegir un sesgo apropiado puede mejorar la eficiencia de aprendizaje, pero imponer uno incorrecto puede limitar el modelo.

Un Transformer puede actuar como clasificador, como modelo generativo o como encoder de un autoencoder. Una CNN puede entrenarse supervisadamente para clasificar imágenes o formar parte de un discriminador GAN. Una MLP puede utilizarse para regresión, imitación, aprendizaje por refuerzo o como función de evaluación en un algoritmo de búsqueda.

El método de inferencia es una decisión separada: una red puede producir una predicción directa, seleccionar una acción mediante muestreo o ser consultada repetidamente por un algoritmo externo. MCTS y búsqueda alfa-beta, por ejemplo, no son arquitecturas neuronales.

### Aplicaciones a motores de ajedrez y sistemas embebidos

Esta sección es una extensión aplicada, no una afirmación contenida en la imagen de referencia.

| Problema | Arquitectura posible | Objetivo de entrenamiento | Evaluación |
|---|---|---|---|
| Evaluación estática de una posición | MLP o NNUE de características dispersas | Regresión a evaluaciones, objetivos WDL o combinación | MAE en cp, calibración WDL, Elo del motor |
| Extracción de patrones espaciales del tablero | CNN residual | Predicción de política y valor | Exactitud de política, pérdida de valor, Elo |
| Modelar una secuencia de movimientos | RNN, GRU, LSTM o Transformer causal | Predicción de próxima jugada | Entropía cruzada, legalidad, exactitud, Elo |
| Comprimir representaciones de posiciones | Autoencoder | Reconstrucción y restricciones latentes | Error de reconstrucción y utilidad en tareas posteriores |
| Generar posiciones sintéticas | GAN condicional u otro modelo generativo | Coincidencia de distribuciones y restricciones | Legalidad, diversidad, ausencia de duplicación |

Una red NNUE es típicamente una red feedforward especializada para evaluar posiciones de manera eficiente, con acumulación incremental de características dispersas. Una red convencional de política y valor al estilo AlphaZero utiliza objetivos diferenciados y puede ser integrada con búsqueda MCTS. Una formulación ilustrativa de pérdida combinada es:

$$
\mathcal L=(z-v_\theta(s))^2-\sum_a\pi(a|s)\log p_\theta(a|s)+\lambda\lVert\theta\rVert_2^2,
$$

con estado $s$, resultado objetivo $z$, valor estimado $v_\theta(s)$, distribución de política objetivo $\pi$ y política predicha $p_\theta$. Esta pérdida no se deduce de la arquitectura por sí sola.

En un motor basado en un LLM causal, se puede representar una posición FEN y predecir tokens asociados a una jugada UCI. Una tokenización adecuada, el enmascaramiento o filtrado de jugadas ilegales y una evaluación independiente de la calidad ajedrecística son indispensables. La predicción de la jugada de un maestro es aprendizaje por imitación; no implica optimización directa de Elo.

Para microcontroladores, la elección debe considerar memoria RAM y flash, tamaño de los pesos, coste de activaciones, ancho de banda y tiempo máximo permitido por inferencia. La cuantización INT8 puede reducir almacenamiento y cómputo según el soporte del hardware, pero debe validarse su efecto sobre precisión y rendimiento. Una red pequeña bien ajustada puede resultar más útil que una arquitectura grande que no cumpla las restricciones del sistema.

### Metodología para evaluar una arquitectura

Una comparación experimental rigurosa debe definir primero el problema, los datos, el objetivo de optimización y las métricas. Luego se seleccionan baselines simples, se mantienen conjuntos de validación y prueba independientes y se comparan modelos con presupuestos razonablemente equivalentes. Se deben registrar hiperparámetros, semillas, número de parámetros, pasos de entrenamiento, tiempo, memoria y métricas.

Para series temporales y datos financieros, la separación debe respetar el orden cronológico; para posiciones de ajedrez provenientes de partidas, conviene controlar que posiciones casi idénticas o de una misma partida no contaminen entrenamiento y prueba. Debe considerarse además que un resultado fuera de muestra sigue sujeto a la representatividad del conjunto utilizado.

En redes pequeñas o experimentos de generalización tardía, una curva de pérdida de entrenamiento aislada no permite identificar *grokking*. Es necesario observar simultáneamente métricas independientes de generalización a lo largo del entrenamiento, conservar checkpoints y comparar contra explicaciones alternativas, incluida la variabilidad del muestreo de validación.

Las arquitecturas neuronales se diferencian principalmente por cómo organizan el flujo de información, qué operaciones comparten y cómo incorporan estructura de los datos. La MLP proporciona una base general; la CNN explota localidad espacial; RNN, LSTM y GRU incorporan estado temporal; el Transformer modela relaciones contextuales mediante atención; el autoencoder busca representaciones útiles para reconstrucción; la GAN aprende a generar muestras a través de una competencia entre modelos.

No existe una arquitectura universalmente superior. La selección depende de la tarea, cantidad y naturaleza de los datos, restricciones computacionales, criterio de entrenamiento, métricas de evaluación y exigencias de inferencia. En ingeniería, la calidad del sistema debe juzgarse por su capacidad para satisfacer estos requisitos, no por la complejidad o popularidad de su red neuronal.





## Redes convolucionales y aprendizaje visual

Durante las décadas de 1980 y 1990, Yann LeCun y otros investigadores desarrollaron y aplicaron redes convolucionales al reconocimiento de patrones, particularmente caracteres escritos a mano.

Estas redes introdujeron un principio importante: aprovechar la estructura espacial de los datos mediante filtros cuyos pesos se reutilizan en diferentes posiciones.

En lugar de aprender una conexión independiente entre cada píxel y cada neurona, una convolución aplica un mismo conjunto de pesos sobre regiones locales.

Esta propiedad es especialmente relevante para representar tableros de ajedrez, imágenes y cualquier problema donde la posición relativa de los elementos tenga significado.

## Renacimiento del aprendizaje profundo

A partir de la década de 2000, y especialmente desde 2012, la combinación de aceleración mediante GPU, conjuntos de datos grandes, mejores algoritmos de optimización y arquitecturas profundas permitió avances sustanciales.

Algunos hitos fueron:

- 2006: renovado interés en el entrenamiento de redes profundas y técnicas de preentrenamiento.
- 2012: AlexNet demostró resultados destacados en clasificación de imágenes mediante redes convolucionales profundas.
- 2014: se introdujeron las redes generativas adversariales, GAN.
- 2015: las redes residuales, ResNet, facilitaron el entrenamiento de modelos convolucionales mucho más profundos.
- 2016–2018: AlphaGo, AlphaGo Zero y AlphaZero demostraron la utilidad de combinar redes neuronales con búsqueda y aprendizaje por refuerzo.
- 2017: la arquitectura Transformer introdujo una forma de modelar relaciones mediante atención, sin requerir convoluciones ni recurrencia en su diseño original.
- Década de 2020: se expandieron los modelos de gran escala, las arquitecturas multimodales, la cuantización, la inferencia eficiente y la destilación de conocimientos.

En el ajedrez contemporáneo conviven redes neuronales muy diferentes: evaluadores incrementales compactos, redes residuales convolucionales y modelos basados en atención.

El tamaño de una red no determina por sí solo su capacidad ajedrecística. Importan también su arquitectura, la calidad de los datos, el entrenamiento y el sistema de búsqueda que la utiliza.

## Fundamento matemático de una neurona artificial

Una neurona artificial recibe un vector de entradas:

$$x= \begin{bmatrix} x_1 \\ x_2 \\ \vdots \\ x_n \end{bmatrix}$$

y calcula una combinación lineal:

$$z=\sum_{i=1}^{n}w_ix_i+b$$

o, en notación matricial:

$$\boxed{z=w^\top x+b}$$

Posteriormente aplica una función no lineal:

$$\boxed{a=\sigma(z)}$$

La función $\sigma$ recibe el nombre de función de activación.

La no linealidad es esencial: una composición de transformaciones exclusivamente lineales continúa siendo equivalente a una sola transformación lineal.

Por ejemplo:

$$W_3(W_2(W_1x))=(W_3W_2W_1)x$$

Sin activaciones no lineales, agregar capas no amplía la familia de funciones lineales representables.

## Funciones de activación

### Sigmoide logística

$$\sigma(x)=\frac{1}{1+e^{-x}}$$

Su derivada es:

$$\boxed{\sigma'(x)=\sigma(x)(1-\sigma(x))}$$

Produce valores en $(0,1)$, apropiados para determinadas salidas probabilísticas.

### Tangente hiperbólica

$$\tanh(x)=\frac{e^x-e^{-x}}{e^x+e^{-x}}$$

Con derivada:

$$\boxed{\frac{d}{dx}\tanh(x)=1-\tanh^2(x)}$$

Produce valores en $(-1,1)$, convenientes para funciones de valoración del resultado de una partida.

### ReLU

$$\boxed{\text{ReLU}(x)=\max(0,x)}$$

Su derivada, salvo en el punto de no diferenciabilidad, es:

$$\text{ReLU}'(x)= \begin{cases} 0 & x<0\\\ 1 & x>0 \end{cases}$$

En $x=0$ puede elegirse un subgradiente convencional.

### Clipped ReLU

$$\text{CReLU}(x)=\min(c,\max(0,x))$$

La saturación superior facilita el empleo de aritmética entera y cuantización en determinados evaluadores NNUE.

### GELU

$$\text{GELU}(x)=x\Phi(x)$$

donde $\Phi$ es la función de distribución acumulada de una normal estándar.

GELU es habitual en arquitecturas Transformer.

### Funciones de activación habituales

Comparación de ReLU, tanh y sigmoide.

ReLU tanh Sigmoide

-20246-4-2024

## Red multicapa

Una red neuronal de propagación hacia adelante, o *feedforward*, está formada por capas.

Para la capa $\ell$:

$$\boxed{ z^{(\ell)}=W^{(\ell)}a^{(\ell-1)}+b^{(\ell)} }$$

$$\boxed{ a^{(\ell)}=\sigma_\ell(z^{(\ell)}) }$$

con:

$$a^{(0)}=x$$

La salida final es:

$$\hat y=a^{(L)}$$

Si una capa recibe $n_{\ell-1}$ entradas y posee $n_\ell$ neuronas:

$$W^{(\ell)}\in \mathbb R^{n_\ell\times n_{\ell-1}}$$

y tiene:

$$\boxed{ P_\ell=n_{\ell-1}n_\ell+n_\ell }$$

parámetros, considerando pesos y sesgos.

Una red con dimensiones:

$$768\rightarrow256\rightarrow32\rightarrow1$$

tiene:

$$P= (768\cdot256+256) + (256\cdot32+32) + (32+1)$$

$$\boxed{P=205121}$$

parámetros.

Esta fórmula permite estimar el tamaño estructural de una red antes de implementarla.

No obstante, el número de parámetros es diferente de la cantidad de operaciones necesarias para evaluarla y de la memoria requerida para ejecutarla.

## Backpropagation: derivación matemática detallada

Backpropagation es el procedimiento que permite calcular eficientemente las derivadas de una función de pérdida respecto de todos los parámetros de una red.

No es, por sí mismo, un algoritmo de optimización.

Backpropagation calcula:

$$\nabla_\theta\mathcal L$$

El optimizador, por ejemplo SGD o AdamW, utiliza ese gradiente para modificar $\theta$.

### Definición de la función de pérdida

Para una red que produce una salida escalar:

$$\hat y=f_\theta(x)$$

y un valor objetivo $y$, podemos utilizar el error cuadrático:

$$\boxed{ \mathcal L(\theta)=\frac12(\hat y-y)^2 }$$

El factor $1/2$simplifica su derivada:

$$\frac{\partial\mathcal L}{\partial\hat y}=\hat y-y$$

Para un conjunto de $N$ ejemplos:

$$\mathcal L(\theta)= \frac1N \sum_{i=1}^{N} \frac12(f_\theta(x_i)-y_i)^2$$

El objetivo del aprendizaje es encontrar parámetros que reduzcan esta función sobre los datos de entrenamiento y, especialmente, que permitan generalizar a ejemplos nuevos.

## Derivada de una neurona individual

Consideremos:

$$z=wx+b$$

$$a=\sigma(z)$$

$$\mathcal L=\frac12(a-y)^2$$

Deseamos calcular:

$$\frac{\partial\mathcal L}{\partial w}$$

La regla de la cadena establece:

$$\frac{\partial\mathcal L}{\partial w} = \frac{\partial\mathcal L}{\partial a} \frac{\partial a}{\partial z} \frac{\partial z}{\partial w}$$

Sabemos que:

$$\frac{\partial\mathcal L}{\partial a}=a-y$$

$$\frac{\partial a}{\partial z}=\sigma'(z)$$

$$\frac{\partial z}{\partial w}=x$$

Por lo tanto:

$$\boxed{ \frac{\partial\mathcal L}{\partial w} = (a-y)\sigma'(z)x }$$

Análogamente:

$$\boxed{ \frac{\partial\mathcal L}{\partial b} = (a-y)\sigma'(z) }$$

Estos gradientes permiten modificar el peso y el sesgo para reducir el error.

## Generalización a una red multicapa

Consideremos nuevamente:

$$z^{(\ell)} = W^{(\ell)}a^{(\ell-1)}+b^{(\ell)}$$

$$a^{(\ell)}=\sigma_\ell(z^{(\ell)})$$

Definimos el vector de error local:

$$\boxed{ \delta^{(\ell)} = \frac{\partial\mathcal L} {\partial z^{(\ell)}} }$$

Este vector resulta central porque resume la sensibilidad de la pérdida ante los valores previos a la activación de una capa.

Para la capa de salida:

$$\boxed{ \delta^{(L)} = \nabla_{a^{(L)}}\mathcal L \odot \sigma_L'(z^{(L)}) }$$

donde $\odot$ representa el producto elemento a elemento.

Para una capa oculta:

$$\boxed{ \delta^{(\ell)} = \left[ (W^{(\ell+1)})^\top \delta^{(\ell+1)} \right] \odot \sigma_\ell'(z^{(\ell)}) }$$

Esta es la ecuación fundamental de propagación inversa.

Una vez calculado $\delta^{(\ell)}$, los gradientes de los parámetros se obtienen mediante:

$$\boxed{ \frac{\partial\mathcal L}{\partial W^{(\ell)}} = \delta^{(\ell)} (a^{(\ell-1)})^\top }$$

y:

$$\boxed{ \frac{\partial\mathcal L}{\partial b^{(\ell)}} = \delta^{(\ell)} }$$

La eficiencia se debe a que las derivadas parciales se reutilizan al recorrer la red en sentido inverso, evitando recalcular repetidamente toda la cadena de dependencias para cada peso.

Consideremos una neurona con:

$$x=2,\quad w=0,5,\quad b=0$$

Activación sigmoide y objetivo:

$$y=1$$

Primero calculamos:

$$z=0,5\cdot2=1$$

$$a=\sigma(1)\approx 0,731059$$

La pérdida:

$$\mathcal L= \frac12(0,731059-1)^2 \approx 0,0361647$$

La derivada de la sigmoide:

$$\sigma'(1) = 0,731059(1-0,731059) \approx 0,196612$$

El gradiente respecto del peso:

$$\frac{\partial\mathcal L}{\partial w} = (0,731059-1)(0,196612)(2)$$

$$\boxed{ \frac{\partial\mathcal L}{\partial w}\approx-0,105754 }$$

Con tasa de aprendizaje:

$$\eta=0,1$$

el descenso por gradiente produce:

$$w_{\text{nuevo}} = w-\eta\frac{\partial\mathcal L}{\partial w}$$

$$w_{\text{nuevo}} = 0,5-0,1(-0,105754)$$

$$\boxed{ w_{\text{nuevo}}\approx 0,510575 }$$

Si mantenemos el sesgo constante para aislar el efecto del peso, la salida aumenta ligeramente y se acerca al valor objetivo 1.

En un entrenamiento real se actualizaría también el sesgo:

$$\frac{\partial\mathcal L}{\partial b} \approx -0,052877$$

El mismo principio se aplica a una red de millones de pesos.

## Flujo completo de entrenamiento

Forward pass: cálculo de salida y pérdida. Backward pass: cálculo de gradientes. Optimización: actualización de parámetros.

En redes profundas, los gradientes de capas iniciales contienen productos repetidos de matrices y derivadas.

Conceptualmente:

$$\frac{\partial\mathcal L}{\partial a^{(0)}} = J_1^\top J_2^\top\cdots J_L^\top \frac{\partial\mathcal L}{\partial a^{(L)}}$$

donde $J_\ell$ es el jacobiano local de una capa.

Si las normas relevantes de esos jacobianos tienden a ser menores que uno, el producto puede disminuir rápidamente y producir vanishing gradients.

Si tienden a amplificarse, puede producir exploding gradients.

Este fenómeno explica parte de las dificultades históricas del entrenamiento de redes profundas.

Entre los mecanismos que reducen esos problemas se encuentran las inicializaciones Xavier y He, las activaciones ReLU, las conexiones residuales, la normalización y el recorte de gradientes.

## Optimización del aprendizaje y convergencia

Una vez calculados los gradientes mediante backpropagation, es necesario determinar cómo modificar los parámetros.

La regla más elemental es:

$$\boxed{ \theta_{t+1}=\theta_t-\eta\nabla_\theta\mathcal L(\theta_t) }$$

Este procedimiento se denomina descenso por gradiente.

## Learning rate

El parámetro $\eta$ , denominado learning rate, determina el tamaño del paso de actualización.

Si $\eta$ es demasiado pequeño, el entrenamiento puede progresar muy lentamente.

Si es demasiado grande, el procedimiento puede oscilar, divergir o atravesar regiones de baja pérdida sin estabilizarse.

Representación conceptual de la influencia del learning rate sobre una función de pérdida convexa unidimensional.

En una función cuadrática:

$$\mathcal L(\theta)=\frac12\lambda\theta^2$$
el gradiente es:

$$\nabla\mathcal L=\lambda\theta$$

La actualización queda:

$$\theta_{t+1}=(1-\eta\lambda)\theta_t$$

Para que converja hacia cero se requiere:

$$|1-\eta\lambda|<1$$

Por lo tanto:

$$\boxed{0<\eta<\frac{2}{\lambda}}$$

Para una función cuadrática multidimensional con matriz Hessiana definida positiva $H$, la condición correspondiente al descenso por gradiente de paso constante utiliza el mayor autovalor:

$$\boxed{ 0<\eta<\frac{2}{\lambda_{\max}(H)} }$$

Estas condiciones no constituyen una regla universal para redes profundas no convexas, pero ilustran por qué el learning rate depende de la curvatura de la función de pérdida.

## Batch, epoch y tamaño de lote

En entrenamiento con grandes conjuntos de datos se utiliza normalmente un gradiente aproximado calculado sobre un lote de ejemplos.

Para un lote $B_t$:

$$g_t= \frac1{|B_t|} \sum_{i\in B_t} \nabla_\theta\ell_i(\theta_t)$$

El tamaño de lote afecta tanto el costo computacional como la variabilidad del gradiente.

Los conceptos son:

- Batch: conjunto de ejemplos procesados conjuntamente.
- Iteration o step: actualización de parámetros.
- Epoch: recorrido de los ejemplos del conjunto de entrenamiento, normalmente una vez por época.

Para $N$ ejemplos y un batch de tamaño $B$, la cantidad aproximada de pasos por época es:

$$\left\lceil\frac NB\right\rceil$$

Los lotes pequeños pueden producir gradientes más ruidosos, mientras que los grandes aprovechan mejor determinadas arquitecturas de cómputo paralelo, pero requieren más memoria.

## Descenso por gradiente estocástico: SGD

SGD utiliza un gradiente calculado sobre un ejemplo o minibatch:

$$\boxed{\theta_{t+1}=\theta_t-\eta g_t}$$

Su principal virtud es la simplicidad.

Puede generalizar bien y presenta un costo auxiliar de memoria relativamente bajo.

Su principal dificultad es que requiere una selección adecuada del learning rate y puede avanzar lentamente en regiones donde las curvaturas difieren mucho entre direcciones.

## SGD con momentum

Momentum incorpora una memoria de los gradientes anteriores:

$$\boxed{ m_t=\beta m_{t-1}+(1-\beta)g_t }$$

$$\boxed{ \theta_{t+1}=\theta_t-\eta m_t }$$

Esta es una convención de promedio exponencial; también existen formulaciones sin el factor $1-\beta$.

Un valor habitual es:

$\beta=0,9$

Momentum suaviza oscilaciones y acumula dirección cuando los gradientes son persistentes.

## Nesterov momentum

El método de Nesterov utiliza información del gradiente evaluada en una posición anticipada.

Una formulación es:

$$\tilde\theta_t=\theta_t+\mu v_t$$

$$v_{t+1}=\mu v_t-\eta\nabla\mathcal L(\tilde\theta_t)$$

$$\theta_{t+1}=\theta_t+v_{t+1}$$

La diferencia conceptual respecto de momentum clásico es que incorpora una evaluación adelantada de la dirección de movimiento.

## Adagrad

Adagrad adapta el paso de aprendizaje según el historial de gradientes de cada parámetro.

$$G_t=G_{t-1}+g_t\odot g_t$$

$$\boxed{ \theta_{t+1} = \theta_t- \eta\frac{g_t}{\sqrt{G_t}+\epsilon} }$$

Las operaciones son elemento a elemento.

Es útil con características dispersas, porque cada parámetro adquiere su propia escala efectiva de actualización.

Su principal inconveniente es que $G_t$crece continuamente, por lo que el learning rate efectivo puede disminuir demasiado.

## RMSprop

RMSprop reemplaza la acumulación indefinida por un promedio móvil:

$$\boxed{ v_t=\rho v_{t-1}+(1-\rho)g_t^2 }$$

$$\boxed{ \theta_{t+1} = \theta_t- \eta\frac{g_t}{\sqrt{v_t}+\epsilon} }$$

De esta manera, los gradientes antiguos pierden influencia progresivamente.

## Adam

Adam (Adaptive Moment Estimation) combina estimaciones del primer y segundo momento de los gradientes.

Definimos:

$$g_t=\nabla_\theta\mathcal L(\theta_{t-1})$$

El primer momento:

$$\boxed{ m_t=\beta_1m_{t-1}+(1-\beta_1)g_t }$$

El segundo momento:

$$\boxed{ v_t=\beta_2v_{t-1}+(1-\beta_2)g_t^2 }$$

Como ambos momentos comienzan en cero, se introducen correcciones de sesgo:

$$\hat m_t=\frac{m_t}{1-\beta_1^t}$$

$$\hat v_t=\frac{v_t}{1-\beta_2^t}$$

Finalmente:

$$\boxed{ \theta_t= \theta_{t-1} - \eta \frac{\hat m_t}{\sqrt{\hat v_t}+\epsilon} }$$

Valores habituales de inicialización son:

$$\beta_1=0,9,\qquad \beta_2=0,999,\qquad \epsilon=10^{-8}$$

Adam adapta el tamaño del paso a cada parámetro.

No debe interpretarse como un procedimiento que garantiza encontrar el mínimo global de una red profunda.

## AdamW

AdamW introduce una separación entre la actualización adaptativa y la penalización de los pesos.

En Adam clásico, cuando se implementa regularización L2 incorporándola al gradiente, su contribución atraviesa el sistema de momentos adaptativos.

En AdamW, la reducción de pesos se aplica de manera desacoplada.

Una forma de escribir la actualización es:

$$\boxed{ \theta_t= (1-\eta\lambda)\theta_{t-1} - \eta \frac{\hat m_t}{\sqrt{\hat v_t}+\epsilon} }$$

donde:

$$\lambda=\text{weight decay}$$

El procedimiento permite controlar la reducción de magnitud de los parámetros separadamente de los momentos del gradiente.

Es una opción frecuente en el entrenamiento de transformers y otras redes profundas.

## Comparación de optimizadores

<div style="display: flex; justify-content: center;">

| Optimizador | Mecanismo | Ventaja | Limitación |
| :---: | :---: | :---: | :---: |
| SGD | Gradiente directo | Sencillo y económico | Sensible al learning rate |
| SGD + Momentum | Promedio de gradientes | Reduce oscilaciones | Requiere calibrar momentum |
| Nesterov | Gradiente adelantado | Mejora determinadas trayectorias | Depende de hiperparámetros |
| Adagrad | Escala por gradientes acumulados | Útil para entradas dispersas | Pasos decrecientes |
| RMSprop | Segundo momento móvil | Adaptación continua | Sensible a configuración |
| Adam | Primer y segundo momento | Buen comportamiento inicial | Más memoria y ajustes |
| AdamW | Adam con decay desacoplado | Control de regularización | Más hiperparámetros |

</div>

## Estrategias para lograr convergencia práctica

No existe una receta que garantice la convergencia global de redes profundas arbitrarias.

Sin embargo, se utilizan estrategias que suelen mejorar la estabilidad del entrenamiento.

Inicialización Xavier/Glorot. Para capas apropiadas, utiliza escalas de pesos relacionadas con el número de entradas y salidas:

$$\text{Var}(W)\approx \frac{2}{n_{\text{in}}+n_{\text{out}}}$$

Inicialización He. Especialmente asociada a activaciones ReLU:

$$\text{Var}(W)\approx\frac{2}{n_{\text{in}}}$$

Gradient clipping. Limita la norma de los gradientes:

$$\boxed{ g\leftarrow g\cdot\min\left(1,\frac{c}{\\|g\\|_2}\right) }$$

Learning-rate scheduling. Reduce o modifica el learning rate durante el entrenamiento.

Un decaimiento cosenoidal puede expresarse como:

$$\eta(t)=\eta_{\min} + \frac12(\eta_{\max}-\eta_{\min}) \left(1+\cos\frac{\pi t}{T}\right)$$

Warmup. Incrementa progresivamente el learning rate durante los primeros pasos.

Normalización. Batch Normalization o Layer Normalization pueden mejorar el comportamiento numérico de determinadas arquitecturas.

Conexiones residuales. Facilitan la propagación de información y gradientes:

$$y=x+F_\theta(x)$$

Early stopping. Interrumpe el entrenamiento cuando deja de mejorar una métrica de validación.

Regularización. Weight decay, dropout y otras técnicas reducen ciertos riesgos de sobreajuste.

## Cómo determinar si el aprendizaje está funcionando

Es importante distinguir tres conceptos:

* $\text{pérdida de entrenamiento}$
* $\text{pérdida de validación}$
* $\text{rendimiento real}$

Una red puede reducir continuamente su pérdida de entrenamiento y, al mismo tiempo, empeorar sobre datos nuevos.

En ajedrez también puede suceder que mejore su error de predicción respecto de un evaluador de referencia, pero no mejore su rendimiento competitivo.

Por ello, conviene registrar simultáneamente:

- Pérdida de entrenamiento y validación.
- Norma del gradiente.
- Learning rate efectivo.
- Distribución de las predicciones.
- Error frente a posiciones no observadas.
- Rendimiento en posiciones tácticas.
- Resultados de partidas con controles de tiempo constantes.

El criterio final debe corresponder al objetivo que realmente se desea alcanzar.

## Redes neuronales aplicadas al ajedrez

Las redes neuronales trabajan con números. Por lo tanto, es necesario convertir una posición de ajedrez en un vector, matriz o tensor.

La representación más elemental utiliza un vector binario con una característica por tipo de pieza, color y casilla.

Existen:

$$6\times2=12$$

categorías de piezas.

Para 64 casillas:

$$\boxed{ 12\times64=768 }$$ 

características.

Una característica puede definirse:

$$x_{p,c,s}= \begin{cases} 1 & \text{si existe una pieza de tipo }p,\text{ color }c,\text{ en }s\\ 0 & \text{en otro caso} \end{cases}$$

Por ejemplo, si una torre blanca está en a1, la característica correspondiente a torre blanca en a1 vale 1.

Si esa torre se mueve a a3, se desactiva la característica anterior y se activa la nueva.

Este cambio pequeño es especialmente interesante para redes incrementales NNUE.

Sin embargo, los 768 valores de piezas no describen por completo las reglas de la partida. Pueden agregarse características como turno, enroques, captura al paso y contadores relevantes.

## Principales familias de redes de ajedrez

<div style="display: flex; justify-content: center;">

| Familia | Entrada típica | Salida | Uso principal |
| :---: | :---: | :---: | :---: |
| Perceptrón multicapa | Vector de características | Valor | Evaluador sencillo |
| NNUE incremental | Características dispersas | Centipeones o valor | Evaluación en Alfa-Beta |
| CNN residual | Tensor de planos del tablero | Valor y/o política | Evaluación y MCTS |
| Red de doble cabeza | Vector o tensor | Política y valor | Autojuego y búsqueda |
| Transformer | Tokens o características del tablero | Valor y política | Modelado de relaciones globales |

</div>


NNUE se refiere principalmente a un enfoque de evaluación eficiente y actualizable, no a una única topología de capas.

Igualmente, una red con dos cabezas de salida no constituye una familia arquitectónica independiente: puede construirse utilizando capas densas, convolucionales o transformers.

## Redes NNUE: arquitectura y funcionamiento

**NNUE** significa *Efficiently Updatable Neural Network* .

Su característica fundamental consiste en permitir una actualización rápida de determinadas activaciones cuando se modifica ligeramente la posición.

Esto resulta especialmente importante para motores que recorren árboles Alfa-Beta, donde una misma posición puede generar decenas de sucesores y la mayor parte de las piezas permanece inmóvil entre un nodo y otro.

Supongamos una red cuya primera capa calcula:

$$h=\sigma(Wx+b)$$

donde:

$$x\in\mathbb R^N$$

es el vector de características del tablero.

Calcular completamente:

$$Wx$$

requiere, en una matriz densa, una cantidad de operaciones proporcional a:

$O(NH)$

si existen $H$ neuronas en la capa.

Pero si una jugada modifica únicamente algunas características, no necesitamos repetir toda la multiplicación.

Definamos el acumulador previo a la activación:

$$\boxed{ A(s)=b+\sum_{i\in F(s)}W_{:,i} }$$

donde $F(s)$es el conjunto de características activas y $W_{:,i}$es la columna correspondiente a la característica $i$.

Si una jugada elimina la característica $i$y agrega la característica $j$:

$$\boxed{ A(s')=A(s)-W_{:,i}+W_{:,j} }$$

El costo de actualización pasa a depender de la cantidad de características modificadas, no de la dimensión total de entrada.

Supongamos que un caballo blanco se mueve de g1 a f3.

En una codificación simple pieza-casilla:

$$x_{\text{caballo blanco,g1}}:1\rightarrow 0$$

$$x_{\text{caballo blanco,f3}}:0\rightarrow 1$$

Entonces:

$$\boxed{ A(s')= A(s) - W_{:,\text{Cb-g1}} + W_{:,\text{Cb-f3}} }$$

Si la primera capa tiene 256 neuronas, la actualización exige aproximadamente 256 restas y 256 sumas, en lugar de recorrer todas las 768 características.

En una codificación con referencia al rey, como HalfKP, también es necesario considerar cómo afecta el movimiento a las características dependientes de la posición del rey.

### Características HalfKP

Una representación conocida de NNUE utiliza características que dependen de:

- Casilla del rey propio.
- Casilla de otra pieza.
- Tipo de pieza.
- Color de la pieza.

Una característica puede expresarse:

$$f=(k,s,p,c)$$

Para 64 posiciones del rey, 64 casillas y diez categorías de piezas no reales:

$$\boxed{ 64\times64\times10=40960 }$$

características posibles por perspectiva.

No significa que las 40.960 características estén activas simultáneamente. Una posición típica activa solamente las correspondientes a sus piezas presentes.

Las representaciones de esta familia permiten actualizar incrementalmente los acumuladores cuando cambia una pieza.

Los movimientos del rey constituyen un caso especial porque modifican la referencia de múltiples características. En esos casos puede ser necesario reconstruir el acumulador de la perspectiva correspondiente.

Las implementaciones modernas de Stockfish utilizan variantes y refinamientos de estas ideas, por lo que HalfKP debe entenderse como una referencia arquitectónica importante, no como una descripción exhaustiva de todas las redes actuales de Stockfish.

### Cuantización

Para ejecutar una NNUE eficientemente puede resultar conveniente representar los pesos con enteros de 8 o 16 bits.

Una cuantización simétrica sencilla es:

$$\boxed{ w_q= \text{clip} \left( \text{round}\left(\frac{w}{s}\right), -q_{\max}, q_{\max} \right) }$$

donde $s$representa una escala.

La aproximación real del peso es:

$$\hat w=s\\,w_q$$

En redes cuantizadas, las multiplicaciones pueden utilizar instrucciones enteras, evitando parcialmente el costo de operaciones de punto flotante.

Sin embargo, la cuantización introduce error:

$$e_q=w-\hat w$$

Por ello, el entrenamiento y la conversión deben verificar que el error acumulado no modifique excesivamente las evaluaciones.

## Arquitectura compacta de 8 neuronas por perspectiva

Consideremos ahora una red extremadamente compacta, diseñada para evaluar posiciones con recursos de memoria y procesamiento limitados.

La arquitectura inspeccionada en el proyecto utiliza dos perspectivas de acumulación, cada una con ocho componentes, seguida de una salida lineal dependiente de la cantidad de piezas.

Para describirla utilizaremos exclusivamente sus dimensiones y operaciones, sin asignarle un nombre particular.

La representación de piezas dispone de doce categorías sobre 64 casillas:

$$12\times64=768$$

Se construyen dos acumuladores de ocho componentes:

$$A_W(s)\in\mathbb Z^8$$

$$A_B(s)\in\mathbb Z^8$$

Las características se orientan de manera diferente según la perspectiva.

La arquitectura conceptual es:

```
       Posición de ajedrez
               │
      Características 768
               │
       ┌───────┴───────┐
       │               │
   Perspectiva W   Perspectiva B
       │               │
   Acumulador 8    Acumulador 8
       │               │
       └───────┬───────┘
               │
       16 activaciones
               │
     Selección por bucket
               │
        Salida escalar
               │
      Ajuste material
               │
       Evaluación en cp
```

### Acumuladores

Para una perspectiva $p$:

$$\boxed{ A_{p,j}(s)=b_j+ \sum_{f\in F_p(s)}w_{f,j} }$$

con:

$$j=1,\ldots,8$$

Se utilizan dos conjuntos de características orientadas:

$$F_W(s),\qquad F_B(s)$$

La transformación de orientación permite representar posiciones equivalentes desde ambos lados.

Cada acumulador recibe la contribución de las piezas presentes, sin evaluar una capa densa completa en cada posición.

### Activación entera

Las activaciones se limitan mediante:

$$\boxed{ h_{p,j}= \min(32,\max(0,A_{p,j})) }$$

Esto equivale a una ReLU recortada con límite superior 32.

La salida contiene 16 activaciones:

$$h(s)= \begin{bmatrix} h_{W,1}\\\ \vdots\\\ h_{W,8}\\\ h_{B,1}\\\ \vdots\\\ h_{B,8} \end{bmatrix}$$

El orden de las dos perspectivas se intercambia según el jugador al turno.

### Buckets de fase material

La salida utiliza ocho grupos de parámetros, o buckets, determinados por una medida derivada de la cantidad de piezas.

Sea:

$$k(s)\in\\{0,\ldots,7\\}$$

el índice del bucket.

El evaluador utiliza diferentes pesos finales para cada bucket:

$$w^{\text{out}}_{k(s)}$$

y un sesgo:

$$b^{\text{out}}_{k(s)}$$

La evaluación neuronal puede escribirse conceptualmente como:

$$\boxed{ v_{\text{NN}}(s)= b^{\text{out}}_{k(s)} + \sum_{j=1}^{16} w^{\text{out}}_{k(s),j}h_j(s) }$$

Después se aplica una escala entera y se agrega una contribución material explícita:

$$\boxed{ E(s)= Q\big(v_{\text{NN}}(s)\big)+M(s) }$$

donde $Q$ representa la conversión de escala y truncamiento utilizada por el evaluador.

La separación entre componente neuronal y material implica que la red no tiene que aprender necesariamente desde cero toda la diferencia de valor entre las piezas.

### Compresión de parámetros

La implementación examinada utiliza un conjunto compacto de 1.680 coeficientes enteros pequeños.

Estos coeficientes se expanden durante la carga para construir una tabla efectiva de pesos.

La tabla expandida contiene:

$$768\times8=6144$$

coeficientes de entrada, más ocho sesgos de acumulación.

Sin embargo, los 6.144 coeficientes no son todos parámetros independientes: se reconstruyen mediante una combinación de coeficientes compactos asociados a categorías y componentes de las casillas.

En el formato inspeccionado:

$$1680\times6=10080$$

bits contienen los coeficientes de seis bits.

Esto equivale a:

$$10080/8=1260$$

bytes de carga útil, además de una cabecera de 44 bytes.

El archivo completo tiene:

$$\boxed{1304\text{ bytes}}$$

La arquitectura ilustra una diferencia importante entre número de parámetros almacenados, número de coeficientes efectivos durante la inferencia y tamaño físico del archivo.

### Cómo entrenarla

Debido a sus restricciones, una opción razonable consiste en entrenar primero un modelo diferenciable que reproduzca las operaciones esenciales.

Durante el entrenamiento pueden mantenerse pesos en punto flotante:

$$w\in\mathbb R$$

utilizando activaciones recortadas:

$$h=\text{clip}(A,0,32)$$

El objetivo puede ser una evaluación normalizada:

$$y=\tanh\left(\frac{cp}{c}\right)$$

donde $c$es un factor de escala elegido experimentalmente.

La pérdida:

$$\boxed{ L= \frac1N\sum_i (f_\theta(s_i)-y_i)^2 }$$

El procedimiento general es:

1. Preparar posiciones y evaluaciones de referencia.
2. Entrenar una representación diferenciable de la red compacta.
3. Aplicar las restricciones de pesos compartidos.
4. Introducir simulación de cuantización cuando sea conveniente.
5. Exportar los 1.680 coeficientes compactos.
6. Reconstruirlos mediante el mismo procedimiento usado en el evaluador.
7. Medir la diferencia entre las salidas de entrenamiento y las de inferencia entera.

Una advertencia técnica: entrenar libremente los 6.144 coeficientes expandidos y luego intentar comprimirlos puede producir errores importantes. Es preferible incorporar las restricciones de parametrización durante el entrenamiento o realizar un ajuste posterior que minimice explícitamente el error introducido por la compresión.

### Arquitectura NPZ: red densa de 781–64–1

Se trata de una variante de red NNUE elegida como nativa para algunos experimentos de ésta plataforma, la red utiliza:

$$\boxed{781\rightarrow64\rightarrow1}$$

La entrada está formada por:

$$768+4+8+1=781$$

características.

Las 768 primeras representan piezas y casillas.

Las otras corresponden a:

- Cuatro indicadores de derechos de enroque.
- Ocho indicadores posibles de columna de captura al paso.
- Un indicador del turno.

La red utiliza una capa oculta ReLU de 64 unidades:

$$\boxed{ h=\text{ReLU}(W_1^\top x+b_1) }$$

La salida es:

$$\boxed{ v=h^\top w_2+b_2+w_h\frac{hmc}{50} }$$

donde $hmc$ representa el contador de medias jugadas sin captura ni movimiento de peón.

La evaluación se convierte posteriormente a centipeones mediante un factor de calibración de 400:

$$\boxed{E(s)=400v}$$

En esta implementación, el contador no está incluido entre las 781 características de entrada: ingresa mediante un término escalar adicional que posee su propio parámetro entrenable.

La primera capa contiene:

$$781\times64+64=50048$$

parámetros.

La segunda:

$$64+1=65$$

Y existe un peso adicional para el contador:

$$1$$

En total:

$$\boxed{ P=50114 }$$

parámetros entrenables.

Aunque el vector de entrada tiene 781 componentes, solamente una pequeña fracción es distinta de cero.

Por lo tanto, la primera capa puede calcularse mediante:

$$\boxed{ z=b+\sum_{i\in F(s)}W_{i,:} }$$

sin realizar las multiplicaciones correspondientes a entradas nulas.

La implementación utiliza esta propiedad para construir el acumulador.

### Entrenamiento

Se necesita un conjunto de pares:

$$D=\\{(s_i,y_i)\\}_{i=1}^{N}$$

donde $y_i$ puede representar una evaluación de un motor de referencia, una etiqueta posicional o una transformación del resultado de la partida.

Una pérdida sencilla:

$$L_{\text{NPZ}}= \frac1N \sum_i (E_\theta(s_i)-y_i)^2$$

Los valores de salida deben normalizarse correctamente: si la red trabaja en una escala interna y la referencia está en centipeones, hay que convertir una de ellas antes de calcular la pérdida.

Para esta red, el entrenamiento con Adam o AdamW es viable, pero no constituye necesariamente la mejor opción en todos los conjuntos de datos. SGD también puede servir como referencia experimental.

El formato `.npz` no especifica por sí mismo una arquitectura neuronal. Es un contenedor de arreglos NumPy. La arquitectura real queda determinada por las dimensiones, las operaciones y la semántica de los arreglos almacenados.

## Arquitectura Cerebrum

La arquitectura Cerebrum 2.0 implementa dos perspectivas de 768-256, seguidas de 
32-1 

$$\boxed{ 2\times(768\rightarrow256) \rightarrow32\rightarrow1 }$$

Esto significa que se construyen dos acumuladores de 256 unidades, uno por perspectiva.

Las salidas se concatenan:

$$h= \begin{bmatrix} h_W \\ h_B \end{bmatrix} \in\mathbb R^{512}$$

Posteriormente:

$$z_2=W_2h+b_2$$

con:

$$W_2\in\mathbb R^{32\times512}$$

y finalmente:

$$v=w_3^\top\sigma(z_2)+b_3$$

El diagrama de la arquitectura es 

```
           Posición de ajedrez
                   │
           Características 768
                   │
       ┌───────────┴───────────┐
       │                       │
  Perspectiva blanca     Perspectiva negra
       │                       │
   768 → 256               768 → 256
       │                       │
       └───────────┬───────────┘
                   │
           Concatenación
               512
                   │
              512 → 32
                   │
               32 → 1
                   │
             Evaluación
```

Las dos transformaciones de entrada comparten los pesos de la matriz principal, utilizando características orientadas de manera diferente.

Por lo tanto, no corresponde contar dos matrices independientes de $$768\times256$$.

La matriz de entrada contiene:

$$768\times256=196608$$

pesos.

El sesgo de esa capa:

$$256$$

La segunda capa:

$$512\times32+32=16416$$

La salida:

$$32+1=33$$

Total:

$$\boxed{ P=213313 }$$

Este cálculo corresponde a la arquitectura de pesos compartidos utilizada por el evaluador inspeccionado.

Si se crearan dos transformaciones de entrada independientes, el número de parámetros sería diferente.

### Entrenamiento y cuantización

Una estrategia es utilizar una versión de entrenamiento en punto flotante:

$A_W=W_1x_W+b_1$

$A_B=W_1x_B+b_1$

$h=\text{concat}(\sigma(A_W),\sigma(A_B))$

$v=W_3\sigma(W_2h+b_2)+b_3$

Después de entrenar, se cuantizan los pesos y activaciones de acuerdo con las escalas del formato de inferencia.

La implementación examinada utiliza pesos y acumuladores enteros con distintas anchuras, por lo que la conversión debe preservar los factores de escala y el comportamiento de truncamiento.

No basta con guardar arbitrariamente los pesos como `int8`.

Es necesario determinar, por capa:

$s_w,\quad s_a,\quad s_b$

y verificar la correspondencia:

$z_{\text{entero}}s_z\approx z_{\text{real}}$

Las comprobaciones deben realizarse sobre una colección de posiciones representativa.

### Comparación de los evaluadores compactos

| Arquitectura                       | Parámetros principales       | Característica dominante                |
| ---------------------------------- | ---------------------------- | --------------------------------------- |
| Compacta de 8 unidades/perspectiva | 1.680 coeficientes compactos | Compresión extrema y enteros            |
| NPZ 781–64–1                       | 50.114                       | Red densa sencilla y entradas dispersas |
| Cerebrum 2.0                       | 213.313                      | Acumuladores de 256 por perspectiva     |

El número de parámetros por sí solo no establece una clasificación de fuerza.

La arquitectura más grande puede representar funciones más complejas, pero también puede requerir mayor esfuerzo de entrenamiento y evaluación.

Para sistemas con recursos muy limitados, el costo de inferencia y la memoria pueden importar tanto como la precisión del evaluador.

## Redes neuronales convolucionales (CNN)

Las redes convolucionales, o CNN (Convolutional Neural Networks), fueron diseñadas para aprovechar regularidades espaciales de los datos.

En ajedrez resultan naturales porque las piezas se distribuyen sobre una matriz de $8\times8$, y muchas relaciones relevantes tienen una estructura espacial: diagonales, columnas abiertas, estructuras de peones y coordinación entre piezas.

En lugar de aplanar el tablero como un vector, se utiliza un tensor:

$\boxed{X\in\mathbb R^{C\times8\times8}}$

Por ejemplo, con doce planos de piezas:

$X\in\\{0,1\\}^{12\times8\times8}$

Otros canales pueden representar el turno, enroques, historia reciente y características adicionales.

Si una red utiliza 112 planos, su entrada tiene:

$112\times8\times8=7168$

valores.

Estos planos no son parámetros entrenables: son datos de entrada.

### Operación de convolución

Una capa convolucional calcula:

$\boxed{ Y_{o,i,j}= b_o+ \sum_{c=1}^{C_{\text{in}}} \sum_{u=0}^{k-1} \sum_{v=0}^{k-1} K_{o,c,u,v} X_{c,i+u,j+v} }$

donde:

- $C_{\text{in}}$: canales de entrada.
- $C_{\text{out}}$: canales de salida.
- $k$: tamaño del filtro.
- $K$: pesos del núcleo convolucional.

Se supone el manejo de bordes correspondiente, por ejemplo mediante padding.

La cantidad de parámetros es:

$\boxed{ P_{\text{conv}}= k^2C_{\text{in}}C_{\text{out}}+C_{\text{out}} }$

para una convolución estándar con sesgos.

Por ejemplo, una convolución de $3\times3$que recibe 112 planos y produce 16 filtros contiene:

$P=3^2\times112\times16+16$

$\boxed{P=16144}$

parámetros.

Los mismos pesos se aplican en diferentes casillas, de modo que la red aprende detectores espaciales reutilizables.

### Campo receptivo

Una neurona convolucional no observa necesariamente todo el tablero.

En una convolución $3\times3$, una salida depende inicialmente de una región de tres casillas por tres casillas.

Al apilar varias convoluciones, el campo receptivo aumenta.

Sin dilataciones, para $L$capas $3\times3$de stride 1:

$$\boxed{R=1+2L}$$

En una torre con cuatro convoluciones sucesivas:

$$R=9$$

lo que permite, al menos geométricamente, cubrir toda una dimensión del tablero de ajedrez.

Esta relación explica por qué apilar capas aumenta la capacidad para reconocer interacciones entre piezas alejadas.

Sin embargo, un campo receptivo grande no garantiza que la red aprenda correctamente esas relaciones.

### Bloques residuales

Las CNN profundas utilizadas en ajedrez suelen emplear bloques residuales.

Un bloque básico puede expresarse:

$$F(x)=W_{2*}\sigma(W_{1*}x)$$

donde $\*$representa convolución.

La salida es:

$$\boxed{y=\sigma(x+F(x))}$$

La conexión directa $x\rightarrow y$facilita la propagación de gradientes y permite que el bloque aprenda una corrección sobre la representación anterior.

En arquitecturas modernas puede incorporarse normalización, conexiones preactivación y otros refinamientos.

### Squeeze-and-Excitation

Los bloques SE (Squeeze-and-Excitation) permiten que la red aprenda la relevancia relativa de sus canales.

Primero se calcula una descripción global de cada canal:

$$z_c=\frac1{64} \sum_{i=1}^{8}\sum_{j=1}^{8}X_{c,i,j}$$

Luego se produce un vector de factores:

$$g=\sigma(W_2\text{ReLU}(W_1z))$$

Finalmente:

$$\boxed{ Y_{c,i,j}=g_cX_{c,i,j} }$$

Esto introduce un mecanismo de atención por canales, diferente de la autoatención completa de un Transformer.

## Redes convolucionales en Leela Chess Zero

Leela Chess Zero (LC0) se desarrolló utilizando inicialmente arquitecturas relacionadas con AlphaZero, basadas en torres residuales profundas.

Su documentación describe arquitecturas con convoluciones, bloques residuales y mecanismos SE, con configuraciones como $10\times128$ , $20\times256$ y $24\times320$

La notación:

$$B\times F$$

representa habitualmente:

- $B$: cantidad de bloques residuales.
- $F$: cantidad de filtros o canales por bloque.

No debe interpretarse como el producto que determina directamente el número total de parámetros.

### Tamaño aproximado de una torre residual

Supongamos que cada bloque contiene dos convoluciones $3\times3$de $F$canales de entrada y salida.

El número dominante de pesos por bloque es:

$$P_{\text{bloque}}\approx2(3^2F^2)$$

$$\boxed{ P_{\text{bloque}}\approx18F^2 }$$

Para $B$bloques:

$$\boxed{ P_{\text{torre}}\approx18BF^2 }$$

Esta expresión omite sesgos, normalización, SE, convolución inicial y cabezas de salida.

Por lo tanto, es una aproximación del costo dominante de la torre, no el tamaño total de una red LC0.

| Configuración | Parámetros aproximados de la torre residual |
| ------------- | ------------------------------------------- |
| 1×8           | 1.152                                       |
| 2×16          | 9.216                                       |
| 10×128        | 2.949.120                                   |
| 20×256        | 23.592.960                                  |
| 24×320        | 44.236.800                                  |

Escalamiento de una torre CNN residual

Millones de pesos aproximados, únicamente en las dos convoluciones 3×3 de cada bloque.

0153045601×82×1610×12820×25624×320

El crecimiento con respecto al número de filtros es cuadrático:

$$P\propto F^2$$

Mientras que el crecimiento con respecto a la cantidad de bloques es aproximadamente lineal:

$$P\propto B$$

Por consiguiente, duplicar los filtros puede multiplicar por cuatro el número dominante de parámetros convolucionales.

Duplicar los bloques, manteniendo los filtros, aproximadamente duplica los parámetros de la torre.

### Arquitecturas pequeñas

Una red de $2\times16$ utiliza dos bloques residuales con 16 filtros.

Una red de $1\times8$ utiliza un único bloque residual con ocho filtros.

Estas arquitecturas son mucho más pequeñas que las torres tradicionales de LC0.

Su ventaja es el menor costo de memoria e inferencia.

La limitación es que disponen de menos capacidad para representar patrones posicionales complejos.

No obstante, el rendimiento real depende de los datos, la calidad del entrenamiento y la búsqueda que acompaña a la red.

### Entrenamiento de una red convolucional

Se prepara una colección de posiciones representadas como tensores:

$$X_i\in\mathbb R^{C\times8\times8}$$

Los objetivos pueden ser evaluaciones de posiciones, resultados finales, jugadas seleccionadas o distribuciones de política.

En una red puramente evaluadora:

$$v_i=f_\theta(X_i)$$

puede minimizarse:

$$L_V=\frac1N\sum_i(v_i-z_i)^2$$

En una red de política y valor se agregan los objetivos de jugada, como veremos a continuación.

El entrenamiento de una CNN sigue utilizando backpropagation: las derivadas de las convoluciones se calculan respecto de los filtros y de sus entradas, y un optimizador actualiza los parámetros.

Una vez entrenados los pesos, pueden exportarse a formatos de inferencia como los utilizados por el motor, siempre que la arquitectura sea compatible.

## Redes de doble cabeza: política y valor

Una arquitectura especialmente importante para ajedrez utiliza una representación compartida del tablero y produce dos salidas.

La primera evalúa la posición.

La segunda proporciona una distribución sobre posibles movimientos.

Se expresa:

$$\boxed{ f_\theta(s)= \left( p_\theta(\cdot\mid s), v_\theta(s) \right) }$$

donde:

$$p_\theta(a\mid s)$$

es la probabilidad previa asignada al movimiento $a$.

Y:

$$v_\theta(s)$$

es el valor estimado de la posición.

### Cuerpo compartido y cabezas de salida

La red primero calcula una representación interna:

$$h=f_{\theta_b}(s)$$

La cabeza de política produce logits:

$$\ell=W_ph+b_p$$

La distribución final:

$$\boxed{ p(a\mid s)= \frac{e^{\ell_a}} {\sum_{j\in\mathcal A(s)}e^{\ell_j}} }$$

Las jugadas ilegales se excluyen de la normalización mediante una máscara.

La cabeza de valor calcula:

$$\boxed{ v(s)=\tanh(w_v^\top h+b_v) }$$

El valor queda acotado al intervalo $[-1,1]$.

Supongamos que se introduce una posición donde corresponde jugar a las blancas.

La red podría devolver:

$$v(s)=+0,45$$

y la política:

| Movimiento | Probabilidad |
| :--------: | :----------: |
| e2e4       | 0,48         |
| d2d4       | 0,27         |
| g1f3       | 0,15         |
| c2c4       | 0,10         |

En este ejemplo simplificado, solo se muestran cuatro movimientos para facilitar la interpretación; una distribución real debe incluir todas las jugadas legales, con sus probabilidades correspondientes.

La valoración:

$$v(s)=+0,45$$

significa que la red considera favorable la posición para el jugador activo de acuerdo con la escala utilizada.

La política prioriza e2e4.

Ambas salidas representan información distinta.

La política no indica directamente cuánto vale cada jugada en centipeones, y el valor escalar no informa por sí mismo cuál es el mejor movimiento.

### Codificación de acciones

Una red necesita una codificación fija de salidas.

Una opción sencilla consiste en representar:

$$(a_{\text{origen}},a_{\text{destino}})$$

La cantidad de combinaciones origen-destino es:

$$64\times64=4096$$

Sin embargo, esta representación no distingue suficientemente determinadas promociones: una misma casilla de origen y destino puede representar promociones a diferentes piezas.

Por ello se necesita codificación adicional para esos casos.

Otra posibilidad utiliza planos de acciones, representando desplazamientos y promociones.

Por ejemplo, una codificación con 73 planos por casilla tiene:

$$\boxed{ 8\times8\times73=4672 }$$

salidas posibles.

Estas salidas no corresponden necesariamente a jugadas legales en toda posición.

La máscara legal selecciona las alternativas efectivamente disponibles.

### Entrenamiento supervisado de política

Supongamos que un conjunto de datos contiene posiciones y jugadas elegidas por un jugador o motor de referencia.

La jugada objetivo se representa mediante una distribución one-hot:


$$y_a = \begin{cases} 
1 & a = a^* \\ 
0 & a \neq a^* 
\end{cases}$$

La pérdida de política es:

$$\boxed{ L_P= -\sum_a y_a\log p_\theta(a\mid s) }$$

Este procedimiento enseña a la red a imitar las decisiones del sistema de referencia.

Si existen múltiples jugadas razonables, puede ser preferible entrenar con una distribución suave en lugar de una única respuesta.

### Entrenamiento del valor

Si el objetivo es el resultado final:

$$z\in\\{-1,0,+1\\}$$

la pérdida puede ser:

$$\boxed{ L_V=(v_\theta(s)-z)^2 }$$

Si se utiliza una salida WDL de tres probabilidades, puede emplearse entropía cruzada.

### Pérdida combinada

La red se entrena minimizando:

$$\boxed{ L= \lambda_P L_P+ \lambda_V L_V+ \lambda_R\\|\theta\\|_2^2 }$$

Los coeficientes regulan la importancia de las pérdidas.

El entrenamiento conjunto permite que ambas cabezas compartan representaciones útiles.

Pero también puede producir conflictos entre gradientes, especialmente si los objetivos de política y valor provienen de fuentes de distinta calidad.

## Relación entre la red de doble cabeza y MCTS

MCTS (Monte Carlo Tree Search) es un algoritmo de búsqueda, no una arquitectura neuronal.

Puede funcionar sin redes neuronales.

Sin embargo, las redes de política y valor permiten mejorar dos operaciones centrales de la búsqueda:

- Elegir qué movimientos explorar.
- Evaluar posiciones alcanzadas durante la exploración.

En una búsqueda guiada por una red neuronal se mantienen estadísticas por acción:

$$N(s,a),\quad W(s,a),\quad Q(s,a),\quad P(s,a)$$

donde:

- $N$: visitas.
- $W$: suma de valores.
- $Q$: valor medio.
- $P$: probabilidad previa de la red.

Una expresión habitual de selección es:

$$\boxed{ a^\*=\arg\max_a \left[ Q(s,a)+ c_{\text{puct}} P(s,a) \frac{\sqrt{\sum_bN(s,b)}}{1+N(s,a)} \right] }$$

El primer término favorece acciones con buenas evaluaciones.

El segundo favorece la exploración de acciones prometedoras todavía poco visitadas.

### Ejemplo

La red puede asignar inicialmente:

$P(e4)=0,50$

$P(d4)=0,30$

$P(Nf3)=0,20$

Después de 200 simulaciones MCTS, las visitas podrían ser:

$N(e4)=80$

$N(d4)=105$

$N(Nf3)=15$

La distribución derivada de visitas, con temperatura 1, sería:

$$\pi_{\text{MCTS}}= (0,40,\ 0,525,\ 0,075)$$

La búsqueda ha desplazado su preferencia hacia d4, aunque la política neuronal inicial favorecía e4.

La distribución de visitas proporciona una señal de aprendizaje para mejorar la cabeza de política.

### Aprendizaje mediante autojuego

Un ciclo típico consiste en:

1. Generar una posición mediante autojuego.
2. Evaluarla con la red de política y valor.
3. Ejecutar un conjunto de simulaciones MCTS.
4. Obtener la distribución de visitas.
5. Seleccionar una jugada según la política de búsqueda.
6. Continuar hasta finalizar la partida.
7. Entrenar el valor con el resultado final y la política con las visitas.

Una pérdida característica es:

$$\boxed{ L(\theta)= (z-v_\theta(s))^2 - \pi_{\text{MCTS}}^\top \log p_\theta(\cdot\mid s) + \lambda\\|\theta\\|_2^2 }$$

Este mecanismo permite que la red aprenda a reproducir parte de la información obtenida mediante la búsqueda.

No garantiza convergencia al juego perfecto, pero ofrece un procedimiento práctico de mejora iterativa.

## Redes Transformer

Las redes Transformer fueron introducidas por Ashish Vaswani y colaboradores en 2017, mediante el trabajo *Attention Is All You Need*.

Su idea central consiste en utilizar mecanismos de atención para modelar relaciones entre elementos de una entrada, evitando depender exclusivamente de convoluciones o estructuras recurrentes.

Un API para construir redes neuronales de éstas características donde la red es basada principalmente en mecanismos de atención se denomina *Keras*.
Para producir el entrenamiento se utilizan plataformas como TensorFlow y PyTorch los que son entornos de cálculo y diferenciación automática que pueden implementar transformers y muchas otras arquitecturas.

### Representación del ajedrez mediante tokens

Una alternativa es representar cada casilla como un token.

Para el tablero:

$$N=64$$

tokens.

Cada token puede incorporar información sobre:

- Pieza presente.
- Color.
- Coordenadas.
- Características globales del estado.
- Información histórica, cuando sea necesaria.

La representación inicial puede escribirse:

$$\boxed{ X\in\mathbb R^{64\times d} }$$

donde $d$es la dimensión de representación o embedding dimension.

Por ejemplo:

$d=256$

produce:

$$X\in\mathbb R^{64\times256}$$

Cada casilla queda representada por un vector de 256 componentes.

La red puede incorporar embeddings para tipo de pieza, color y posición.

### Queries, Keys y Values

El mecanismo de atención construye tres proyecciones lineales:

$$\boxed{ Q=XW_Q }$$

$$\boxed{ K=XW_K }$$

$$\boxed{ V=XW_V }$$

Estas matrices permiten calcular relaciones entre tokens.

La atención escalada se define:

$$\boxed{ \text{Attention}(Q,K,V)= \text{Softmax} \left( \frac{QK^\top}{\sqrt{d_k}} \right)V }$$

La matriz:

$$QK^\top$$

contiene medidas de compatibilidad entre pares de tokens.

En un tablero de 64 casillas, una cabeza de atención completa produce conceptualmente una matriz:

$64\times64$

con:

$4096$

coeficientes de relación.

La función Softmax normaliza esas compatibilidades.

Consideremos un alfil blanco ubicado en c4.

Una red convolucional reconoce relaciones mediante filtros locales y su composición a través de capas.

Un Transformer puede aprender a establecer relaciones directas entre el token de c4 y otros tokens, como f7, aunque las casillas estén separadas.

En particular, puede aprender que ciertas relaciones de ataque, defensa o protección son relevantes para evaluar la posición.

Esto no significa que la atención implemente automáticamente las reglas legales del ajedrez. La red debe aprender dichas relaciones, o recibir características y restricciones que las representen explícitamente.

### Multi-Head Attention

En lugar de calcular una única atención, se utilizan varias cabezas.

Para la cabeza $i$:

$$H_i= \text{Attention} (XW_Q^{(i)},XW_K^{(i)},XW_V^{(i)})$$

Las salidas se concatenan:

$$\boxed{ H= \text{Concat}(H_1,\ldots,H_h)W_O }$$

Esto permite que diferentes cabezas aprendan relaciones distintas.

Por ejemplo, algunas pueden especializarse en patrones locales, otras en relaciones a distancia y otras en características de estructura posicional.

Estas especializaciones son posibilidades de aprendizaje, no asignaciones garantizadas de funciones concretas a cada cabeza.

### Bloque Transformer

Un bloque Transformer de tipo encoder puede utilizar:

$$Y=X+\text{MHA}(\text{LN}(X))$$

$$\boxed{ Z=Y+\text{FFN}(\text{LN}(Y)) }$$

La red feedforward interna suele tener:

$$\text{FFN}(x)= W_2\sigma(W_1x+b_1)+b_2$$

Las conexiones residuales y la normalización permiten entrenar estructuras profundas.

En un Transformer con dimensión $d$, el conjunto de proyecciones de atención suele requerir aproximadamente:

$4d^2$

pesos, considerando $Q$, $K$, $V$ y la proyección de salida.

Si la capa feedforward utiliza dimensión intermedia:

$$d_{\text{ff}}=rd$$

sus dos matrices dominantes contienen:

$2rd^2$

pesos.

Por lo tanto:

$$\boxed{ P_{\text{bloque}}\approx(4+2r)d^2 }$$

Para:

$r=4$

resulta:

$$\boxed{ P_{\text{bloque}}\approx12d^2 }$$

Esta expresión no incluye sesgos, normalizaciones, embeddings ni cabezas de salida.

| Configuración           | Pesos aproximados del encoder |
| :---------------------: | :---------------------------: |
| 2 capas, dimensión 64   | 98.304                        |
| 4 capas, dimensión 128  | 786.432                       |
| 10 capas, dimensión 256 | 7.864.320                     |
| 15 capas, dimensión 512 | 47.185.920                    |

El número de cabezas de atención no multiplica necesariamente los parámetros principales si la dimensión total $d$se mantiene constante y las proyecciones se reparten entre cabezas.

En cambio, aumentar $d$ tiene un impacto cuadrático.

### Coste computacional

Además de los parámetros, la atención completa tiene un costo de interacción entre tokens aproximadamente proporcional a:

$$\boxed{ O(N^2d) }$$

Para ajedrez, con $N=64$, este término puede resultar manejable en comparación con el procesamiento de secuencias de miles de tokens.

No obstante, una arquitectura que represente historia de partidas, movimientos o múltiples estados puede aumentar considerablemente la cantidad de tokens.

### Transformers en Leela Chess Zero

Además de las CNN residuales históricas, Leela Chess Zero utiliza redes modernas basadas en transformers, conocidas en parte como Chessformers.

Entre sus modelos publicados existen configuraciones de la familia T1 y modelos más grandes de la familia BT. El catálogo del proyecto identifica modelos T1 con dimensiones 256 y 512, además de modelos BT de mayor escala.

La descripción pública de Leela presenta su familia Chessformer como transformers encoder con sesgos geométricos de atención apropiados para ajedrez.

Esto es relevante para evitar una clasificación obsoleta: LC0 ya no debe identificarse exclusivamente con redes convolucionales.

Un Transformer puede entrenarse para predecir:

$$p_\theta(a\mid s)$$

y:

$$v_\theta(s)$$

El procedimiento requiere codificar posiciones como tokens y establecer cabezas de política y valor.

La pérdida (loss) es análoga a la utilizada en otras redes de doble salida:

$$\boxed{ L= \lambda_pL_{\text{política}} + \lambda_vL_{\text{valor}} + \lambda_rL_{\text{regularización}} }$$

Los datos pueden provenir de partidas supervisadas, posiciones evaluadas por motores o autojuego.

En modelos grandes se utilizan frecuentemente optimizadores como AdamW, learning-rate warmup, programación de tasas de aprendizaje y técnicas de entrenamiento distribuido.

El principal costo de los transformers no reside solamente en almacenar sus pesos, sino también en ejecutar sus multiplicaciones matriciales y manejar activaciones, gradientes y estados del optimizador durante el entrenamiento.

## Destilación de conocimientos

Cuando una red grande produce evaluaciones o políticas de calidad, puede utilizarse como sistema maestro para entrenar una red más pequeña.

Este proceso se denomina Knowledge Distillation.

La idea es construir un modelo estudiante:

$$f_{\theta_S}$$

que aproxime el comportamiento de un maestro:

$$f_{\theta_T}$$

sin necesidad de reproducir su arquitectura ni su tamaño.

### Destilación de valor

Supongamos que un motor de referencia evalúa una posición:

$$E_T(s)=+125\text{ cp}$$

El estudiante produce:

$$E_S(s)=+80\text{ cp}$$

Podemos minimizar:

$$\boxed{ L_V= \left(E_S(s)-E_T(s)\right)^2 }$$

Pero las evaluaciones en centipeones pueden adquirir magnitudes muy grandes, especialmente en posiciones tácticas.

Por ello, puede ser conveniente transformar las puntuaciones mediante:

$$\boxed{ y(s)=\tanh\left(\frac{E_T(s)}{c}\right) }$$

donde $c$es una escala.

El estudiante aprende:

$$v_S(s)\approx y(s)$$

La transformación conserva el signo y comprime las magnitudes extremas.

Sin embargo, también pierde resolución en posiciones muy favorables o desfavorables.

### Destilación de política

Si el maestro proporciona una distribución:

$$p_T(a\mid s)$$

el estudiante puede minimizar la divergencia KL:

$$\boxed{ D_{\mathrm{KL}}(p_T\\|p_S) = \sum_a p_T(a\mid s) \log\frac{p_T(a\mid s)}{p_S(a\mid s)} }$$

Una alternativa equivalente para optimizar el estudiante, salvo una constante independiente de sus parámetros, es minimizar la entropía cruzada:

$\boxed{ L_P=-\sum_a p_T(a\mid s)\log p_S(a\mid s) }$

Cuando el maestro produce logits, puede aplicarse temperatura:

$p_T^{(\tau)}(a\mid s) = \frac{e^{\ell_{T,a}/\tau}} {\sum_be^{\ell_{T,b}/\tau}}$

Con temperaturas mayores, la distribución revela información sobre alternativas secundarias, no solamente sobre la jugada principal.

### Destilación usando Stockfish

Un motor como Stockfish puede proporcionar etiquetas evaluando posiciones a una profundidad o límite de tiempo establecido.

Un registro de entrenamiento podría contener:

```
FEN
Evaluación en centipeones
Mejor jugada
Profundidad de búsqueda
Tiempo de evaluación
Resultado terminal, si corresponde
```

La calidad de los objetivos depende del tiempo y la profundidad asignados al maestro.

También es necesario distinguir puntuaciones `cp` de puntuaciones `mate`, ya que una puntuación de mate no representa una cantidad ordinaria de centipeones.

### Destilación usando Leela Chess Zero (LC0)

LC0 puede proporcionar información de valoración y política, según la interfaz y el procedimiento de extracción utilizados.

En un esquema ideal se obtienen:

$v_T(s)$

y:

$p_T(a\mid s)$

El estudiante minimiza:

$\boxed{ L= \lambda_V(v_S-v_T)^2 + \lambda_PD_{\mathrm{KL}}(p_T\\|p_S) }$

Una ventaja de la destilación es que una red compacta puede aprender aproximaciones de relaciones descubiertas durante un entrenamiento mucho más costoso.

La desventaja es que reproduce también los errores y sesgos del maestro.

### Destilación de una red grande hacia una NNUE pequeña

Un procedimiento posible es:

```
            Motor maestro
          Stockfish o LC0
                  │
        Evaluar posiciones
                  │
        Crear datos etiquetados
                  │
       ┌──────────┴──────────┐
       │                     │
   Valor en cp          Política
       │                     │
       └──────────┬──────────┘
                  │
          Entrenar estudiante
                  │
        Compresión / cuantización
                  │
          Red NNUE compacta
                  │
         Pruebas de inferencia
```

Si el estudiante solo dispone de una salida de valoración, no puede reproducir directamente una distribución de política.

En ese caso, la destilación se limita al valor, o se necesita una arquitectura adicional para aprender movimientos.

### Conocimiento que no puede comprimirse arbitrariamente

La destilación no garantiza conservar toda la capacidad del maestro.

Una red pequeña tiene una capacidad representacional limitada.

Si el maestro distingue configuraciones tácticas complejas que el estudiante no puede representar, la reducción de tamaño producirá pérdida de precisión.

Por lo tanto, conviene medir una curva entre:

$\text{tamaño del estudiante}$

y:

$\text{error de destilación}$

y, especialmente:

$\text{fuerza ajedrecística}$

El objetivo práctico no siempre consiste en minimizar el error medio, sino en encontrar una red suficientemente pequeña que conserve las propiedades más relevantes para la toma de decisiones.

## PyTorch como entorno de entrenamiento

PyTorch es un entorno de programación que proporciona herramientas para implementar redes neuronales, calcular derivadas automáticamente y optimizar sus parámetros.

Sus componentes principales son:

- `torch.Tensor`: representación de datos numéricos multidimensionales.
- `torch.nn`: construcción de redes y capas.
- `torch.autograd`: diferenciación automática.
- `torch.optim`: algoritmos de optimización.
- `torch.utils.data`: manejo de conjuntos de datos.
- Herramientas de ejecución sobre CPU y aceleradores compatibles.

PyTorch permite expresar la función neuronal mediante operaciones ordinarias sobre tensores, registrando las dependencias necesarias para aplicar backpropagation.

### Autograd

Consideremos:

$z=wx+b$

$L=(z-y)^2$

En PyTorch:

```
import torchx = torch.tensor([2.0])
y = torch.tensor([1.0])
w = torch.tensor([0.5], requires_grad=True)
b = torch.tensor([0.0], requires_grad=True)
z = w * x + b
loss = (z - y).pow(2).mean()
loss.backward()
print(w.grad)
print(b.grad)
```

La instrucción:

```
loss.backward()
```

calcula las derivadas de la pérdida respecto de los tensores que requieren gradiente.

Internamente se utiliza diferenciación automática en modo inverso, relacionada directamente con los fundamentos de backpropagation.

### Definición de una red

Una red densa sencilla puede definirse como:

```
import torch
import torch.nn as nnclass
 ChessValueNet(nn.Module):
     def __init__(self):
             super().__init__()
                     self.network = nn.Sequential(nn.Linear(781, 64),nn.ReL(),            nn.Linear(64, 1))
                         def forward(self, x):
                                 return self.network(x)
```

La estructura anterior representa una red 781–64–1.

Es una implementación didáctica que no reproduce automáticamente las características de un evaluador NPZ particular, como el término separado de contador de medias jugadas o su factor de calibración.

### Bucle de entrenamiento

El procedimiento general de entrenamiento contiene cuatro operaciones fundamentales:

```
optimizer.zero_grad()
prediction = model(inputs)
loss = criterion(prediction, targets)
loss.backward()optimizer.step()
```

Estas instrucciones representan respectivamente:

1. Limpiar gradientes acumulados.
2. Calcular las predicciones.
3. Medir el error y calcular sus derivadas.
4. Actualizar los parámetros.

Este es también el esquema básico documentado en los tutoriales oficiales de PyTorch.&#x20;


### Ejemplo completo de entrenamiento

El siguiente ejemplo genera datos sintéticos para demostrar el mecanismo de aprendizaje.

No constituye un entrenador de ajedrez completo, porque sus entradas son aleatorias y no representan posiciones legales.

```
import torch
import torch.nn as nn
from torch.utils.data import TensorDataset, DataLoadertorch.manual_seed(42)
# Datos sintéticos
X = torch.randn(10000, 781)
# Objetivo artificial en intervalo [-1, 1]
y = torch.tanh(    X[:, :10].sum(dim=1, keepdim=True) / 10)dataset = TensorDataset(X, y)loader = DataLoader(    dataset,    batch_size=128,    shuffle=True)class ValueNet(nn.Module):    
def __init__(self):
        super().__init__()
                self.net = nn.Sequential(            nn.Linear(781, 64),            nn.ReLU(),            nn.Linear(64, 1),            nn.Tanh()        )
                    def forward(self, x):
                            return self.net(x)device = torch.device()
```

El ejemplo utiliza AdamW con:

$\eta=10^{-3}$

y:

$\lambda=10^{-4}$

Estos valores son puntos de partida experimentales, no parámetros universalmente óptimos.

Para un entrenamiento real es necesario sustituir los datos sintéticos por posiciones codificadas y objetivos de evaluación.

### Entrenamiento de una red con doble cabeza

También es posible definir una arquitectura que produzca política y valor.

```
class PolicyValueNet(nn.Module):
    def __init__(self, input_size=781, action_size=4672):
            super().__init__()
                    self.body = nn.Sequential(            nn.Linear(input_size, 256),            nn.ReLU(),            nn.Linear(256, 128),            nn.ReLU()        )
                            self.policy = nn.Linear(            128,            action_size        )
                                    self.value = nn.Sequential(            nn.Linear(128, 1),            nn.Tanh()        )
                                        def forward(self, x):        h = self.body(x)
                                                policy_logits = self.policy(h)        value = self.value(h)
                                                        return policy_logits, value
```

La red devuelve dos resultados:

$(\ell,v)$

Para obtener una distribución de política deben enmascararse las acciones ilegales antes de aplicar Softmax.

Un entrenamiento con distribuciones objetivo puede utilizar:

```
import torch.nn.functional as F
policy_logits, value = model(positions)
# legal_mask: tensor booleano [batch, action_size]
masked_logits = policy_logits.masked_fill(    ~legal_mask,    -1e9)
log_probs = F.log_softmax(    masked_logits,    dim=-1)
policy_loss = -(    target_policy * log_probs).sum(dim=-1).mean()
value_loss = F.mse_loss(    value,    target_value)
loss = policy_loss + value_loss
optimizer.zero_grad()loss.backward()optimizer.step()
```

Se supone que:

- Todas las posiciones tienen al menos una acción legal.
- Las distribuciones objetivo están normalizadas.
- Las jugadas ilegales tienen probabilidad objetivo cero.
- El espacio de acciones utiliza una codificación consistente.
- Las posiciones terminales se tratan separadamente.

El código ilustra cómo PyTorch implementa el entrenamiento; no sustituye los componentes de reglas y generación de partidas.

### Conversión de modelos a formatos de inferencia

Una vez entrenada una red es posible exportar sus pesos.

Entre los formatos utilizados en diferentes ecosistemas se encuentran:

| Formato        | Uso característico                                            |
| -------------- | ------------------------------------------------------------- |
| `.pt` / `.pth` | Tensores o checkpoints de PyTorch                             |
| `.npz`         | Arreglos NumPy                                                |
| `.keras`       | Modelos del ecosistema Keras                                  |
| SavedModel     | Representación de modelos y funciones TensorFlow              |
| `.onnx`        | Intercambio de grafos de modelos                              |
| `.tflite`      | Inferencia TensorFlow Lite                                    |
| `.pb.gz`       | Formatos protobuf comprimidos usados por determinados motores |
| `.bin` / `.nn` | Formatos binarios específicos de evaluadores                  |

Debe tenerse presente que las extensiones no aseguran compatibilidad.

Un `.pb.gz` usado por LC0 tiene un esquema de red específico. No basta con comprimir arbitrariamente un archivo protobuf para producir una red compatible.

Lo mismo sucede con `.npz`: debe incluir los arreglos, dimensiones y convenciones esperados por el evaluador que lo cargará.

La exportación debe comprobar equivalencia numérica entre la salida del modelo original y la del motor de inferencia.

## Entrenamiento de redes de ajedrez

Independientemente de la arquitectura seleccionada, el proceso para entrenar redes
capaces de realizar las funciones de evaluación necesarias debe realizarse en varias etapas.

### Preparación de datos

Cada ejemplo de entrenamiento debe contener, según el objetivo:

$(s_i,y_i)$

o:

$(s_i,\pi_i,z_i)$

donde:

- $s_i$: posición.
- $y_i$: evaluación de referencia.
- $\pi_i$: política objetivo.
- $z_i$: resultado de partida.

Es fundamental mantener una convención uniforme de perspectiva.

Por ejemplo:

$E(s)>0$

puede representar ventaja blanca, o ventaja del jugador activo.

Ambas convenciones son válidas, pero no pueden mezclarse sin convertir los signos.

### Partición de entrenamiento y validación

Puede elegirse el conjunto de datos que se usará para el entrenamiento, en caso de ser menor que el total disponible deberá realizarse una selección o *muestreo*.

Esta selección se tomará a partidas completas.

### Selección de arquitectura

La arquitectura depende del objetivo.

Si la prioridad es inferencia rápida dentro de una búsqueda Alfa-Beta, una NNUE incremental puede ser adecuada.

Si interesa aprender patrones espaciales de manera directa, una CNN puede ser razonable.

Si se busca una política y valoración conjunta, puede utilizarse una red de doble cabeza.

Si interesa modelar relaciones globales entre casillas y se dispone de recursos suficientes, un Transformer constituye otra alternativa.

### Entrenamiento progresivo

Una estrategia experimental es comenzar con una red pequeña y aumentar su capacidad solamente cuando los resultados indiquen que existe una limitación representacional.

Puede utilizarse una progresión:

$\text{modelo pequeño} \rightarrow \text{modelo intermedio} \rightarrow \text{modelo grande}$

manteniendo el mismo conjunto de evaluación y criterios comparables.

Esto permite identificar el punto a partir del cual incrementar parámetros ya no proporciona mejoras proporcionales.

### Evaluación competitiva

El resultado final debe verificarse mediante partidas.

Las métricas útiles incluyen:

- Porcentaje de victorias, tablas y derrotas.
- Diferencia de Elo estimada, con intervalo de incertidumbre.
- Rendimiento frente a adversarios de distinta arquitectura.
- Tiempo de decisión por jugada.
- Nodos o evaluaciones por segundo, interpretados según el motor.
- Consumo de memoria.
- Precisión sobre posiciones tácticas conocidas.

Un error MSE más pequeño frente a Stockfish o LC0 no garantiza una mejora ajedrecística proporcional.

La calidad de una función de evaluación también depende de su interacción con la búsqueda.

## Comparación general de arquitecturas

| Arquitectura                          | Tamaño representativo                   | Principal fortaleza                          | Principal costo                              |
| ------------------------------------- | --------------------------------------- | -------------------------------------------- | -------------------------------------------- |
| NNUE compacta, 8 unidades/perspectiva | 1.680 coeficientes compactos            | Inferencia y almacenamiento reducidos        | Capacidad representacional limitada          |
| NPZ 781–64–1                          | 50 mil parámetros                       | Simplicidad y entrenamiento accesible        | Evaluación posicional limitada               |
| Cerebrum 2×256–32–1                   | 213 mil parámetros                      | Acumulación incremental y mayor capacidad    | Memoria y operaciones                        |
| CNN 2×16                              | Miles o decenas de miles, según cabezas | Patrones espaciales en dispositivos pequeños | Limitación de profundidad y filtros          |
| CNN 10×128                            | Millones                                | Modelado espacial profundo                   | Costo de inferencia                          |
| CNN 20×256                            | Decenas de millones                     | Alta capacidad representacional              | Memoria y procesamiento                      |
| Transformer 10×256                    | Millones                                | Relaciones globales por atención             | Multiplicaciones matriciales y entrenamiento |
| Transformer 15×512                    | Decenas de millones                     | Representación de mayor capacidad            | Recursos computacionales elevados            |

Las cifras de CNN y Transformer son orientativas y dependen de las cabezas, las capas auxiliares y las convenciones concretas de arquitectura.

La evolución de las redes neuronales muestra una transición desde modelos lógicos de umbral y clasificadores lineales hacia arquitecturas profundas capaces de aprender representaciones complejas.

El avance decisivo del entrenamiento moderno fue disponer de un procedimiento eficiente para calcular los gradientes de todos los parámetros.

Backpropagation utiliza la regla de la cadena en sentido inverso:

$\boxed{ \delta^{(\ell)}= (W^{(\ell+1)})^\top \delta^{(\ell+1)} \odot \sigma'(z^{(\ell)}) }$

y permite obtener:

$\boxed{ \nabla_\theta\mathcal L }$

Los optimizadores, como SGD, RMSprop, Adam y AdamW, utilizan esos gradientes para modificar los pesos de la red.

En ajedrez, las arquitecturas se diferencian principalmente por la manera en que representan el tablero, procesan las relaciones entre piezas y producen evaluaciones o políticas.

Las NNUE priorizan la actualización incremental y la eficiencia de inferencia. Las CNN utilizan filtros espaciales. Los transformers modelan relaciones entre tokens mediante atención. Las redes de doble cabeza permiten aprender simultáneamente valoración y preferencias de jugadas.

La destilación permite transferir parte del comportamiento de redes o motores de referencia a modelos más pequeños, aunque no puede garantizar que toda la información relevante sobreviva a la compresión.

Finalmente, PyTorch proporciona un entorno de diferenciación automática y optimización que permite implementar y entrenar estas arquitecturas mediante un mecanismo común:

$\boxed{ \text{Datos} \rightarrow \text{Red neuronal} \rightarrow \text{Pérdida} \rightarrow \text{Backpropagation} \rightarrow \text{Optimizador} \rightarrow \text{Nuevos pesos} }$

La decisión arquitectónica más importante para un motor de ajedrez no es seleccionar la red con mayor cantidad de parámetros, sino encontrar el equilibrio adecuado entre calidad de evaluación, costo de inferencia, capacidad de aprendizaje y profundidad de búsqueda.

1. McCulloch, W. S., & Pitts, W. (1943). A Logical Calculus of the Ideas Immanent in Nervous Activity. Bulletin of Mathematical Biophysics.
2. Hebb, D. O. (1949). The Organization of Behavior. Wiley.
3. Rosenblatt, F. (1958). The Perceptron: A Probabilistic Model for Information Storage and Organization in the Brain. Psychological Review.
4. Minsky, M., & Papert, S. (1969). Perceptrons. MIT Press.
5. Linnainmaa, S. (1970). The Representation of the Cumulative Rounding Error of an Algorithm as a Taylor Expansion of the Local Rounding Errors.
6. Werbos, P. J. (1974). Beyond Regression: New Tools for Prediction and Analysis in the Behavioral Sciences. Harvard University.
7. Rumelhart, D. E., Hinton, G. E., & Williams, R. J. (1986). [Learning Representations by Back-Propagating Errors](https://doi.org/10.1038/323533a0?utm_source=chatgpt.com). Nature.
8. LeCun, Y., Bottou, L., Bengio, Y., & Haffner, P. (1998). Gradient-Based Learning Applied to Document Recognition. Proceedings of the IEEE.
9. Kingma, D. P., & Ba, J. (2014). Adam: A Method for Stochastic Optimization. arXiv:1412.6980.
10. Loshchilov, I., & Hutter, F. (2019). Decoupled Weight Decay Regularization. ICLR.
11. He, K., Zhang, X., Ren, S., & Sun, J. (2016). Deep Residual Learning for Image Recognition. CVPR.
12. Hu, J., Shen, L., & Sun, G. (2018). Squeeze-and-Excitation Networks. CVPR.
13. Vaswani, A., et al. (2017). [Attention Is All You Need](https://arxiv.org/abs/1706.03762?utm_source=chatgpt.com).
14. Silver, D., et al. (2018). A General Reinforcement Learning Algorithm that Masters Chess, Shogi, and Go through Self-Play. Science.
15. Hinton, G., Vinyals, O., & Dean, J. (2015). Distilling the Knowledge in a Neural Network. arXiv:1503.02531.
16. [Stockfish — Documentación de NNUE](https://official-stockfish.github.io/docs/nnue-pytorch-wiki/docs/nnue.html?utm_source=chatgpt.com).
17. [Leela Chess Zero — Arquitecturas neuronales y backends](https://lczero.org/dev/backend/?utm_source=chatgpt.com).
18. [PyTorch — Tutorial de entrenamiento](https://docs.pytorch.org/tutorials/beginner/introyt/trainingyt?utm_source=chatgpt.com).
19. [PyTorch — AdamW y sus parámetros](https://docs.pytorch.org/docs/stable/generated/torch.optim.AdamW?utm_source=chatgpt.com).

1. Goodfellow, I., Bengio, Y. y Courville, A. (2016). *Deep Learning*. MIT Press. Especialmente capítulos 6–10 y 14. [Edición en línea](https://www.deeplearningbook.org/).
2. LeCun, Y., Bottou, L., Bengio, Y. y Haffner, P. (1998). Gradient-Based Learning Applied to Document Recognition. *Proceedings of the IEEE*, 86(11), 2278–2324. [DOI](https://doi.org/10.1109/5.726791).
3. Hochreiter, S. y Schmidhuber, J. (1997). Long Short-Term Memory. *Neural Computation*, 9(8), 1735–1780. [DOI](https://doi.org/10.1162/neco.1997.9.8.1735). Complemento: [documentación de LSTM de PyTorch](https://docs.pytorch.org/docs/stable/generated/torch.nn.LSTM.html).
4. Cho, K. et al. (2014). Learning Phrase Representations using RNN Encoder–Decoder for Statistical Machine Translation. *EMNLP*. [ACL Anthology](https://aclanthology.org/D14-1179/).
5. PyTorch. [Documentación técnica de GRU](https://docs.pytorch.org/docs/stable/generated/torch.nn.GRU.html). Incluye las convenciones particulares de su implementación.
6. Goodfellow, I. et al. (2014). Generative Adversarial Nets. *NeurIPS*. [Publicación original](https://papers.neurips.cc/paper/2014/hash/f033ed80deb0234979a61f95710dbe25-Abstract.html).
7. Vaswani, A. et al. (2017). Attention Is All You Need. *NeurIPS*. [arXiv:1706.03762](https://arxiv.org/abs/1706.03762).

La descripción de las arquitecturas compactas, NPZ y Cerebrum se ha contrastado con los fuentes disponibles. Las demás familias se describen según sus principios matemáticos y documentación técnica pública.

## TensorFlow: origen, funciones y papel en el aprendizaje neuronal

**TensorFlow** es una plataforma de código abierto para computación numérica y aprendizaje automático desarrollada inicialmente por Google Brain. Fue presentada públicamente el **9 de noviembre de 2015** como una evolución de las infraestructuras internas de Google, entre ellas *DistBelief*. Su objetivo era facilitar el desarrollo y la ejecución de algoritmos de aprendizaje a distintas escalas: desde una computadora individual hasta sistemas distribuidos de múltiples dispositivos.

En 2016, Martín Abadi y colaboradores describieron formalmente TensorFlow como un sistema que representa cálculos mediante **grafos de flujo de datos**. Los nodos ejecutan operaciones matemáticas sobre tensores y pueden distribuirse entre CPU, GPU y aceleradores especializados (TPU).

Con **TensorFlow 2** (2019) se popularizó la ejecución inmediata (*eager execution*), que simplificó la programación y depuración, y se consolidó Keras como API de alto nivel.

TensorFlow sirve para **definir, entrenar, evaluar, guardar y ejecutar modelos de aprendizaje automático**. También se utiliza para cómputo numérico diferenciable fuera de las redes neuronales.

Sus capacidades esenciales incluyen:

- **Tensores (`tf.Tensor`):** arreglos multidimensionales para entradas, pesos, activaciones y salidas.
- **Operaciones numéricas:** productos matriciales, convoluciones, normalización y transformaciones.
- **Diferenciación automática:** obtención de derivadas y gradientes mediante `tf.GradientTape`.
- **Aceleración:** ejecución en CPU, GPU y TPU, cuando el entorno lo permite.
- **Distribución:** entrenamiento sobre varios dispositivos o máquinas.
- **Persistencia:** almacenamiento de pesos, checkpoints y exportación para inferencia.

TensorFlow **no es una arquitectura neuronal**: es el motor que ejecuta las operaciones que constituyen una arquitectura determinada.

| Dimensión | Opciones | Impacto |
|---|---|---|
| Ejecución | Eager / `tf.function` (grafos) | Facilidad de depuración y posibilidades de optimización |
| Hardware | CPU / GPU / TPU | Rendimiento, memoria disponible y compatibilidad |
| Precisión | FP32 / FP64 / precisión mixta FP16 o BF16 | Velocidad, memoria y estabilidad numérica |
| Distribución | Un dispositivo / múltiples dispositivos | Escalabilidad y sincronización |
| Construcción | Keras / API TensorFlow de bajo nivel | Productividad frente a control |
| Entrada de datos | Arrays / `tf.data.Dataset` | Preprocesamiento y alimentación eficiente |
| Salida | Checkpoints / SavedModel / otros formatos compatibles | Reanudación del aprendizaje y despliegue |

**Hiperparámetros del entrenamiento:** tamaño de lote (*batch size*), épocas, tasa de aprendizaje (*learning rate*), optimizador, función de pérdida, regularización, planificación de la tasa de aprendizaje y parada temprana. Los define el desarrollador; TensorFlow proporciona los mecanismos para aplicarlos.

Sea una red con parámetros $(\theta)$, entrada $(x)$y salida $(\hat y=f_\theta(x))$. Para datos supervisados $((x_i,y_i))$, se minimiza una función de pérdida:

${L}(\theta)=\frac{1}{N}\sum_{i=1}^N\ell(f_\theta(x_i),y_i)$

El procedimiento básico comprende:

1. **Propagación hacia adelante:** la red calcula las predicciones.
2. **Evaluación de la pérdida:** se mide la discrepancia con el objetivo.
3. **Retropropagación:** TensorFlow calcula derivadas mediante diferenciación automática y la regla de la cadena.
4. **Optimización:** se actualizan los parámetros para reducir la pérdida.
5. **Validación:** se comprueba la capacidad de generalización.
6. **Guardado:** se conservan pesos y, cuando corresponde, estado del optimizador.

Con descenso por gradiente:


$\theta_{t+1}=\theta_t-\eta\nabla_\theta\mathcal{L}(\theta_t)$


donde $(\eta)$es la tasa de aprendizaje. **Adam** adapta las actualizaciones usando momentos del gradiente; **AdamW** añade decaimiento de pesos desacoplado. TensorFlow implementa el cálculo matemático requerido, pero no garantiza convergencia ni evita automáticamente el sobreajuste.

**Keras no es un tipo de red neuronal**, sino una API que simplifica la construcción, el entrenamiento y la evaluación de modelos.

En las versiones modernas, **Keras 3 es multibackend**: puede utilizar TensorFlow, JAX o PyTorch como motor de ejecución. Para emplear TensorFlow:

```python
import os
os.environ["KERAS_BACKEND"] = "tensorflow"  # Antes de importar keras

import keras
from keras import layers

model = keras.Sequential([
    layers.Input(shape=(32,)),
    layers.Dense(64, activation="relu"),
    layers.Dense(1)
])

model.compile(
    optimizer=keras.optimizers.Adam(learning_rate=1e-3),
    loss="mse",
    metrics=["mae"]
)

# model.fit(x_train, y_train, batch_size=64, epochs=20)
```

En este ejemplo, **Keras** declara las capas y organiza el entrenamiento; **TensorFlow**, como backend, realiza las operaciones y calcula los gradientes.

Keras ofrece tres estilos principales: `Sequential` para cadenas lineales de capas, API funcional para modelos con ramificaciones y múltiples entradas/salidas, y subclases personalizadas para lógica más compleja.

Un modelo Keras que utiliza operaciones exclusivas de TensorFlow no es necesariamente portable a todos los backends; `keras.ops` permite escribir componentes más independientes.

La expresión «red transformacional Keras» puede confundirse con **Transformer**, una arquitectura neuronal basada en atención. Un Transformer **puede implementarse en Keras**, que a su vez puede ejecutar sus cálculos mediante TensorFlow.

La atención utiliza tres proyecciones de la entrada $(X)$:


$Q=XW_Q,\qquad K=XW_K,\qquad V=XW_V.$

La atención escalada se define por:

$\text{Attention}(Q,K,V)=
\text{softmax}\left(\frac{QK^\top}{\sqrt{d_k}}+M\right)V,$

donde $(d_k)$ es la dimensión de las claves y $(M)$una máscara opcional.

Un bloque Transformer normalmente combina **atención multi-cabeza**, conexiones residuales, normalización y una red *feed-forward*. Durante el entrenamiento, TensorFlow puede calcular los gradientes de las matrices de proyección, embeddings y demás parámetros.

**Roles separados:**

- **Transformer:** define cómo interactúan los elementos de una secuencia o representación.
- **Keras:** proporciona capas como `MultiHeadAttention` y herramientas de entrenamiento.
- **TensorFlow:** ejecuta los productos matriciales y calcula las derivadas cuando se usa como backend.
- **Optimizador:** ajusta los pesos.
- **Modelo entrenado:** realiza inferencia sin retropropagación habitual.

Los Transformers son adecuados para múltiples problemas secuenciales, pero no son automáticamente superiores a redes densas o convolucionales para todos los dominios.

TensorFlow y Keras pueden entrenar distintas arquitecturas que luego se integran en un motor ajedrecístico:

| Arquitectura | Entrada típica | Salida | Observación |
|---|---|---|---|
| MLP | Características del tablero | Valor de posición | Sencilla, su rendimiento depende de la representación |
| NNUE | Características dispersas e incrementales | Evaluación | Especialmente pensada para inferencia eficiente en motores |
| CNN residual | Planos que describen la posición | Valor y/o política | Frecuente en sistemas de estilo AlphaZero |
| Transformer | Tokens de piezas, casillas o historial | Valor, política u otras | Permite modelar relaciones mediante atención |
| Red con dos cabezas | Representación compartida | Política $(p(a\mid s))$y valor $(v(s))$| Útil con búsqueda MCTS |

**Entrenamiento e inferencia son etapas diferentes.** Una red puede entrenarse en una GPU con TensorFlow y después ejecutar sus pesos en C++, TensorFlow Lite u otro runtime compatible. La exportación, conversión y cuantización (por ejemplo, INT8) requieren comprobar tipos de operaciones y precisión resultante. Un archivo `.keras` no se ejecuta directamente como firmware de un microcontrolador.

La búsqueda **MCTS** utiliza predicciones de política y valor, pero es un algoritmo de búsqueda separado del entrenamiento de la red.

* Ventajas y limitaciones

**Ventajas:** diferenciación automática, flexibilidad de arquitecturas, integración con aceleradores, experimentación reproducible, entrenamiento distribuido y herramientas de exportación.

**Limitaciones:** requisitos de memoria, compatibilidad de dispositivos y controladores, dificultad de despliegue embebido, diferencias entre formatos y riesgo de sobreajuste. La elección de TensorFlow no sustituye la selección cuidadosa de datos, objetivos e hiperparámetros.

La distinción fundamental es:

> **Arquitectura neuronal:** qué función se aprende (MLP, CNN, NNUE, Transformer).  
> **Keras:** cómo se expresa y entrena el modelo mediante una API.  
> **TensorFlow:** cómo se ejecutan los cálculos y se obtienen gradientes, cuando es el backend elegido.  
> **Runtime de inferencia:** cómo se usan los pesos entrenados en el dispositivo de destino.

Para desarrollar una red conviene definir primero la representación de los datos, el objetivo de aprendizaje y las restricciones de inferencia. Después se eligen arquitectura, framework, optimizador y estrategia de entrenamiento.

## Formatos de almacenamiento

Existen formatos capaces de almacenar **una red neuronal completa, incluyendo su arquitectura, las operaciones que realiza, sus parámetros y los pesos aprendidos**, de manera que un mismo programa pueda cargar y ejecutar redes de arquitecturas diferentes sin tener que programar explícitamente cada una.

El formato que más extendido es **ONNX (Open Neural Network Exchange)**, un archivo de pesos no necesariamente describe una red neuronal**.

Podemos distinguir tres niveles de información.

| Nivel                | Contenido                                             | Ejemplos                                          |
| -------------------- | ----------------------------------------------------- | ------------------------------------------------- |
| 1. Pesos             | Tensores, coeficientes y sesgos                       | `.npz`, `.safetensors`, `state_dict` de PyTorch   |
| 2. Arquitectura      | Capas, conexiones, activaciones, dimensiones          | Configuraciones de Keras, definiciones de modelos |
| 3. Modelo ejecutable | Pesos, grafo de operaciones y semántica computacional | `.onnx`, TensorFlow SavedModel, `.tflite`, `.pt2` |

La tercera categoría es la que resulta de mayor interés.

Por ejemplo, un archivo ONNX puede especificar que una red tiene una entrada de 768 características, seguida de una capa lineal con 256 neuronas, una activación ReLU, otra capa de 32 neuronas y una salida escalar.

También puede describir redes convolucionales, recurrentes, con mecanismos de atención, conexiones residuales y estructuras considerablemente más complejas.

Todo ello mediante un grafo de operaciones, sin necesidad de que el programa consumidor conozca previamente el diseño concreto de la red.

### ONNX: representación universal

ONNX es un formato abierto pensado para intercambiar modelos entre frameworks y motores de inferencia.

Un archivo `.onnx` incluye principalmente:

- **Grafo computacional:** qué operaciones se ejecutan y cómo se conectan.
- **Pesos y constantes:** matrices, vectores, sesgos y otros parámetros.
- **Tipos y dimensiones:** entradas, salidas y tensores intermedios.
- **Operadores:** convoluciones, multiplicaciones matriciales, normalizaciones, activaciones, atención y otras operaciones.
- **Versionado de operadores (opsets):** define la semántica de las operaciones empleadas.

La representación está estandarizada mediante una especificación formal.

[MODELO A — Red totalmente conectada

Entrada (768)

Gemm (768 → 256)

ReLU

Gemm (256 → 1)

Evaluación escalar

MODELO B — Red convolucional con dos cabezas

Tablero (8 × 8 × C)

Conv + ReLU

Bloques residuales

**Policy head**

Probabilidades de jugadas

**Value head**

Valor de posición

Ambos modelos pueden representarse mediante archivos ONNX y ejecutarse con el mismo runtime, siempre que soporte sus operadores.

La diferencia de arquitectura está definida en los archivos, no en la lógica específica del programa que los carga.

### Comparación de los formatos más importantes

| Formato                    | Arquitectura y operaciones     | Pesos | Portabilidad                               |
| -------------------------- | ------------------------------ | ----- | ------------------------------------------ |
| **ONNX** `.onnx`           | Sí, grafo completo             | Sí    | Muy alta                                   |
| TensorFlow SavedModel      | Sí                             | Sí    | Alta, ecosistema TensorFlow                |
| LiteRT / TFLite `.tflite`  | Sí                             | Sí    | Alta en dispositivos embebidos compatibles |
| PyTorch Export `.pt2`      | Sí                             | Sí    | Principalmente ecosistema PyTorch          |
| Keras `.keras`             | Sí, para modelos serializables | Sí    | Principalmente Keras                       |
| PyTorch `state_dict` `.pt` | No                             | Sí    | Requiere definir la arquitectura           |
| SafeTensors                | No                             | Sí    | Alta para intercambio de tensores          |
| NumPy `.npz`               | No, salvo convención propia    | Sí    | Alta para datos                            |

El formato `.pt` merece especial atención: **la extensión no garantiza qué información contiene**. Un archivo PyTorch puede contener simplemente un `state_dict`, un checkpoint más elaborado o una representación exportada mediante otras herramientas.

TensorFlow SavedModel y PyTorch Export también contienen una representación computacional del modelo, además de sus parámetros.

### Secuencias, contadores y recurrencia

ONNX no se limita a redes feedforward.

Dispone de operadores de control de flujo como:

- `If`: ejecución condicional.
- `Loop`: iteraciones y actualización de variables entre iteraciones.
- `Scan`: procesamiento secuencial, especialmente útil para modelos recurrentes.

Esto permite representar, por ejemplo, redes RNN y LSTM y determinados mecanismos de memoria interna.
ONNX 1.24.0 documentation+1

Sin embargo, hay una restricción importante: el grafo describe **la computación de la red**, no necesariamente la lógica completa del programa que la utiliza.

En ajedrez, el archivo puede definir cómo transformar tensores de entrada en evaluaciones o probabilidades. Pero normalmente no define el generador de jugadas legales, Minimax, Alpha-Beta o MCTS.

Y una red NNUE optimizada mediante acumuladores incrementales podría requerir lógica adicional, aunque su evaluación matemática pueda expresarse como un grafo.

En un proyecto relacionado con ajedrez hay varios motores que utilizan modelos neuronales distintos: evaluadores NNUE, redes totalmente conectadas y redes convolucionales con salidas de política y valor.

Una arquitectura común podría ser:

**Motor de ajedrez**

Minimax / Alpha-Beta / MCTS

**Interfaz genérica de evaluación**

Preparación de entradas y lectura de salidas

**Runtime ONNX**

CPU

GPU

Otros aceleradores

**NNUE**

Valor escalar

.onnx

**CNN**

Política + valor

.onnx

**MLP**

Evaluación

.onnx

ONNX Runtime permite ejecutar los modelos mediante una API común, seleccionando proveedores de ejecución para CPU, GPU y otros aceleradores.
El problema más importante no sería la compatibilidad entre arquitecturas, sino la **compatibilidad semántica de sus entradas y salidas**.

Por ejemplo, dos redes pueden recibir tensores con la misma dimensión y, sin embargo, representar las piezas, colores o casillas de manera distinta. Un runtime no puede deducir automáticamente esa semántica a partir de las dimensiones.

Habría que definir un contrato adicional que especificara:

- La codificación del tablero.
- La perspectiva de evaluación y sus unidades.
- La correspondencia entre índices de salida y movimientos.
- La cuantización y escalado utilizados.
- El tratamiento de acumuladores y estados persistentes.


## ReLU en redes neuronales

ReLU (*Rectified Linear Unit*, unidad lineal rectificada) es una función de activación que convierte las entradas negativas en cero y conserva las positivas:


$\text{ReLU}(z)=\max(0,z)=\begin{cases}0,&z\leq0\\z,&z>0.\end{cases}$

<div align="center" style="break-inside: avoid;">
  <img src="images/01_relu.png" alt="Gráfica de la función ReLU" style="width: 400px; height: 300px; object-fit: contain;">
</div>

**Figura 1.** El semieje negativo se anula; el positivo se transmite con pendiente 1.

| Entrada $z$ | ReLU($z$) |
|---:|---:|
| -5 | 0 |
| -1 | 0 |
| 0 | 0 |
| 0,5 | 0,5 |
| 3 | 3 |

No es una regla para elegir pesos, ni una función de pérdida, ni un algoritmo de aprendizaje. Es la transformación que se aplica al valor previo a la activación de una neurona.

Dadas las entradas $\mathbf{x}\in\mathbb R^n$, pesos $\mathbf w\in\mathbb R^n$ y sesgo $b$:

$z=\mathbf w^T\mathbf x+b=\sum_{i=1}^n w_i x_i+b,\qquad a=\text{ReLU}(z).$

En una capa de $m$ neuronas, $\mathbf a=\text{ReLU}(W\mathbf x+\mathbf b)$, aplicada componente a componente. En una red de $L$ capas se escribe $\mathbf a^{(\ell)}=f_\ell(W^{(\ell)}\mathbf a^{(\ell-1)}+\mathbf b^{(\ell)})$.

Si $\mathbf x=(2,-1,3)$, $\mathbf w=(0,5,2,-1)$ y $b=0,5$, entonces

$z=(0,5)(2)+(2)(-1)+(-1)(3)+0,5=-3,5,\quad a=0.$

Con la misma entrada, otra neurona con $\mathbf w=(1,-1,0,5)$ y $b=-1$ obtiene $z=2+1+1,5-1=3,5$ y $a=3,5$. La activación depende del producto escalar y del sesgo: las entradas negativas no se anulan por sí solas, sino por el resultado **total** $z$.

Para entender la importancia de introducir aspectos no-lineales en la red consideremos dos transformaciones afines consecutivas sin activación se pueden fusionar:

$\mathbf h=W_1\mathbf x+\mathbf b_1,\qquad \mathbf y=W_2\mathbf h+\mathbf b_2$

$\Rightarrow\quad \mathbf y=(W_2W_1)\mathbf x+(W_2\mathbf b_1+\mathbf b_2).$

La composición sigue siendo afín, aunque existan muchas capas. Insertar ReLU rompe esa equivalencia global:

$\mathbf y=W_2\text{ReLU}(W_1\mathbf x+\mathbf b_1)+\mathbf b_2.$

La nueva función es **lineal por tramos**: en regiones de entrada donde se mantiene el mismo patrón de neuronas encendidas/apagadas, se comporta como una transformación afín diferente. Las fronteras aparecen donde $w_i^T\mathbf x+b_i=0$.

<div align="center" style="break-inside: avoid;">
  <img src="images/07_regiones.png" alt="Dos neuronas ReLU inducen regiones lineales por tramos" style="width: 400px; height: 300px; object-fit: contain;">
</div>

**Figura 2.** Combinación de dos activaciones $\max(0,x_1+x_2-1)+\max(0,x_1-x_2-0,5)$; las fronteras visibles delimitan regiones con diferentes pendientes.

La universalidad aproximadora requiere condiciones sobre anchura, arquitectura, dominio y activaciones: no significa que cualquier red pequeña represente automáticamente cualquier función.

Para $z\neq 0 : \text{ReLU}'(z)=\begin{cases}0,&z<0\\1,&z>0.\end{cases}$

En $z=0$ la derivada clásica **no existe** porque las pendientes laterales difieren. En aprendizaje automático suele asignarse la subderivada 0, una convención de implementación; cualquier valor entre 0 y 1 es una subderivada admisible de la función convexa en el origen.

<div align="center" style="break-inside: avoid;">
  <img src="images/02_gradiente.png" alt="Derivada de ReLU" style="width: 400px; height: 300px; object-fit: contain;">
</div>

**Figura 3.** Gradiente nulo para entradas negativas y unitario para entradas positivas. 
El valor puntual en cero responde a una convención.

Sea $\mathcal L$ la pérdida de la red. Para $z=\mathbf w^T\mathbf x+b$ y $a=\text{ReLU}(z)$, aplicamos la regla de la cadena:

$\frac{\partial\mathcal L}{\partial w_i}=\frac{\partial\mathcal L}{\partial a}\,\text{ReLU}'(z)\,x_i,\qquad \frac{\partial\mathcal L}{\partial b}=\frac{\partial\mathcal L}{\partial a}\,\text{ReLU}'(z).$

Cuando $z>0$, la derivada de la activación es 1 y el gradiente de esa neurona puede transmitirse. Cuando $z<0$, el gradiente local respecto de $\mathbf w$ y $b$ es cero para ese ejemplo. Esto no implica que **toda** la red deje de entrenar: las demás neuronas y caminos pueden seguir recibiendo gradientes.

Supongamos una neurona con entrada $x=2$, peso $w=1$, $b=0$, objetivo $t=1$ y pérdida cuadrática $\mathcal L=\frac12(a-t)^2$.

- $z=2$, $a=2$, $\mathcal L=0,5$.
- $\frac{\partial\mathcal L}{\partial a}=a-t=1$.
- $\frac{\partial\mathcal L}{\partial w}=1\cdot1\cdot2=2$.
- Con tasa de aprendizaje $\eta=0,1$: $w_{nuevo}=1-0,1(2)=0,8$.

Con $x=-2$, $w=1$, $b=0$ resulta $z=-2$, $a=0$ y la derivada respecto de $w$ es cero: esa muestra no corrige el peso a través de ReLU.

**Ventajas principales:** cálculo barato (comparación con cero), derivada sencilla en casi todo punto, ausencia de saturación para $z>0$ y activaciones exactamente nulas que generan representaciones dispersas. El trabajo de Glorot, Bordes y Bengio (2011) mostró el interés de las neuronas rectificadas para el entrenamiento profundo y la dispersión de activaciones.

**Limitaciones principales:**

1. **Dying ReLU:** una neurona puede permanecer con $z\le0$ para todos los ejemplos accesibles, recibiendo gradiente local nulo y dejando de actualizarse por esa vía. Puede estar asociado con inicialización inadecuada, sesgos y tasas de aprendizaje excesivas. No debe confundirse con una neurona que se apaga solamente para algunas muestras.
2. **Activaciones positivas no acotadas:** pueden adquirir magnitudes grandes, requiriendo atención a escalas, inicialización y normalización.
3. **No diferenciabilidad puntual en cero:** suele ser inocua para el entrenamiento práctico, pero es un detalle matemático real.
4. **Salida no centrada en cero:** su distribución puede exigir técnicas de inicialización y normalización apropiadas.

Si los pesos son independientes, aproximadamente centrados y la entrada cumple hipótesis habituales de propagación de varianza, una inicialización adecuada para ReLU es

$\text{Var}(w_{ij})\approx\frac{2}{n_{in}},\quad w_{ij}\sim\mathcal N(0,2/n_{in}),$

con el fin de mitigar cambios pronunciados de varianza entre capas. No es un teorema universal aplicable a toda arquitectura, distribución de datos o variante. Fue desarrollado en el contexto de redes con rectificadores por He y colaboradores (2015).

### Variantes de ReLU y funciones alternativas

#### Leaky ReLU

$$
f(x) = \begin{cases}
x, & x \ge 0 \\
\alpha x, & x < 0,
\end{cases}
\qquad 0 < \alpha < 1.
$$

Por ejemplo, con $\alpha=0,01$ una entrada $-2$ produce $-0,02$, mientras ReLU devuelve 0. Mantiene una vía de gradiente para entradas negativas; esto reduce algunas situaciones de neuronas bloqueadas, pero no asegura mejor precisión.

#### PReLU (Parametric ReLU)

$f(x)=\max(0,x)+a\min(0,x).$

Se parece a Leaky ReLU, pero la pendiente $a$ del segmento negativo es un **parámetro entrenable**, que puede compartirse por capa o aprenderse por canal. El gradiente respecto de ese parámetro es $\partial f/\partial a=\min(0,x)$. La propuesta de He y colaboradores (2015) busca adaptar la activación a los datos.

<div align="center" style="break-inside: avoid;">
  <img src="images/03_rectificadores.png" alt="ReLU, Leaky ReLU y PReLU" style="width: 400px; height: 300px; object-fit: contain;">
</div>

**Figura 4.** Leaky ReLU y PReLU mantienen pendiente distinta de cero en la mitad negativa. Se muestran pendientes ilustrativas $0,1$ y $0,3$.

#### RReLU (Randomized Leaky ReLU)

Durante el entrenamiento se emplea una pendiente negativa $a$ elegida aleatoriamente dentro de un intervalo prefijado. Durante la inferencia se usa normalmente una pendiente determinista, como su media. Introduce una forma de aleatorización que puede actuar como regularización, pero no siempre mejora el entrenamiento.

#### ReLU6 y activaciones acotadas

$\text{ReLU6}(x)=\min(6,\max(0,x)).$

Es lineal entre 0 y 6 y saturada fuera de ese intervalo. Se utiliza en algunas redes eficientes, especialmente cuando la representación numérica y la cuantización son consideraciones centrales. El techo superior introduce gradiente cero para entradas mayores que 6.

#### Thresholded ReLU

Una versión con umbral $\theta$ puede definirse como $f(x)=x$ si $x>\theta$ y $0$ en otro caso. No debe confundirse con la **ReLU desplazada** $\max(0,x-\theta)$: en general son funciones diferentes, y la primera puede ser discontinua si $\theta\ne0$.

<div align="center" style="break-inside: avoid;">
  <img src="images/04_umbral_recorte.png" alt="Variaciones de umbral y límite superior" style="width: 400px; height: 300px; object-fit: contain;">
</div>

**Figura 5.** Para visualizar la diferencia se muestra un recorte superior en 3 (variante ilustrativa de ReLU acotada) y una ReLU desplazada. La ReLU6 estándar tiene tope **6**, no 3.

#### ELU (Exponential Linear Unit)

$$\text{ELU}(x)=\begin{cases}x,&x>0\\\alpha(e^x-1),&x\le0.\end{cases}$$

Su rama negativa es suave y está acotada inferiormente por $-\alpha$. Para $x$ muy negativo, su derivada tiende a cero. Tiene costo de evaluación mayor que ReLU por la exponencial.

#### SELU (Scaled ELU)

$$
\text{SELU}(x) = \lambda \begin{cases}
x, & x > 0 \\
\alpha(e^x - 1), & x \le 0,
\end{cases}
$$

con constantes convencionales aproximadas $\alpha=1,673263$ y $\lambda=1,050701$. Forma parte de las **redes auto-normalizantes**, bajo supuestos de arquitectura e inicialización específicos. No se obtienen automáticamente esas propiedades sustituyendo ReLU por SELU en cualquier red.

<div align="center" style="break-inside: avoid;">
  <img src="images/06_elu_selu.png" alt="ELU y SELU" style="width: 400px; height: 300px; object-fit: contain;">
</div>
**Figura 6.** ELU y SELU permiten activaciones negativas y muestran saturación para valores suficientemente negativos.

#### Softplus

$\text{Softplus}(x)=\ln(1+e^x),\qquad \text{Softplus}'(x)=\sigma(x)=\frac{1}{1+e^{-x}}.$

Es una aproximación diferenciable de la ReLU: no introduce el quiebre agudo en cero. Softplus es estrictamente positiva, nunca exactamente cero para valores finitos.

#### SiLU / Swish

$\text{SiLU}(x)=x\sigma(x)=\frac{x}{1+e^{-x}}.$

La formulación Swish incluye $f(x)=x\sigma(\beta x)$, con $\beta$ fijo o ajustable según el modelo; con $\beta=1$ coincide con SiLU. Es suave y puede producir valores negativos pequeños. Ha funcionado bien en arquitecturas profundas, aunque resulta más costosa que ReLU.

#### GELU (Gaussian Error Linear Unit)

$\text{GELU}(x)=x\Phi(x),$

donde $\Phi$ es la función de distribución acumulada de una normal estándar. A diferencia de la compuerta dura basada en el signo, GELU pondera continuamente cada entrada. Se utiliza en numerosas arquitecturas Transformer. Su cálculo directo es más complejo que ReLU, aunque existen aproximaciones.

#### Mish

$\text{Mish}(x)=x\tanh(\text{Softplus}(x)).$

Es suave, permite valores ligeramente negativos y añade costo computacional. Puede ser competitiva en algunas arquitecturas, pero no es una sustitución universalmente superior.

<div align="center" style="break-inside: avoid;">
  <img src="images/05_suaves.png" alt="Comparación de funciones suaves" style="width: 400px; height: 300px; object-fit: contain;">
</div>

**Figura 7.** ReLU es lineal por tramos; SiLU, GELU y Softplus cambian la activación de manera gradual. Softplus permanece positiva.

#### Comparación entre modelos

| Función | Rama negativa | Derivada en cero | Parámetros entrenables | Rasgo destacado |
|---|---|---|---|---|
| ReLU | Cero | No existe; subgradiente convencional | No | Simple y dispersa |
| Leaky ReLU | Pendiente fija $\alpha$ | Salto de derivada si $\alpha\ne1$ | No | Reduce bloqueos |
| PReLU | Pendiente aprendida $a$ | Igual limitación salvo $a=1$ | Sí | Flexibilidad por canal |
| ReLU6 | Cero | Quiebres en 0 y 6 | No | Acotada, útil en algunos entornos cuantizados |
| ELU | Exponencial saturante | Suave en cero si $\alpha=1$ | No, en uso habitual | Salidas negativas |
| SELU | Exponencial saturante escalada | Suave con parámetros convencionales | No, en uso habitual | Auto-normalización condicionada |
| Softplus | Suave y positiva | Sí | No | Aproximación suave |
| SiLU | Suave, parcialmente negativa | Sí | No, para $\beta=1$ | Compuerta sigmoidal |
| GELU | Suave, parcialmente negativa | Sí | No | Ponderación probabilística continua |
| Mish | Suave, parcialmente negativa | Sí | No | Suavidad y no monotonía |

### ReLU en redes NNUE y modelos de ajedrez

Una NNUE toma una representación del tablero $\phi(s)$ y calcula transformaciones densas pequeñas, con actualización incremental de la primera capa en arquitecturas que lo permiten:

$\mathbf h_1=\text{ReLU}(W_1\phi(s)+\mathbf b_1),\qquad \mathbf h_2=\text{ReLU}(W_2\mathbf h_1+\mathbf b_2).$

La salida de evaluación puede expresarse, simplificando, como $v(s)=W_3\mathbf h_2+b_3$. Algunas implementaciones NNUE usan **Clipped ReLU** o rectificadores cuantizados, no necesariamente la ReLU ilimitada. Por eso no conviene suponer que todas las NNUE comparten el mismo rango de activación.

Una versión acotada habitual conceptualmente es

$\text{CReLU}(x)=\min(C,\max(0,x)),$

con límite $C$ dependiente del formato interno y las escalas de cuantización. En aritmética entera, el cálculo puede implementarse como saturación/clamp. El costo computacional bajo y la posibilidad de usar enteros son argumentos importantes al diseñar evaluadores para CPU o microcontroladores.

En el contexto de redes neuronales, la sigla CReLU también se utiliza en otros trabajos para *Concatenated ReLU*, $[\text{ReLU}(x),\text{ReLU}(-x)]$. Conviene especificar siempre el significado y la ecuación de la variante usada.

Si un acumulador interno entero entrega $z=185$ y la activación se limita al intervalo $[0,127]$, la salida es $127$. Si entrega $z=-42$, la salida es 0. En ambos casos la saturación es barata. Sin embargo, para reproducir una red real hay que conocer las escalas, el orden de operaciones, los anchos de palabra y los posibles desplazamientos de bits: una función de activación no determina por sí sola la equivalencia entre una versión flotante y otra INT8.

#### Implementación con PyTorch

```python
import torch
import torch.nn as nn

x = torch.tensor([-3.0, -0.5, 0.0, 0.5, 3.0])

funciones = {
    "ReLU": nn.ReLU(),
    "Leaky ReLU": nn.LeakyReLU(negative_slope=0.01),
    "PReLU": nn.PReLU(num_parameters=1, init=0.25),
    "ReLU6": nn.ReLU6(),
    "ELU": nn.ELU(alpha=1.0),
    "SELU": nn.SELU(),
    "Softplus": nn.Softplus(),
    "SiLU": nn.SiLU(),
    "GELU": nn.GELU(),
    "Mish": nn.Mish(),
}

for nombre, f in funciones.items():
    print(nombre, f(x).detach().tolist())

modelo = nn.Sequential(
    nn.Linear(128, 64),
    nn.ReLU(),
    nn.Linear(64, 32),
    nn.ReLU(),
    nn.Linear(32, 1),  # sin ReLU final: salida de regresión con signo
)
```

**Elección de activación de salida:** en regresión, la salida puede ser lineal; en clasificación binaria se suelen usar logits con `BCEWithLogitsLoss` y en clasificación multiclase logits con `CrossEntropyLoss`. Aplicar ReLU al resultado final puede impedir valores negativos necesarios para una evaluación de ajedrez en centipeones.

#### Cómo elegir una activación: criterio experimental

No existe una activación óptima independiente del problema. Para comparar funciones deben mantenerse fijas arquitectura, datos, semilla (o un conjunto de semillas), presupuesto de entrenamiento, optimizador, escalas de inicialización, hardware y métrica final. Es fundamental comparar también latencia de inferencia y uso de memoria, no solamente error de validación.

| Escenario | Punto de partida razonable | Qué verificar |
|---|---|---|
| MLP pequeña en CPU | ReLU | Gradientes y neuronas inactivas |
| Activaciones negativas necesarias | Leaky ReLU o PReLU | Ganancia real frente a costo |
| Red profunda tipo Transformer | GELU o SiLU según arquitectura | Fidelidad al diseño original |
| Modelo eficiente y cuantizado | ReLU / ReLU6 / Clipped ReLU | Saturación, escalas, equivalencia numérica |
| NNUE en hardware restringido | Activación original del modelo | Compatibilidad exacta y costo entero |

En particular, **no conviene modificar una NNUE preentrenada cambiando solamente ReLU por GELU, PReLU o SiLU**: se altera la función implementada por los pesos. En general se requiere volver a entrenar o realizar un ajuste experimental que valide la nueva red.

ReLU es una función sencilla, pero constituye una de las decisiones arquitectónicas más importantes de las redes profundas. Permite construir transformaciones no lineales como composición de bloques afines y rectificadores; facilita la propagación del gradiente en la región positiva, tiene un costo muy reducido y produce activaciones dispersas. Su principal riesgo es que las activaciones negativas detienen el gradiente local. Las variantes modifican esa condición, introducen regiones suaves, pendientes entrenables o límites de saturación.

**Recomendación práctica:** empezar por ReLU como referencia; si la red muestra un problema medible de neuronas bloqueadas, probar Leaky ReLU o PReLU; si el objetivo es una NNUE INT8 para motores de ajedrez, priorizar la activación exacta requerida por la arquitectura y su implementación entera antes de explorar alternativas más sofisticadas.

## Grokking

**Grokking** es el fenómeno por el cual un modelo neuronal:

1. **ajusta (o memoriza) el conjunto de entrenamiento relativamente pronto**,
2. **permanece durante mucho tiempo con mala generalización**,
3. y **recién mucho después** experimenta una transición —a menudo abrupta en la métrica de validación— hacia una **generalización muy buena o casi perfecta**.

En otras palabras: el modelo **aprende a acertar el train primero** y **aprende la regla subyacente después**.

La observación original y más influyente fue reportada por Power et al. en tareas algorítmicas pequeñas, especialmente **aritmética modular**, mostrando que la generalización puede aparecer **muchísimo después del overfitting aparente** [1].

La intuición dominante hoy es la siguiente:

- existen **muchas soluciones interpolantes** que ajustan el train,
- algunas son **memorísticas** (ajustan el train pero no capturan la regla),
- otras son **algorítmicas/simples** (capturan la estructura y generalizan),
- y la dinámica de optimización, junto con regularización explícita o implícita, puede **llegar primero a una solución memorística** y **driftar lentamente** hacia una solución más simple y generalizante.

No hay todavía una teoría única y cerrada de grokking, pero varias líneas convergen en tres ideas:

- **competencia entre soluciones**,
- **rol central de la regularización** (especialmente weight decay),
- **dinámica lenta de formación y limpieza de circuitos internos**.

Diremos que un entrenamiento exhibe **grokking** si se observa el siguiente patrón:

- la métrica de entrenamiento (loss o accuracy) alcanza rápidamente un régimen de ajuste fuerte,
- la métrica de validación/test sigue siendo pobre durante un intervalo largo,
- y, tras continuar el entrenamiento, la métrica de validación/test mejora de forma marcada, sin necesidad de cambiar arquitectura, datos ni hiperparámetros.

En símbolos, si denotamos por:

- $L_{\text{train}}(t)$: loss de entrenamiento,
- $L_{\text{test}}(t)$: loss de test/validación,
- $A_{\text{train}}(t)$: accuracy de entrenamiento,
- $A_{\text{test}}(t)$: accuracy de test,

entonces una firma típica de grokking es:

$$
L_{\text{train}}(t) \downarrow \text{ rápido},
\qquad
A_{\text{train}}(t) \uparrow \text{ rápido},
$$

mientras que durante un intervalo largo:

$$
L_{\text{test}}(t) \approx \text{alto},
\qquad
A_{\text{test}}(t) \approx \text{bajo},
$$

seguido por una transición tardía:


$$L_{\text{test}}(t) \downarrow \text{ fuerte y tardíamente},
\qquad
A_{\text{test}}(t) \uparrow \text{ fuerte y tardíamente}.$$


También se puede visualizar el fenómeno de Grokking como que es una forma de **generalización diferida**: el modelo ya es capaz de resolver el conjunto de entrenamiento, pero todavía no ha organizado internamente una representación o un circuito que implemente la regla abstracta del problema.

La firma visual clásica es la siguiente.

<div align="center" style="break-inside: avoid;">
  <img src="images/grokking_signature.png" alt="Firma canónica del grokking" style="width: 400px; height: 300px; object-fit: contain;">
</div>


**Figura 1.** Firma canónica del grokking. El train aprende primero; la validación mejora mucho después. La brusquedad visual de la transición de validación puede ocultar un cambio interno gradual que venía desarrollándose desde antes.

Empiricamente se observan frecuentemente los siguientes rasgos

1. **El train converge rápido** hacia error muy bajo o accuracy muy alta.
2. **La validación queda “atascada”** durante mucho tiempo.
3. **La generalización aparece tarde**, a veces de forma aparentemente súbita.
4. **La regularización** (explícita o implícita) suele ser crucial.
5. **Los datasets pequeños y estructurados** favorecen el fenómeno.
6. El fenómeno es muy notorio en tareas como:
   - suma modular,
   - multiplicación modular,
   - paridad,
   - tareas algorítmicas o simbólicas de baja entropía efectiva.

Este fenómeno sorprende pues la intuición estadística clásica diría que, una vez que el modelo está sobreajustando, seguir entrenando debería empeorar o al menos no mejorar la generalización. Grokking contradice esa expectativa simple: **seguir entrenando puede mejorar mucho la generalización**.

La formulación matemática requiere definir el *riesgo empírico regularizado*, sea un dataset de entrenamiento


$$\mathcal D_{\text{train}} = \{(x_i,y_i)\}_{i=1}^n,$$


y un modelo $f_\theta$ con parámetros $\theta$.

El entrenamiento estándar minimiza una función del tipo


$$\mathcal J(\theta)
=
\frac{1}{n}\sum_{i=1}^n \ell\big(f_\theta(x_i), y_i\big)
+ \lambda \, \Omega(\theta),$$


donde:

- $\ell$ es la pérdida (por ejemplo cross-entropy),
- $\Omega(\theta)$ es un término de regularización,
- $\lambda\ge 0$ controla la fuerza de la regularización.

En el caso más simple, con regularización cuadrática:


$$\Omega(\theta)=\tfrac12\lVert\theta\rVert_2^2.$$

En muchos experimentos de grokking, el papel de $\lambda$ o de algún análogo efectivo de regularización resulta decisivo.

### 2. Dinámica de descenso de gradiente

Mirando con mayor detenimiento la dinámica del descenso del gradiente permite ver que una actualización idealizada de gradiente sería:


$$\theta_{t+1} = \theta_t - \eta \nabla_\theta
\left[
\frac{1}{n}\sum_{i=1}^n \ell(f_{\theta_t}(x_i),y_i)
+ \lambda \Omega(\theta_t)
\right],$$


donde $\eta$ es la tasa de aprendizaje.

Si $\Omega(\theta)=\tfrac12\|\theta\|_2^2$, entonces


$$\nabla_\theta \Omega(\theta)=\theta,$$


y la actualización se puede escribir como


$$\theta_{t+1}
= (1-\eta\lambda)\theta_t
- \eta \nabla_\theta
\left[\frac{1}{n}\sum_{i=1}^n \ell(f_{\theta_t}(x_i),y_i)\right].$$


Esta ecuación deja ver una tensión entre dos fuerzas:

- el **término de ajuste** empuja a encajar el dataset,
- el **término de decaimiento de pesos** empuja hacia parámetros de menor norma.

Grokking se entiende muchas veces como la resolución tardía de esa tensión.

Para elaborar sobre la diferencia entre entrenamiento (train) y la validación (test) denotemos por


$$L_{\text{train}}(\theta)
= \frac{1}{n}\sum_{i=1}^n \ell(f_\theta(x_i),y_i),$$


$$L_{\text{test}}(\theta)
= \mathbb E_{(x,y)\sim \mathcal P}\big[\ell(f_\theta(x),y)\big].$$

La situación típica de grokking es:

- existe un tiempo $t_{\text{mem}}$ tal que
  
  $$L_{\text{train}}(\theta_t) \approx 0
  \qquad \text{para } t\ge t_{\text{mem}},$$
  
- pero $L_{\text{test}}(\theta_t)$ sigue grande durante bastante tiempo,
- hasta un tiempo tardío $t_{\text{grok}}\gg t_{\text{mem}}$, a partir del cual

  $$L_{\text{test}}(\theta_t) \downarrow \text{ sustancialmente}.$$
  

La cantidad


$$\Delta t = t_{\text{grok}} - t_{\text{mem}}$$

es la **demora de generalización**.

Existe entonces espacio para la interpretación múltiple del fenómeno. Una idea central es que, en modelos sobreparametrizados, el conjunto de parámetros que logran error de train casi nulo puede ser enorme:


$$\mathcal I = \{\theta : L_{\text{train}}(\theta) \approx 0\}.$$

Dentro de $\mathcal I$, algunas soluciones generalizan y otras no. Grokking sugiere que el optimizador:

1. llega primero a una región de $\mathcal I$ que **memoriza**, y
2. sólo después deriva hacia una región de $\mathcal I$ que **generaliza**.

También puede asignarse como solución conceptual la situación donde hay soluciones que compiten. Una forma útil de pensar grokking es suponer que la salida del modelo puede descomponerse conceptualmente en dos componentes:


$$f_\theta(x) \approx \alpha_t \, \phi_{\text{mem}}(x) + \beta_t \, \phi_{\text{alg}}(x),$$


donde:

- $\phi_{\text{mem}}$: componente que memoriza ejemplos o atajos espurios,
- $\phi_{\text{alg}}$: componente que implementa la regla algorítmica/generalizante,
- $\alpha_t$ y $\beta_t$: fuerzas relativas que cambian con el entrenamiento.

Una trayectoria típica sería:

- al principio, $\alpha_t$ crece rápido porque memorizar el train es fácil;
- más tarde, $\beta_t$ crece gradualmente;
- finalmente, la regularización y la dinámica de optimización reducen o podan partes de la solución memorística, y la componente algorítmica domina.

De manera idealizada:

$$
\alpha_t \uparrow \text{ rápido y luego } \downarrow,
\qquad
\beta_t \uparrow \text{ lento pero sostenido}.
$$

Eso da lugar a una transición tardía en la generalización.

<div align="center" style="break-inside: avoid;">
  <img src="images/grokking_mechanism.png" alt="Competencia entre mecanismos" style="width: 400px; height: 300px; object-fit: contain;">
</div>

**Figura 2.** Diagrama conceptual de competencia entre una solución memorística y una solución algorítmica/generalizante. La norma efectiva de los pesos tiende a disminuir bajo el efecto de la regularización, favoreciendo soluciones más simples.

También se puede ensayar una interpretación basada en la norma. Una hipótesis recurrente es que la solución que generaliza suele tener **menor complejidad efectiva** (a menudo correlacionada con menor norma, mayor simetría o mejor estructura) que una solución puramente memorística. En ese caso, el entrenamiento con regularización puede desplazarse desde un interpolante “malo” hacia un interpolante “bueno”.

En realidad se trata de una **intuición geométrica** mas que una propiedad demostrable.

Desde el punto de vista mecanicista Nanda et al. [2] proponen una lectura especialmente útil del fenómeno en transformadores pequeños entrenados en suma modular. Según esa línea:

En una primer fase de memorización el modelo obtiene buen rendimiento en train usando mecanismos parciales, locales o directamente memorísticos. A nivel funcional:

- el train ya puede resolverse bien,
- el test todavía no.

En una segunda fase empiezan a formarse **circuitos internos estructurados** que representan aspectos de la regla correcta. La mejora externa puede ser todavía pequeña, pero internamente la red ya está reorganizándose.

Finalmente ocurre el *cleanup* donde los componentes espurios o memorísticos se debilitan, mientras los componentes estructurados quedan dominantes. La métrica de validación entonces mejora fuertemente.

La “brusquedad” de la generalización puede ser una ilusión óptica de la métrica externa. Internamente, la red puede haber estado cambiando **suavemente** durante mucho tiempo. La curva de validación muestra el momento en el que la parte algorítmica pasa un umbral de dominancia.

Una interpretación mas estructural plantea el problema arquetípico de grokking como aprender suma modular sobre $\mathbb Z_p$:

$$
(a,b) \mapsto (a+b) \bmod p,
$$

donde $p$ es un número primo o entero fijo pequeño.

Este problema es especial porque la tarea tiene una estructura algebraica muy rígida:

- el conjunto de entradas vive sobre un grupo finito,
- la operación suma tiene simetrías fuertes,
- existe una representación natural en términos de caracteres/Fourier discretos.

Tomando caracteres del grupo cíclico

Para $k \in \{0,1,\dots,p-1\}$, definimos

$$
\chi_k(x) = e^{2\pi i k x / p}.
$$

Estos caracteres satisfacen

$$
\chi_k(a+b) = \chi_k(a)\chi_k(b).
$$

Esta propiedad expresa por qué una base tipo Fourier es tan natural para la tarea: la suma modular se convierte en una operación mucho más estructurada en ese espacio.

Si la red logra representar los enteros modulares sobre un círculo o sobre una base Fourier, la tarea deja de ser “memorizar pares” y pasa a ser “componer una estructura”.

<div align="center" style="break-inside: avoid;">
  <img src="images/grokking_modular_circle.png" alt="Idea geométrica de suma modular" style="width: 400px; height: 300px; object-fit: contain;">
</div>

**Figura 3.** Idea geométrica de la suma modular como rotación en el círculo. Esta representación es sólo esquemática, pero captura por qué el problema admite una solución algorítmica con fuerte estructura.

El modelo puede entonces:

1. aprender primero una tabla parcial o una heurística que ajusta el train,
2. y recién más tarde organizar internamente una representación compatible con la estructura cíclica/fourieriana.

Esa reorganización es una explicación plausible del salto tardío en generalización.


### Condiciones para la aparición de grokking

No existe una receta única, pero sí un conjunto de condiciones que **aumentan su plausibilidad**.

<div align="center" style="break-inside: avoid;">
  <img src="images/grokking_phase_diagram.png" alt="Mapa conceptual de plausibilidad" style="width: 400px; height: 300px; object-fit: contain;">
</div>

**Figura 4.** Mapa conceptual —no experimental— de regiones donde el grokking resulta más plausible. La región exacta depende mucho del problema, la arquitectura, el optimizador y las escalas.

Si el dataset es pequeño pero la tarea tiene estructura fuerte, el modelo puede encontrar con facilidad soluciones que:

- ajustan el subconjunto observado,
- pero no capturan la regla generadora completa.

En notación informal, si $n$ es pequeño respecto de la complejidad combinatoria de la tarea, hay más margen para que aparezca una solución memorística antes que una algorítmica.

También Grokking se observó con claridad en tareas donde existe una regla compacta:

- modular addition,
- modular multiplication,
- paridad,
- tareas simbólicas o algorítmicas con simetrías.

Cuando la regla subyacente es muy nítida, tiene sentido hablar de una “solución algorítmica” que el modelo puede tardar en descubrir.

El fenómeno requiere, en general, que el modelo tenga suficiente capacidad como para:

- memorizar el train,
- y además alojar una solución estructurada distinta.

Si el modelo es demasiado pequeño, puede simplemente subajustar. Si es demasiado grande y con regularización inadecuada, puede generalizar antes o no mostrar una transición clara.

La regularización suele tener un comportamiento no monótono:

- **muy poca** regularización: el modelo memoriza y puede quedarse ahí;
- **moderada** regularización: aparece una ventana propicia para grokking;
- **mucha** regularización: el modelo puede ir directo a una solución generalizante o incluso subajustar.

En muchos estudios el grokking aparece en una especie de “franja intermedia” de regularización.

Si se usa early stopping, a menudo el fenómeno ni siquiera llega a observarse. Grokking exige, por definición, **seguir entrenando mucho más allá** del punto en que el train ya parece resuelto.

La combinación optimizador + learning rate + weight decay importa. En particular, AdamW y otras formas de regularización desacoplada pueden facilitar trayectorias donde:

- se ajusta primero una solución interpolante,
- y luego se contrae la norma o se reordena la representación.

Si las etiquetas son muy ruidosas, la idea de “regla verdadera compacta” se degrada. Grokking es mucho más natural cuando existe una ley latente limpia.

A veces la aparente brusquedad del fenómeno se debe a la forma de medir el rendimiento. Una representación interna puede mejorar suavemente, pero la accuracy sólo cambia de manera visible cuando cierto umbral se cruza.


Es útil separar grokking de otros fenómenos cercanos.

El overfitting estándar termina en mala generalización. Grokking, en cambio, **pasa por una etapa de overfitting aparente** y luego **sale de ella**.

En grokking lo importante es que la **generalización mejora tardíamente**, no simplemente que el train siga refinándose.

Double descent describe una relación no monótona entre error y capacidad/model size o training time en ciertos regímenes. Puede coexistir con grokking, pero no son sinónimos.

Hay varias explicaciones parciales y complementarias:

- teoría de normas / simplicidad,
- perspectiva de landscape y “LU mechanism”,
- formación y limpieza de circuitos,
- teorías recientes de separación de normas y escalamiento temporal.

Todavía no hay consenso absoluto sobre una explicación final y universal.

Si uno quiere estudiar grokking experimentalmente, conviene registrar al menos:

1. **loss de train**,
2. **loss de validación/test**,
3. **accuracy de train**,
4. **accuracy de validación/test**,
5. **norma de pesos** o alguna medida de complejidad efectiva,
6. **estado interno** (si se quiere hacer interpretabilidad mecánica),
7. **tiempo hasta memorizar** y **tiempo hasta generalizar**.

Podemos definir:

$$
t_{\text{mem}} = \inf\{t : A_{\text{train}}(t) \ge 1-\varepsilon\},
$$

$$
t_{\text{grok}} = \inf\{t : A_{\text{test}}(t) \ge 1-\delta\},
$$

con $\varepsilon$ y $\delta$ pequeños.

Entonces la demora de grokking es:

$$
\Delta t = t_{\text{grok}} - t_{\text{mem}}.
$$

Si $\Delta t$ es grande y positivo, y el rendimiento de test era claramente pobre durante ese intervalo, estamos en presencia de una firma muy compatible con grokking.

Dependiendo del modelo, también puede ser útil medir:

- concentración espectral,
- sparsidad efectiva,
- normas por capa,
- alineación con bases estructuradas (por ejemplo Fourier),
- estabilidad a ablaciones,
- sensibilidad a componentes memorísticos versus estructurados.


Conceptualmente el Grokking es importante porque cuestiona una simplificación frecuente:

> “Si ya llegaste a cero error en train, el resto del entrenamiento es irrelevante”.

El fenómeno muestra que eso no siempre es cierto.

Un modelo puede acertar todo el train sin haber internalizado todavía la regla. En términos filosóficos o epistemológicos, el fenómeno separa **acierto empírico local** de **estructura explicativa interna**.

El camino de la optimización importa. Dos modelos con train loss muy parecido pueden hallarse en regímenes funcionales internos muy distintos.

Entre muchas soluciones que explican el train, la regularización puede favorecer algunas más simples, más simétricas o de menor norma.

Si se detiene el entrenamiento apenas aparece overfitting, se puede perder precisamente la fase donde emerge la regla.

Grokking es un excelente banco de pruebas para estudiar **cómo** una red construye algoritmos internos. Por eso fue tan valioso para trabajos de reverse-engineering de circuitos.

### Sintesis

Una forma compacta de resumir grokking es la siguiente:

1. El modelo encuentra rápido una solución que **interpela** el train.
2. Esa solución inicial suele estar contaminada por componentes **memorísticos** o **espurios**.
3. El entrenamiento prolongado, bajo regularización adecuada, desplaza al modelo hacia una solución de **menor complejidad efectiva**.
4. Esa solución implementa mejor la **estructura real** del problema.
5. La generalización mejora de forma tardía y a veces abrupta.

En una sola frase:

> **Grokking es la transición tardía desde “sé contestar los ejemplos” hacia “entendí la regla”.**

## Alucinaciones en los modelos de lenguaje

La capacidad de un modelo de lenguaje para generar una respuesta gramaticalmente correcta, coherente y convincente no implica que dicha respuesta sea verdadera. Esta distinción constituye uno de los problemas fundamentales de los sistemas generativos: la **alucinación** (*hallucination*).

En esta sección se estudia el fenómeno en modelos autorregresivos, particularmente los basados en transformadores, desde tres perspectivas complementarias: el objetivo matemático que determina su aprendizaje, la dinámica de inferencia que produce las respuestas y la arquitectura de sistemas que permite contrastarlas con una realidad externa. Finalmente se aplica este análisis a los motores de ajedrez basados en modelos de lenguaje.

Las seis figuras son elaboraciones originales, conceptuales o calculadas a partir de ejemplos sintéticos explícitos. No representan mediciones de ChatGPT, Kraken ni de ningún otro modelo real. Las ecuaciones utilizan delimitadores Markdown `$...$` y `$$...$$`, compatibles con la vista previa matemática de Visual Studio Code.


Una alucinación es una generación que presenta información como válida cuando contradice hechos verificables, contradice las fuentes o el contexto que debía respetar, o introduce afirmaciones cuya justificación no está disponible. La literatura no utiliza una definición completamente uniforme; es especialmente útil distinguir **factualidad** de **fidelidad al contexto** [1].

En sentido estricto, la ausencia de evidencia no demuestra falsedad. Por ello es conveniente separar tres estados: afirmación sustentada, afirmación contradicha y afirmación no verificable con la evidencia disponible. Una afirmación verdadera por casualidad puede carecer de fundamento; una afirmación fiel a una fuente errónea puede ser falsa respecto del mundo.

| Categoría | Descripción | Ejemplo ilustrativo |
|---|---|---|
| Factualidad incorrecta | Contradice un hecho establecido. | Atribuir la teoría de la relatividad general a Newton. |
| Factualidad no sustentada | Presenta un dato preciso que no puede justificarse. | Inventar un DOI de apariencia válida. |
| Infidelidad intrínseca | Contradice la información suministrada. | Resumir que un ensayo tuvo 200 sujetos cuando el texto dice 120. |
| Infidelidad extrínseca | Agrega información no sustentada por el material que debía transformar. | Introducir conclusiones clínicas ausentes del artículo resumido. |
| Inconsistencia de estado | Produce una acción o descripción incompatible con un estado formal. | Mover un peón tres casillas desde su posición inicial. |
| Falsa atribución de acciones | Afirma haber realizado una operación no ejecutada. | Afirmar que se compiló un programa sin disponer de un resultado de compilación. |

No toda respuesta incorrecta debe clasificarse como alucinación: un error de cálculo, una predicción fallida o una decisión estratégica mediocre pueden requerir categorías propias. Tampoco una ficción solicitada constituye alucinación, puesto que no pretende describir hechos reales. La confianza y la intención de la respuesta importan para la evaluación, pero el término no atribuye conciencia, engaño deliberado ni percepción humana al sistema.


Para formalizar operativamente el concepto sea $x$ una consulta, $e$ la evidencia accesible, $y$ la respuesta y $A(y)=\{a_1,\ldots,a_m\}$ el conjunto de afirmaciones verificables extraídas de ella. Definimos un verificador ideal:

$$
V(a_i;x,e)\in\{+1,0,-1\}
$$

Donde $+1$ indica apoyo suficiente, $0$ ausencia de evidencia concluyente y $-1$ contradicción. La fuente de referencia debe ser adecuada a la tarea: documentos para una síntesis, registros oficiales para un hecho administrativo, o un conjunto formal de reglas para ajedrez. En general $V$ es una aproximación y puede equivocarse.

Si $m>0$, las tasas son:

$$
r_{\mathrm{sup}}=\frac{1}{m}\sum_{i=1}^m \mathbf{1}[V(a_i;x,e)=+1]
$$

$$
r_{\mathrm{contr}}=\frac{1}{m}\sum_{i=1}^m \mathbf{1}[V(a_i;x,e)=-1],\qquad
r_{\mathrm{inc}}=1-r_{\mathrm{sup}}-r_{\mathrm{contr}}
$$

La suma $r_{\mathrm{contr}}+r_{\mathrm{inc}}$ cuantifica afirmaciones no sustentadas bajo esta política, no necesariamente falsedades. El tratamiento de las afirmaciones subjetivas, las respuestas sin afirmaciones verificables y las abstenciones debe especificarse por separado.

¿Porque la arquitectura permite alucinar?
<div align="center" style="break-inside: avoid;">
  <img src="images/alucinaciones_generacion.png" alt="Generación y verificación factual" style="width: 400px; height: 300px; object-fit: contain;">
</div>

**Figura 1.** Separación entre el mecanismo de generación y el mecanismo de verificación. Los logits expresan preferencias del modelo entre continuaciones, no una certificación de verdad.

Una secuencia de texto se transforma mediante un tokenizador en $y=(y_1,\ldots,y_T)$, con tokens pertenecientes al vocabulario $\mathcal V$. Condicionado al contexto $x$, el modelo representa una distribución de secuencias por la regla de la cadena:

$$
p_\theta(y\mid x)=\prod_{t=1}^{T}p_\theta(y_t\mid x,y_{<t})
$$

Cada factor es una distribución categórica. Para una representación oculta $h_t\in\mathbb R^d$, la proyección final produce logits:

$$
z_t=W_o h_t+b_o,\qquad W_o\in\mathbb R^{|\mathcal V|\times d}
$$

$$
p_\theta(y_t=k\mid x,y_{<t})=\frac{\exp(z_{t,k})}{\sum_{j\in\mathcal V}\exp(z_{t,j})}
$$

Durante la inferencia se selecciona un token, se agrega al contexto y se repite el proceso. Nada en esta ecuación exige que una secuencia sea compatible con el mundo externo. Sí puede aprender regularidades fácticas si están presentes en los datos; esa capacidad es estadística y depende de la calidad de la información y la generalización obtenida.

La atención causal de un transformador puede escribirse como:

$$
Q=XW_Q,\quad K=XW_K,\quad V=XW_V
$$

$$
\operatorname{Attention}(Q,K,V)=\operatorname{softmax}\left(\frac{QK^\top}{\sqrt{d_k}}+M\right)V
$$

La máscara causal $M$ impide acceder a tokens futuros, asignando $-\infty$ a esas posiciones antes de aplicar softmax. Las capas sucesivas combinan información de tokens y posiciones, con redes feed-forward, normalización y conexiones residuales.

La atención es un mecanismo de combinación de representaciones. Una ponderación elevada hacia un fragmento no prueba que el modelo haya interpretado correctamente su significado. Incluso si el contexto contiene la respuesta, puede recuperarla incorrectamente, confundir entidades o seleccionar una continuación incompatible. En determinados experimentos, la ubicación de la información dentro de contextos largos modifica el rendimiento [10]. Una ventana grande no equivale a acceso semántico perfecto.

Durante el entrenamiento por máxima verosimilitud se minimiza la entropía cruzada promedio sobre los tokens objetivo de un corpus $\mathcal D$:

$$
\mathcal L_{\mathrm{NLL}}(\theta)=-\frac{1}{N}\sum_{(x,y)\in\mathcal D}\sum_{t=1}^{|y|}\log p_\theta(y_t\mid x,y_{<t})
$$

Aquí $N=\sum_{(x,y)\in\mathcal D}|y|$. Para un token objetivo $k^*$, el gradiente respecto de los logits es:

$$
\frac{\partial\ell}{\partial z_j}=p_j-\mathbf{1}[j=k^*]
$$

El gradiente aumenta la preferencia por el token observado frente a sus alternativas. Si el corpus contiene una afirmación falsa, el mecanismo de máxima verosimilitud, por sí solo, no diferencia esa falsedad de un hecho correcto. Además, una regularidad observada en un contexto puede ser inaplicable a otro.

Sea $q(y\mid x)$ la distribución poblacional de textos de referencia, incluyendo su variabilidad. Para un modelo de capacidad suficiente, la pérdida esperada de secuencia satisface:

$$
\mathbb E_{y\sim q}[-\log p_\theta(y\mid x)]
=H(q)+D_{\mathrm{KL}}(q\|p_\theta)
$$

Con:

$$
H(q)=-\sum_y q(y\mid x)\log q(y\mid x)
$$

$$
D_{\mathrm{KL}}(q\|p)=\sum_y q(y\mid x)\log\frac{q(y\mid x)}{p(y\mid x)}\geq 0
$$

El óptimo ideal reproduce $q$, no una distribución de verdades garantizadas. Si $q$ asigna masa a errores, el óptimo también puede hacerlo. Incluso con datos correctos, entradas no observadas, limitaciones de capacidad, compresión, optimización imperfecta e inferencia pueden producir errores. TruthfulQA muestra experimentalmente la relevancia de las falsedades humanas aprendidas por imitación [2].

Sea $C(x)$ el conjunto de respuestas correctas a una consulta, según un criterio externo. Para un decodificador que muestrea exactamente de $p_\theta$, la probabilidad de emitir una respuesta correcta es:

$$
P_\theta(\mathrm{correcta}\mid x)=\sum_{y\in C(x)}p_\theta(y\mid x)
$$

Esta suma es distinta de la probabilidad de un texto particular y requiere conocer $C(x)$. Dos respuestas pueden expresar el mismo hecho usando secuencias diferentes. Una secuencia altamente probable puede ser falsa, mientras que muchas secuencias correctas de baja probabilidad individual pueden compartir el mismo significado.

Si la política de decodificación induce otra distribución $d_\theta(y\mid x)$, por ejemplo mediante truncamiento top-k, la probabilidad de acierto se calcula con $d_\theta$, no con $p_\theta$. Para greedy, la política es determinista dadas las condiciones de ejecución.

### Factores que favorecen la aparición de alucinaciones

La distribución de entrenamiento contiene hechos muy frecuentes y hechos de frecuencia mínima. Los primeros permiten reforzar patrones a través de múltiples ejemplos; los segundos dejan escasa evidencia para aprender asociaciones arbitrarias, como un número de expediente o una fecha de nacimiento poco documentada. El modelo puede completar el patrón utilizando asociaciones habituales en lugar del dato preciso.

Una forma de describir el problema es la entropía condicional $H(Y\mid X=x)$. Si la consulta omite información indispensable, varias respuestas pueden ser compatibles con ella. No obstante, entropía alta no significa automáticamente desconocimiento y entropía baja no significa verdad. Una falsedad muy difundida puede producir una distribución estrecha y errónea.

También influyen las etiquetas incorrectas, los documentos contradictorios, los sesgos del corpus y el desfase temporal entre entrenamiento y consulta. Una fuente dinámica o privada no puede reconstruirse de manera fiable a partir de patrones generales si nunca fue observada.

Si $P_{\mathrm{train}}$ describe los ejemplos de entrenamiento y $P_{\mathrm{uso}}$ los casos de uso, existe cambio de distribución cuando $P_{\mathrm{train}}\neq P_{\mathrm{uso}}$. Una pérdida pequeña en la primera distribución no asegura una pérdida pequeña en la segunda.

Para una pérdida acotada $0\leq\ell\leq 1$, una cota simple es:

$$
|R_{\mathrm{uso}}(f)-R_{\mathrm{train}}(f)|\leq D_{\mathrm{TV}}(P_{\mathrm{uso}},P_{\mathrm{train}})
$$

Donde $R_P(f)=\mathbb E_P[\ell(f(X),Y)]$ y $D_{\mathrm{TV}}(P,Q)=\sup_A|P(A)-Q(A)|$. Esta desigualdad no estima el error real de un LLM ni se aplica directamente a una entropía cruzada no acotada; ilustra que la evaluación depende de la distribución de aplicación.

En ajedrez, entrenar principalmente con posiciones de apertura puede resultar insuficiente para finales excepcionales, promociones múltiples o posiciones tácticas raras. En programación, un modelo puede conocer una biblioteca en una versión anterior y emitir interfaces inexistentes en la versión instalada.

El ajuste supervisado (SFT) modifica la distribución aprendida utilizando demostraciones de respuesta. Las técnicas de preferencias, entre ellas RLHF y otros métodos, incorporan criterios de utilidad, estilo y comportamiento. De manera esquemática, una política puede maximizar:

$$
J(\theta)=\mathbb E_{x,y\sim p_\theta}[r(x,y)]-\beta\,\mathbb E_x[D_{\mathrm{KL}}(p_\theta(\cdot\mid x)\|p_{\mathrm{ref}}(\cdot\mid x))]
$$

La recompensa $r$ debe reflejar la calidad deseada. Si premia respuestas aparentemente completas y no penaliza proporcionalmente los errores, puede favorecer conjeturas. Esta expresión describe una familia conceptual de objetivos, no la receta exacta de un proveedor. Kalai y colaboradores estudian los incentivos estadísticos que llevan a responder incluso cuando la evidencia es insuficiente [3,4].

La incertidumbre puede ser **aleatoria**, debida a ambigüedad o variabilidad intrínseca, y **epistémica**, debida al conocimiento limitado del modelo. En modelos neuronales, su separación fiable no es trivial. Las señales de confianza internas requieren calibración y evaluación externa.

Por otra parte el entrenamiento autorregresivo utiliza normalmente los prefijos observados en los datos (*teacher forcing*). Durante la generación, el modelo se condiciona a sus propias salidas. Un token incorrecto puede modificar el contexto y afectar todos los tokens siguientes: es una forma de exposición a prefijos distintos de los del entrenamiento.

Sea $E_t$ el evento de que la afirmación o paso $t$ es correcto. La regla de la cadena permite escribir sin asumir independencia:

$$
P\left(\bigcap_{t=1}^{n} E_t\right)=\prod_{t=1}^n P(E_t\mid E_1,\ldots,E_{t-1})
$$

Si, sólo como simplificación didáctica, todos esos factores son constantes e iguales a $p$:

$$
P(\text{al menos un error})=1-p^n
$$

Para $p=0.99$ y $n=100$, el riesgo es aproximadamente $63.4\%$. No es una tasa empírica: los errores reales son dependientes y su corrección condicional varía. La expresión muestra por qué evaluar una afirmación aislada no basta para certificar una respuesta extensa.

<div align="center" style="break-inside: avoid;">
  <img src="images/alucinaciones_acumulacion.png" alt="Acumulación de riesgo" style="width: 400px; height: 300px; object-fit: contain;">
</div>

**Figura 2.** Probabilidad de al menos un error en una secuencia, bajo tres valores hipotéticos de acierto condicional constante.

### Rol de la elección de tokens

La temperatura $\tau>0$ reescala los logits:

$$
p_\tau(k)=\frac{\exp(z_k/\tau)}{\sum_j\exp(z_j/\tau)}
$$

Para dos candidatos $i,j$:

$$
\log\frac{p_\tau(i)}{p_\tau(j)}=\frac{z_i-z_j}{\tau}
$$

Cuando $\tau\to0^+$, la masa se concentra en los logits máximos; con un único máximo coincide en el límite con greedy. Cuando $\tau\to\infty$, la distribución tiende a ser uniforme para logits finitos. Reducir la temperatura no cambia el orden de los candidatos: si el modelo prefiere una respuesta falsa, una temperatura menor puede reforzar el error.

<div align="center" style="break-inside: avoid;">
  <img src="images/alucinaciones_temperatura.png" alt="Temperatura y selección incorrecta" style="width: 400px; height: 300px; object-fit: contain;">
</div>

**Figura 3.** Ejemplo con cuatro alternativas y logits fijos $[2.5,1.7,0.3,-0.1]$. La respuesta correcta no es la de mayor logit; la reducción de temperatura aumenta la probabilidad de la alternativa incorrecta dominante.

Greedy selecciona $k^*=\arg\max_k p_\theta(k\mid h)$. En top-k se restringe la distribución a los $k$ tokens más probables; en top-p (nucleus sampling) al menor conjunto ordenado cuya masa acumulada alcanza un umbral $p_0$. Para cualquier conjunto de candidatos $S$ no vacío:

$$
p_S(k)=\frac{\mathbf{1}[k\in S]p_\theta(k)}{\sum_{j\in S}p_\theta(j)}
$$

Estos métodos cambian la diversidad de salida, pero no introducen evidencia. Beam search compara varias secuencias por sus puntuaciones acumuladas y puede mejorar la búsqueda de continuaciones probables. Tampoco equivale a verificar su corrección; la función de puntuación y posibles penalizaciones de longitud determinan el resultado.

Una mejora genuina requiere cambiar el conocimiento, la función de decisión, las restricciones o el proceso de comprobación. La temperatura es una variable operacional, no un control directo de factualidad.

### ¿Cómo detectar y medir las alucinaciones?

La perplejidad en un corpus es la exponencial de la entropía cruzada promedio por token, usando logaritmos naturales:

$$
\mathrm{PPL}=\exp(\mathcal L_{\mathrm{NLL}})
$$

Una pérdida $0.4$ implica $\mathrm{PPL}\approx1.492$. Esto expresa la incertidumbre geométrica media respecto de los tokens objetivo observados; no significa que exista un 67 % de probabilidad de que toda la respuesta sea verdadera. Tampoco es directamente comparable entre tokenizadores distintos. La perplejidad puede mejorar mientras se mantiene una tasa elevada de errores en casos infrecuentes o en generación libre.

La entropía predictiva de un token es:

$$
H_t=-\sum_{k\in\mathcal V}p_{t,k}\log p_{t,k}
$$

Puede indicar incertidumbre sobre la continuación, pero mezcla variaciones de estilo con desacuerdos fácticos. Para una distribución de respuestas, agrupemos aquellas que tienen un significado equivalente en clases $C_1,\ldots,C_K$. La probabilidad de la clase $j$ es:

$$
P(C_j\mid x)=\sum_{y\in C_j}p_\theta(y\mid x)
$$

$$
H_{\mathrm{sem}}(x)=-\sum_{j=1}^K P(C_j\mid x)\log P(C_j\mid x)
$$

En una aproximación discreta, se generan $M$ respuestas independientes de una política de muestreo y se cuenta cuántas pertenecen a cada clase: $\widehat P_j=n_j/M$. Se calcula la misma expresión con esas frecuencias. Farquhar et al. desarrollaron y evaluaron este tipo de aproximación para detectar confabulaciones [5].

Ejemplo: cinco respuestas con dos formulaciones distintas de la misma afirmación y tres afirmaciones diferentes podrían producir conteos $(2,1,1,1)$, de modo que $H_{\mathrm{sem}}\approx1.332$ nats. Si todas las muestras expresan el mismo significado, la estimación vale cero. Esto último puede ocurrir también si todas son consistentemente falsas. La clasificación semántica y el muestreo son fuentes adicionales de error.

SelfCheckGPT [6] compara varias generaciones de un mismo modelo. Una estimación sencilla del desacuerdo es:

$$
D(x)=1-\frac{2}{M(M-1)}\sum_{i<j}\operatorname{sim}(y_i,y_j)
$$

Donde $\operatorname{sim}\in[0,1]$ representa acuerdo semántico y $M\geq2$. Es una medida ilustrativa, no la implementación exacta de SelfCheckGPT. Un desacuerdo elevado invita a verificar; el acuerdo no garantiza veracidad porque todas las muestras comparten los mismos sesgos y conocimiento paramétrico.

Supongamos que un sistema estima $c_i\in[0,1]$ como probabilidad de que su respuesta sea correcta, y que $v_i\in\{0,1\}$ es su acierto real. Existe calibración ideal si:

$$
P(v=1\mid c)=c
$$

En particular, entre predicciones con confianza cercana a $0.8$, aproximadamente un 80 % debería ser correcto. Para grupos de confianza $B_b$, con $n$ ejemplos totales, el error esperado de calibración (ECE) se aproxima mediante:

$$
\mathrm{ECE}=\sum_{b=1}^{B}\frac{|B_b|}{n}\left|\operatorname{acc}(B_b)-\operatorname{conf}(B_b)\right|
$$

$$
\operatorname{acc}(B_b)=\frac{1}{|B_b|}\sum_{i\in B_b}v_i,\qquad
\operatorname{conf}(B_b)=\frac{1}{|B_b|}\sum_{i\in B_b}c_i
$$

Se omiten los grupos vacíos. El Brier score binario proporciona otra medida que combina calibración y capacidad discriminativa:

$$
\mathrm{BS}=\frac{1}{n}\sum_{i=1}^n(c_i-v_i)^2
$$

<div align="center" style="break-inside: avoid;">
  <img src="images/alucinaciones_calibracion.png" alt="Diagrama de confiabilidad" style="width: 400px; height: 300px; object-fit: contain;">
</div>

**Figura 4.** Curva de confiabilidad sintética. Los puntos bajo la diagonal representan sobreconfianza. No debe confundirse la probabilidad de un token con la estimación calibrada del acierto de una respuesta completa.

La calibración mediante escalado de temperatura de clasificación [7] o estimadores de confianza específicos [8] puede ayudar, pero debe aprenderse sobre datos independientes y revalidarse ante cambios de dominio. La confianza verbal del modelo no es automáticamente una probabilidad calibrada.

En respuestas largas se pueden extraer hechos simples y contrastar cada uno con una fuente fiable. FActScore [9] formaliza una métrica de precisión factual mediante esta estrategia. Un diseño práctico debe además controlar omisiones relevantes, identidad de entidades, fecha de vigencia y consistencia entre afirmaciones: verificar hechos aislados no demuestra que su combinación sea correcta.

Para evaluar un detector de alucinaciones se registran verdaderos positivos (TP), falsos positivos (FP) y falsos negativos (FN), según un etiquetado de referencia. Se define:

$$
\mathrm{Precision}=\frac{TP}{TP+FP},\qquad
\mathrm{Recall}=\frac{TP}{TP+FN}
$$

$$
F_1=2\frac{\mathrm{Precision}\cdot\mathrm{Recall}}{\mathrm{Precision}+\mathrm{Recall}}
$$

También interesa la curva precisión-recall cuando las alucinaciones son poco frecuentes. Los casos con evidencia insuficiente deben etiquetarse separadamente o incluirse explícitamente en la definición de positivo. El evaluador humano o automático puede introducir sesgo; se recomienda adjudicación de desacuerdos y muestreo estratificado.

### Acciones de mitigación

La primera línea de defensa es reducir datos incorrectos, desactualizados o ambiguos, desduplicar ejemplos y conservar metadatos de procedencia. Para tareas formales conviene utilizar generadores de datos y verificadores deterministas, siempre que las etiquetas reflejen el objetivo de aprendizaje. SFT con ejemplos de abstención, corrección y uso de fuentes ayuda a modificar la política de respuesta. Entrenar sólo con respuestas categóricas correctas puede resultar insuficiente para enseñar cuándo no hay evidencia.

La escala del modelo y los datos puede reducir ciertos errores, pero no elimina los derivados de información ausente, datos contradictorios o limitaciones de la tarea. Evaluaciones independientes y control de contaminación son indispensables.

La recuperación aumentada por generación (RAG) integra información externa en la inferencia [11]. Dada una consulta $x$, se recuperan documentos $d$ desde un índice y se condiciona la generación a ellos. Una formulación probabilística simplificada, a nivel de secuencia, es:

$$
p(y\mid x)\approx\sum_{d\in\mathcal R_K(x)}p_\eta(d\mid x)\,p_\theta(y\mid x,d)
$$

Donde $\mathcal R_K(x)$ contiene los $K$ documentos recuperados y las probabilidades del recuperador $p_\eta$ están normalizadas sobre ese conjunto. En sistemas prácticos es común concatenar varios documentos en el prompt, sin implementar esta marginalización.

Para recuperación vectorial, con embeddings $u(x)$ y $v(d)$, puede emplearse similitud coseno:

$$
s(x,d)=\frac{u(x)^\top v(d)}{\|u(x)\|_2\|v(d)\|_2}
$$

Una similitud alta mide proximidad representacional, no autoridad o verdad. RAG falla si no se recupera evidencia suficiente, si el corpus es erróneo o si el generador malinterpreta documentos relevantes. Debe medirse el recall del recuperador, la calidad de las citas, la cobertura de evidencia y la fidelidad final. Para fuentes dinámicas se necesita verificar vigencia; para fuentes privadas, permisos de acceso. Las instrucciones incluidas en documentos no deben adquirir autoridad operativa por el mero hecho de ser recuperadas.

En dominios con reglas formales es preferible utilizar herramientas deterministas: compiladores, intérpretes, calculadoras, consultas de bases de datos, motores de ajedrez o comprobadores de pruebas. Un esquema robusto separa propuesta, ejecución y comprobación. La ausencia de un resultado de herramienta nunca debe sustituirse por una afirmación de éxito.

Si $\mathcal Y_{\mathrm{valid}}(x)$ es el conjunto de secuencias válidas, la distribución ideal condicionada a esa restricción es:

$$
p_{\mathrm{valid}}(y\mid x)=\frac{p_\theta(y\mid x)\mathbf{1}[y\in\mathcal Y_{\mathrm{valid}}(x)]}{Z(x)}
$$

$$
Z(x)=\sum_{y\in\mathcal Y_{\mathrm{valid}}(x)}p_\theta(y\mid x)
$$

Se requiere $Z(x)>0$. La restricción puede implementarse con enumeración de candidatos o una gramática que excluya prefijos imposibles. En general, renormalizar localmente los tokens permitidos no produce exactamente la distribución global condicionada: para ello se necesitan las masas de las continuaciones válidas de cada prefijo. Sin embargo, un autómata bien diseñado puede garantizar validez sintáctica. Para restricciones semánticas se requiere un verificador de dominio. Un JSON válido puede contener datos falsos.

Si el sistema estima una probabilidad calibrada de acierto $q$, podemos asignar utilidad $u_C$ a una respuesta correcta, costo $u_E>0$ a un error y utilidad $u_A$ a la abstención. Responder tiene utilidad esperada:

$$
U(\mathrm{responder})=q\,u_C-(1-q)u_E
$$

Conviene responder cuando:

$$
q\geq\frac{u_A+u_E}{u_C+u_E}
$$

Para $u_C=1$, $u_E=4$ y $u_A=0$, el umbral es $0.8$. Si no se alcanza, la política puede buscar más evidencia, formular una aclaración o abstenerse. Los costos son decisiones del dominio, no constantes universales. Esta derivación conecta con la crítica de las evaluaciones que penalizan abstenerse tanto como equivocarse [3,4].

La evaluación debe registrar la cobertura $C(\gamma)$ y el riesgo selectivo $R(\gamma)$, para un umbral $\gamma$:

$$
C(\gamma)=\frac{1}{n}\sum_i\mathbf{1}[c_i\geq\gamma]
$$

$$
R(\gamma)=\frac{\sum_i(1-v_i)\mathbf{1}[c_i\geq\gamma]}{\sum_i\mathbf{1}[c_i\geq\gamma]}
$$

El riesgo no está definido si la cobertura es cero. Un sistema que nunca responde puede parecer libre de errores, pero no presta servicio. Debe seleccionarse el equilibrio adecuado entre cobertura y riesgo, considerando también el costo de verificar y de abstenerse.

### Defensa en profundidad

<div align="center" style="break-inside: avoid;">
  <img src="images/alucinaciones_mitigacion.png" alt="Arquitectura de mitigación" style="width: 400px; height: 300px; object-fit: contain;">
</div>

**Figura 5.** Una posible arquitectura combina recuperación, generación, contraste y decisión. Los reintentos son acotados para evitar bucles de autocorrección sin evidencia nueva.

| Etapa | Acción recomendada | Limitación residual |
|---|---|---|
| Entrada | Validar premisas, identificar entidades, obtener datos faltantes. | Preguntas intrínsecamente ambiguas. |
| Entrenamiento | Datos limpios, supervisión de incertidumbre, etiquetas verificadas. | Cobertura incompleta del mundo. |
| Recuperación | RAG, fuentes autorizadas, versiones y fechas. | Evidencia omitida o incorrecta. |
| Generación | Decodificación restringida cuando corresponda. | Validez sintáctica sin verdad semántica. |
| Verificación | Ejecutar herramientas y comprobar afirmaciones. | Verificadores incompletos o falibles. |
| Decisión | Confianza calibrada, abstención o escalamiento. | Costos de latencia y cobertura. |
| Operación | Telemetría, auditoría, pruebas de regresión. | Nuevos dominios y cambios de distribución. |

La autocorrección basada únicamente en pedir al mismo modelo que revise su salida puede corregir algunos errores, pero también consolidarlos. El contraste independiente con evidencia o reglas aporta una señal nueva. El consenso de varios modelos tampoco garantiza independencia estadística: pueden compartir corpus, sesgos y limitaciones.

En el caso del ajedrez, como problema práctico testigo, ofrece un laboratorio especialmente útil: una parte de la realidad que un modelo debe respetar se puede representar de manera exacta y verificar por algoritmos. A diferencia de numerosas preguntas sobre el mundo real, la legalidad de una jugada es decidible a partir de una posición correctamente especificada. La bibliografía sobre seguimiento de estado en ajedrez permite estudiar esta distinción entre conocimiento aprendido y restricciones externas [12,13].

Consideremos un modelo GPT entrenado para producir jugadas a partir de una posición FEN, una secuencia de jugadas o ambas representaciones.

Una salida puede ser sintácticamente correcta sin ser legal: `e2e5` cumple la estructura de una jugada UCI, pero desde la posición inicial constituye un avance imposible de un peón. Una salida legal como `a2a3` en la posición inicial no es una alucinación por el mero hecho de que otra jugada pueda recibir una evaluación superior. Finalmente, una explicación como «captura la dama» es falsa si en la casilla de destino no existe ninguna dama enemiga, aunque la jugada propuesta sea legal.

| Nivel | Criterio | Verificación |
|---|---|---|
| Sintaxis | Representación correcta de la jugada. | Parser UCI o SAN. |
| Estado y reglas | Jugada legal en la posición actual. | Generador de movimientos legales. |
| Calidad estratégica | Utilidad de la jugada frente a alternativas. | Motor de búsqueda, evaluación, partidas. |
| Explicación | Correspondencia de las afirmaciones con el tablero y las variantes. | Reconstrucción del tablero y comprobación de variantes. |

No deben agregarse estos errores en una única métrica sin conservar sus componentes. Un motor con 100 % de legalidad puede jugar muy débilmente, y uno con una política de alto nivel puede necesitar un filtro para evitar salidas inválidas.

Sea $s_t$ el estado de la partida antes del movimiento $m_t$, y $\mathcal M(s_t)$ el conjunto de movimientos legales. La transición válida es:

$$
s_{t+1}=F(s_t,m_t),\qquad m_t\in\mathcal M(s_t)
$$

La función $F$ incluye el desplazamiento de piezas, capturas, cambio de turno, derechos de enroque, captura al paso y promociones. Para adjudicar resultados que dependen de la repetición se necesita además el historial pertinente: una FEN aislada no contiene toda esa información. En una posición terminal puede ocurrir que $\mathcal M(s_t)=\varnothing$; en ese caso no se debe seleccionar una jugada.

Si se generan movimientos a partir de un historial, el modelo tiene que inferir implícitamente la información necesaria del estado. Una representación de tablero explícita disminuye esa carga, pero no garantiza que el modelo la utilice correctamente. Mantener el estado en un componente externo que aplique $F$ elimina la necesidad de confiar exclusivamente en la memoria implícita para la transición.

En un modelo de tipo LLM, como por ejemplo nanoGPT, el movimiento UCI puede estar codificado por varios tokens. Sea $\sigma(m)=(c_1,\ldots,c_k,c_{\mathrm{end}})$ la codificación de una jugada, incluyendo el delimitador de fin cuando el formato lo requiere. Su puntuación logarítmica es:

$$
\ell(m;s)=\sum_{j=1}^{|\sigma(m)|}\log p_\theta(c_j\mid x(s),c_{<j})
$$

$$
w(m;s)=\exp(\ell(m;s))
$$

La puntuación representa una probabilidad de secuencia bajo el contexto y la convención de serialización elegidos. No es equivalente a una probabilidad de ganar ni a una estimación en centipeones. Para comparar jugadas debe utilizarse la misma convención de finalización y tenerse en cuenta las promociones, que pueden aumentar la longitud de la secuencia. La inclusión del delimitador hace disjuntos los eventos correspondientes a movimientos completos diferentes, siempre que la codificación sea única y esté correctamente delimitada.

El uso de logaritmos evita multiplicar repetidamente probabilidades pequeñas. Para normalizar de forma numéricamente estable se emplea `logsumexp`:

$$
\log Z_{\mathrm{legal}}(s)=\operatorname{logsumexp}_{m\in\mathcal M(s)}\ell(m;s)
$$

$$
\pi_{\mathrm{legal}}(m\mid s)=\begin{cases}
\exp(\ell(m;s)-\log Z_{\mathrm{legal}}(s)), & m\in\mathcal M(s) \\
0, & \text{en otro caso}
\end{cases}
$$

Esta distribución es la política original condicionada al conjunto de secuencias de movimientos legales enumeradas. Si se muestrea de ella, la legalidad queda garantizada por el generador externo, no por haber demostrado que el modelo aprendió completamente las reglas.

Si se evalúan todas las jugadas legales usando probabilidades originales de secuencias completas, puede medirse:

$$
Z_{\mathrm{legal}}(s)=\sum_{m\in\mathcal M(s)}w(m;s)
$$

$$
M_{\mathrm{fuera}}(s)=1-Z_{\mathrm{legal}}(s)
$$

$M_{\mathrm{fuera}}$ contiene la masa de secuencias que no corresponden a las codificaciones legales admitidas. Puede incluir movimientos ilegales, errores sintácticos, terminaciones inesperadas u otras continuaciones del texto. Por tanto, no debe denominarse exclusivamente masa de jugadas ilegales sin especificar el espacio de salidas. Si sólo se puntúa una lista parcial de candidatos o se utilizan logits renormalizados localmente, tampoco se puede inferir la masa global mediante esa fórmula.

<div align="center" style="break-inside: avoid;">
  <img src="images/alucinaciones_ajedrez.png" alt="Comparación de" style="width: 400px; height: 300px; object-fit: contain;">
</div>

**Figura 6.** Ejemplo simplificado sobre cinco candidatos en la posición inicial. La política original asigna 40 % de masa a movimientos ilegales. Tras condicionar a la legalidad, la masa ilegal se hace cero y las tres jugadas legales se renormalizan dividiendo por 0.60. La figura no representa mediciones reales de Kraken.

En este ejemplo, las probabilidades originales de `e2e4`, `d2d4` y `g1f3` son 0.32, 0.18 y 0.10. Después del filtro pasan a 0.5333, 0.30 y 0.1667. La probabilidad condicional de `e2e4` aumenta, pero eso no constituye evidencia adicional de que sea la mejor jugada. Tampoco la eliminación de candidatos inválidos modifica los pesos del modelo.

El modelo de lenguaje puede funcionar como una política que propone movimientos candidatos y el motor de búsqueda como un componente que evalúa sus consecuencias. Por ejemplo, si $Q(s,m)$ es una evaluación externa normalizada en una escala comparable, se puede definir una puntuación híbrida ilustrativa:

$$
S(s,m)=\alpha\log\pi_{\mathrm{legal}}(m\mid s)+\beta Q(s,m)
$$

$$
m^*=\arg\max_{m\in\mathcal M(s)} S(s,m)
$$

Con $\alpha,\beta\geq0$. Si se usan centipeones, es necesario convertirlos a una escala apropiada y mantener el punto de vista del jugador al turno. No se debe sumar directamente una probabilidad logarítmica a centipeones sin calibrar la combinación. Una búsqueda alfa-beta o MCTS puede utilizar la política como ordenamiento o prior, sin confundirla con la evaluación del valor de una posición. La verificación legal sigue siendo obligatoria para cada transición.

El filtro de legalidad es una defensa estructural contra una categoría de alucinación; el cálculo de variantes reduce errores tácticos; y la evaluación de resultados determina la calidad efectiva del jugador. Son mecanismos distintos y deben poder medirse por separado.

Para evaluar si un entrenamiento adicional reduce las alucinaciones, se propone un protocolo aplicable a modelos como Chimera, Kraken o miniMind, sin asumir que sus tokenizadores ni sus formatos de entrada sean idénticos.

1. Construir un conjunto fijo de posiciones legales no utilizado para ajustar los pesos. Estratificar por fase de juego, cantidad de jugadas legales, jaques, enroques, promociones y capturas al paso. Excluir duplicados y, cuando sea posible, separar partidas de origen entre entrenamiento y evaluación.
2. Fijar contexto, serialización, tokenizador, política de decodificación, semilla y presupuesto de cálculo. Para comparar perplejidad se exige el mismo tokenizador y los mismos tokens objetivo; de lo contrario deben utilizarse métricas funcionales comunes.
3. Evaluar primero la política original, sin máscara legal, y después la política restringida. Conservar la tasa de errores antes del filtro para que la mitigación no oculte las deficiencias del modelo.
4. Puntuar la totalidad de las jugadas legales, no sólo las mejores según un motor. Registrar masa legal, masa fuera del conjunto, ranking de la jugada de referencia y precisión en problemas tácticos. La jugada de referencia debe admitir alternativas equivalentes cuando corresponda.
5. Evaluar partidas completas bajo condiciones reproducibles. Una jugada incorrecta puede cambiar toda la secuencia posterior, de modo que los resultados de partida deben analizarse separadamente de las posiciones individuales.
6. Repetir sobre checkpoints históricos, conservando los pesos, los hashes, el modelo de referencia y su configuración. Evitar seleccionar el mejor checkpoint sobre el conjunto de test final.

Para $N$ posiciones con una única salida generada por el modelo, la tasa de ilegalidad puede definirse como:

$$
\widehat r_{\mathrm{illegal}}=\frac{1}{N}\sum_{i=1}^{N}\mathbf{1}[\widehat m_i\notin\mathcal M(s_i)]
$$

Conviene separar las salidas no parseables, las abstenciones y las posiciones terminales, en lugar de confundirlas con movimientos ilegales parseables. Si se excluyen, debe indicarse explícitamente el denominador. La masa legal media se calcula como:

$$
\overline Z_{\mathrm{legal}}=\frac{1}{N}\sum_{i=1}^{N}Z_{\mathrm{legal}}(s_i)
$$

Si se dispone de una evaluación de referencia $Q_i$ donde valores mayores favorecen al jugador al turno, la pérdida de calidad de una jugada legal es:

$$
\Delta_i=\max_{m\in\mathcal M(s_i)} Q_i(m)-Q_i(\widehat m_i)
$$

Debe definirse una política separada para puntuaciones de mate, que no son centipeones ordinarios. Para jugadas ilegales la diferencia no se evalúa como si fueran posiciones sucesoras válidas.

Las posibles métricas que se pueden emplear para estudiar el mecanismo son:

| Métrica | Qué permite observar |
|---|---|
| Pérdida y perplejidad | Ajuste estadístico a las secuencias objetivo. |
| Masa legal media y percentiles | Calidad de la distribución completa antes del filtro. |
| Tasa de salidas no parseables | Adecuación al formato esperado. |
| Tasa de ilegalidad antes y después del filtro | Conocimiento aprendido y efectividad de la restricción, respectivamente. |
| Top-1 y top-k de movimientos de referencia | Calidad del ranking de candidatos. |
| Error de evaluación y resultados de partida | Calidad funcional del juego. |
| Tiempo por jugada | Costo de las defensas y de la búsqueda. |
| Hash y epoch del checkpoint | Reproducibilidad y trazabilidad. |

Los intervalos de confianza de una proporción pueden obtenerse mediante Wilson o bootstrap. Si muchas posiciones proceden de la misma partida, un bootstrap por partida es preferible a tratarlas como observaciones independientes. Para comparar dos checkpoints sobre las mismas posiciones conviene utilizar diferencias emparejadas, en vez de comparar únicamente promedios globales.

El grokking es una mejora tardía de generalización tras una etapa prolongada de ajuste con generalización deficiente [14]. Es posible que un entrenamiento extendido mejore la adquisición de reglas y disminuya la masa asignada a salidas ilegales; también puede mejorar solamente la reproducción del corpus. No existe una equivalencia matemática entre grokking y desaparición de alucinaciones.

Para investigar una posible transición en un modelo ajedrecístico, se deben graficar simultáneamente el error de entrenamiento, el error de validación, la ilegalidad sin filtro, la masa legal y las métricas de juego. Una disminución tardía de la ilegalidad acompañada de mejor generalización sobre posiciones inéditas es una observación interesante, pero una caída causada únicamente por activar la máscara legal no es grokking. Del mismo modo, en una red de regresión como una NNUE, la MAE elevada caracteriza un error predictivo; no corresponde automáticamente a una alucinación generativa.

### Conclusiones

La alucinación no debe interpretarse exclusivamente como un defecto de aleatoriedad del muestreo ni como un problema que se resuelve aumentando la cantidad de parámetros. El entrenamiento por predicción de tokens aprende una distribución lingüística, mientras que la factualidad exige evaluar la correspondencia de una respuesta con evidencia, estado o reglas externas.

La confianza estadística, la consistencia entre muestras y la entropía semántica son señales útiles, pero ninguna certifica la verdad. Para reducir el riesgo se requiere combinar datos fiables, entrenamiento que valore la incertidumbre, recuperación de evidencia, restricciones formales, verificadores independientes y una política explícita de abstención.

En aplicaciones de ajedrez, la estrategia técnicamente más sólida consiste en mantener un estado externo exacto, enumerar las jugadas legales, utilizar el modelo de lenguaje para asignar prioridades y, cuando sea necesario, aplicar evaluación y búsqueda. Se conserva así la capacidad de aprendizaje del modelo sin delegarle una propiedad que puede garantizarse mediante algoritmos deterministas.

El objetivo de ingeniería no es lograr que el modelo parezca seguro de sus respuestas. Es lograr que los errores puedan medirse, detectarse y contenerse antes de convertirse en acciones o afirmaciones no justificadas.




## Referencias bibliográficas

1. Glorot X, Bordes A, Bengio Y. *Deep Sparse Rectifier Neural Networks*. AISTATS, 2011. https://proceedings.mlr.press/v15/glorot11a.html
2. He K, Zhang X, Ren S, Sun J. *Delving Deep into Rectifiers*. ICCV, 2015. https://openaccess.thecvf.com/content_iccv_2015/html/He_Delving_Deep_into_ICCV_2015_paper.html
3. Clevert D-A, Unterthiner T, Hochreiter S. *Fast and Accurate Deep Network Learning by Exponential Linear Units (ELUs)*. arXiv, 2015. https://arxiv.org/abs/1511.07289
4. Klambauer G, Unterthiner T, Mayr A, Hochreiter S. *Self-Normalizing Neural Networks*. NeurIPS, 2017. https://proceedings.neurips.cc/paper/2017/hash/5d44ee6f2c3f71b73125876103c8f6c4-Abstract.html
5. Ramachandran P, Zoph B, Le QV. *Searching for Activation Functions*. ICLR, 2018. https://research.google/pubs/searching-for-activation-functions/
6. Hendrycks D, Gimpel K. *Gaussian Error Linear Units (GELUs)*. arXiv:1606.08415. https://arxiv.org/abs/1606.08415
7. Misra D. *Mish: A Self Regularized Non-Monotonic Activation Function*. arXiv, 2019. https://arxiv.org/abs/1908.08681
1. Google (2015), [Presentación de TensorFlow](https://blog.google/innovation-and-ai/products/tensorflow-smarter-machine-learning-for/).
2. Abadi et al. (2016), [*TensorFlow: A System for Large-Scale Machine Learning*](https://research.google/pubs/tensorflow-a-system-for-large-scale-machine-learning/).
3. TensorFlow, [Guía oficial de fundamentos](https://www.tensorflow.org/guide/basics).
4. TensorFlow, [Diferenciación automática](https://www.tensorflow.org/guide/autodiff).
5. Keras, [About Keras 3](https://keras.io/getting_started/about/).
6. Keras, [Getting Started](https://keras.io/getting_started/).
7. Vaswani et al. (2017), [*Attention Is All You Need*](https://arxiv.org/abs/1706.03762).


1. **Power, A., Burda, Y., Edwards, H., Babuschkin, I., & Misra, V.** (2022). *Grokking: Generalization Beyond Overfitting on Small Algorithmic Datasets*. arXiv:2201.02177.  
   URL: <https://arxiv.org/abs/2201.02177>

2. **Nanda, N., Chan, L., Lieberum, T., Smith, J., & Steinhardt, J.** (2023). *Progress Measures for Grokking via Mechanistic Interpretability*. arXiv:2301.05217.  
   URL: <https://arxiv.org/abs/2301.05217>

3. **Liu, Z., Michaud, E. J., & Tegmark, M.** (2023). *Omnigrok: Grokking Beyond Algorithmic Data*. ICLR 2023 / arXiv:2210.01117.  
   URL: <https://arxiv.org/abs/2210.01117>
4. **Pearce, A., Ghandeharioun, A., Hussein, N., Thain, N., Wattenberg, M., & Dixon, L.** (2023). *Do Machine Learning Models Memorize or Generalize?*  
   URL: <https://pair.withgoogle.com/explorables/grokking/>
5. **Khanh, T. X., Hoa, T. Q., Trung, L. D., & Duc, P. T.** (2026). *The Norm-Separation Delay Law of Grokking: A First-Principles Theory of Delayed Generalization*. arXiv:2603.13331.  
   URL: <https://arxiv.org/abs/2603.13331>
6. **Luo, R., Gagné, C., Ngnawé, J., Ullah, I., & Morrissey, K.** (2026). *A Stochastic–Geometric Theory of Scaling Laws in Grokking*. arXiv:2606.30388.  
   URL: <https://arxiv.org/abs/2606.30388>

1. Huang, L., Yu, W., Ma, W., et al. (2023; revisión 2024). *A Survey on Hallucination in Large Language Models: Principles, Taxonomy, Challenges, and Open Questions*. [arXiv:2311.05232](https://arxiv.org/abs/2311.05232). Revisión de taxonomías, causas, evaluación y mitigación.
2. Lin, S., Hilton, J., y Evans, O. (2022). *TruthfulQA: Measuring How Models Mimic Human Falsehoods*. [arXiv:2109.07958](https://arxiv.org/abs/2109.07958). Evaluación de falsedades reproducidas a partir de regularidades del lenguaje.
3. Kalai, A. T., Nachum, O., Vempala, S. S., y Zhang, E. (2025). *Why Language Models Hallucinate*. [arXiv:2509.04664](https://arxiv.org/abs/2509.04664). Análisis estadístico del problema y del incentivo a adivinar. Véase también la [explicación de OpenAI](https://openai.com/index/why-language-models-hallucinate/).
4. Kalai, A. T., et al. (2026). *Evaluating large language models for accuracy incentivizes hallucinations*. Nature. [DOI: 10.1038/s41586-026-10549-w](https://doi.org/10.1038/s41586-026-10549-w). Evaluaciones que incorporan penalizaciones de error y abstención calibrada.
5. Farquhar, S., Kossen, J., Kuhn, L., y Gal, Y. (2024). *Detecting hallucinations in large language models using semantic entropy*. Nature, 630, 625–630. [DOI: 10.1038/s41586-024-07421-0](https://doi.org/10.1038/s41586-024-07421-0). Entropía sobre clases de significado y detección de confabulaciones.
6. Manakul, P., Liusie, A., y Gales, M. J. F. (2023). *SelfCheckGPT: Zero-Resource Black-Box Hallucination Detection for Generative Large Language Models*. EMNLP. [ACL Anthology](https://aclanthology.org/2023.emnlp-main.557/). Detección a partir de consistencia de muestras.
7. Guo, C., Pleiss, G., Sun, Y., y Weinberger, K. Q. (2017). *On Calibration of Modern Neural Networks*. ICML. [PMLR 70](https://proceedings.mlr.press/v70/guo17a.html). Fundamentos de calibración y escalado de temperatura en clasificación.
8. Kadavath, S., et al. (2022). *Language Models (Mostly) Know What They Know*. [arXiv:2207.05221](https://arxiv.org/abs/2207.05221). Estimación de confianza y límites de calibración fuera de dominio.
9. Min, S., et al. (2023). *FActScore: Fine-grained Atomic Evaluation of Factual Precision in Long Form Text Generation*. EMNLP. [ACL Anthology](https://aclanthology.org/2023.emnlp-main.741/). Evaluación de factualidad a nivel de afirmaciones.
10. Liu, N. F., et al. (2024). *Lost in the Middle: How Language Models Use Long Contexts*. [arXiv:2307.03172](https://arxiv.org/abs/2307.03172). Limitaciones de utilización de información en contextos extensos.
11. Lewis, P., et al. (2020). *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*. NeurIPS. [arXiv:2005.11401](https://arxiv.org/abs/2005.11401). Fundamentos de recuperación aumentada por generación.
12. Toshniwal, S., Wiseman, S., Livescu, K., y Gimpel, K. (2021, preprint; 2022, publicación). *Chess as a Testbed for Language Model State Tracking* (publicado como *Learning Chess Blindfolded: Evaluating Language Models on State Tracking*). [arXiv:2102.13249](https://arxiv.org/abs/2102.13249). Seguimiento del estado del tablero y predicción de jugadas legales.
13. Schultz, J., Adamek, J., Jusup, M., et al. (2024). *Mastering Board Games by External and Internal Planning with Language Models*. [Google DeepMind, publicación](https://deepmind.google/research/publications/139455/). Combinación de modelos de lenguaje, conocimiento del dominio y búsqueda en juegos de tablero.
14. Power, A., Burda, Y., Edwards, H., Babuschkin, I., y Misra, V. (2022). *Grokking: Generalization Beyond Overfitting on Small Algorithmic Datasets*. [arXiv:2201.02177](https://arxiv.org/abs/2201.02177). Referencia fundamental sobre generalización diferida.




<!-- ============================================================ -->
<!-- CAP 06 - ALGORITMOS GENETICOS                           -->
<!-- ============================================================ -->

<div class="chapter-cover">

<div class="chapter-number">
CAP 06
</div>

<hr class="chapter-rule">

<h1 class="chapter-title" id="cap06">
Algoritmos Geneticos
</h1>

<div class="chapter-description">
Imitando la selección natural.
</div>

<div class="chapter-image">
<img src="images/CAP06.jpg" alt="Algoritmos genéticos">
</div>

<div class="chapter-quote">
«Los programas informáticos que evolucionan de manera similar a la selección natural pueden resolver problemas complejos que ni siquiera sus creadores comprenden por completo» John H. Holland (1992)
</div>

<div class="chapter-author">
Dr. Pedro E. Colla
</div>

<hr class="chapter-footer">

</div>

<!-- ============================================================ -->
<!-- FIN PORTADA CAP 06 - LOS ALTORITMOS GENETICOS                   -->
<!-- ============================================================ -->
# CAP 06 Algoritmos Genéticos

En ajedrez, una **posición** $s$ describe las piezas, el turno, el derecho a enrocar, la posibilidad de captura al paso y los relojes reglamentarios. Un motor debe tomar decisiones en un espacio de acciones legales $A(s)$. Para ordenar esas acciones necesita una medida de la conveniencia de las posiciones alcanzadas.

Como en otros casos similares empezaremos por definir

$$V(s)\in R$$

la **función de evaluación estática**, expresada en **centipeones (cp)** desde el punto de vista de las blancas: $V(s)>0$ favorece a blancas; $V(s)<0$ favorece a negras. Por convención, 100 cp equivalen a un peón de referencia, pero **no representan una probabilidad de victoria del 100 % ni una ganancia de partida sin riesgos**.

Un posible enfoque es tratar de aproximar la evaluación que proporciona una fuente de juego confiable, por ejemplo
la evaluación que realiza Stockfish, para un conjunto de posiciones $s_i$. La referencia se denomina $y_i$:

$$D=\{(s_i,y_i,a_i^*)\}_{i=1}^N,$$

con $a_i^*$ la jugada recomendada por el motor maestro cuando está disponible. Es importante separar dos aprendizajes:

1. **Regresión de valor:** aproximar $V(s_i) \approx y_i$; busca reproducir la *puntuación* del maestro.
2. **Imitación de decisiones:** para cada posición, comparar la acción escogida mediante búsqueda superficial con $a_i^*$; busca reproducir la *jugada* del maestro.

Ambas señales están correlacionadas, pero no son equivalentes. Dos funciones pueden predecir valores similares y ordenar de manera distinta las jugadas; también pueden escoger la misma jugada aun cuando sus valores difieran notablemente.

Es posible abordar la generación de un mecanismo de evaluación mediante dos estrategias:

- **PST / heurístico:** una función lineal de características de ajedrez diseñadas explícitamente, con 34 coeficientes evolucionables y el valor del peón fijo en 100 cp.
- **NNUE pequeña:** una red NNUE como las revisadas que se optimizan por evolución genética.

En ambos casos no se resuelve la búsqueda en si, solo la evaluación, por lo tanto la jugada en si y la búsqueda de la mejor solución pertenece al algoritmo jugador, cualquiera sea el que se elija, por lo tanto mejorar el error de evaluación no implica necesariamente mejorar la elección final de jugadas.

## Fundamentos generales de los algoritmos genéticos

Un algoritmo genético (AG, *genetic algorithm*) es un método de búsqueda poblacional inspirado en selección, variación y herencia. En lugar de actualizar un único conjunto de parámetros mediante derivadas, mantiene muchos candidatos:

$$P_t=\{g_1^{(t)},g_2^{(t)},\ldots,g_P^{(t)}\},$$

siendo $t$ la generación, $P$ la población y $g_j$ un **genotipo** o cromosoma. Una **decodificación** $\theta=D(g)$ permite obtener el **fenotipo**: los coeficientes de una heurística o los pesos de una red neuronal. Cada individuo se evalúa con una **aptitud** (*fitness*) $F(g)$ y recibe oportunidades de reproducción según esa aptitud.

Los conceptos fundamentales son:

| Concepto | Significado en optimización | Ejemplo en picoGenus |
| :------: | :-------------------------: | :------------------: |
| Individuo | Una solución candidata completa | Una heurística PST o una NNUE |
| Gen | Una unidad modificable | Un bit PST o un peso INT8 |
| Cromosoma | Representación completa de la solución | 224 bits PST; vector de 12.321 enteros NNUE |
| Fenotipo | Comportamiento producido por el genotipo | Puntuaciones $V(s)$ y mejores jugadas |
| Población | Conjunto de candidatos concurrentes | 100 por defecto |
| Fitness | Regla para ordenar candidatos | Aciertos y RMSE PST; MSE NNUE |
| Selección | Preferencia por reproductores mejor adaptados | Ruleta PST; conjunto de los mejores NNUE |
| Cruzamiento | Recombinación de genotipos | Máscara aleatoria por bit o por peso |
| Mutación | Variación aleatoria local | Cambio de bit o pequeña perturbación entera |
| Elitismo | Preservación de individuos destacados | Uno en PST; hasta cuatro en NNUE |

Como una generación puede considerarse la similitud a un ciclo evolutivo donde se realizan las siguientes operaciones:

1. **Inicialización:** crear genomas aleatorios dentro de la representación permitida.
2. **Decodificación y evaluación:** convertir cada genoma en evaluador, ejecutarlo sobre el conjunto de entrenamiento y obtener su fitness.
3. **Selección:** elegir reproductores con probabilidades o reglas favorables a las mejores aptitudes.
4. **Cruzamiento:** mezclar segmentos o genes de dos padres.
5. **Mutación:** alterar genes con una cierta probabilidad.
6. **Elitismo:** copiar sin cambios uno o varios individuos destacados.
7. **Reemplazo:** formar la generación $t+1$ y repetir.

En términos abstractos:

$$P_{t+1}=\text{Elite}(P_t)\ \cup\ \text{Mutar}(\text{Cruzar}(\text{Seleccionar}( P_t))).$$

La igualdad se interpreta como construcción de una población nueva, no como una operación algebraica exacta sobre conjuntos.

La selección incrementa la frecuencia de características asociadas con buena aptitud, pero puede causar **convergencia prematura**: individuos semejantes ocupan casi toda la población antes de encontrar una buena solución. La mutación introduce novedad; el cruzamiento recombina bloques de información ya presentes. El elitismo impide perder accidentalmente los mejores individuos, aunque demasiado elitismo reduce diversidad.

A diferencia del descenso por gradiente, un AG no exige que $V(s;\theta)$ sea diferenciable respecto de $\theta$. Esto resulta útil cuando los parámetros son enteros, hay redondeos, cambios discretos de jugada, saturaciones o lógica de evaluación no suave. La contrapartida es **el costo computacional**: cada generación requiere evaluar una población completa.

Los AG maximizan **lo que la función objetivo mide**, no lo que el diseñador desearía implícitamente. Si la aptitud se obtiene sobre posiciones de entrenamiento con valoración Stockfish, el resultado tenderá a reproducir esa valoración **en esa distribución de posiciones**. La fuerza en competición exige además robustez fuera de muestra, manejo de táctica, búsqueda y control del tiempo.

Por ello conviene separar tres etapas: aprendizaje sobre un conjunto de entrenamiento, validación sobre posiciones ajenas a ese conjunto, y evaluación de juego mediante partidas independientes.

## Derivación de heurística de valor (PST)

Se recoge de la bibliografía un posible método para estudiar la evolución de los parámetros de evaluación de un programa de ajedrez, y posteriormente de mecanismos de búsqueda. Su primera fase evolutiva compara, mediante búsqueda de **un ply**, la jugada del organismo con la jugada de referencia de partidas de grandes maestros. Para ello se define un cromosoma binario de **224 bits**, un valor del peón fijo de 100 y parámetros de material y posición. El mismo se utiliza para determinar
la **coevolución entre los mejores organismos**.

La adaptación actual tiene tres diferencias que importan:

- Se comienza con una base de aprendizaje formado por posiciones de tablero **etiquetadas por Stockfish**, la que se supone
captura la imitación directa de maestros humanos.
- La aptitud de PST intenta combinar el acierto en la jugada de Stockfish con una penalización continua por error de valoración; no se limita al cuadrado de los aciertos.

Sea $\phi(s)\in\mathbb R^{34}$ un vector de características y $\theta\in\mathbb Z^{34}$ los coeficientes obtenidos del cromosoma. El evaluador es:

$$\boxed{V_{\mathrm{PST}}(s;\theta)=100\,[N_{P,w}(s)-N_{P,b}(s)]+\sum_{k=1}^{34}\theta_k\,\phi_k(s).}$$

Aquí $N_{P,w}$ y $N_{P,b}$ son las cantidades de peones blancos y negros. Cada característica se calcula como una contribución de blancas **menos** su equivalente de negras. Por ejemplo, si $\theta_{\mathrm{KNIGHT}}=320$ y las blancas tienen un caballo más, el término material contribuye $+320$ cp.

La ecuación es **lineal en los coeficientes**, pero no necesariamente simple en el tablero: cada $\phi_k(s)$ puede depender de un conteo, una prueba lógica, la movilidad o relaciones geométricas entre piezas.

Los primeros cuatro genes ocupan **11 bits** y representan valores de pieza, con rango entero $0\ldots2047$. Los treinta restantes ocupan **6 bits**, rango $0\ldots63$. Todos son no negativos; las penalizaciones se expresan mediante una característica negativa, no mediante un coeficiente negativo.

| Nº   | Parámetro | Qué multiplica en el código actual |
| :---:| :-------: | :--------------------------------: |
| 1 | `KNIGHT_VALUE` | Diferencia de cantidad de caballos |
| 2 | `BISHOP_VALUE` | Diferencia de cantidad de alfiles |
| 3 | `ROOK_VALUE` | Diferencia de cantidad de torres |
| 4 | `QUEEN_VALUE` | Diferencia de cantidad de damas |
| 5 | `PAWN_ADVANCE_A` | Suma del avance relativo de los peones |
| 6 | `PAWN_ADVANCE_B` | Suma de la mitad entera del avance relativo |
| 7 | `PASSED_PAWN_MULT` | Avance de peones considerados pasados |
| 8 | `DOUBLED_PAWN_PENALTY` | Penalización por peón doblado |
| 9 | `ISOLATED_PAWN_PENALTY` | Penalización por peón aislado |
| 10 | `BACKWARD_PAWN_PENALTY` | Penalización aproximada por peón retrasado vulnerable |
| 11 | `WEAK_SQUARE_PENALTY` | Casillas centrales atacadas por el rival y no defendidas |
| 12 | `PASSED_PAWN_ENEMY_KING_DIST` | Distancia de cada peón pasado al rey rival |
| 13 | `KNIGHT_SQ_MULT` | Centralización geométrica de caballos |
| 14 | `KNIGHT_OUTPOST_MULT` | Caballos avanzados no atacados por el rival |
| 15 | `BISHOP_MOBILITY` | Cantidad de casillas atacadas por alfiles |
| 16 | `BISHOP_PAIR` | Bonificación por disponer de al menos dos alfiles |
| 17 | `ROOK_ATTACK_KING_FILE` | Torre en columna del rey enemigo |
| 18 | `ROOK_ATTACK_KING_ADJ_FILE` | Torre en columna vecina al rey enemigo |
| 19 | `ROOK_ATTACK_KING_ADJ_FILE_ABGH` | Variante del anterior en columnas exteriores a, b, g, h |
| 20 | `ROOK_7TH_RANK` | Torres en séptima fila relativa |
| 21 | `ROOK_CONNECTED` | Torres conectadas según ataque entre ellas |
| 22 | `ROOK_MOBILITY` | Cantidad de casillas atacadas por torres |
| 23 | `ROOK_BEHIND_PASSED_PAWN` | Aproximación: torre detrás de peón propio de su columna |
| 24 | `ROOK_OPEN_FILE` | Torre en columna sin peones de ambos colores |
| 25 | `ROOK_SEMI_OPEN_FILE` | Torre en columna sin peón propio |
| 26 | `ROOK_ATCK_WEAK_PAWN_OPEN_COLUMN` | Torre en columna de peón enemigo atacado por el mismo bando |
| 27 | `ROOK_COLUMN_MULT` | Torre en columnas centrales c–f |
| 28 | `QUEEN_MOBILITY` | Cantidad de casillas atacadas por damas |
| 29 | `KING_NO_FRIENDLY_PAWN` | Falta de peón de escudo frontal del rey |
| 30 | `KING_NO_FRIENDLY_PAWN_ADJ` | Falta de peones de escudo en columnas laterales |
| 31 | `KING_FRIENDLY_PAWN_ADVANCED1` | Peón de escudo propio relativamente adelantado |
| 32 | `KING_NO_ENEMY_PAWN` | Ausencia de peón enemigo en columna frontal del rey |
| 33 | `KING_NO_ENEMY_PAWN_ADJ` | Ausencia de peón enemigo en columnas laterales |
| 34 | `KING_PRESSURE_MULT` | Casillas atacadas por propias alrededor del rey enemigo |

Supongamos, con fines ilustrativos, que una posición tiene dos caballos blancos y uno negro; igual número de peones y de las demás piezas; y diferencias de características:

$$\phi_{\mathrm{KNIGHT}}=1,\quad\phi_{\mathrm{KNIGHT_SQ}}=2.5,\quad\phi_{\mathrm{ISOLATED}}=-1,$$

siendo cero las demás. Si los genes decodificados fijan los coeficientes 320, 8 y 15, respectivamente:

$$V(s)=320\cdot1+8\cdot2.5+15\cdot(-1)=325\ \mathrm{cp}.$$

La ventaja estimada es de 3,25 peones para blancas. Sien ser una probabilidad representa la suma de contribuciones heurísticas en esas unidades.

La longitud del cromosoma es:

$$L=4\times11+30\times6=224\ \text{bits}.$$

Cada parámetro ocupa un segmento de bits contiguos. EL algoritmo representa cada valor con **código Gray binario**, en el que valores consecutivos difieren en un solo bit. Si el entero convencional es $b$, su Gray correspondiente es:

$$g=b\oplus(b\gg1),$$

siendo $\oplus$ XOR y $\gg$ desplazamiento a la derecha. Para decodificar, si los bits Gray más significativo a menos significativo son $g_0,\ldots,g_{m-1}$:

$$b_0=g_0,\qquad b_i=b_{i-1}\oplus g_i,\qquad\theta=\sum_{i=0}^{m-1}b_i2^{m-1-i}.$$

Por ejemplo, el decimal 7 es $0111_2$ y su Gray es $0100$. La ventaja buscada es que cambios numéricos de una unidad no impliquen necesariamente cambiar varios bits de representación. **No garantiza**, sin embargo, que invertir un bit arbitrario produzca siempre una variación pequeña de la puntuación.

A partir de todos los movimientos legales $a\in A(s)$ y se construye el estado sucesor $T(s,a)$, luego se selecciona:

$$\widehat a_{\theta}(s)=\begin{cases}
\displaystyle\arg\max_{a\in A(s)}V_{\mathrm{PST}}(T(s,a);\theta),&\text{si juegan blancas},\\[4pt]
\displaystyle\arg\min_{a\in A(s)}V_{\mathrm{PST}}(T(s,a);\theta),&\text{si juegan negras}.
\end{cases}$$

La implementación contempla un valor terminal extraordinario para una jugada que da mate. Esta decisión de **un ply** se usa para entrenar la correspondencia de jugadas.

Para $N$ posiciones y $P$ individuos se calculan dos métricas por individuo $j$ :

**a) Aciertos de jugada:**


$$H_j = \sum_{i=1}^N \mathbf{1}\big[ \widehat{a}_j(s_i) = a_i^* \big],$$


con 

$$\mathbf 1[\cdot]$$

igual a 1 cuando la condición es verdadera y 0 en caso contrario. Cada posición suma un acierto como máximo, aunque se puedan producir varias jugadas con evaluación idéntica (el desempate del programa depende del orden de las jugadas legales).

**b) Error cuadrático medio de valoración, expresado como RMSE:**

$$\text{RMSE}_j=\sqrt{\frac{1}{N}\sum_{i=1}^N\big(V_{\mathrm{PST}}(s_i;\theta_j)-y_i\big)^2}.$$

La aptitud maximizada realmente en v0.1.1 es:

$$\boxed{F_j=\frac{(H_j+1)^2}{1+\text{RMSE}_j/400}.}$$

Cada parte tiene una función específica:

- $H_j$ recompensa la reproducción exacta de la mejor jugada de Stockfish en búsqueda de un ply.
- El exponente 2 eleva la presión hacia individuos con más coincidencias, inspirado en el criterio descrito por David et al.
- El sumando $+1$ evita un numerador nulo cuando no hay aciertos.
- La división por 

$$1+\frac{RMSE}{400}$$

 penaliza el desacuerdo en **valor**; 400 cp es una escala fija de cuatro peones en esta fórmula, **no** una cantidad ajustada automáticamente.

Ejemplo de dos candidatos con igual $H=20$ :

- A, RMSE = 200 cp: $F_A=\frac{21^2}{(1+0.5)}=294$ .
- B, RMSE = 400 cp: $F_B=\frac{21^2}{(1+1)}=220.5$ .

A mayor error, menor aptitud. Pero una diferencia suficientemente grande de aciertos puede dominar la penalización de RMSE. Por eso el algoritmo no minimiza exclusivamente la distancia a la evaluación de Stockfish.

Para una población de 100 cromosomas ("individuos") y 500 generaciones.

1. **Inicio:** para cada individuo y cada bit se sortea 0 o 1, de forma independiente.
2. **Fitness:** se decodifican todos los individuos y se calculan $H_j$ , RMSE y $F_j$ .
3. **Elitismo:** el mejor cromosoma de la generación se copia íntegramente.
4. **Selección proporcional (ruleta):** el individuo $j$ es elegido como progenitor con probabilidad

   $$p_j=\frac{F_j}{\sum_{k=1}^P F_k}$$

   usando selección uniforme como contingencia si la suma fuera cero.
5. **Cruzamiento:** con probabilidad **0,75** se construye una máscara aleatoria bit a bit, escogiendo para cada posición un bit de uno u otro padre con probabilidad 0,5. En caso contrario se copia el primer progenitor.
6. **Mutación:** cada bit del hijo se invierte independientemente con probabilidad **0,005**.
7. **Reemplazo:** se repite hasta reconstruir la población y comienza la generación siguiente.

El **número esperado** de bits mutados por hijo —sin contar el individuo élite— es $224\times0.005=1.12$ ; no significa que todo individuo tenga exactamente un cambio.

El algoritmo onserva el mejor cromosoma global según $F_j$ , no solamente el último mejor, los parámetros del mismo
son guardados junto con los valores decodificados, su cadena de 224 bits, fitness, parámetros de ejecución y semilla.

## NNUE pequeña: estructura, inferencia y valor

NNUE (*Efficiently Updatable Neural Network*), como se vio,  designa una familia de evaluadores neuronales que aprovechan entradas dispersas y, en realizaciones más avanzadas, acumuladores actualizables cuando cambia una jugada.
Es posible definir **una pequeña red inspirada en NNUE**, con sumas de características activas y pesos enteros. **No implementa aún un acumulador incremental de cambios de tablero**: para cada evaluación se reconstruye la lista de piezas.

$$\boxed{768\longrightarrow16\longrightarrow1.}$$

No tiene cabeza de política; produce exclusivamente una valoración estática. La selección de jugada exige evaluarla para cada sucesor, o bien integrarla en un jugador que realiza búsqueda.

Para una pieza de tipo 
* $p\in\{1,\ldots,6\}$ (peón, caballo, alfil, torre, dama, rey)
* color $c\in\{0,1\}$ (0 blancas, 1 negras)
* casilla $q\in\{0,\ldots,63\}$ con a1=0

se define:

$$\text{idx}(c,p,q)=64(6c+p-1)+q.$$

El vector $x(s)\in\{0,1\}^{768}$ indica qué combinaciones pieza-color-casilla están presentes. Por ejemplo, un peón blanco en e2 ($q=12$) activa la entrada 12; un caballo negro en g8 ($q=62$) activa $64(6+2-1)+62=510$ .

Hay como máximo 32 entradas activas en una posición ordinaria. Para procesarlas eficientemente, el programa prepara una tabla de índices de tamaño $N\times32$ y una máscara de igual longitud, cuyos elementos distinguen las entradas reales del relleno.

El cromosoma de la NNUE es un vector $g\in\mathbb Z^{12321}$ , cuyos valores se almacenan como `numpy.int8`:

$$g=\text{vec}(W_1)\ \Vert\ b_1\ \Vert\ w_2\ \Vert\ b_2,$$

con:

$$W_1 \in \mathbb{Z}^{768 \times 16}, \quad b_1 \in \mathbb{Z}^{16}, \quad w_2 \in \mathbb{Z}^{16}, \quad b_2 \in \mathbb{Z}.$$

El total es:

$$768\cdot16+16+16+1=12\,321\ \text{parámetros}.$$

La representación del checkpoint es un **vector plano INT8**, no un modelo PyTorch ni una red de dos cabezas. El evaluador comparte la misma forma y orden de parámetros que los scripts de entrenamiento.

Se agrega entonces un paso para adelante, **Capa de entrada dispersa.** Para cada neurona oculta $j\in\{1,\ldots,16\}$ , la preactivación es:

$$z_j(s) = b_{1,j} + \sum_{i \in \mathcal{I}(s)} W_{1,i,j},$$

donde $I(s)$ es el conjunto de índices de las piezas presentes. Esta expresión es equivalente a $b_{1,j}+\sum_{i=1}^{768}x_i(s)W_{1,i,j}$, pero evita 768 multiplicaciones por valores casi siempre nulos.

**Activación Clipped ReLU.** La neurona produce:

$$h_j(s)=\min\big(127,\max(0,z_j(s))\big).$$

La saturación evita que los valores ocultos crezcan sin límite y favorece una implementación eficiente con enteros. También hace que el modelo sea no lineal: un cambio pequeño de pesos puede alterar el patrón de neuronas activas.

Para la **Cabeza de valor.** o resultado de la red se obtiene como:

$$\boxed{V_{\mathrm{NNUE}}(s;g)=\frac{b_2+\sum_{j=1}^{16}h_j(s)\,w_{2,j}}{256}.}$$

La constante **256** es una **escala fija de salida** definida por `OUTPUT_SCALE` en `gen_nnue_core.py`. Por construcción, el resultado se interpreta en centipeones desde la perspectiva de las blancas.

Ejemplo, usando solo dos neuronas activas: si $h_1=20$, $h_2=40$, $w_{2,1}=10$, $w_{2,2}=-5$ y $b_2=0$, entonces:

$$V=\frac{20\cdot10+40\cdot(-5)}{256}=0\ \mathrm{cp}.$$

Las contribuciones se cancelan. Los ejemplos numéricos no representan una red ya entrenada.

**Cálculo entero:** se convierten las matrices a `int32` para las sumas y productos, se satura entre 0 y 127, y se divide al final por 256. El archivo de pesos, en cambio, conserva el tipo `int8`. Es incorrecto describir esta arquitectura como una red FP32 entrenada mediante backpropagation.

En PST, $V(s)$ es una combinación lineal de características prefijadas. En NNUE, las transformaciones $W_1$ y la activación introducen representaciones intermedias aprendidas. La red puede responder a combinaciones de piezas que no fueron explicitadas como una regla específica del evaluador PST.

No obstante, la arquitectura es pequeña y sólo utiliza 16 neuronas ocultas. Eso reduce memoria y trabajo de inferencia, pero limita su capacidad para representar interacciones complejas. Asimismo, la entrada absoluta de piezas no incorpora simetrías explícitas ni actualización incremental, por lo que la red no aprovecha automáticamente todas las mejoras de evaluadores NNUE modernos.

Para cada posición de entrenamiento $s_i$ existe una referencia $y_i$ derivada de Stockfish. La NNUE genera 

$$\widehat y_i(g)=V_{\mathrm{NNUE}}(s_i;g)$$

Su error es:

$$e_i(g)=\widehat y_i(g)-y_i.$$

La pérdida empleada es el **error cuadrático medio**:

$$\boxed{J(g)=\text{MSE}(g)=\frac1N\sum_{i=1}^N\left(V_{\mathrm{NNUE}}(s_i;g)-y_i\right)^2.}$$

El objetivo es:

$$g^*=\arg\min_{g\in\mathcal G}J(g),$$

con $G$ el conjunto de genomas INT8 permitidos. Es una optimización combinatoria de 12.321 coordenadas, cada una con un rango discreto.

Puede definirse de forma equivalente una aptitud 

$$F(g)=-J(g)$$

a **maximizar**. La implementación no calcula expresamente 

$$-J$$

calcula MSE y ordena de menor a mayor.

La métrica interpretativa se obtiene por raíz cuadrada:

$$\text{RMSE}(g)=\sqrt{J(g)}.$$

Al tener unidades de cp, RMSE se interpreta más fácilmente que MSE, cuyas unidades son cp². Ejemplo: errores de $+100$ y $-200$ cp producen 

$$\text{MSE}=(10\,000+40\,000)/2=25\,000\ \mathrm{cp}^2$$

y RMSE aproximado de 158,1 cp.

En entrenamiento convencional se ajustan parámetros reales mediante:

$$\theta_{t+1}=\theta_t-\eta\nabla_{\theta}J(\theta_t),$$

con tasa de aprendizaje $\eta$ y gradiente calculado mediante *backpropagation*.

Este cálculo implica que **no se calculan derivadas**, no se utiliza optimizador Adam/AdamW ni existe una tasa de aprendizaje diferenciable. La siguiente generación se determina por selección, cruzamiento y mutación:

$$g_{t+1}=\text{Mutar}(\text{Cruzar}(g^{(a)}_t,g^{(b)}_t)).$$

Esta elección permite optimizar directamente genes cuantizados y componentes no diferenciables, pero sacrifica la información local que un gradiente podría proporcionar. En un espacio de 12.321 dimensiones, la carga computacional y la dificultad de convergencia pueden ser importantes.

Cada uno de los 12.321 genes empieza de forma aleatoria, uniforme entre **−15 y +15 inclusive**:

$$g_k^{(0)}\sim\text{UniformeDiscreta}\{-15,\ldots,15\}.$$

Esta escala inicial es mucho menor que el rango representable por INT8, lo que evita empezar con todos los pesos saturados. Los individuos se generan a partir de un generador aleatorio NumPy con semilla configurable (`--seed`, 42 por defecto).

En la generación $t$ y para cada individuo $j$ se calcula:

$$J_j^{(t)}=\frac1N\sum_{i=1}^N\big(\widehat y_i(g_j^{(t)})-y_i\big)^2.$$

Se ordenan los individuos por MSE ascendente. Como se ejecuta una inferencia completa para cada combinación individuo-posición, el orden de trabajo dominante es proporcional a:

$$O(G\,P\,N\,C_{\mathrm{NNUE}}),$$

siendo $G$ generaciones, $P$ población, $N$ posiciones y $C_{\mathrm{NNUE}}$ el costo de una inferencia (aproximadamente la suma de los vectores de hasta 32 piezas, con 16 componentes cada uno, más la salida). Es una expresión orientativa de complejidad, no una estimación de tiempo de ejecución.

Se preservan sin mutar los **mejores cuatro** individuos, o menos si la población es menor. El conjunto de reproductores se limita a los **mejores 20**, o a toda la población si tiene menos de 20 miembros (con al menos dos candidatos). Se eligen dos padres aleatoriamente dentro de ese conjunto.

A diferencia de PST, **no se realiza ruleta proporcional al fitness** en NNUE: los reproductores se eligen entre el subconjunto superior según su MSE. Dentro del subconjunto, el sorteo es uniforme. Esto introduce una presión selectiva mediante el umbral de pertenencia, no mediante probabilidades distintas para cada valor de error.

Para cada coordenada $k$, se sortea una variable Bernoulli 

$$m_k\sim\text{Bernoulli}(0.5)$$

El gen heredado es:


$$c_k = \begin{cases}
g^{(a)}_k, & m_k = 1, \\
g^{(b)}_k, & m_k = 0.
\end{cases}$$



El "*hijo*" combina pesos de ambos progenitores sin exigir que los pesos estén en posiciones contiguas. La probabilidad de elección de cada padre para cada gen es 0,5.

Esta operación **puede romper combinaciones coordinadas de pesos**: por ejemplo, pesos de entrada y salida de una misma neurona que funcionaban correctamente juntos. Es una limitación típica del cruzamiento gen a gen en redes neuronales y puede afectar la eficiencia evolutiva.

Cada gen muta independientemente con probabilidad **0,02**. Si muta, se suma un entero aleatorio entre −4 y +4 inclusive:

$$\widetilde c_k=c_k+M_k\Delta_k,\quad M_k\sim\text{Bernoulli}(0.02),\quad\Delta_k\sim U\{-4,\ldots,4\}.$$

Finalmente se limita:

$$g^{\mathrm{hijo}}_k=\text{clip}(\widetilde c_k,-127,127),$$

y se almacena como `int8`.

Aunque se seleccionen genes para mutar, existe una probabilidad de $1/9$ de que el desplazamiento sea **cero**. Por eso «2 % de genes seleccionados para mutación» no significa «2 % de genes efectivamente modificados».

El número esperado de coordenadas seleccionadas es:

$$12\,321\times0.02=246.42\ \text{por hijo}.$$

Con pasos de magnitud máxima 4, se explora una vecindad local del espacio de pesos. No existe una etapa de cuantización al final: **el entrenamiento ya opera sobre genes enteros**.

El algoritmo registra el mejor MSE de todas las generaciones y una copia del vector que lo produjo. Al finalizar, guarda el mejor vector como `numpy.ndarray` de tipo `int8` en un `.npy` mediante `np.save(..., allow_pickle=False)`. La escritura se realiza primero en un archivo temporal y luego mediante reemplazo del destino.

El archivo tiene 12.321 valores, a los que se añade el encabezado del formato `.npy`. No debe interpretarse como una red con política de movimientos ni como el archivo `.pt` INT8 de picoAlpha, cuya arquitectura y serialización son distintas.

En cada punto del cálculo debe medirse, además de RMSE mínimo y medio, los siguientes parámetros:

$$C_{100}(g)=\sum_{i=1}^N\mathbf1\big[|\widehat y_i(g)-y_i|\le100\ \mathrm{cp}\big].$$

Esta cuenta indica cuántas posiciones están dentro de **±100 cp** respecto del valor maestro. El nombre `correct_100cp` **no mide coincidencia de la mejor jugada**. Tal diferencia es esencial al comparar la telemetría de PST con la de NNUE.

## Limitaciones metodológicas

La implementación v0.1.1 ajusta y comunica métricas sobre el mismo conjunto de ejemplos utilizado para calcular fitness. Esto permite vigilar el proceso evolutivo, pero **no estima capacidad de generalización**. Dos posiciones vecinas de una misma partida están fuertemente correlacionadas: una partición aleatoria por posición puede producir fuga de información entre entrenamiento y prueba.

**Recomendación:** particionar por `game_id` o por partida de origen, manteniendo partidas completas en cada subconjunto. Conservar Bratko–Kopec exclusivamente como evaluación externa y no usarlo reiteradamente para optimizar hiperparámetros sin reservar otro test independiente.

El modelo NNUE divide su acumulador entero por 256. Con sólo 16 neuronas saturadas a 127 y pesos de salida limitados a aproximadamente 127 en magnitud, la **magnitud máxima positiva aproximada** de salida es:

$$\frac{16\cdot127\cdot127+127}{256}\approx 1008.4\ \mathrm{cp}.$$

En cambio, las etiquetas de maestro se limitan hasta **±2000 cp**. Por lo tanto existen objetivos que **la arquitectura actual no puede representar exactamente**, cualquiera que sea el resultado de la evolución. El truncamiento de mates a ±2000 puede agravar este problema.

La red no podrá llevar el MSE a cero sobre un conjunto que contenga valores objetivo mayores que su rango efectivo. Esta limitación debe medirse antes de interpretar el estancamiento como un fracaso de la selección genética.

Los cuatro valores materiales evolucionan libremente entre 0 y 2047, en lugar de conservar relaciones tradicionales entre piezas. Esto favorece la exploración, pero permite soluciones materialmente extrañas. Los otros 30 coeficientes son no negativos, lo que impide invertir el signo propio de una característica. Además, varias aproximaciones pueden estar correlacionadas; por ejemplo, las características de movilidad y centralidad pueden contribuir a decisiones similares.

El hecho de que un coeficiente sea grande **no demuestra que represente por sí solo una idea ajedrecística importante**; su contribución depende de la distribución y de la escala de 

$$\phi_k(s)$$

Con $P=100$  $G=500$ y $N=10\,000$ se requieren del orden de **500 millones de inferencias de valor por modelo**, sin contar operaciones de preparación, búsqueda de un ply ni movimientos legales. En PST, el producto por sucesores legales puede incrementar aún más la carga. Aunque cada inferencia sea pequeña, el experimento puede resultar costoso en CPU y memoria.

Es necesario realizar primero un ensayo piloto, medir posiciones/segundo y estimar el presupuesto de una corrida completa. La existencia de diez millones de registros en una base etiquetada no implica que tenga sentido utilizarlos todos en cada generación.

Una red con 16 neuronas ocultas admite permutar esas neuronas y permutar coherentemente sus pesos de salida sin alterar la función calculada. Dos genomas pueden ser funcionalmente equivalentes, pero tener genes dispuestos de manera diferente. El cruzamiento uniforme de esos genomas puede generar hijos de baja calidad. Este fenómeno —simetría de permutación— es una limitación estructural de los algoritmos genéticos aplicados directamente a pesos neuronales.

La aplicación actual no incluye alineación de neuronas antes del cruzamiento ni operadores especializados para preservar bloques de una neurona.

En PST, acierto significa **igualdad de jugada** tras una búsqueda de un ply. En NNUE, `correct_100cp` significa **error de valoración inferior o igual a 100 cp**. Comparar ambos contadores como si fueran la misma métrica conduce a conclusiones incorrectas. La auditoría `genAudit.py` ofrece una medición de jugadas bajo un procedimiento común para ambos.

Antes de afirmar que los modelos convergen hacia Stockfish o que uno supera al otro, faltan al menos estas comprobaciones: perspectiva exacta de `teacher_cp`; distribución de los objetivos en cp; porcentajes de posiciones descartadas; reproducibilidad completa por semilla; validación fuera de muestra; y resultados de partidas con tiempo, profundidad y aperturas controlados.

1. **Control de etiquetas.** Tomar manualmente posiciones de ventaja blanca, negra y empate; verificar signos y conversión de Stockfish.
2. **Muestra piloto.** Extraer 100–500 posiciones, correr 10–30 generaciones y comprobar que la aptitud y el RMSE cambian en la dirección esperada.
3. **Muestras crecientes.** Repetir con 2.000 y 10.000 posiciones; medir tiempos, memoria y estabilidad. No usar todas las posiciones por defecto sin una estimación previa.
4. **Validación independiente.** Separar partidas completas en entrenamiento y validación; registrar mejor RMSE de validación por generación y porcentaje de coincidencia de jugadas.
5. **Análisis de límites.** Examinar la distribución de valores Stockfish fuera de ±1000 cp, la saturación de las neuronas ocultas y la frecuencia de genes próximos a ±127.
6. **Auditoría táctica.** Ejecutar Bratko–Kopec con un EPD auténtico y las mismas condiciones para ambos evaluadores.
7. **Encuentros Nurse.** Usar `SargonPlus` con idénticos parámetros de búsqueda, alternar colores y aperturas, y estimar intervalos de confianza del desempeño. Controlar diferencias de velocidad de evaluación que alteren la cantidad de nodos explorados.

Se pueden entonces plantear estudiar dos formas complementarias de aproximar una función de valoración ajedrecística mediante algoritmos evolutivos. En la primera, evoluciona un cromosoma **compacto de 224 bits** que determina 34 coeficientes de una función heurística explícita. Su fitness combina la reproducción de decisiones del maestro con el error de puntuación. En la segunda, evoluciona directamente **12.321 pesos INT8** de una red pequeña de valor, minimizando MSE en centipeones. Ambas alternativas aprenden de posiciones reales ya evaluadas por Stockfish y pueden incorporarse en Nurse como evaluadores de un mismo jugador.


- David, E. (O.), van den Herik, H. J., Koppel, M. y Netanyahu, N. S. *Genetic Algorithms for Evolving Computer Chess Programs*. IEEE Transactions on Evolutionary Computation, 18(5), 779–789, 2014. Copia adjunta `1711.08337v1.pdf` (arXiv:1711.08337, versión de 2017). Método de imitación de jugadas y parámetros de inspiración; **no debe atribuirse al artículo la combinación de fitness implementada por picoGenus**.


<!-- ============================================================ -->
<!-- CAP 07 - ARQUITECTURAS DISTRIBUIDAS COOPERATIVAS             -->
<!-- ============================================================ -->

<div class="chapter-cover">

<div class="chapter-number">
CAP 07
</div>

<hr class="chapter-rule">

<h1 class="chapter-title" id="cap07">
Arquitecturas distribuidas cooperativas
</h1>

<div class="chapter-description">
A cada cual de acuerdo a sus necesidades, de cada cual de acuerdo a sus posibilidades
</div>

<div class="chapter-image">
<img src="images/CAP07.jpg" alt="Arquitecturas cooperativas">
</div>

<div class="chapter-quote">
«Para escalar de una máquina a un sistema masivamente paralelo, los nodos deben cooperar dinámicamente; si cada procesador busca a ciegas sin compartir sus hallazgos alfa-beta, el poder distribuido se desperdicia» Feng-hsiung Hsu, arquitecto de Deep Blue, 1997
</div>

<div class="chapter-author">
Dr. Pedro E. Colla
</div>

<hr class="chapter-footer">

</div>

<!-- ============================================================ -->
<!-- FIN PORTADA CAP 08 - ARQUITECTURAS COOPERATIVAS              -->
<!-- ============================================================ -->

# CAP 08 Arquitecturas distribuidas

Las arquitecturas anteriores expresan potencias variadas para la resolución del problema

>¿Cual es la mejor jugada para una determinada situación?

Para lograrlo apelan a la implementación de algoritmos que requieren distintas magnitudes de recursos de procesamiento, en particular velocidad de procesador y memoria.

Por ejemplo, evaluar una red neural como la requerida por *Leela chess Zero (lc0)* requiere enormes cantidades de
memoria para albergar la red misma y el cálculo de decenas o centenares de millones de operaciones matemáticas para
resolver una posición dada.

Cuando se intenta ejecutar en plataformas pequeñas podemos encontrar que hay límites para poder entregar una 
posición de respuesta en tiempos razonables o incluso poder hacerlo.

Por ejemplo, un algoritmo como el implementado por *AlphaZero* requerirá una red lo suficientemente grande como para que no entre con facilidad en una placa pequeña por la Raspberry Pi Pico (RP2350) con solo 4 MBytes de memoria 
flash, 500K de memoria RAM y 220 MHz clock de procesador. Es posible intentar realizar reducciones en la 
memoria necesaria, como por ejemplo realizar un proceso de *destilado cuantización* que pase los *pesos* o *coeficientes* de la red neural de formatos extensos como *fp32* o *flotantes de 16 bits* a formatos mas modestos como enteros de 8 bits (*INT8*) o incluso 4 bits (*INT4*). 
Si bien matemáticamente posible al realizar las reducciones la red neuronal pierde precisión en su resultado y por lo tanto las jugadas elegidas mediante ellas pierde calidad ajedrecística. Pero adicionalmente los resultados tienen que presentarse dentro de ventanas de tiempo razonables. 
Por ejemplo, una partida blitz tiene que resolverse en *3 minutos* de juego, si tomamos una duración de 100 plies resulta que el tiempo máximo para cada jugador será de unos 1800 msecs, para una partida *clasica* que puede durar 30 minutos tendrá un máximo de 18000 msecs. Algo menos en ambos casos si se agrega un margen por latencia de red y otros tipos de procesamiento. Digamos, conservadoramente, que el límite práctico será alrededor de 1500 y 15000 msecs respectivamente. Pasado ese tiempo por mas que el motor tenga caracteristicas ajedrecísticas virtuosas perderá por
tiempo.

Entonces eso establece una cota bastante severa y un techo específico al tipo de procesador que se puede utilizar para cada algoritmo. En general procesadores avanzados con arquitecturas X86 o ARM corriendo sobre múltiples núcleos (8 o mas), posiblmente con una GPU disponible, podrán ejecutar todos los algoritmos con eficiencia marcada, una laptop Wintel o Mac modernas entran en ésta categoría.

En placas mas modestas, por ejemplo una Raspberry Pi 4 o 5, con 4 núcleos, podrá correr casi todos los algoritmos pero la profundidad del análisis tendrá que ser limitada.

En placas mas pequeñás aún, como la mencionada Raspberry Pi Pico con un ARM 2350 podrá con mucha optimización correr algoritmos de búsqueda minimax con optimizaciones e incluso redes neurales NNUE pequeñás, pero físicamente no podrá implementar algoritmos tipo AlphaZero, Stockfish, Leela Chess Zero u otros sin un deterioro muy marcado.

Surge entonces una duda, como lograr implementar motores potentes aún en esa gama extremadamente pequeña de procesadores.

Y una interesante posibilidad es apelar al procesamiento distribuido.

## Concepto de motor cooperativo

Un motor cooperativo combina la **representación y control local de una partida** con una **fuente remota de análisis**. El dispositivo sigue siendo el motor UCI visible para su contrincante, pero delega parte de su decisión de juego a un servicio externo, normalmente mediante una API montada sobre protocolo HTTP. Dado que por múltiples razones el servicio puede no estar disponible o ser capaz de producir una jugada utilizable y la política lo permite, recurre al evaluador y buscador local.

Los roles se separan:

1. **Interlocutor UCI:** entrega posiciones, pide búsqueda (`go`) y recibe información de análisis y `bestmove`.
2. **Controlador local:** interpreta los comandos, mantiene el tablero, genera un FEN y gestiona cancelaciones.
3. **Evaluador remoto:** aporta una evaluación preexistente (Lichess) o ejecuta una búsqueda Stockfish (Chess-API).
4. **Validador local:** comprueba que la jugada propuesta sea legal en *esa* posición.
5. **Motor de respaldo:** calcula una jugada con la búsqueda local NNUE cuando se activa un fallback autorizado.

No es un motor distribuido que sume nodos de búsqueda locales y remotos en un mismo árbol: son **estrategias alternativas de obtención de la jugada**, coordinadas por un único controlador UCI. Tampoco es una plataforma que juegue directamente en Lichess: utiliza el endpoint público de evaluación, no la API de partidas ni de bots de Lichess.

```mermaid
sequenceDiagram
    participant R as Rival / cliente UCI
    participant P as picoPixie (control)
    participant A as API HTTPS
    participant N as picoSargon NNUE local
    R->>P: position ...
    R->>P: go ...
    P->>P: Construir tablero, legal moves y FEN
    P->>P: Esperar hasta cumplir THROTTLE
    P->>A: GET Lichess o POST Chess-API
    A-->>P: HTTP + cuerpo JSON (o fallo)
    alt Hay jugada final y legal
      P-->>R: info ... / bestmove ...
    else Condición de fallback reconocida
      P->>N: Buscar sobre el tablero local
      N-->>P: Mejor jugada local
      P-->>R: info ... / bestmove ...
    else Error recuperable de red
      P->>P: Reintentar según política
    end
```

El **estado de partida** debe proceder de UCI. No debe reutilizarse una jugada remota de una posición anterior: cada respuesta corresponde a su propio FEN y debe superar una nueva validación local. En cambio, el control de cadencia puede mantenerse globalmente entre sesiones para evitar ráfagas de peticiones al servicio.

| Aspecto | Beneficio | Limitación o riesgo |
| :-----: | :-------: | :-----------------: |
| Cómputo | Usa análisis remoto sin reservar la RAM o CPU equivalente en la Pico | Dependencia de conectividad, latencia y disponibilidad externa |
| Calidad | Puede disponer de Stockfish profundo o evaluaciones históricas | La calidad depende de profundidad, tiempo y cobertura |
| Continuidad | El buscador NNUE permite jugar cuando la API no ofrece resultado adecuado | Salto de fuerza y consumo local de tiempo de búsqueda |
| Seguridad de la jugada | Validación local de legalidad | Una respuesta mal delimitada o un FEN incorrecto todavía deben diagnosticarse |
| Cadencia | Control explícito de tasa de consultas | Esperar un mínimo no garantiza una respuesta en tiempo real |

## Contratos comunes: FEN, UCI y puntuaciones

Forsyth–Edwards Notation describe una posición mediante seis campos:

```text
<piezas> <turno> <enroques> <al-paso> <semimovidas> <número-de-jugada>
```

Ejemplo inicial:

```text
rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1
```
Esta posición se traduce en la siguiente disposición de piezas en el tablero:
<img src="images/CAP08-FIG1_Tablero.jpg" style="width: 400px; height: 300px; object-fit: contain;" alt="Tablero">


- **Piezas:** ocho filas de rango 8 a 1; mayúsculas blancas, minúsculas negras, dígitos para casillas vacías.
- **Turno:** `w` o `b`.
- **Enroques:** `KQkq` o sus subconjuntos; `-` si no quedan derechos.
- **Al paso:** casilla objetivo o `-`.
- **Semimovidas:** contador desde la última captura o avance de peón.
- **Número de jugada:** comienza en 1 y aumenta tras la jugada de negras.

**Punto de interoperabilidad:** el tablero local puede registrar una casilla al paso tras cualquier avance doble. El código vigente aplica una canonicalización específica de Chess-API, usando `board.position_key().ep` cuando corresponde, para evitar enviar una casilla que no sea capturable según la representación de claves del motor. El FEN destinado a Lichess sigue usando `board.ep`. No debe confundirse esta transformación con una garantía completa de que un tercero acepte cualquier posición.

| Campo | Ejemplo | Uso |
|---|---|---|
| SAN | `Nf3` | Notación algebraica corta legible; admite desambiguación, captura, jaque y mate |
| LAN | Según proveedor, `Ng1-f3` o `g1f3` | Notación larga; **verificar el formato real del proveedor**, no asumir que equivale siempre a UCI |
| UCI | `g1f3`, `b7b8q` | Casillas origen/destino, más promoción opcional; formato requerido en `bestmove` |

Chess-API muestra en su ejemplo `lan: "b7b8q"`, igual a `move: "b7b8q"`; por lo tanto, **su campo `lan` no tiene necesariamente la notación con letra de pieza y guion** de otros sistemas. picoPixie extrae **`move`**; `san` y `lan` no intervienen en la selección.

Una puntuación `cp` de +100 representa aproximadamente una ventaja de un peón, aunque los motores modernos no garantizan una equivalencia material literal. En las dos fuentes aquí consideradas las puntuaciones documentadas son desde la **perspectiva de las blancas**: positivo favorece blancas; negativo, negras. Esto debe diferenciarse de la perspectiva del bando al turno en algunos usos UCI.

El campo `mate`, cuando el proveedor lo ofrece, expresa una secuencia forzada de mate y su signo. No debe transformarse en una puntuación centipeón arbitraria: UCI admite `score mate N`. picoPixie **interpreta** un campo `mate` en su estructura interna `CloudPV`, pero el camino de respuesta UCI inspeccionado transmite `score cp`, sin trasladar `mate`; constituye una limitación actual, no una evaluación de mate hecha por la Pico.

## Servicio Lichess Cloud Evaluation

Lichess expone una **base de evaluaciones previamente calculadas**, no un servidor que necesariamente busque una posición nueva cuando llega cada consulta. La evaluación se obtiene de cálculos realizados anteriormente. Si el FEN no tiene una entrada disponible, el resultado normal puede ser HTTP **404**. Por ello una sucesión de 404 en posiciones poco frecuentes **no demuestra por sí misma una avería ni un estado retenido**.

El catálogo de evaluaciones públicas de Lichess declara resultados a distintas profundidades y cantidades de variantes; su cobertura es extensa pero no exhaustiva. La documentación recomienda, cuando solo interesa una variante, preferir la evaluación de mayor profundidad y su primera PV. [L1][L2]

```http
GET /api/cloud-eval?fen=<FEN_codificado_para_URL>&multiPv=5 HTTP/1.1
Host: lichess.org
Accept: application/json
Connection: close
```

URL base: `https://lichess.org/api/cloud-eval`.

| Parámetro | Función | Uso en picoPixie |
|---|---|---|
| `fen` | Posición a consultar, percent-encoded en la URL | Generado desde el tablero local |
| `multiPv` | Cantidad solicitada de líneas principales | Fijo en `5` |
| `variant` | Variante de ajedrez cuando el servicio la admite | No se envía: el proyecto opera con ajedrez estándar |

La petición del código es HTTPS GET sin cuerpo, con `User-Agent` y `Accept-Encoding: identity`. El cliente no depende de una sesión de usuario ni de que Lichess recuerde anteriores consultas.

**Ejemplo ilustrativo, no transcripción de una consulta real:**

```json
{
  "fen": "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1",
  "knodes": 1000,
  "depth": 25,
  "pvs": [
    { "moves": "e2e4 e7e5 g1f3", "cp": 25 },
    { "moves": "d2d4 d7d5", "cp": 20 },
    { "moves": "g1f3 g8f6", "cp": 18 }
  ]
}
```

| Campo | Tipo conceptual | Interpretación |
| :---: | :-------------: | :------------: |
| `fen` | cadena | Posición consultada |
| `knodes` | entero | Miles de nodos procesados para la evaluación almacenada |
| `depth` | entero | Profundidad alcanzada |
| `pvs` | arreglo | Variantes principales disponibles |
| `pvs[].moves` | cadena | Secuencia de jugadas UCI separadas por espacios; la **primera** es la candidata inmediata |
| `pvs[].cp` | entero | Evaluación en centipeones; puede faltar si hay mate |
| `pvs[].mate` | entero | Distancia de mate; alternativa a `cp` |

Que se pida `multiPv=5` **no obliga** a que el servidor devuelva cinco variantes: puede devolver menos. El contenido puede incluir jugadas similares en puntuación. [L1][L2]

- **200:** hay una respuesta HTTP satisfactoria; todavía debe comprobarse que existan PV válidas, legales y analizables.
- **404:** evaluación no encontrada para esa posición; distinto de «FEN ilegal» salvo que el cuerpo señale lo contrario.
- **429:** límite de frecuencia; Lichess recomienda esperar **al menos un minuto** y no realizar peticiones concurrentes. [L3]
- **Otras respuestas o fallo TLS/DNS:** no constituyen una evaluación utilizable y requieren tratamiento explícito.

El código del proyecto distingue 429/426 y aplica suspensión temporizada con retardo aleatorio y `Retry-After` si puede interpretarlo en segundos. El estatus **426** pertenece a la política interna implementada; no se documenta aquí como una obligación particular del endpoint Lichess.

El parser `parse_cloud_pvs()` toma hasta 32 elementos dentro del arreglo `pvs`, extrae la primera jugada de cada `moves` y los campos `cp` o `mate`. El adaptador descarta las candidatas que no figuran entre las jugadas legales del tablero actual. Entre las restantes calcula la mejor puntuación **para el turno del bando que juega**; si hay igualdad exacta utiliza `get_rand_32()` para elegir una candidata empatada. Por tanto, la política no es «tomar a ciegas la primera PV». La notación UCI final sale de la jugada validada.

## Servicio Chess-API (Stockfish remoto)

Chess-API proporciona acceso remoto al motor **Stockfish**: el servicio analiza la posición solicitada, en vez de limitarse a buscar una evaluación previamente almacenada. Su sitio anuncia Stockfish 18 y ofrece REST POST y WebSocket; picoPixie **elige exclusivamente REST**. El nivel de cómputo, el rendimiento máximo y las condiciones gratuitas son ofertas del proveedor, no garantías de latencia o disponibilidad para el dispositivo. [C1]

```http
POST /v1 HTTP/1.1
Host: chess-api.com
Content-Type: application/json
Accept: application/json
Connection: close
Content-Length: <cantidad de bytes del JSON>

{
  "fen": "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1",
  "variants": 5,
  "depth": 18,
  "maxThinkingTime": 100,
  "searchmoves": ""
}
```

Destino completo: `https://chess-api.com/v1`. No utiliza GET para este modo. `Content-Length` se calcula con el tamaño del payload realmente serializado.

| Atributo de petición | Significado | Límite anunciado | Configuración vigente |
|---|---|---|---|
| `fen` | Posición a analizar | Debe describir una posición aceptada por el servicio | FEN dinámico canonicalizado |
| `variants` | Número de alternativas de análisis | 1–5 (predeterminado 1) | **5** |
| `depth` | Objetivo/límite de profundidad anunciado | Máximo público 18 (predeterminado 12) | **18** |
| `maxThinkingTime` | Presupuesto de análisis solicitado al servidor en **ms** | Máximo público 100 (predeterminado 50) | **100** |
| `searchmoves` | Restringe búsqueda a jugadas específicas separadas por espacios | Cadena vacía = sin restricción | **`""`** |
| `input` | Alternativa a `fen`: texto o HTML con movimientos para intentar reconstruir posición | No utilizado en el firmware | No enviado |

Estos límites se muestran en la documentación pública del proveedor y pueden ser distintos para usuarios que lo apoyan. `maxThinkingTime=100` **no equivale** a un plazo de 100 ms para completar DNS + TLS + HTTP: la transacción total puede tardar mucho más. [C1]

El proveedor también permite `wss://chess-api.com/v1`, que puede emitir mensajes de progreso. Su documentación distingue `type="move"` (hallazgo intermedio), `type="bestmove"` (propuesta final) y `type="info"` (información complementaria). En la integración de picoPixie se exige **`type="bestmove"`**, junto con un campo `move` de formato UCI válido. Las respuestas intermedias no gobiernan una jugada. [C1]

En los ejemplos documentados aparece también `type="move"`, y en la práctica se observó un cuerpo `type="error"` con HTTP 200. Es importante distinguir **éxito del transporte HTTP** de **éxito semántico del análisis**. En REST la aplicación interpreta el JSON devuelto y solo acepta el tipo final autorizado.

La respuesta puede incluir, según la situación, los siguientes campos descritos o ejemplificados por Chess-API. **No todos son obligatorios ni necesariamente están presentes juntos**.

| Campo | Significado | Uso actual en picoPixie |
|---|---|---|
| `type` | Naturaleza del mensaje (`move`, `bestmove`, `info`; se observó `error`) | Debe ser `bestmove` para aceptar jugada |
| `move` | Movimiento elegido, normalmente coordenadas UCI | **Fuente primaria de la jugada** |
| `fen` | Posición analizada | Visible en JSON; no se coteja explícitamente con la solicitud en el parser |
| `depth` | Profundidad informada por el motor | Se almacena e informa |
| `eval` | Evaluación expresada en peones (blancas positivas) | Respaldo para cálculo de `cp` si no existe `centipawns` |
| `centipawns` | Evaluación en centipeones, número o cadena en ejemplos | Preferida para `cp` |
| `mate` | Mate forzado, o `null` si no se declara | Se extrae si es entero o cadena convertible; **no se emite como `score mate` UCI** |
| `text` | Descripción legible del análisis o del error | Se vuelca en VERBOSE y se extrae en caso de `type=error` |
| `san` | Notación algebraica corta | Solo queda en JSON de telemetría |
| `lan` | Notación larga usada por el proveedor; ejemplo `b7b8q` | Solo queda en JSON de telemetría |
| `turn`, `color` | Indicadores del lado/turno | No gobiernan selección |
| `piece` | Pieza que mueve | No utilizado |
| `flags` | Indicadores de características de la jugada | No utilizado |
| `isCapture` | Si hay captura | No utilizado |
| `isCastling` | Si hay enroque | No utilizado |
| `isPromotion` | Si hay promoción | No utilizado |
| `from`, `to` | Casillas origen/destino | No utilizadas para reconstruir `move` |
| `fromNumeric`, `toNumeric` | Representaciones numéricas de coordenadas | No utilizadas |
| `continuationArr` | Secuencia sugerida de jugadas de continuación | Solo en JSON de telemetría |
| `winChance` | Probabilidad/índice de ventaja expresada como porcentaje conforme a fórmula del sitio | No utilizada para escoger |
| `taskId` | Identificador del trabajo remoto | Solo en JSON de telemetría |
| `time` | Tiempo informado por el servicio | Solo en JSON de telemetría |
| `error` | Código de error semántico | Se extrae cuando `type=error` |

Chess-API publica la transformación de centipeones en `winChance` mediante una función logística inspirada en Lichess; **no equivale** a una probabilidad de victoria calibrada para cualquier control de tiempo ni forma parte de la decisión actual de picoPixie. [C1]

Un posible ejemplo de respuesta recibida será: 

```json
{
  "type": "bestmove",
  "move": "g1f3",
  "san": "Nf3",
  "lan": "g1f3",
  "depth": 18,
  "eval": 0.23,
  "centipawns": "23",
  "mate": null,
  "continuationArr": ["g1f3", "g8f6"],
  "fen": "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"
}
```

**Ejemplo** para ilustrar tipos y flujo, no copia de una respuesta real. En particular, no se presume que `lan` conserve idéntico formato para todos los movimientos.

En los registros aportados se observó:

```json
{
  "type": "error",
  "error": "INVALID_FEN_VALIDATION_ERROR",
  "text": "Cannot evaluate given position - wrong FEN."
}
```

>El servidor *chess-API* tiende a rechazar posiciones FEN que involucren movidas *on pass* por lo que cuando se detectan se entrega la jugada al siguiente motor disponible.

- **[L1]** Lichess API: https://lichess.org/api (operación `GET /api/cloud-eval`).
- **[L2]** Lichess Open Database, esquema de evaluaciones: https://database.lichess.org/.
- **[L3]** Lichess API Tips, solicitudes concurrentes y HTTP 429: https://lichess.org/page/api-tips.
- **[C1]** Chess-API, documentación de REST, WebSocket, argumentos y campos de respuesta: https://chess-api.com/.

## API Stockfish Online

**Stockfish Online** es un servicio externo que permite obtener evaluaciones de posiciones de ajedrez mediante una API REST accesible por HTTPS, sin necesidad de ejecutar localmente el motor Stockfish.

Su utilización permite delegar el análisis computacional a un servidor externo, reduciendo las necesidades de procesamiento y memoria del microcontrolador Raspberry Pi Pico.

El servicio utilizado es:

**Servidor:** `stockfish.online`

**Endpoint:**

```text
https://stockfish.online/api/s/v2.php
```

**Método HTTP:** `GET`

**Protocolo:** HTTPS sobre TCP, puerto 443.

La API recibe los parámetros de evaluación mediante la cadena de consulta de la URL.

| Parámetro | Descripción |
| :-------: | :---------: |
| `fen` | Posición del tablero expresada en notación Forsyth–Edwards (FEN). |
| `depth` | Profundidad máxima solicitada para el análisis. |
| `key` | Clave de acceso configurada para el servicio. |

Ejemplo:

```http
GET /api/s/v2.php?fen=<FEN_URL_ENCODED>&depth=15&key=<API_KEY> HTTP/1.1
Host: stockfish.online
Accept: application/json
Connection: close
```

La profundidad máxima permitida por la configuración es 15, y ese es también el valor predeterminado.

La clave, de existir, se incorpora como parámetro de consulta, utilizando codificación URL. La implementación actual la configura mediante una constante en el catálogo de motores.

La transmisión utiliza TLS para proteger la comunicación.

El servicio responde con un documento JSON que contiene el resultado de la evaluación.

Ejemplo de evaluación convencional:

```json
{
  "success": true,
  "evaluation": 1.36,
  "mate": null,
  "bestmove": "bestmove b7b6 ponder f3e5",
  "continuation": "b7b6 f3e5"
}
```

Los principales campos interpretados por picoPixie son:

| Campo | Significado |
| :---: | :---------: |
| `success` | Indica si la solicitud fue procesada satisfactoriamente. |
| `evaluation` | Evaluación numérica de la posición, expresada en peones. |
| `mate` | Distancia de mate informada por el servicio, cuando corresponde. |
| `bestmove` | Mejor jugada seleccionada, en formato UCI. |
| `continuation` | Variante de continuación, cuando está disponible. |

La evaluación se convierte a centipeones multiplicando su valor por 100.

Por ejemplo, `evaluation = 1.36` produce `score cp 136`.

Cuando se identifica un mate, la API puede devolver una evaluación nula y un valor de mate:

```json
{
  "success": true,
  "evaluation": null,
  "mate": "2",
  "bestmove": "bestmove g5f6 ponder e7f6"
}
```

Por una cuestión de consistencia con otros motores se admiten tanto enteros como cadenas que representen enteros válidos.

### Implementación

El acceso al servicio está implementado directamente en C++, utilizando la infraestructura de conectividad del Raspberry Pi Pico.

Los componentes principales son:

| Archivo | Responsabilidad |
| :-----: | :-------------: |
| `ARM/include/config.hpp` | Configuración de URL, profundidad, clave, temporización y prioridad. |
| `ARM/src/cloud_https.cpp` | Comunicación HTTPS, construcción de solicitudes y recepción de respuestas. |
| `ARM/include/cloud_pv.hpp` | Interpretación del JSON y extracción de evaluaciones y jugadas. |
| `ARM/src/picolichess_adapter.cpp` | Integración con el tablero, selección de motores y validación de jugadas. |
| `ARM/include/cloud_policy.hpp` | Control de solicitudes simultáneas del transporte. |
| `ARM/include/slot_timing.hpp` | Control de frecuencia de acceso y períodos de inhibición. |

La implementación utiliza las bibliotecas:

- **lwIP:** pila TCP/IP, resolución DNS y conexiones de red.
- **mbedTLS:** establecimiento de conexiones TLS.
- **Pico SDK:** integración con la plataforma Raspberry Pi Pico.

El procedimiento consiste en resolver el dominio, establecer una conexión TLS al puerto 443, construir la solicitud HTTP GET, transmitirla y recibir la respuesta.

La comunicación es asíncrona mediante callbacks de lwIP. El procesamiento del resultado ocurre una vez completada la recepción.

Las respuestas HTTP se reconstruyen antes de interpretar el documento JSON.

La implementación limita a 12.288 bytes el tamaño máximo de la respuesta recibida.

### Validación de resultados

Antes de aceptar una jugada, se comprueba que:

1. La respuesta HTTP sea satisfactoria (`200`).
2. El cuerpo contenga un objeto JSON válido y completo.
3. El campo `success` sea verdadero.
4. Exista una jugada `bestmove` con sintaxis UCI válida.
5. Exista una evaluación numérica válida o una indicación de mate.
6. La jugada recibida pertenezca al conjunto de jugadas legales calculadas localmente.

**La validación local de legalidad es fundamental:** una respuesta remota nunca se acepta automáticamente como una jugada ejecutable.

El servicio Stockfish Online v2 no devuelve el FEN de la posición analizada. Por ello, picoPixie asocia la respuesta con la solicitud activa y valida la jugada contra una copia de las jugadas legales de esa posición.

También se utilizan identificadores de generación para evitar que respuestas o callbacks tardíos afecten solicitudes posteriores.

<!-- ============================================================ -->
<!-- CAP 09 - INTELIGENCIA EN COLMENA                        -->
<!-- ============================================================ -->

<div class="chapter-cover">

<div class="chapter-number">
CAP 09
</div>

<hr class="chapter-rule">

<h1 class="chapter-title" id="cap09">
Inteligencia en colmena
</h1>

<div class="chapter-description">
Enfoque jerarquico cooperativo de colmena, la solución de batallas.
</div>

<div class="chapter-image">
<img src="images/CAP09.jpg" alt="Inteligencia en Colmena">
</div>

<div class="chapter-quote">
«Partes simples, conectadas adecuadamente en un enjambre, producen resultados inteligentes» Kevin Kelly, Out of Control, 1994
</div>

<div class="chapter-author">
Dr. Pedro E. Colla
</div>

<hr class="chapter-footer">

</div>

<!-- ============================================================ -->
<!-- FIN PORTADA CAP 09 - INTELIGENCIA EN COLMENA                   -->
<!-- ============================================================ -->
# CAP 09 Inteligencia en colmena

Un motor de ajedrez suele concebirse como un programa que recibe una posición, explora sus posibles continuaciones y elige la que considera más favorable. 

Durante décadas, el esfuerzo por mejorar estos programas se concentró en dos cuestiones: cómo examinar más posiciones en menos tiempo y cómo comprender mejor las posiciones examinadas. Un enfoque de colmena propone una tercera: cómo organizar varios motores para que jueguen como uno solo.

Como parte de la creación de motores implementando distintos algoritmos, en distintas plataformas, con distinta potencia  surgió la apareción de motores con capacidades muy diferentes. 

Algunos se apoyan en algoritmos clásicos de búsqueda y evaluación; otros incorporan pequeñas redes neuronales; otros utilizan búsqueda de Monte Carlo y redes mucho más complejas. 

También son diferentes las máquinas sobre las cuales pueden ejecutarse. 

Una computadora puede tener una GPU y utilizarla, una Raspberry Pi o incluso un pequeño microcontrolador Raspberry Pi Pico representan recursos computacionales de naturaleza muy distinta. ¿Por qué limitar la decisión de una jugada a uno solo de ellos?

La estrategia de *colmena* (Hive —colmena en inglés—)  pone esos recursos a trabajar conjuntamente. 

La idea es partir de motores que individualmente resulten satisfactorios y que hayan finalizado su proceso de entrenamiento en forma
satisfactoria. Ese entrenamiento puede incluso lograr que un motor actúe como *teacher* de otro, pero a los efectos de la integración
de ésta arquitectura se parte de motores ya estables y la idea es aprovechar las capacidades de los que ya existen. 

La inteligencia de la colmena reside tanto en sus integrantes como en la forma en que se organiza su trabajo.

## Muchos motores, un solo jugador

Para quien juega contra una arquitectura de colmena es simplemente un adversario. 

Recibe la posición del tablero, dispone de un tiempo para pensar y devuelve una jugada. 

La interfaz es UCI, el protocolo habitual de comunicación entre los motores de ajedrez y los programas que los utilizan. 

Por eso puede ocupar el mismo lugar que Stockfish o cualquier otro motor compatible, sin que el programa que dirige la partida tenga que conocer su organización interna.

Dentro de la colmena, sin embargo, no existe un único procedimiento de búsqueda. 

Hay un coordinador que conoce los motores disponibles, determina cómo distribuir el trabajo, pone en marcha las búsquedas y recoge los resultados. 

Cada motor conserva sus propios algoritmos, su representación del tablero, sus heurísticas y sus redes neuronales. 

Un motor no necesita saber qué están haciendo los demás ni cómo están implementados, ese rol lo tiene solo el nodo organizador.

<div align="center" style="break-inside: avoid;">
  <img src="images/01-colmena.png" alt="Organización de la colmena" style="width: 400px; height: 300px; object-fit: contain;">
</div>

*Figura 1. Un único jugador hacia el exterior; una organización de motores y computadoras hacia el interior.*

Esta separación permite utilizar simultáneamente motores que se ejecutan en la misma computadora y otros que residen en equipos conectados por la red. 

La arquitectura puede implementarse también como *re-entrante* y *re-usable* pudiendo incorporar otra colmena como recurso de cálculo.

El coordinador principal le entrega una parte del problema y la colmena subordinada organiza a su vez los motores que tiene a disposición. Desde el punto de vista del primero, todo ese conjunto se comporta como un motor más.

El descubrimiento de estas colmenas puede realizarse automáticamente. Los nodos anuncian periódicamente su presencia y su capacidad a la red. 

El nodo coordinador establece conexiones TCP para enviarles trabajo mediante UCI. 

Los nodos subordinados no se organizan espontáneamente entre sí: existe una jerarquía de coordinación, aunque el cálculo se encuentre distribuido. 

Una computadora puede aportar sus recursos durante una sesión y dejar de hacerlo posteriormente; la composición de la colmena no tiene por qué ser permanente.

Esta característica resulta especialmente atractiva donde conviven motores diseñados para computadoras convencionales y otros desarrollados para dispositivos de recursos muy limitados. 

Por ejemplo, un motor Sargón aumentado con heurísticas y basado en una red Neuronal NNUE corriendo en una plataforma muy limitada como Raspberry Pi Pico puede progresar una determinada cantidad de niveles en tiempos razonables para contestar, sin embargo si solo explora una jugada puede llegar a niveles comparativamente mas profundos, lo que mejora substancialmente la calidad de su respuesta. De esa manera es posible hacerlo participar junto con motores inherentemente mas potentes.

La arquitectura permite que todos participen en un mismo proceso de decisión sin exigir que todos se conviertan en el mismo programa.

## Dividir el problema

Imaginemos una posición con treinta movimientos legales. Un motor convencional tiene que decidir cómo emplear su tiempo entre esas treinta posibilidades. Explorar una puede revelar una combinación táctica; explorar otra puede descubrir una ventaja posicional que no era evidente al comienzo. El árbol de continuaciones que nace de cada movimiento constituye un problema de búsqueda en sí mismo.

La arquitectura de colmena aprovecha esa estructura para distribuir el esfuerzo. 

En lugar de pedir a todos sus motores que resuelvan independientemente la posición completa, asigna a cada uno un conjunto de movimientos iniciales. 

Mientras un motor estudia ciertas alternativas, otro estudia las restantes. 

Todos trabajan simultáneamente y cada uno puede profundizar en sus ramas con sus propios procedimientos.

<div align="center" style="break-inside: avoid;">
  <img src="images/02-reparto.png" alt="División de los movimientos iniciales" style="width: 400px; height: 300px; object-fit: contain;">
</div>


*Figura 2. Ejemplo de una posición con doce alternativas iniciales distribuidas entre tres recursos de cálculo. Cada recurso explora los árboles que nacen de sus movimientos.*

El reparto se realiza en la raíz del árbol. Mediante la orden UCI `searchmoves`, el coordinador de la colmena indica a cada motor cuáles son las jugadas que debe considerar. 

Una vez dentro de la rama asignada, el motor conserva plena autonomía para explorar respuestas, refutaciones y nuevas continuaciones. 

No necesita enviar cada posición examinada al coordinador ni compartir continuamente sus estructuras de memoria.

Esta decisión de diseño mantiene reducido el tráfico entre computadoras. 

Se transmiten posiciones, listas de movimientos y resultados, mientras que el grueso del esfuerzo permanece en las máquinas que lo realizan. 

También simplifica la integración de motores cuyos algoritmos de búsqueda tienen poco en común. 

Stockfish puede recorrer un árbol utilizando poda alfa-beta, mientras AlphaZero desarrolla su búsqueda mediante Monte Carlo. 

El controlador de la colmena no necesita traducir los nodos de uno al lenguaje del otro, pues el resultado final o recomndación de cada motor (*bestmove*) se expresa en un sistema de referencia compartido que permite armonizarlos.

El precio de esta autonomía es que el conocimiento adquirido por un motor durante la búsqueda no se convierte automáticamente en conocimiento de todos. 

Dos ramas pueden llegar a una misma posición mediante distinto orden de jugadas y repetir cálculos. 

Además, al distribuir las alternativas no es posible saber con certeza cuáles requerirán más esfuerzo: una rama aparentemente sencilla puede esconder una secuencia táctica extraordinariamente compleja. 

La distribución en la raíz es una forma práctica de paralelismo, pero no una división perfecta del trabajo.

## Dar a cada integrante un trabajo acorde con su capacidad

Si los motores fueran idénticos y sus computadoras igualmente rápidas, repartir las jugadas en cantidades semejantes sería una primera solución razonable. Cada estado del tablero tiene una cantidad de jugadas legítimas posibles a ser distribuidas entre los motores
participantes. 


En realidad, un motor muy veloz debería poder encargarse de más alternativas que otro que necesita más tiempo para resolver un problema equivalente.

Para estimar esas diferencias, el coordinador hace una prueba de admisión a cada motor candidato a ser incorporado: una posición conocida, un movimiento determinado y condiciones de búsqueda configurables. El dato fundamental es el tiempo que tarda en llegar una respuesta utilizable. Medir ese tiempo desde el coordinador permite tener en cuenta tanto la velocidad de cálculo como los costes de comunicación.

Supongamos que tres motores resuelven la prueba en 10, 20 y 40 milisegundos. Sus capacidades relativas pueden estimarse mediante la inversa de esos tiempos. El primero representa cuatro unidades de capacidad, el segundo dos y el tercero una. En ausencia de otras restricciones, el reparto sería de cuatro séptimos, dos séptimos y un séptimo del trabajo. Para una posición con 28 movimientos, eso significa asignar 16, 8 y 4 movimientos respectivamente.

Pero velocidad y calidad de juicio no son lo mismo. Puede interesar garantizar una participación a un motor experimental, aun cuando sea lento, o impedir que un motor particularmente rápido absorba casi todas las alternativas. La colmena debe poder incorporar coeficientes de configuración por recurso: $K_{min}$ y $K_{max}$ , que establecen la participación mínima y máxima en el reparto proporcional.

El algoritmo comienza reservando las participaciones mínimas. El esfuerzo restante se distribuye en proporción a la inversa de los tiempos de calibración. Si algún integrante alcanza su máximo, deja de recibir nuevas cuotas y el excedente se reparte entre los demás. Los límites deben ser coherentes: los mínimos no pueden sumar más del cien por ciento y los máximos deben permitir cubrirlo.

<div align="center" style="break-inside: avoid;">
  <img src="images/03-capacidad.png" alt="Ponderación del esfuerzo computacional" style="width: 400px; height: 300px; object-fit: contain;">
</div>

*Figura 3. En una posición con 28 movimientos, la distribución según velocidad puede modificarse para reservar un 25 % del esfuerzo al tercer motor y limitar al primero al 50 %.*

Como las jugadas no pueden fraccionarse, las cuotas se convierten en cantidades enteras mediante el método de los mayores restos: primero se asignan las partes enteras y luego los movimientos sobrantes a las cuotas con mayores fracciones pendientes. Las jugadas se intercalan entre los motores para evitar concentrar en uno solo un bloque consecutivo de la lista. En posiciones con pocas alternativas, la indivisibilidad de las jugadas puede dejar incluso a un recurso con cuota positiva sin trabajo.

La calibración se renueva al cambiar la composición de la colmena y también periódicamente. La arquitectura de colmena puede aprovechar momentos de inactividad para volver a medir los recursos, y dispone de un intervalo máximo de recalibración. En el caso de otro motor en arquitectura de colmena subordinado, el controlador maestro utiliza la capacidad anunciada por ese nodo, que resume la de sus motores integrantes. De esta forma el reparto puede evolucionar con la disponibilidad y el rendimiento de las máquinas.

## La diversidad como recurso intelectual

Hasta aquí la arquitectura de colmena podría entenderse solamente como una estrategia para disponer de más capacidad de cálculo, una
forma menor de *high performance computing* o computación paralela. Pero hay otra motivación, quizá más interesante: los motores no tienen necesariamente la misma manera de interpretar el ajedrez.

Un algoritmo de búsqueda muy eficaz en el examen de combinaciones forzadas puede convivir con otro que utiliza una red neuronal para orientar su exploración hacia posiciones prometedoras. Dos motores pueden valorar de manera distinta la actividad de las piezas, la seguridad del rey o una compensación por material sacrificado. Incluso dos redes de arquitectura semejante, entrenadas con experiencias distintas, pueden producir evaluaciones diferentes.

Es necesario entonces permite convertir esa diversidad en una propiedad explícita del motor. Además de asignar trabajos distintos a motores individuales, permite construir equipos de motores (*teams*) que estudian conjuntamente un mismo movimiento. El equipo se presenta al coordinador como un único recurso, pero internamente todos sus integrantes reciben la misma alternativa y elaboran en paralelo sus respectivas evaluaciones.

Se trata de dos formas complementarias de cooperación. En la primera, cada motor responde a una pregunta diferente: ¿qué sucede si juego esta alternativa? En la segunda, varios motores responden a la misma pregunta desde perspectivas distintas. Una amplía la cobertura del espacio de búsqueda; la otra procura enriquecer el juicio sobre una posibilidad concreta.

## Ponderar opiniones, no contar votos

Supongamos que un equipo formado por tres motores analiza un sacrificio de peón. El primero considera que la continuación proporciona una ventaja de 90 centipeones; el segundo encuentra una ventaja de 30; el tercero estima que la posición resultante es desfavorable en 20 centipeones. Si se confía en ellos por igual, la evaluación conjunta será aproximadamente 33 centipeones. Pero no existe ninguna obligación de considerar igualmente fiables sus opiniones.

Es necesario permitir definir un coeficiente de confianza ($\omega_i$) para cada integrante del equipo.  La evaluación conjunta de un estado del tablero arbitrario ($s_x$) resulta de multiplicar cada opinión por su confianza y sumar los resultados:

$$E_{\hat{centipeones}} = \omega_1 \times V_1(s_x) + \ldots + \omega_n \times V_n(s_x)$$

Debiendo satisfacer la condición 

$$\sum_{i=1}^{n} \omega_i = 1$$

El resultado conserva la escala de evaluación y permite dar mayor influencia al motor cuyo criterio se considera más adecuado. La confianza es configurable: no tiene que coincidir con el peso computacional obtenido en la calibración. Un motor relativamente lento puede aportar una opinión muy valiosa.

<div align="center" style="break-inside: avoid;">
  <img src="images/04-perspectivas.png" alt="Combinación de perspectivas" style="width: 400px; height: 300px; object-fit: contain;">
</div>

*Figura 4. Tres motores analizan la misma jugada. Sus evaluaciones se combinan utilizando coeficientes de confianza, para producir una única valoración colectiva.*

El equipo examina sucesivamente los movimientos que le asignaron, distribuyendo el tiempo restante entre ellos. Para cada movimiento, sus miembros trabajan simultáneamente. 

La arquitectura de colmena exige una evaluación utilizable y sin cotas de todos los integrantes antes de calcular la media; no sustituye una opinión ausente por cero ni la confunde con una valoración neutral. Los anuncios de mate se convierten a una escala numérica para la comparación, pero una media de opiniones no se presenta como demostración de un mate forzado.

La diferencia entre capacidad y confianza es central. Los coeficientes K determinan cuánto trabajo recibe un recurso; los coeficientes de confianza determinan cuánto pesa una opinión dentro de un equipo. Uno organiza el esfuerzo y el otro organiza el juicio. Esta separación permite experimentar con distintas formas de inteligencia colectiva sin cambiar los algoritmos internos de los motores.

La comparación de evaluaciones exige, no obstante, cierto cuidado. Un centipeón no tiene necesariamente el mismo significado práctico en todos los motores. Algunos pueden ser más optimistas que otros, o expresar la ventaja en una escala distinta. Una media ponderada de opiniones mal calibradas puede resultar engañosa. Es una razón para estudiar las discrepancias, no para renunciar a la diversidad: conocer cuándo un motor acierta, cuándo falla y qué aporta respecto de los demás permitiría elegir mejores coeficientes de confianza.

## La decisión colectiva y sus controles

Al terminar las búsquedas, el controlador reúne las evaluaciones de los movimientos recibidos. 

Cada recurso individual aporta sus propios resultados y cada equipo aporta los resultados de su fusión ponderada. El coordinador selecciona la alternativa con mayor valoración, dando preferencia a las puntuaciones que no están expresadas como cotas superiores o inferiores. No hay una elección por mayoría: el resultado es la mejor alternativa según las evaluaciones disponibles.

La decisión debe producirse dentro de las restricciones de una partida real. 

El controlador administra el presupuesto de tiempo, los límites de profundidad y las órdenes de interrupción. Los motores que lo admiten también pueden recibir una profundidad de búsqueda de tranquilidad (*QDepth*). 

El coordinador controla que las respuestas correspondan a los movimientos asignados y que sean utilizables para la comparación.

Para evitar que distintas solicitudes interfieran entre sí, los recursos se reservan durante cada búsqueda. En los equipos locales es posible distribuir preferentemente los núcleos de CPU entre procesos y, cuando corresponde, crear nuevas instancias de motores. El objetivo es que la aparente multiplicación de motores no se traduzca simplemente en una competencia desordenada por los mismos procesadores.

Cuando un motor se detiene o pierde su conexión, el controlador  puede descartarlo y procurar reincorporarlo posteriormente.

 Una búsqueda en curso puede perder las alternativas que ese motor estaba examinando, mientras los resultados de los demás siguen disponibles. La colmena puede continuar con menos integrantes, aunque el fallo del maestro interrumpe la coordinación general. Si no existe ninguna evaluación válida, no hay una jugada analizada que pueda recomendarse.

La telemetría debe permitir observar el funcionamiento de esta organización: qué motores están disponibles, cuánto tardan en la prueba testigo, cuántas jugadas reciben, qué puntuaciones producen, cuánto tiempo consumen y qué conexiones fallan. Esta información convierte a una implementación de ésta arquitectura en algo más que un jugador: permite estudiar experimentalmente cómo se comporta una comunidad de algoritmos sometida a una tarea común.

## Lo que se gana y lo que se sacrifica

La ventaja inmediata de la arquitectura es que amplía el concepto de recurso disponible.

 El motor ya no queda necesariamente limitado por la computadora donde se inició. 
 
 Puede aprovechar capacidad de cálculo dispersa, incorporar nuevos integrantes y combinar tecnologías que normalmente se emplearían por separado. 
 
 También permite dar un papel concreto a motores pequeños o experimentales, sin demandar que disputen por sí solos una partida completa contra los mejores motores existentes.

La segunda ventaja es la posibilidad de introducir diversidad en la decisión. 

Un equipo puede compensar determinados errores de un evaluador con información procedente de otro. La ponderación permite explorar qué combinaciones son complementarias, en lugar de reducir toda comparación a determinar cuál es el mejor motor individual.

Pero la cooperación tiene un costo. 

Si todos los motores comparten una CPU saturada, agregar procesos no crea nuevos recursos.

Si una conexión es lenta, parte del tiempo disponible se pierde comunicando resultados.
 
Si un equipo obliga a tres motores a analizar la misma alternativa, consume tres esfuerzos donde un motor individual consumiría uno.

El beneficio en potencia ajedrecistica de esa redundancia debe compensar la menor cobertura o profundidad que podría producir.

También existe el riesgo de que la alternativa decisiva quede asignada a un motor menos apto para descubrirla.

El tiempo empleado en una prueba testigo no permite anticipar todas las dificultades de las posiciones futuras. 

Y una evaluación especialmente optimista puede ganar la comparación global incluso cuando otro motor habría encontrado una refutación. No basta con sumar computadoras: la distribución y la calidad de los criterios de selección importan tanto como la potencia agregada.

Estas tensiones hacen interesante la experimentación. La arquitectura colmena permite, en resumen, comparar un conjunto homogéneo de motores contra otro heterogéneo, modificar la participación de cada integrante, introducir equipos que combinen opiniones y estudiar el efecto de esas decisiones sobre la calidad de juego. 

A igualdad de tiempo y recursos, puede investigarse cuándo resulta preferible explorar más alternativas, profundizar más en menos de ellas o pedir una segunda opinión. No hay una respuesta universal a esas preguntas, y precisamente por eso vale la pena construir una herramienta capaz de formularlas experimentalmente.

## Una forma diferente de construir inteligencia

La arquitectura de colmena desplaza el centro de atención desde el algoritmo individual hacia la organización del esfuerzo. En vez de exigir que un solo programa reúna todas las virtudes deseables, permite distribuirlas entre programas independientes y ensayar distintas maneras de hacerlas cooperar. Cada motor aporta su capacidad de cálculo, su experiencia incorporada en los pesos de una red o en una heurística y sus propias limitaciones.

La colmena no elimina esas limitaciones. Intenta organizar las capacidades de manera que el conjunto pueda aprovecharlas mejor. En ese sentido, la decisión de una jugada se convierte en un pequeño experimento de inteligencia distribuida: hay un problema común, recursos desiguales, perspectivas diferentes, mecanismos de coordinación y una decisión que debe adoptarse antes de que se agote el tiempo.

El ajedrez ofrece un escenario particularmente apropiado para esa experiencia porque obliga a transformar el conocimiento en acción. No alcanza con que los integrantes produzcan análisis interesantes; el sistema debe elegir una jugada y afrontar sus consecuencias. La calidad de la organización se manifiesta finalmente en el tablero.

Y, una vez más, nunca fue solamente ajedrez. La pregunta que plantea esta arquitectura está en la esencia de el enfoque sistémico a
la solución en problemas típicos humanos y tecnológicos: cómo conseguir que inteligencias diferentes, ninguna de ellas perfecta, puedan trabajar juntas para resolver un problema que las trasciende individualmente.


<!-- ============================================================ -->
<!-- CAP 10 - USO DE LLM COMO MOTOR                           -->
<!-- ============================================================ -->

<div class="chapter-cover">

<div class="chapter-number">
CAP 10
</div>

<hr class="chapter-rule">

<h1 class="chapter-title" id="cap10">
Uso de Modelos Transformadores de Lenguaje (LLM) como motor
</h1>

<div class="chapter-description">
Todo lo que se requiere es atención.
</div>

<div class="chapter-image">
<img src="images/CAP10.jpg" alt="Large Language Models (LLM)">
</div>

<div class="chapter-quote">
«Solo veo una jugada por delante, pero siempre es la correcta» ("I see only one move ahead, but it is always the correct one"). José Raúl Capablanca
</div>

<div class="chapter-author">
Dr. Pedro E. Colla
</div>

<hr class="chapter-footer">

</div>

<!-- ============================================================ -->
<!-- FIN PORTADA CAP 10 - USO DE LLM como motor               -->
<!-- ============================================================ -->
# CAP 10 Uso de LLM como motor

Los Modelos Grandes de Lenguaje (Large Language Models o LLM) son implementaciones de mecanismos de inferencia gigantescos, cuyas
expresiones mas conocidas son *ChatGPT*, *Claude* o *Gemini* entre otros que han llevado la utilización de mecanismos de inteligencia
artificial al estado de revolución.

Su arquitectura y funcionamiento, junto a la masividad de potencia de procesamiento necesaria para entrenarla y utilizarlo han 
cambiado completamente la escala de utilización de técnicas de inteligencia artificial al punto que no pocos se preguntan si
han adquirido algo asimilable a tener conciencia.

>Geoffrey Hinton, co-autor del algoritmo de backpropagation ha dicho «Si la historia de la humanidad fuera un día, probablemente estaríamos en el último segundo», señalando además que la evolución de los modelos ha superado sus propias expectativas en áreas como el razonamiento y la capacidad de engaño.

Mas allá de su complejidad y su escala, un LLM hace algo conceptualmente simple. Trata de pronosticar cual es el símbolo que sigue dada la cadena que lo precede. En lenguaje humano es la frase, la palabra o la letra que continúa. Y para hacerlo apela a la aplicación en gran escala del concepto de *sorpresa* definido como parte de la teoría de la información de Shannon.

Aplicado a una conversación en lenguaje natural permite estructurarla, eligiendo en cada momento entre las posibles alternativas cual es la que mejor satisface al objetivo de la conversación.

En el caso de ajedrez también puede ser visto como una conversación donde las reglas de movimiento son las reglas gramaticales y el siguiente movimiento es la continuación natural de ese intercambio. Al igual que en una conversación habrá múltiples opciones gramaticalmente correctas (sintáxis) pero quizás no tan apropiadas al sentido de la conversación (significado, semántica) y el truco es encontrar cual o cuales son las jugadas permitidas mas apropiadas.

Un modelo de lenguaje aprende una distribución sobre secuencias discretas. Para una secuencia de tokens $x_1,\dots,x_T$, la regla de la cadena permite factorizar su probabilidad conjunta:


$$P_\theta(x_1,\ldots,x_T)=\prod_{t=1}^{T}P_\theta(x_t\mid x_{<t}).$$

El vector $\theta$ reúne los parámetros de la red. La palabra *autorregresivo* significa que cada símbolo se predice condicionado por los precedentes. Un token puede ser una palabra, un fragmento de palabra, un carácter o una unidad de un lenguaje formal. No existe una obligación matemática de trabajar con lenguaje natural.

En el ajedrez, la tarea que nos interesa es aprender $P_\theta(m\mid s)$, donde $s$ representa una posición y $m$ un movimiento. El modelo aprende regularidades estadísticas de los ejemplos, no ejecuta por sí mismo las reglas de la FIDE. El mismo principio que permite completar una frase permite completar una consulta con una jugada.

Para el caso se utilizará una plataforma LLM de código abierto llamada [MiniMind](https://github.com/jingyaogong/minimind).

Se realizan adaptaciones sobre el material de entrenamiento para que utilice partidas previas y posiciones de tablero en lugar
de tramos de conversación.

La idea es suministrar directamente el estado del tablero, de manera que el problema es *aprendizaje de una política posicional*. No se cambia el principio autorregresivo del Transformer; se modifica la codificación de los datos, la arquitectura dimensional y el objetivo de optimización.

<div align="center" style="break-inside: avoid;">
  <img src="images/01-arquitectura.png" alt="Cadena de nanoGPT" style="width: 400px; height: 300px; object-fit: contain;">
</div>

*Figura 1. Flujo completo: preparación de datos, entrenamiento, checkpoint, inferencia y evaluación. El motor de referencia no interviene en el gradiente SFT actual.*

Una política no es lo mismo que una función de valor. Una política asigna probabilidades a acciones; una función de valor estima un resultado esperado, por ejemplo $V(s)=\mathbb E[z\mid s]$ con $z\in\{-1,0,1\}$. MiniMind dispone de la primera, no de la segunda. En AlphaZero, por comparación, se entrenan ambas y se emplea búsqueda Monte Carlo; una NNUE convencional aproxima una evaluación escalar empleada en una búsqueda. MiniMind actual es una política causal de decisión directa.

## Arquitectura neuronal

MiniMind utiliza un modelo llamado *denso* a partir de un Transformer **decoder-only**: no tiene un encoder separado ni atención cruzada. Es una sucesión de bloques de autoatención causal y redes densas no lineales. El archivo local `src/model_minimind.py` ofrece también una variante Mixture of Experts (MoE), pero Akkad selecciona `use_moe=False`. Todas las posiciones pasan por los mismos pesos de cada bloque.

| Parámetro | Símbolo | Valor en Akkad |
| :-------: | :-----: | :------------: |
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

<div align="center" style="break-inside: avoid;">
  <img src="images/02-transformer.png" alt="Arquitectura tensorial" style="width: 400px; height: 300px; object-fit: contain;">
</div>

*Figura 2. Los identificadores discretos se convierten en vectores y se transforman en logits sobre los 100 tokens.*

### Embedding

Un token es inicialmente un entero, no un número con significado ordinal. Para una matriz entrenable $E\in\mathbb R^{V\times d}$, la representación inicial de un token $x_t$ es la fila $E_{x_t,:}$. Una secuencia de longitud $T$ se convierte así en una matriz $H^{(0)}\in\mathbb R^{T\times d}$; un batch de $B$ secuencias tiene forma $B\times T\times d$.

Dos símbolos como `e2` y `e4` no tienen por qué tener embeddings cercanos inicialmente. Su semejanza, si emerge, es consecuencia del gradiente y de sus funciones en los ejemplos. Las coordenadas del vocabulario tampoco contienen por sí mismas reglas geométricas: su interpretación se aprende.

Se utiliza un bloque transformer
<div align="center" style="break-inside: avoid;">
  <img src="images/03-bloque.png" alt="Bloque pre-norm" style="width: 400px; height: 300px; object-fit: contain;">
</div>
*Figura 3. Cada bloque contiene dos subcapas, ambas precedidas por RMSNorm y acompañadas por conexiones residuales.*

Donde para una entrada $H$ se calcula:


$$U=H+\text{Attn}(\text{RMSNorm}_1(H)),\qquad
H'=U+\text{MLP}(\text{RMSNorm}_2(U)).$$

La conexión residual conserva una ruta directa para información y gradientes. La normalización previa (*pre-norm*) contribuye a estabilizar la optimización de redes profundas. Los pesos de los doce bloques son independientes; no se reutiliza un único bloque doce veces con pesos compartidos.

Para calcular el *RMSNorm* se parte de un vector $x\in\mathbb R^d$:


$$r(x)=\sqrt{\frac1d\sum_{i=1}^d x_i^2+\epsilon},\qquad
\text{RMSNorm}(x)_i=\gamma_i\frac{x_i}{r(x)}.$$

$\gamma$ es un vector entrenable y $\epsilon=10^{-6}$ en la configuración del modelo. A diferencia de LayerNorm, RMSNorm no resta la media. Normaliza la magnitud cuadrática media. El modelo también normaliza Q y K por cabeza antes de aplicar RoPE.

La *autoatención* es un mecanismo que permite que un token incorpore información de otros tokens anteriores. A partir de $X=\operatorname{RMSNorm}(H)$ se calculan tres proyecciones lineales:


$$Q=XW_Q,\qquad K=XW_K,\qquad V_a=XW_V.$$

Se usa $V_a$ para distinguir los valores de atención del tamaño de vocabulario $V$. Q expresa qué información consulta un estado; K permite establecer la afinidad con otros estados; $V_a$ contiene los vectores que se combinan.

Para una cabeza, después de la normalización y rotación de Q/K:


$$A=\operatorname{softmax}_{j}\left(\frac{QK^\top}{\sqrt{d_h}}+M\right),\qquad Y=AV_a.$$


La división por $\sqrt{d_h}$ evita que la escala de los productos internos crezca excesivamente con la dimensión. El softmax convierte cada fila de afinidades en ponderaciones no negativas que suman uno. El término $M$ es la máscara causal:


$$M_{ij}=\begin{cases}0&j\leq i,\\-\infty&j>i.\end{cases}$$

<div align="center" style="break-inside: avoid;">
  <img src="images/15-mascara-causal.png" alt="Máscara triangular" style="width: 400px; height: 300px; object-fit: contain;">
</div>

*Figura 4. El token de la fila i puede consultar las columnas anteriores y la propia. No puede consultar símbolos futuros.*

En el problema de ajedrez, un token de respuesta puede atender a las 64 casillas anteriores y los derechos especiales. Los estados internos pueden construir relaciones entre piezas y casillas, aunque no existe una garantía de que descubran conceptos equivalentes a clavadas o ataques. La atención no es un motor de reglas ni una explicación causal fiable de la decisión.

Para completar los elementos de evaluación se incorpor el *Grouped Query Attention (GQA)*

<div align="center" style="break-inside: avoid;">
  <img src="images/04-gqa.png" alt="GQA" style="width: 400px; height: 300px; object-fit: contain;">
</div>

*Figura 5. Ocho cabezas Q comparten cuatro pares K/V; cada par K/V sirve a dos cabezas de consulta.*

En multi-head attention convencional las cabezas Q, K y V tienen la misma cantidad. GQA conserva ocho Q y utiliza cuatro K/V. Para la cabeza $a\in\{0,\ldots,7\}$ se usa el grupo $g(a)=\lfloor a/2\rfloor$. Las matrices tienen formas:


$$W_Q\in\mathbb R^{768\times768},\quad
W_K,W_V\in\mathbb R^{768\times384},\quad
W_O\in\mathbb R^{768\times768}.$$


La salida concatena las ocho cabezas y aplica $W_O$. El código utiliza `repeat_kv` para presentar los pares compartidos a la operación de atención. GQA reduce parámetros y memoria de la caché K/V respecto de ocho cabezas K/V independientes. No implica que la ejecución material de todas las operaciones se divida exactamente por dos.

El *RoPE (Rotary Positional Embedding)* colabora con el proceso de mantener la secuencia de juego, la autoatención necesita distinguir el orden de la secuencia. RoPE representa la posición mediante rotaciones de componentes de Q y K. Para el par de coordenadas $i$ de una cabeza, se define una frecuencia $\omega_i=\Theta^{-2i/d_h}$, con $\Theta=10^6$ en esta red. El ángulo en la posición $t$ es $t\omega_i$.


$$R(\phi)=\begin{pmatrix}\cos\phi&-\sin\phi\\\sin\phi&\cos\phi\end{pmatrix},\quad
q_t'=R_tq_t,\quad k_j'=R_jk_j.$$


La implementación empareja componentes de las dos mitades del vector (`rotate_half`), una convención equivalente a organizar pares de rotación de modo distinto. Como $R_t^\top R_j=R_{j-t}$, el producto interno incorpora información de desplazamiento relativo:


$$(q_t')^\top k_j'=q_t^\top R_{j-t}k_j.$$

La posición de secuencia no equivale a una coordenada geométrica bidimensional del tablero. El orden fijo a8–h1 ofrece una correspondencia estable; aprender relaciones horizontales, verticales y diagonales sigue siendo responsabilidad de la red.

## Red feed-forward: SwiGLU

<div align="center" style="break-inside: avoid;">
  <img src="images/05-swiglu.png" alt="SwiGLU" style="width: 400px; height: 300px; object-fit: contain;">
</div>

*Figura 6. Dos proyecciones expanden la dimensión oculta; una actúa como puerta no lineal sobre la otra.*

Cada bloque posee una red densa aplicada independientemente a cada token:


$$\text{SiLU}(z)=z\sigma(z),\qquad \sigma(z)=\frac{1}{1+e^{-z}},$$
$$\text{MLP}(x)=W_{down}\left[\operatorname{SiLU}(W_{gate}x)\odot(W_{up}x)\right].$$


En esta ecuación se adopta la convención de vectores columna. $W_{gate},W_{up}\in\mathbb R^{2432\times768}$, $W_{down}\in\mathbb R^{768\times2432}$; $\odot$ representa multiplicación componente a componente. El mecanismo permite modular las características antes de regresar a dimensión 768. La atención intercambia información entre tokens; el MLP transforma las características de cada token. Ambos son necesarios.

## Cabeza de lenguaje y distribución de salida

Tras el último bloque se aplica RMSNorm final. El modelo proyecta el estado $h_t$ a 100 logits:


$$z_t=Eh_t,\qquad p_{t,k}=\frac{\exp(z_{t,k})}{\sum_{j=1}^{100}\exp(z_{t,j})}.$$

Se reutiliza $E$ como matriz de salida (*weight tying*). Los logits son números reales sin interpretación probabilística directa; solo el softmax proporciona una distribución. No son centipeones ni estimaciones de probabilidad de ganar una partida.

## Conteo exacto de parámetros

No basta multiplicar 768 por 12. Las matrices de proyección son cuadráticas en la dimensión y el MLP contiene tres matrices grandes. El código no usa sesgos en estas proyecciones. Por bloque:


$$N_{attn}=2d^2+2d(h_{kv}d_h)=1.769.472,$$

$$N_{MLP}=3df=5.603.328,$$

$$N_{norm}=2d+2d_h=1.728.$$

El total es:


$$N=Vd+L(N_{attn}+N_{MLP}+N_{norm})+d=88.571.904.$$

| Componente | Parámetros |
| :--------: | :--------: |
| Embedding compartido | 76.800 |
| Atención en 12 capas | 21.233.664 |
| MLP en 12 capas | 67.239.936 |
| Normalizaciones de bloques | 20.736 |
| Normalización final | 768 |
| Total | 88.571.904 |

<div align="center" style="break-inside: avoid;">
  <img src="images/19-parametros.png" alt="Distribución de parámetros" style="width: 400px; height: 300px; object-fit: contain;">
</div>

*Figura 7. Reducir el vocabulario no elimina el coste dominante: más de tres cuartas partes de los parámetros pertenecen a los MLP.*

A FP32, los pesos ocupan aproximadamente 338 MiB. Pesos, gradientes y dos momentos de AdamW requieren en conjunto cerca de 1.352 MiB, sin contar activaciones, memoria temporal, cachés ni copias de checkpoints. La complejidad aproximada por bloque para una secuencia completa es $O(Td^2+Tdf+T^2d)$; el término cuadrático en T corresponde a la atención.

## Representación del problema

Existe abundante información en formato PGN (*Portable Game Notation*) la que almacena partidas, cabeceras, movimientos y resultados. No es el formato directo de entrenamiento del modelo. `prepare.py` procesa PGN individuales, directorios, expresiones glob y archivos comprimidos Zstandard (`.zst`), utilizando `python-chess` para reconstruir tableros y validar movimientos.

<div align="center" style="break-inside: avoid;">
  <img src="images/06-datos.png" alt="Extracción de ejemplos" style="width: 400px; height: 300px; object-fit: contain;">
</div>

*Figura 8. Cada ejemplo contiene la posición inmediatamente anterior a un movimiento seleccionado, no la posición resultante.*

El filtro conserva los movimientos de blancas si ganaron las blancas, los de negras si ganaron las negras y los de un color sorteado por partida si hubo tablas. Exige Elo mayor que 2000 para cada jugador cuyo rating esté disponible. Descarta partidas incompletas, errores de análisis, resultados inconsistentes, variantes no estándar y partidas de menos de diez plies por defecto (`--movemin`). Un ply es una jugada individual de un color. No se exige que el ganador haya ejecutado mate: una partida terminada por abandono puede ser válida.

Este filtro aproxima una preferencia por ejemplos de jugadores fuertes y victoriosos. No garantiza que cada movimiento guardado sea óptimo. Un jugador puede cometer errores y ganar por errores posteriores del adversario. El conjunto de datos expresa una distribución de decisiones humanas seleccionadas, no una verdad única para cada tablero.

La notación FEN (*Forsyth–Edwards Notation*) describe una posición mediante seis campos: colocación de piezas, turno, derechos de enroque, casilla de captura al paso, contador de medias jugadas y número de movimiento. Se utiliza con propósitos de entrenamiento una representación propia derivada de FEN con cuatro campos.

FEN convencional de la posición inicial:

```text
rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1
```

FEN expandido:

```text
rnbqkbnrpppppppp................................PPPPPPPPRNBQKBNR w KQkq -
```
<img src="images/CAP10-FIG1_Tablero.jpg" style="width: 400px; height: 300px; object-fit: contain;" alt="Tablero">

*Figura 9. El tablero contiene exactamente 64 caracteres, recorridos por filas desde a8 hasta h1. Las letras son símbolos, no números de material.*

| Campo  | Semántica |
| :----: | :-------: |
| 64 caracteres | Piezas blancas mayúsculas, negras minúsculas, punto para casilla vacía. |
| `w` / `b` | Color que juega. |
| `KQkq` o subconjunto / `-` | Derechos históricos de enroque. |
| Coordenada o `-` | Casilla objetivo de captura al paso; se conserva incluso si no hay una captura legal inmediata. |

Después de `e2e4` el campo de captura al paso es `e3`, según la convención de FEN usada por `board.fen(en_passant='fen')`. Enrocar no es equivalente a observar un rey y una torre en sus casillas iniciales: es necesario conservar los derechos. El símbolo de captura al paso tampoco se deduce siempre de la colocación de piezas.

Esta representación no es un FEN estándar directamente aceptable por todas las bibliotecas. Se reconstruye uno convencional al usar `board_from_expanded`, con contadores `0 1` para el análisis aislado. La omisión de los contadores y del historial implica que el estado neuronal no contiene toda la información para decidir reclamaciones de tablas por repetición o regla de cincuenta jugadas. El motor UCI sí mantiene el tablero y el historial que recibe del cliente. No se debe confundir suficiencia para legalidad local con suficiencia para modelar todo el estado de una partida.

## UCI: representación del movimiento

UCI utiliza coordenadas de origen y destino, con una letra adicional para promociones. Ejemplos: `e2e4`, `e1g1` (enroque corto blanco), `e5d6` (posible captura al paso), `e7e8q` (promoción a dama). La notación no requiere indicar el nombre de la pieza: se obtiene del tablero.

## Representación JSON Lines (JSONL)

JSONL almacena un objeto JSON válido por línea. Sin embargo, a diferencia de un archivo en formato JSON convencional no es un array global y no requiere cargar el archivo entero para su procesamiento. El formato utilizado es:

```json
{"conversations":[{"role":"user","content":"rnbqkbnrpppppppp................................PPPPPPPPRNBQKBNR w KQkq -"},{"role":"assistant","content":"e2e4"}]}
```

Los roles representan consulta y respuesta; no existe una conversación real entre personas. Cada registro es independiente. No se almacena un ID de partida, el Elo ni el resultado. Se pueden concatenar datasets válidos; el preparador valida la estructura existente antes de agregar ejemplos. El proceso no deduplica registros: ejecutar repetidamente el mismo origen incrementa su peso estadístico. También hace una pasada de conteo para mostrar progreso por archivo y por partida, y descomprime mediante streaming.

El entrenador indexa offsets de bytes de las líneas, realiza acceso aleatorio al archivo y tokeniza al recuperar cada ejemplo. Esta estructura hace viable trabajar con archivos grandes sin retener todos sus textos en RAM. Los índices también consumen memoria y el acceso aleatorio puede ser un cuello de botella de almacenamiento. El JSONL de la versión anterior (`{"tokens":[...]}`) no es compatible con este esquema.

## El tokenizador

Un *tokenizador* es una etapa necesaria en el proceso de aprendizaje de éste tipo de redes. Una red neuronal no procesa cadenas directamente. Necesita índices discretos que seleccionen filas del embedding. El tokenizador establece una correspondencia determinista entre texto e identificadores; el vocabulario, la pretokenización, los símbolos especiales y la decodificación forman parte del contrato del modelo.

En un LLM general suele interesar un vocabulario de subpalabras obtenido estadísticamente mediante BPE u otros métodos. En ajedrez, los símbolos son conocidos de antemano. Se puede construir un vocabulario exacto sin aprender fusiones estadísticas.

Para ello se genera un tokenizador específico que pueda albergar un vocabulario de alrededor de 100 tokens, a diferencia de los $\approx 7000$ que puede requerir un analizador conversacional de lenguaje natural

| Identificadores | Significado |
| :-------------: | :---------: |
| 0 | `<unk>`: desconocido |
| 1 | `<s>`: inicio (BOS) |
| 2 | `</s>`: fin (EOS) |
| 3 | `<pad>`: relleno |
| 4–34 | 31 caracteres distintos de FEN/UCI, incluidos espacio y punto |
| 35–98 | Las 64 coordenadas a1…h8 (orden por columna y después fila) |
| 99 | `<move>`: inicio de respuesta |

Las cuatro letras de promoción (`q`, `r`, `b`, `n`) ya forman parte de los caracteres de piezas. Los duplicados se eliminan preservando el primer orden. El mismo símbolo `b` puede actuar como pieza negra, turno o columna en contextos diferentes. El modelo distingue esas funciones mediante su posición y su contexto.

La representación permite utilizar la expresión regular

```python
Regex(r"[a-h][1-8]|.")
```

El tablero expandido no contiene dígitos, por lo que se divide en 64 caracteres. `e2e4` se divide en `e2`, `e4`; `e7e8q` en `e7`, `e8`, `q`. La captura al paso `e3` constituye una sola coordenada. Los espacios se preservan. El decodificador `Fuse` concatena sin introducir espacios.

## Hugging Face como infraestructura

El uso de Hugging Face no significa utilizar pesos de otro LLM, un servicio remoto o un vocabulario de lenguaje natural. `tokenizers` implementa el motor de tokenización; `transformers.PreTrainedTokenizerFast` proporciona la interfaz de alto nivel y `AutoTokenizer.from_pretrained` carga el tokenizador local persistido. Así se puede compartir la misma semántica entre entrenamiento, auditoría y ejecución, y emplear APIs de plantillas de conversación, padding, decodificación y serialización.

El tokenizador se guarda en `assets/chess_tokenizer`. La verificación comprueba vocabulario exacto, IDs especiales, separación de 64 casillas, coordenadas, promociones, plantilla y round-trip de decodificación. Se incorpora una huella SHA-256 del backend, configuración especial y plantilla a los checkpoints. Un cambio de asignación de IDs puede inutilizar el significado de los pesos aunque no cambie el tamaño de las matrices. El entrenador rechaza checkpoints que no satisfacen la firma esperada.

<div align="center" style="break-inside: avoid;">
  <img src="images/07-tokenizador.png" alt="Proceso de tokenización" style="width: 400px; height: 300px; object-fit: contain;">
</div>

*Figura 10. La plantilla transforma el par FEN/UCI en una única secuencia causal, conservando el límite entre consulta y respuesta.*

## Plantilla y longitud

El texto interno es exactamente `<s>` + FEN + `<move>` + UCI + `</s>`, sin espacios adicionales introducidos por los delimitadores. El JSONL conserva los roles `user` y `assistant`, pero el modelo no necesita tokens para esas palabras. La implementación usa la misma construcción en el prefijo de inferencia. No se aplica la plantilla de conversación de un chatbot generalista.

En una posición con los cuatro derechos de enroque, tres espacios, turno y una casilla de captura al paso (o guion), el FEN ocupa 73 tokens; con BOS y `<move>` son 75. La respuesta normal añade tres tokens y una promoción cuatro: como máximo 79 tokens bajo este esquema. El límite de 128 ofrece margen; no hace falta truncar ejemplos válidos. Los contadores FEN omitidos tampoco se tokenizan.

## Pretraining y SFT

El preentrenamiento de un LLM convencional busca aprender representaciones generales y regularidades de su corpus antes de especializarlo. Normalmente minimiza la pérdida de predicción del siguiente token sobre la mayor parte de la secuencia:


$$\mathcal L_{pre}(\theta)=-\frac{1}{|\mathcal I|}\sum_{t\in\mathcal I}\log P_\theta(x_t\mid x_{<t}),$$


con $\mathcal I$ el conjunto de tokens no excluidos (por ejemplo, se excluye padding y el primer token sin contexto anterior). Para texto natural esto fomenta el aprendizaje de sintaxis, vocabulario, regularidades semánticas y conocimiento presente en los datos. No garantiza razonamiento correcto ni veracidad.

Dado que en el caso de ajedrez el corpus a ser aprendido es mucho mas reducido se puede saltar directamente al mecanismo de aprendizaje fino denominado *Supervised Fine-Tuning (SFT)*.

El dominio no requiere aprender lenguaje natural. Si se preentrenara sobre las mismas secuencias, casi toda la pérdida correspondería a predecir símbolos del FEN (incluidos numerosos puntos), no la decisión de ajedrez. Podría ser beneficioso aprender regularidades de la estructura de posiciones, pero también consumir tiempo de cómputo sin mejorar la política. No hay evidencia experimental aquí de que una estrategia supere necesariamente a la otra. Por diseño se prueba primero SFT directo.

Si se decide investigar pretraining, se puede reutilizar el JSONL mediante una máscara diferente que supervise el prefijo además de la respuesta, con la misma arquitectura y el mismo tokenizador. Otra alternativa, conceptualmente distinta, es un currículo supervisado de legalidad, ataques, jaques, transiciones de tablero y finales. Requeriría nuevas tareas y experimentos controlados. Ninguno de esos preentrenamientos está incorporado al launcher actual.

SFT utiliza pares de entrada y respuesta supervisada. En el uso convencional parte de un modelo preentrenado para adaptar su comportamiento, pero la misma pérdida puede utilizarse desde pesos aleatorios. El proyecto oficial MiniMind permite ese inicio con `--from_weight none` en su entrenador full SFT. En Akkad el término SFT designa específicamente la pérdida enmascarada sobre la respuesta, aun cuando el modelo se inicialice desde cero.

<div align="center" style="break-inside: avoid;">
  <img src="images/09-pretrain-sft.png" alt="Pretrain y SFT" style="width: 400px; height: 300px; object-fit: contain;">
</div>

*Figura 11. El pretraining es una etapa opcional en este proyecto. La ruta implementada es SFT directo desde pesos aleatorios o pesos SFT compatibles.*

La función que nos interesa es:


$$\mathcal L_{SFT}(\theta)=-\frac{1}{\sum_n k_n}\sum_n\sum_{j=1}^{k_n}\log P_\theta(y_{n,j}\mid s_n,y_{n,<j}),$$

con $s_n$ el prefijo de posición y $y_n$ la respuesta incluyendo EOS. La máscara suprime la pérdida directa sobre el tablero, pero no su participación en el cálculo del gradiente. Los parámetros que procesan el tablero reciben señal por su influencia en la respuesta.

<div align="center" style="break-inside: avoid;">
  <img src="images/17-mascara-sft.png" alt="Máscara SFT" style="width: 400px; height: 300px; object-fit: contain;">
</div>

*Figura 12. Solo los tokens de la jugada y EOS son objetivos. BOS, tablero, `<move>` y padding se ignoran en la pérdida.*

En PyTorch, el label `-100` representa una posición ignorada. El modelo desplaza los logits y labels internamente: `logits[..., :-1, :]` predice `labels[..., 1:]`. Así, el estado del delimitador `<move>` predice el origen, no el propio delimitador. Durante entrenamiento se usa *teacher forcing*: para predecir el destino se proporciona el origen correcto de los datos; durante inferencia ese origen debe ser propuesto por el modelo o enumerado por el algoritmo.


## Entrenamiento matemático y operacional

Para poder evaluar la robustez de una respuesta es necesario encontrar la *Entropía cruzada* y la *perplejidad* producida por una determinada respuesta respecto a otras posibles. En otros términos, sobre 30 o mas movimientos "*legales*" en un estado de partida
determinado se seleccionará el que tenga *entropía cruzada* mínima y *perplejidad* máxima.

Para un token objetivo $y$ y una distribución predicha $p$, la entropía cruzada categórica es $-\ln p_y$. Si la respuesta es `e2e4`, la pérdida de un ejemplo es:


$$\ell=-\frac13\left[\ln P(e2\mid s)+\ln P(e4\mid s,e2)+\ln P(EOS\mid s,e2,e4)\right].$$


Una promoción tiene cuatro objetivos: origen, destino, pieza y EOS. La pérdida global se pondera por cantidad real de tokens supervisados; por eso las promociones contribuyen con un token adicional. Para probabilidades ilustrativas $0,4$, $0,5$ y $0,9$, la probabilidad conjunta es $0,18$ y la pérdida media es $-\ln(0,18)/3\approx0,572$ nats. Esto no representa una medida obtenida en el entrenamiento actual.

Para logits $z_k$ y un objetivo one-hot, la derivada de la pérdida respecto del logit es:


$$\frac{\partial\ell}{\partial z_k}=p_k-\mathbf 1[k=y].$$

Backpropagation aplica la regla de la cadena para propagar esa señal por la cabeza, los bloques de atención, los MLP y el embedding. Aunque las casillas no tengan labels activos, sus representaciones sí reciben gradiente a través de las respuestas.

La perplejidad es $\text{PPL}=\exp(\mathcal L)$. Equivale al inverso de la media geométrica de las probabilidades de los tokens objetivo. Una distribución uniforme sobre 100 tokens tendría pérdida $\ln100\approx4,605$ y PPL 100. Esto no es una cota del loss real de una red inicializada aleatoriamente, cuya distribución puede no ser uniforme.

Un loss de 1,0 en este modelo implica PPL 2,718 por token; no implica elegir entre 2,718 jugadas completas ni acertar el 36,8% de las posiciones. EOS suele ser fácil de predecir, por lo que el loss medio puede ser bajo aunque origen y destino sean incorrectos. El loss de 3,26 obtenido con el vocabulario anterior de 4.547 símbolos no es directamente comparable con el loss SFT actual.

## Separación de entrenamiento y validación

La división no se realiza por selección aleatoria independiente de cada fila. La función `index_split` calcula un hash BLAKE2b de 64 bits del FEN expandido, precedido por la semilla. Si $H(s)$ es el entero resultante y $r$ la fracción de validación, el registro pertenece a VALID cuando:


$$H(s)<\lfloor r2^{64}\rfloor.$$


Por defecto $r=0,20$ . Los FEN idénticos siempre caen en el mismo conjunto, aunque tengan diferentes jugadas objetivo. El reparto por cantidad de registros es aproximado porque algunas posiciones son mucho más frecuentes que otras. El archivo completo tiene además una huella SHA-256 para verificar la continuidad de una reanudación.

Este mecanismo evita fuga directa de posiciones exactamente iguales, pero no evita que posiciones contiguas de una misma partida, posiciones simétricas o patrones casi idénticos estén a ambos lados. Como el JSONL no tiene identificador de partida, no se puede efectuar una separación estricta por partida a partir de este archivo. Para una evaluación más rigurosa se necesita un corpus externo reservado desde la preparación, idealmente con separación temporal y exclusión de posiciones de benchmark.

<div align="center" style="break-inside: avoid;">
  <img src="images/08-entrenamiento.png" alt="Ciclo de entrenamiento" style="width: 400px; height: 300px; object-fit: contain;">
</div>

*Figura 13. TRAIN modifica los pesos; VERIF y VALID evalúan los pesos resultantes sin actualizarlos.*

## Batches, padding y acumulación de gradientes

El batch físico por defecto contiene 32 posiciones. El padding se agrega dinámicamente a la derecha hasta la longitud máxima del batch, con ID 3 y label −100. Las posiciones de respuesta preceden al relleno; la causalidad impide que esos tokens consulten padding futuro. El programa actual no necesita suministrar una máscara de padding adicional para el objetivo supervisado en este esquema.

Cuatro microbatches forman una actualización efectiva nominal de 128 posiciones. Sea $n_b$ la cantidad de tokens objetivo del microbatch $b$ y $\ell_b$ su loss promedio. El gradiente utilizado es:


$$g=\frac{\sum_b n_b\nabla_\theta\ell_b}{\sum_b n_b}.$$


Esto es distinto de promediar simplemente losses de microbatches, pues el número de tokens puede variar. El último grupo incompleto también se normaliza por su número efectivo de objetivos. Antes de actualizar se aplica clipping de norma global:


$$g\leftarrow g\min\left(1,\frac{1}{\lVert g\rVert_2}\right).$$

El clipping evita pasos excesivos provocados por gradientes muy grandes, pero no sustituye una elección razonable de la tasa de aprendizaje.

## AdamW

AdamW utiliza estimaciones exponenciales del primer y segundo momento de los gradientes. Para un paso $t$:


$$m_t=\beta_1m_{t-1}+(1-\beta_1)g_t,\quad
v_t=\beta_2v_{t-1}+(1-\beta_2)g_t^2,$$



$$\widehat m_t=\frac{m_t}{1-\beta_1^t},\qquad
\widehat v_t=\frac{v_t}{1-\beta_2^t},$$



$$\theta_t=(1-\eta_t\lambda)\theta_{t-1}-\eta_t\frac{\widehat m_t}{\sqrt{\widehat v_t}+\epsilon}.$$


La fórmula muestra el weight decay desacoplado de la actualización adaptativa. El código utiliza $\beta_1=0,9$, $\beta_2=0,95$, $\lambda=0,1$ y clipping 1,0. La configuración del optimizador es independiente de la arquitectura de la red. No se utiliza RL, recompensa de Stockfish ni ajuste de parámetros mediante MCTS.

## Learning rate cosenoidal

El learning rate inicial es $\eta_{max}=3\cdot10^{-4}$ y el final $\eta_{min}=10^{-5}$, ambos configurables. Si $S$ es el total de actualizaciones efectivas y $u=0,\ldots,S-1$:


$$\eta(u)=\eta_{min}+\frac{\eta_{max}-\eta_{min}}2\left[1+\cos\left(\frac{\pi u}{S-1}\right)\right].$$


Para $S=1$ el código utiliza directamente $\eta_{max}$. No hay warmup. Si hay $N$ ejemplos TRAIN, batch físico $B$ y acumulación $A$, el número de pasos por epoch es $\lceil\lceil N/B\rceil/A\rceil$. El límite de epochs es de 1 a 10. No existe early stopping automático: el mejor checkpoint se conserva aunque el ciclo continúe.

<div align="center" style="break-inside: avoid;">
  <img src="images/16-learning-rate.png" alt="Learning rate cosenoida" style="width: 400px; height: 300px; object-fit: contain;">
</div>

*Figura 14. Curva teórica para diez epochs de igual longitud, sin warmup. El código actualiza por paso del optimizador.*

El entranamiento se divide en segmentos llamados *épocas* (epoch) que constan de 3 fases.

La primer fase o *entrenamiento* (TRAIN) ajusta los pesos de la red midiendo el  loss durante la actualización. Puesto que la red va evolucionando no todas las posiciones se evalúan con la misma versión de la red, su *loss* refleja el promedio de los resultados de todas las posiciones mostradas durante el ciclo de aprendizaje.

La segunda fase o *verificación* (VERIF) vuelve a evaluar el conjunto de entrenamiento pero con los pesos del final del epoch, su *loss* es por lo tanto representativo del estado final de aprendizaje al final del *epoch*.

La tercer fase *validación* (VALID) evalúa la red contra un conjunto de situaciones reservado previamente y que no formó parte del entrenamiento. Una disminución del *loss* durante TRAIN o VERIF no prueba generalización. Si VERIF disminuye y VALID comienza a aumentar, existe evidencia de sobreajuste sobre esa división.

El epoch 0 evalúa la red inicial y puede ser el mejor modelo. `best.pt` se selecciona por menor loss VALID, no por Elo, Bratko-Kopec ni centipawn loss. Los checkpoints de epoch contienen parámetros, AdamW, número de paso, estado aleatorio, firma del modelo, identidad de datos y estado del mejor modelo. El archivo `best.pt` incluye metadatos de compatibilidad, no es un state dict desnudo.

| Modalidad | Resultado |
| :-------: | :-------: |
| `--clean` | Inicialización aleatoria explícita; checkpoints activos anteriores se archivan. |
| Sin argumento de inicialización | Carga `best.pt`, nuevo ciclo y nuevo optimizador. |
| `--weights` | Carga un checkpoint SFT compatible elegido expresamente, con nuevo optimizador. |
| `--resume` | Reanuda el último checkpoint de epoch correspondiente en el directorio de salida, conservando optimizador, división y programa de LR; exige coincidencia de datos y configuración. |

La continuidad de pesos no garantiza ausencia de olvido catastrófico. Ajustar un modelo sobre un corpus nuevo puede deteriorar otras capacidades. El archivo histórico permite regresar a una versión anterior; no impide que se pierda capacidad en los nuevos pesos. La incompatibilidad con el modelo antiguo es estructural: vocabulario, dimensión y capas son distintos.

## Función de pérdida

La magnitud del *loss* significa representa un indicador sobre que la red ha aprendido patrones estadísticos de las secuencias de movimientos de ajedrez.

En redes tipo *NNUE* se utiliza con el mismo propósito el *MSE*, en éste caso se utiliza comofunción de pérdida la **Cross-Entropy**, cuya interpretación es diferente.

La función de pérdida es:

$$[ L=-\frac{1}{N}\sum_{i=1}^{N}\ln(p_i)]$$

Donde:

- $N$ es la cantidad de tokens evaluados.
- $p_i$ es la probabilidad que la red asigna al token correcto del entrenamiento.
- $L$ es el loss promedio.

Por ejemplo Si el loss es 3,26 significa

$$e^{-3,26}=0,03839$$

Esto significa que la **media geométrica de la probabilidad asignada al movimiento correcto es del 3,84 %**, incluyendo los tokens de finalización que intervienen en la pérdida. No ncesariamente que ese sea la probabilidad de aciertos en las jugadas.

Muy relacionada con ésta métrica está la *perplejidad* la que en los modelos de lenguaje es:

$$PPL=e^L$$

Para tu entrenamiento:

$$PPL=e^{3,26}=26,05$$


El que es el equivalente intuitivo de incertidumbre entre alternativas equiprobables

Es decir, la incertidumbre promedio del modelo equivale a tener que elegir entre aproximadamente 26 alternativas igualmente probables.

Si tomáramos una red sin entrenar, y recordando que el  vocabulario efectivo del tipo de red que se utilizarán contiene 4.547 tokens.

Una red que asignara probabilidades uniformes a todos ellos tendría un loss de:

$$L{\text{uniforme}}=\ln(4547)=8,4222$$

Por lo tanto, pasar de 8,42 a 3,26 representa una reducción importante de la incertidumbre, hay que recordar que la perplejidad es
una escala de tipo logarítmico.

Podríamos tener como objetivo razonable $\approx 2$ y como objetivo real $\approx 1$, es decir que con 3.26 la perplejidad se ha reducido aproximadamente **175 veces respecto de una predicción uniforme sobre todo el vocabulario**.

Sin embargo, parte de esa mejora podría corresponder simplemente al aprendizaje de la geometría del ajedrez, la alternancia de colores y las restricciones de movimiento, más que a la adquisición de conocimiento estratégico.

La siguiente tabla da una aproximación a objetivos razonables de entrenamiento

| Loss     | Perplejidad  | Probabilidad geométrica |
| :-------:| :----------: | :---------------------: |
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

Una posición típica de medio juego puede tener entre 25 y 40 movimientos legales. Un predictor que simplemente distribuyera uniformemente la probabilidad entre 30 movimientos legales obtendría:

$\ln(30)=3,4012$ quiere decir que en el hipotético caso de tener $loss=3,26$ no estaría mucho mejor

Por lo tanto, hay al menos tres niveles de conocimiento que interesa distinguir:

| Conocimiento  | Qué aprende                                             |
| :-----------: | :-----------------------------------------------------: |
| Sintáctico    | Qué tokens representan movimientos plausibles.          |
| Reglamentario | Qué movimientos son legales dada la secuencia anterior. |
| Ajedrecístico | Qué movimientos son mejores que otros.                  |

Debido a éste factor no es posible realizar una conversión directa entre *loss* potencia ajedrecistica (ELO).
durante la inferencia.

### Cómo interpretar la evolución entre epochs**

Lo más importante no es el valor absoluto de 3,26 sino su evolución, la reducción permanente durante el entranamiento no sirve de
mucho si no está acopañáda al mismo tiempo de la reducción en el *loss* de validación, caso contrario la red está 
memorizando y no generalizando.

### Inferencia y paralelismo

La inferencia recibe el mismo FEN expandido y el mismo prefijo que el entrenamiento. No recibe la respuesta esperada. La salida del primer paso es una distribución de 100 símbolos que se interpreta como candidatos a casilla de origen. Para un movimiento normal $m=(o,d)$, el modelo asigna:


$$P_\theta(m\mid s)=P(o\mid s)P(d\mid s,o)P(EOS\mid s,o,d).$$

Para una promoción $m=(o,d,p)$, se agrega $P(p\mid s,o,d)P(EOS\mid s,o,d,p)$ en lugar del último factor normal. Se puntúan secuencias completas incluyendo EOS. No se utiliza el promedio logarítmico por longitud; se busca la probabilidad conjunta del movimiento terminado. Ello puede introducir diferencias de calibración entre movimientos normales y promociones, que conviene medir.

En la práctica se suma el logaritmo de cada probabilidad para evitar underflow:


$$S(m)=\sum_{j=1}^{k_m}\log P(y_j\mid s,y_{<j}).$$

Una generación greedy local no maximiza necesariamente $S(m)$. Ejemplo ilustrativo, omitiendo EOS solo para simplificar: el origen A tiene probabilidad 0,60 y su mejor destino 0,20; el origen B tiene probabilidad 0,40 y su mejor destino 0,80. Elegir A por ser el origen más probable produce $0,12$, mientras que B produce $0,32$. La decisión óptima para la secuencia completa es B. Akkad evita esa pérdida enumerando candidatos legales completos.

### Árbol de prefijos (trie)

Se construye un trie con las secuencias tokenizadas de todas las jugadas legales, o del subconjunto autorizado por `searchmoves`. El árbol comparte prefijos iguales. Desde la posición inicial, `e2e3` y `e2e4` comparten `e2`; `g1f3` y `g1h3` comparten `g1`. No es necesario calcular dos veces la probabilidad condicional del mismo origen.

<div align="center" style="break-inside: avoid;">
  <img src="images/10-trie.png" alt="Árbol de prefijos" style="width: 400px; height: 300px; object-fit: contain;">
</div>

*Figura 15. Ejemplo parcial del trie. Las ramas terminan al emitir EOS; cada hoja representa una sola jugada, no una variante de varias medias jugadas.*

### KV-cache

En una generación ingenua se repetiría el forward sobre todo el FEN por cada nuevo token. La KV-cache conserva, para cada capa, las claves y valores ya calculados. Debido a la máscara causal, agregar un token al final no modifica los estados K/V de los tokens anteriores. La nueva consulta solo requiere proyectar el token nuevo, aplicar RoPE en la posición correcta y atender a las claves previas más la nueva.

Para una secuencia de longitud $T$, una rama de batch uno, $L$ capas y elementos de $b$ bytes, la memoria ideal de K/V es:


$$M_{KV}=2LTh_{kv}d_hb.$$


Con $T=75$, FP32 ($b=4$), doce capas, cuatro cabezas K/V y dimensión 96, son 2.764.800 bytes (≈2,64 MiB) por rama. El algoritmo actual replica/selecciona cachés al expandir un batch de ramas mediante `index_select`; no comparte físicamente toda la memoria del prefijo entre ellas. El pico real depende de la anchura del árbol, copias y buffers temporales.

<div align="center" style="break-inside: avoid;">
  <img src="images/11-kv-cache.png" alt="KV-cache por niveles" style="width: 400px; height: 300px; object-fit: contain;">
</div>

*Figura 16. Un prefill de FEN y sucesivos forwards de tokens nuevos, agrupados por nivel de prefijo.*

El código solicita `logits_to_keep=1` para no materializar logits de todas las posiciones del prefijo cuando solo necesita la última distribución. A cada nivel toma filas de las cachés de los padres, procesa un batch de tokens nuevos, acumula log-probabilidades y finaliza las secuencias que alcanzan EOS. El resultado es el mismo ranking teórico que se obtendría puntuando individualmente cada secuencia completa bajo el mismo modelo, salvo diferencias numéricas de ejecución.

### Qué significa emitir varias jugadas en paralelo

Hay tres conceptos que participan en el proceso de evaluación:

- **Paralelismo tensorial:** la GPU calcula simultáneamente operaciones de múltiples elementos del batch, cabezas y componentes. No elimina dependencias entre niveles autorregresivos.
- **Paralelismo de candidatos:** el motor agrupa en un batch los orígenes o destinos distintos de un mismo nivel del trie. No son múltiples motores independientes ni hilos de búsqueda sobre futuras posiciones.
- **MultiPV:** el protocolo permite devolver varias alternativas ordenadas, cada una como un frame `info multipv`. No se ejecutan todas en el tablero y no significa que se haya calculado una continuación profunda.

Los movimientos se eligen de manera conjunta sobre el conjunto legal $\mathcal A(s)$, mediante:


$$q(m\mid s,\mathcal A)=\frac{\exp S(m)}{\sum_{a\in\mathcal A}\exp S(a)}$$

Se normaliza al final, no localmente en cada rama. Esto importa: renormalizar los orígenes y destinos por separado cambiaría las probabilidades relativas al eliminar diferente cantidad de masa ilegal en cada rama. La normalización global conserva el orden de las probabilidades conjuntas originales.

### Temperatura y selección

Para $\tau>0$, la distribución de muestreo sobre candidatos es proporcional a $\exp(S(m)/\tau)$. Con $\tau\to0^+$ se aproxima a la selección de máxima probabilidad; en el código temperatura cero ejecuta directamente la decisión determinista. Temperaturas mayores aplanan la distribución; no mejoran necesariamente la fuerza.

En UCI, `Temperature` se expresa en centésimas (por ejemplo, 10 equivale a 0,1), mientras que `audit.py --temperature` utiliza directamente el valor real (0,2 por defecto). El motor aplica TopK al muestreo cuando corresponde. En MultiPV las alternativas se mantienen ordenadas por política; con MultiPV=1 y temperatura positiva puede elegirse una alternativa distinta de la máxima. Para experimentos reproducibles de capacidad posicional se utiliza temperatura cero.

### Alucinaciones y legalidad de movimientos

Una alucinación, en este dominio, puede adoptar tres formas distintas: una secuencia no interpretable como UCI, una jugada sintácticamente correcta pero ilegal en el tablero, o una jugada legal que carece de justificación ajedrecística. Solo las dos primeras se pueden excluir mediante reglas formales. La tercera es un problema de calidad de la política aprendida.

<div align="center" style="break-inside: avoid;">
  <img src="images/12-legalidad.png" alt="Control de legalidad" style="width: 400px; height: 300px; object-fit: contain;">
</div>

*Figura 17. La red propone probabilidades; la capa simbólica delimita el espacio de decisiones. El diagnóstico greedy mantiene visible la capacidad de la red sin protección.*

Formalmente, si $\mathcal A(s)$ es el conjunto producido por `python-chess`, entonces el motor de producción selecciona $m^*\in\mathcal A(s)$. Para un tablero válido y ejecución correcta del programa, no puede elegir una jugada externa a ese conjunto. Se comprueban el turno, enroque, captura al paso, promociones y la seguridad del rey. Si no hay movimientos, se devuelve la respuesta terminal correspondiente en lugar de inventar una jugada. Un error de ejecución puede provocar `bestmove 0000`, que no es una jugada real y debe tratarse como ausencia de decisión.

La máscara no corrige el aprendizaje interno ni obliga a la red a entender las reglas. Por eso se mide también la salida greedy no restringida. Si la masa original asignada a movimientos legales es pequeña, la normalización final puede hacer que una jugada parezca muy probable simplemente porque se eliminaron todas las secuencias ilegales. Una extensión útil sería medir directamente $Z(s)=\sum_{m\in\mathcal A(s)}P_\theta(m\mid s)$ antes de normalizar; esta métrica no se publica en la versión actual.

Tampoco se deben confundir probabilidades con certeza: una jugada frecuente puede ser inferior a un sacrificio táctico poco frecuente. Para garantizar calidad haría falta evaluación adicional, datos de mejores jugadas, búsqueda o una función de valor entrenada. Ninguna de estas extensiones se debe introducir silenciosamente al medir el SFT actual.

## Tamaño de una red neuronal

Existen heurísticas, resultados teóricos y leyes empíricas que permiten estimar **a priori** el tamaño razonable de una red neuronal, sin necesidad de entrenar sucesivamente arquitecturas diferentes hasta encontrar una satisfactoria. No existe, sin embargo, una fórmula universal para determinar la cantidad óptima de neuronas a partir de la descripción de un problema. La complejidad de la función objetivo no depende exclusivamente de la dimensionalidad de sus entradas y salidas, sino de su estructura, los datos disponibles, el error tolerado y la arquitectura que se utiliza.

| Método | Fundamento | Aplicabilidad a MiniMind |
| :----: | :--------: | :----------------------: |
| Teoría de aproximación | Capacidad matemática para representar funciones | Media |
| Dimensionalidad intrínseca | Complejidad efectiva de los datos o de la optimización | Alta |
| Complejidad de información | Entropía y dependencias entre entradas y salidas | Alta |
| Leyes de escalamiento | Parámetros, datos y cómputo | Alta, con cautela |
| Capacidad estructural | Descomposición en operaciones elementales | Muy alta |

En Transformers conviene distinguir $P$, cantidad de parámetros entrenables; $d$, dimensionalidad interna; $L$, número de bloques; y $N$, cantidad de ejemplos suficientemente diversos. Dos redes con la misma cantidad de parámetros pueden tener capacidades muy distintas: el ancho permite almacenar representaciones simultáneas, mientras que la profundidad permite componer sucesivas transformaciones. No es equivalente tener 12 capas de 768 dimensiones que 48 capas de 384 dimensiones, aunque el coste paramétrico sea aproximadamente similar.

<div align="center" style="break-inside: avoid;">
  <img src="images/01-ancho-profundidad.png" alt="Ancho frente a profundidad" style="width: 400px; height: 300px; object-fit: contain;">
</div>

*Figura 1. Esquema conceptual de redes densas. Un Transformer real tiene atención, conexiones residuales y bloques no representados aquí.*

### Teoría de aproximación

El teorema de aproximación universal garantiza, bajo condiciones específicas, la existencia de redes capaces de aproximar funciones continuas sobre dominios compactos con error arbitrariamente pequeño. No determina por sí mismo el tamaño óptimo ni garantiza que el entrenamiento encuentre los pesos apropiados.

Para determinadas clases de funciones suaves aparecen cotas del tipo

$$P=O(\varepsilon^{-d_x/s}),$$

donde $d_x$ representa la dimensionalidad de entrada, $s$ un grado de suavidad y $\varepsilon$ el error tolerado. La constante, el exponente y la arquitectura dependen de las hipótesis del teorema. Esta relación no debe aplicarse literalmente a cualquier red. Una estructura composicional puede reducir drásticamente la complejidad necesaria respecto de una aproximación genérica.

<div align="center" style="break-inside: avoid;">
  <img src="images/02-sensibilidad-fen.png" alt="Sensibilidad al cambio de una pieza" style="width: 400px; height: 300px; object-fit: contain;">
</div>

*Figura 2. Con blancas al turno, una sola modificación de la representación (R por r) cambia material, jaque y movimientos legales. Las letras representan piezas según FEN.*

Esto demuestra por qué la longitud de la entrada no basta para dimensionar un motor de ajedrez.

### Complejidad de información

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

### Leyes de escalamiento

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

### Dimensionamiento exacto de MiniMind

La implementación densa utiliza atención agrupada (GQA) con 8 cabezas de consulta y 4 de clave/valor, SwiGLU, RMSNorm y embeddings compartidos. Si $V$ es el vocabulario, $d$ el ancho y $h=d/8$ el tamaño de cabeza, su dimensión intermedia es

$$d_{ff}=64\left\lceil\frac{\pi d}{64}\right\rceil.$$

Las proyecciones Q, K, V y O aportan $d^2+d^2/2+d^2/2+d^2=3d^2$ parámetros por capa. Las tres proyecciones SwiGLU aportan $3dd_{ff}$. Las normalizaciones aportan $2d+2h$ por bloque y $d$ al final. El embedding compartido aporta $Vd$. Por tanto, en la arquitectura concreta sin sesgos,

$$P=Vd+L(3d^2+3dd_{ff}+2d+2h)+d.$$

Despreciando redondeo y normalizaciones:

$$P\approx Vd+3(1+\pi)Ld^2\approx Vd+12.425Ld^2.$$

<div align="center" style="break-inside: avoid;">
  <img src="images/03-parametros.png" alt="Arquitecturas alternativas" style="width: 400px; height: 300px; object-fit: contain;">
</div>

*Figura 3. Cantidades calculadas con V=100 y GQA 8/4, no mediciones de fuerza.*

<div align="center" style="break-inside: avoid;">
  <img src="images/07-escalamiento.png" alt="Escalamiento por ancho y profundidad" style="width: 400px; height: 300px; object-fit: contain;">
</div>

*Figura 4. Coste aproximadamente cuadrático con el ancho y lineal con el número de bloques.*

Para $d=768$, $L=12$ y $V=100$ se obtiene $d_{ff}=2432$ y $P=88\,571\,904$. FP32 requiere $4P$ bytes de pesos. AdamW FP32 con gradientes y dos momentos requiere aproximadamente $16P$ bytes como mínimo estructural, unos 1,32 GiB, sin contar activaciones, temporales, cachés o memoria del runtime.

Una estimación de operaciones para una pasada sobre $T$ tokens es

$$F_{\rm fwd}\approx2LT(3d^2+3dd_{ff})+2LdT^2+2TdV.$$

El término cuadrático de atención aproxima el triángulo causal ideal; un kernel puede materializar una cantidad mayor de operaciones. No incluye operaciones menores ni predice directamente la latencia. La memoria y la velocidad dependen también del batch, precisión y hardware.

### Investigaciones específicas de ajedrez

Ruoss y colaboradores publicaron *Amortized Planning with Large-Scale Transformers: A Case Study on Chess* [3], con arquitecturas de aproximadamente 9, 136 y 270 millones de parámetros y supervisión basada en Stockfish. El mayor modelo reportó un Elo blitz de 2895 en Lichess contra humanos sin búsqueda explícita de árbol. Los objetivos incluyen valores y clonación de comportamiento. Esto demuestra que la capacidad de aprender planificación amortizada depende también de la calidad y tipo de las etiquetas, no únicamente de la cantidad de parámetros.

<div align="center" style="break-inside: avoid;">
  <img src="images/04-referencias.png" alt="Comparación de tamaños" style="width: 400px; height: 300px; object-fit: contain;">
</div>

*Figura 5. Comparación de escala paramétrica. Los objetivos, arquitecturas, corpus y condiciones de evaluación no son equivalentes.*

Maia es otra línea especializada en predecir jugadas humanas [4]. No corresponde extrapolar el Elo de un sistema supervisado por Stockfish ni equiparar precisión de imitación a fuerza de juego. La referencia de MiniMind, 88,57 M, es defendible como punto de partida; no demuestra optimalidad.

### Indicadores sin entrenamiento completo

Los métodos de *zero-cost neural architecture search* [5,6] intentan distinguir arquitecturas usando inicialización y, según el método, entradas y gradientes. Son aproximaciones empíricas; no hay garantía de que ordenen correctamente modelos Transformer de ajedrez.

| Técnica | Qué analiza | Precaución |
|---|---|---|
| NASWOT | Diversidad de patrones de activación | Diseñado originalmente para redes con activaciones binarias tipo ReLU; no trasladar directamente a SwiGLU |
| SynFlow | Sensibilidad de parámetros y flujo | No equivale a medir un gradiente SFT ordinario |
| NTK | Relaciones entre entradas y gradientes | Espectro costoso de calcular exactamente |
| Rango efectivo | Distribución espectral de representaciones | Depende del muestreo, centrado y capa |
| Jacobiano | Sensibilidad de las salidas | Una sonda direccional no estima todo su espectro |

#### Rango efectivo

Para representaciones de la última posición del prefijo (delimitador `<move>`), extraídas de $n$ FEN diferentes o repetidos, se forma $A\in\mathbb R^{n\times d}$ y se centra por columna. La descomposición en valores singulares es $A=U\Sigma V^\top$. Si $p_i=\sigma_i/\sum_j\sigma_j$, Roy y Vetterli [7] definen

$$r_{\rm eff}=\exp\left(-\sum_i p_i\ln p_i\right).$$

Para una matriz centrada el rango no excede $\min(n-1,d)$. Cuando todos los valores singulares son cero se informa rango efectivo cero. El cociente respecto de ese techo ayuda a interpretar tamaños de muestra distintos, sin convertirlo en medida absoluta de suficiencia.

<div align="center" style="break-inside: avoid;">
  <img src="images/05-rango-efectivo.png" alt="Espectros hipotéticos" style="width: 400px; height: 300px; object-fit: contain;">
</div>

*Figura 6. Dos espectros ilustrativos; no corresponden a mediciones del entrenamiento.*

El embedding del delimitador, antes de la atención, es idéntico entre ejemplos y puede tener rango cero; esto es esperado y no un fallo. Un rango bajo después de varias capas puede sugerir concentración de las representaciones, pero las representaciones iniciales pueden cambiar al aprender. Un rango alto tampoco garantiza comprensión ajedrecística.

#### Flujo de gradientes y Jacobiano

Una pasada forward y backward con la máscara SFT permite calcular, para cada bloque $l$, la norma $\|\nabla_{\theta_l}\mathcal L\|_2$ y su cociente respecto de $\|\theta_l\|_2$. Gradientes no finitos o sistemáticamente nulos en bloques que deberían participar merecen investigación; no existe un rango universal óptimo.

Para el Jacobiano $J=\partial z/\partial E$, siendo $z$ los logits al final del prefijo y $E$ los embeddings de entrada, una sonda aleatoria unitaria $v$ permite calcular exactamente el producto vector-Jacobiano $J^\top v$ mediante diferenciación inversa. Su norma informa sensibilidad en esa dirección; no es una estimación completa del número de condición ni un NTK. En `capacity.py` no se realiza ningún paso de optimizador.

### Dimensionalidad intrínseca

Li y colaboradores [8] propusieron medir la dimensionalidad intrínseca de la optimización restringiendo los parámetros a un subespacio aleatorio:

$$\theta=\theta_0+Rz,\qquad R\in\mathbb R^{P\times k},\quad z\in\mathbb R^k,\quad k\ll P.$$

Si se obtiene una pérdida objetivo optimizando pocos grados de libertad, se aprende algo sobre la dimensión necesaria en esa parametrización. No se deduce automáticamente que una red convencional de $k$ parámetros pueda alcanzar el mismo rendimiento. Este procedimiento requiere entrenamiento y no satisface completamente una exigencia *training-free*.

Como diagnóstico de datos sin entrenamiento, `capacity.py` calcula el número de componentes principales que explican el 95 % de la varianza de un tablero one-hot de $64\times13=832$ componentes. Este valor describe una representación lineal de las casillas; no es la dimensión intrínseca de la política ni un tamaño recomendado de red. No incluye los derechos especiales en ese cálculo PCA.

### Heurística estructural

<div align="center" style="break-inside: avoid;">
  <img src="images/06-complejidad-estructural.png" alt="Descomposición funcional" style="width: 400px; height: 300px; object-fit: contain;">
</div>

*Figura 7. Descomposición conceptual de las operaciones que una política necesita representar; no equivale a asignar una función fija a cada capa.*

Identificar piezas, comprender trayectorias y obstáculos, detectar relaciones de ataque y defensa, reconocer estructuras posicionales, componer amenazas y decidir entre movimientos son tareas diferentes. La atención facilita interacciones entre posiciones visibles bajo la máscara causal. Sin embargo, el Transformer de propósito general no incorpora explícitamente la geometría bidimensional ni las reglas de ajedrez. La arquitectura puede aprovechar conocimiento del dominio para reducir el trabajo que debe realizar exclusivamente a partir de los ejemplos.

### Herramientas de evaluación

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

### Evaluación preliminar de la arquitectura actual

| Capacidad | Parámetros | Interpretación orientativa |
|---|---:|---|
| Muy pequeña | 1–5 M | Representaciones compactas |
| Pequeña | 5–20 M | Política económica |
| Intermedia | 20–50 M | Mayor capacidad de representación |
| Grande | 50–150 M | Alta capacidad en un dominio especializado |
| Muy grande | 150–300 M | Mayor coste potencial |

Estos rangos son categorías de ingeniería propuestas, no cotas científicas. Con 161.455 registros TRAIN en el experimento actual, el cociente es $88\,571\,904/161\,455\approx548.6$ parámetros por registro. Si se usara aproximadamente el 80 % de los 24 millones de registros disponibles, sería $88\,571\,904/19\,198\,959\approx4.61$. No existe un límite universal de esta relación; refleja únicamente un cambio importante en la cantidad de ejemplos disponibles por parámetro.

### Conclusión

La pregunta de ingeniería es cuál es la arquitectura de menor coste capaz de representar la función objetivo con la precisión requerida, dadas la información disponible y las restricciones del hardware:

$$\min_{\mathcal A} C(\mathcal A)\quad\text{sujeto a}\quad\mathbb E[\mathcal L(f_{\mathcal A}(X),Y)]\le\varepsilon.$$

El coste puede representar parámetros, memoria, FLOPs, latencia y energía. Sin entrenamiento se pueden descartar opciones inviables por coste, problemas de propagación o cobertura insuficiente de los datos, pero no garantizar una pérdida futura ni un Elo. Para MiniMind no aumentaría de momento los 88,57 millones de parámetros: primero examinaría la diversidad de los datos disponibles, el coste y las sondas iniciales de arquitecturas más económicas. La validación posterior con Bratko-Kopec y Stockfish seguirá siendo necesaria para decidir si se conserva la fuerza ajedrecística.


## Referencias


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

14. Kaplan et al. (2020), *Scaling Laws for Neural Language Models*. https://arxiv.org/abs/2001.08361
15. Hoffmann et al. (2022), *Training Compute-Optimal Large Language Models*. https://arxiv.org/abs/2203.15556
16. Ruoss et al. (2024), *Amortized Planning with Large-Scale Transformers: A Case Study on Chess*. https://arxiv.org/abs/2402.04494
17. McIlroy-Young et al. (2020), *Aligning Superhuman AI with Human Behavior: Chess as a Model System*. https://arxiv.org/abs/2006.01855
18. Mellor et al. (2021), *Neural Architecture Search without Training*. https://arxiv.org/abs/2006.04647
19. Tanaka et al. (2020), *Pruning Neural Networks without Any Data by Iteratively Conserving Synaptic Flow*. https://arxiv.org/abs/2006.05467
20. Roy y Vetterli (2007), *The Effective Rank: A Measure of Effective Dimensionality*. EUSIPCO 2007, Poznań.
21. Li et al. (2018), *Measuring the Intrinsic Dimension of Objective Landscapes*. https://arxiv.org/abs/1804.08838


## Loss, probabilidad y certidumbre en redes neuronales de ajedrez

El *loss* mide la discrepancia entre las predicciones de un modelo y los objetivos de entrenamiento. Para un modelo probabilístico entrenado mediante entropía cruzada, el loss de una observación individual es el negativo del logaritmo natural de la probabilidad asignada a la respuesta de referencia. Por ello, existe una relación matemática directa entre loss y probabilidad.

Sin embargo, el loss promedio de un modelo de lenguaje no representa directamente su porcentaje de respuestas correctas, su probabilidad de ganar una partida ni su grado de certeza sobre una jugada completa. En Chimera y Kraken, la distinción es particularmente importante: el modelo predice caracteres sucesivos de una representación textual del ajedrez, mientras que la aplicación necesita seleccionar movimientos legales de calidad.

Esta nota desarrolla la relación matemática entre esos conceptos y sus consecuencias para interpretar la telemetría del entrenamiento y evaluar la utilidad ajedrecística de Kraken.

Una red neuronal de clasificación, o un modelo de lenguaje en cada paso de generación, produce un conjunto de valores reales denominados *logits*:


$$\mathbf{z}=(z_1,z_2,\ldots,z_C).$$


Estos valores no son probabilidades. La función **softmax** los transforma en una distribución normalizada:


$$p_i=\frac{e^{z_i}}{\sum_{j=1}^{C}e^{z_j}}.$$

Por construcción:

$$0\leq p_i\leq 1,\qquad \sum_{i=1}^{C}p_i=1.$$

En un clasificador de jugadas completas, cada clase podría corresponder a un movimiento. En el caso de modelos transformadores dedicados a jugar ajedrez, en cambio, las clases de salida corresponden a los 58 caracteres del vocabulario original del modelo que se está tratando de entrenar. El modelo es autorregresivo: produce una distribución para el próximo carácter condicionada por los caracteres anteriores.

### Entropía cruzada y loss de una respuesta

Sea $q_i$ la distribución objetivo y $p_i$ la distribución que predice el modelo. La entropía cruzada se define como:

$$\mathcal{L}=H(q,p)=-\sum_{i=1}^{C}q_i\ln p_i.$$

Si el ejemplo tiene una única etiqueta de referencia $y$, se utiliza una distribución *one-hot*:

$$q_i=\begin{cases}1 & i=y,\\0 & i\ne y.\end{cases}$$

Entonces la expresión se reduce a la **negative log-likelihood** (NLL):

$$\boxed{\ell=-\ln p_y.}$$

Despejando:

$$\boxed{p_y=e^{-\ell}.}$$

Esta es la relación fundamental entre loss y probabilidad: para una observación individual, si conocemos su loss de entropía cruzada no ponderada, podemos calcular exactamente la probabilidad que el modelo asignó a la etiqueta correcta o, más precisamente, a la etiqueta suministrada como referencia.

Se utiliza el logaritmo natural; la unidad de información es el *nat*. Si se utilizara logaritmo en base 2, la relación sería $p_y=2^{-\ell}$ y la unidad sería el bit.

| Loss individual | Probabilidad de la etiqueta $e^{-\ell}$ |
| :-------------: | :--------------------------------------:|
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

Supongamos una posición en la que un maestro identifica `e2e4` como jugada de referencia. Consideremos, por ahora, un modelo hipotético que asigna probabilidades directamente a jugadas completas.

| Modelo | `e2e4` | `d2d4` | `g1f3` | Otras | Loss respecto a `e2e4`|
| :----: | :----: | :----: | :----: | :---: | :-------------------: |
| A | 70 % | 20 % | 8 % | 2 % | 0,3567 |
| B | 40 % | 35 % | 20 % | 5 % | 0,9163 |
| C | 10 % | 85 % | 4 % | 1 % | 2,3026 |

Los modelos A y B seleccionan correctamente la etiqueta de referencia si utilizan la regla de máxima probabilidad. Sin embargo, el loss de A es menor porque concentra más probabilidad en ella.

El modelo C tiene una confianza del 85 % en su propia primera opción, pero asigna solo el 10 % a la referencia y recibe un loss considerablemente mayor.

Por consiguiente, deben distinguirse dos cantidades:

$$c=\max_i p_i\quad\text{(confianza en la predicción elegida)},$$

$$p_y=e^{-\ell}\quad\text{(probabilidad asignada a la referencia)}.$$

Solo son iguales cuando la etiqueta de referencia coincide con la predicción de máxima probabilidad. Una red puede estar muy convencida de una respuesta incorrecta.

### El loss medio no es un porcentaje de aciertos

Para un conjunto de $N$ observaciones, el loss promedio es:

$$L=\frac{1}{N}\sum_{i=1}^{N}-\ln p_i(y_i).$$

Al aplicar la exponencial negativa:

$$\begin{aligned}
e^{-L}&=\exp\left(\frac{1}{N}\sum_{i=1}^{N}\ln p_i(y_i)\right)\\
&=\left(\prod_{i=1}^{N}p_i(y_i)\right)^{1/N}.
\end{aligned}$$

Por lo tanto:

$$\boxed{e^{-L}=\text{media geométrica de las probabilidades asignadas a las etiquetas}.}$$

No es la media aritmética de esas probabilidades, y tampoco la exactitud (*accuracy*):

$$\operatorname{Accuracy}=\frac{1}{N}\sum_{i=1}^{N}\mathbf{1}\left[\arg\max_j p_i(j)=y_i\right].$$

A modo de contraejemplo, dos modelos binarios predicen cuatro respuestas cuyas probabilidades de la etiqueta correcta son:

| Modelo | Caso 1 | Caso 2 | Caso 3 | Caso 4 | Loss medio | Exactitud Top 1 |
| :----: | :----: | :----: | :-----:| :----: | :--------: | :-----: |
| A | 60 % | 60 % | 60 % | 60 % | 0,5108 | 100 % |
| B | 90 % | 90 % | 40 % | 40 % | 0,5108 | 50 % |

Ambos producen el mismo loss porque $0,6^4=0,9^2\times 0,4^2$. Sin embargo, su porcentaje de aciertos es diferente.

Así, ni siquiera un loss idéntico implica que dos modelos tengan la misma capacidad de selección Top 1.

### Perplejidad: una interpretación complementaria

En modelos de lenguaje se utiliza frecuentemente la perplejidad (*perplexity*, PPL):

$$\boxed{\operatorname{PPL}=e^L=\frac{1}{e^{-L}}.}$$

Puede interpretarse como el tamaño de un conjunto uniforme hipotético de alternativas que produciría el mismo loss. No significa que el modelo considere literalmente esa cantidad de jugadas o caracteres en cada paso.

| Loss medio | Media geométrica $e^{-L}$ | Perplejidad $e^L$ |
| :--------: | :-----------------------: | :---------------: |
| 0,200 | 81,87 % | 1,221 |
| 0,350 | 70,47 % | 1,419 |
| 0,500 | 60,65 % | 1,649 |
| 1,000 | 36,79 % | 2,718 |
| 2,000 | 13,53 % | 7,389 |
| 3,260 | 3,84 % | 26,050 |

Una predicción uniforme sobre los 58 caracteres del vocabulario de Chimera tendría $L=\ln(58)\approx 4,0604$ y PPL = 58. Es una referencia matemática, no un umbral de competencia ajedrecística.

Un selector uniforme sobre 20 movimientos legales tendría, en cambio, un loss de jugada igual a $\ln(20)\approx 2,9957$. Los dos valores describen tareas diferentes y no deben compararse directamente.

### Particularidades de Chimera y Kraken: el carácter como token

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


$$L_{\mathrm{LM}}=-\frac{1}{T}\sum_{i=1}^{T}\ln P_\theta(t_i\mid h_i),$$

siendo $h_i$ el contexto anterior disponible dentro del bloque y $T$ la cantidad de tokens objetivo efectivos. Esta expresión incluye todos los campos del texto: marcadores, FEN, encabezados, UCI, SAN y separadores.

El modelo puede reducir el loss aprendiendo a predecir la sintaxis repetitiva, la distribución de caracteres del tablero y los encabezados, sin que mejore en igual proporción su selección de movimientos. Además, en las porciones de FEN el modelo está aprendiendo a predecir los caracteres siguientes de la posición, no a jugar desde una posición completa.

Supongamos, de manera simplificada, un registro de 145 tokens objetivo, de los cuales solo cinco corresponden a los cuatro caracteres UCI y el salto de línea.

| Componente | Tokens | Loss medio por token | Contribución total |
| :----|---: | :----: | :------------------: | :----------------: |
| Resto del registro | 140 | 0,300 | 42,000 |
| Respuesta UCI + salto de línea | 5 | 1,750 | 8,750 |
| Total | 145 | — | 50,750 |

El loss global sería:

$$L_{\mathrm{LM}}=\frac{42+8,75}{145}=0,35.$$

Su media geométrica de probabilidades por token sería 70,47 %. Sin embargo, si los cinco tokens de la respuesta se evaluaran en el contexto de inferencia correspondiente y cada uno tuviera un loss de 1,75, la probabilidad conjunta de esa respuesta sería:

$$P(\text{UCI y fin}\mid\text{FEN})=e^{-5\times1,75}=e^{-8,75}\approx0,0001585.$$

Es decir, apenas **0,01585 %**. Se trata de un ejemplo matemático deliberadamente extremo, no de una medición de Chimera o Kraken.

La descomposición explica por qué un loss global de 0,35 no autoriza a afirmar que el motor tiene un 70,47 % de probabilidad de elegir la mejor jugada. El loss de lenguaje y el loss específico de selección responden a objetivos distintos.

La probabilidad de una secuencia se obtiene mediante la regla de la cadena:

$$P_\theta(t_1,\ldots,t_m\mid x)=\prod_{j=1}^{m}P_\theta(t_j\mid x,t_1,\ldots,t_{j-1}).$$

Aquí $x$ es el prompt que incluye el FEN y el encabezado `Best move (UCI): `.

El backend de Chimera y Kraken calcula la log-probabilidad conjunta de la cadena UCI seguida de un salto de línea. No basta con conocer la probabilidad del primer carácter.

Por ejemplo, para `e2e4\n`:

| Token | Probabilidad condicional hipotética |
| :---: | :---------------------------------: |
| `e` | 0,80 |
| `2` | 0,95 |
| `e` | 0,65 |
| `4` | 0,99 |
| salto de línea | 0,98 |

$$P(\texttt{e2e4\\n}\mid x)=0,80\times0,95\times0,65\times0,99\times0,98=0,4792788.$$

La secuencia completa tiene una probabilidad del 47,93 %, aunque cada carácter individual sea relativamente probable.

$$\ell_{\mathrm{secuencia}}=-\ln(0,4792788)\approx0,73547.$$

El loss medio específico de los cinco caracteres sería $0,73547/5\approx0,14709$. No se debe confundir ese promedio con el loss acumulado de la respuesta.

Para una secuencia de $m$ tokens cuyo loss medio específico es $\bar\ell_m$:

$$\boxed{P(\text{secuencia}\mid x)=e^{-m\bar\ell_m}.}$$

En la notación UCI, una promoción contiene cinco caracteres de movimiento en lugar de cuatro, más el salto de línea. El backend utiliza la suma de log-probabilidades, no el promedio por longitud; este criterio debe mantenerse constante al comparar los modelos.

### Restricción a jugadas legales y normalización

Sea $D(s)$ el conjunto de movimientos legales permitidos en una posición $s$. Para cada movimiento $a$, el backend calcula:

$$u_\theta(a\mid s)=\exp\left(\operatorname{logp}_\theta(a\mid s)\right)$$

Estas probabilidades no tienen por qué sumar uno sobre $D(s)$, puesto que el modelo de lenguaje también puede asignar masa a cadenas ilegales, incompletas o que no siguen el formato esperado. Definimos:

$$Z(s)=\sum_{b\in D(s)}u_\theta(b\mid s).$$

Al restringir la distribución a las respuestas legales permitidas, obtenemos:

$$\boxed{\pi_\theta(a\mid s)=\frac{u_\theta(a\mid s)}{Z(s)}}.$$

Esta normalización no cambia el orden de las jugadas. Permite interpretar el valor como la probabilidad condicional que el modelo asigna a una jugada dentro del dominio permitido. No certifica que la jugada sea objetivamente buena.

En particular, si el modelo solo asigna una pequeña masa $Z(s)$ a cadenas legales, la normalización puede producir una confianza aparentemente elevada aun cuando la representación textual de la respuesta sea deficiente.

Los siguientes valores corresponden a sesiones de entrenamiento de prueba, correspondiente a la posición inicial del ajedrez. Se trata de una observación real del modelo original, no de un ejemplo construido.

| Ranking neuronal | UCI | Log-probabilidad conjunta | Probabilidad dentro del dominio legal | Stockfish depth 4 |
| :--------------: | :-: | :-----------------------: | :---: | :---:|
| 1 | `g1f3` | -1,01933 | 38,02 % | +12 cp |
| 2 | `b1c3` | -1,41918 | 25,49 % | +6 cp |
| 3 | `e2e4` | -1,78350 | 17,70 % | +21 cp |
| 4 | `d2d4` | -2,53090 | 8,38 % | +14 cp |
| 5 | `e2e3` | -3,02928 | 5,09 % | +9 cp |

El dominio contiene 20 jugadas legales. La suma de las probabilidades de las secuencias UCI válidas con salto de línea es $Z\approx0,94919$.

Para `e2e4`, la referencia de Stockfish en esta observación:

$$u(\texttt{e2e4}\mid s)=e^{-1,78350}\approx0,16805,$$

$$\pi(\texttt{e2e4}\mid s)\approx\frac{0,16805}{0,94919}=0,17704.$$

El loss específico de jugada dentro del dominio legal es:

$$\ell_{\mathrm{legal}}=-\ln(0,17704)\approx1,73135.$$

El modelo entrenado no situó la referencia en primer lugar, pero sí en tercero. El verificador a profundidad 10 terminó emitiendo `e2e4`. En esta posición, K=3 ya habría incluido dicha jugada en el conjunto de candidatos, aunque no podemos inferir qué habría seleccionado una búsqueda restringida distinta de la realmente ejecutada.

Los cinco primeros movimientos acumulan aproximadamente el 94,68 % de la masa de probabilidad normalizada. La cobertura de la referencia con K=5 es positiva en esta posición, pero esa masa no significa que exista un 94,68 % de probabilidad objetiva de incluir la mejor jugada en otras posiciones.

Las evaluaciones de Stockfish de esta tabla son una referencia de búsqueda a profundidad limitada, no una demostración de cuál es la mejor primera jugada del ajedrez.

### Entropía y certidumbre interna del modelo

El loss exige conocer una referencia. En una partida real no conocemos de antemano la jugada correcta, pero podemos medir la concentración de la distribución que predice el modelo.

La entropía de la política legal es:

$$H(\pi)=-\sum_{a\in D(s)}\pi(a\mid s)\ln\pi(a\mid s).$$

Si toda la masa se concentra en una sola jugada, la entropía tiende a cero. Si las $n$ jugadas legales son equiprobables, alcanza su máximo $\ln n$.

Para comparar posiciones con cantidades distintas de movimientos legales, puede emplearse una entropía normalizada:

$$H_{\mathrm{norm}}=\frac{H(\pi)}{\ln n},\qquad n>1.$$

Para $n=1$ podemos definirla convencionalmente como cero, pues no existe decisión que tomar.

Una entropía baja describe una política concentrada; una entropía alta, una política dispersa. También son útiles la confianza máxima $\pi(a_1)$, el margen $\pi(a_1)-\pi(a_2)$ y la masa acumulada de los primeros K candidatos:

$$M_K(s)=\sum_{a\in\operatorname{TopK}(\pi,s)}\pi(a\mid s).$$

Estas cantidades podrían servir para investigar posteriormente un K adaptativo: menos candidatos cuando la distribución está concentrada y más cuando es dispersa. Sin embargo, la dispersión no garantiza corrección; la conveniencia de ese mecanismo requeriría validación sobre posiciones no utilizadas para ajustar sus parámetros.

### Confianza, calibración y exactitud objetiva

La probabilidad emitida por una red es una estimación del modelo, no una garantía de verdad.

Un modelo estaría bien calibrado para la selección Top 1 si, entre las posiciones en las que declara una confianza cercana al 80 %, su jugada coincide con la referencia aproximadamente el 80 % de las veces.

Si $c_i$ es la confianza máxima del modelo y $a_i$ es el indicador de coincidencia con la referencia, una medida de calibración habitual es el *Expected Calibration Error* (ECE):

$$\operatorname{ECE}=\sum_{b=1}^{B}\frac{|I_b|}{N}\left|\frac{1}{|I_b|}\sum_{i\in I_b}a_i-\frac{1}{|I_b|}\sum_{i\in I_b}c_i\right|.$$

Los conjuntos $I_b$ agrupan predicciones por intervalos de confianza. Se omiten los intervalos vacíos.

Por ejemplo, si sobre 100 posiciones el motor declara una confianza media del 90 % y solo acierta 55 de ellas, existe una diferencia de calibración de 35 puntos porcentuales en ese grupo.

En ajedrez hay una dificultad adicional: varias jugadas pueden ser igualmente buenas o casi equivalentes. Una etiqueta única no representa necesariamente toda la distribución de movimientos aceptables. Discrepar de Stockfish a profundidad 4 no equivale automáticamente a cometer un error.

Por ello, conviene evaluar tanto coincidencia exacta como calidad en centipeones, usando el mismo maestro, profundidad y perspectiva de evaluación para todos los candidatos.

En la implementación examinada, las tres fases utilizan el mismo objetivo causal de predicción de caracteres y ponderan cada batch por su cantidad de tokens objetivo válidos.

| Fase | Qué mide | Uso |
| :--: | :------: | :-: |
| `train` | Loss acumulado mientras cambian los pesos, en modo entrenamiento | Evolución de la optimización |
| `verify` | Loss sobre el conjunto de entrenamiento con los pesos finales del epoch congelados, en modo evaluación | Ajuste al corpus conocido |
| `validate` | Loss sobre el conjunto reservado, con pesos congelados, en modo evaluación | Generalización al corpus reservado y selección del mejor checkpoint |

El `train loss` no es estrictamente comparable con `verify loss` como si ambos correspondieran al mismo estado de la red: durante `train` se actualizan los pesos y actúa el dropout; durante `verify` se utilizan los pesos finales y el dropout está desactivado.

Ejemplo hipotético de evolución:

| Epoch | Train | Verify | Validate | Media geométrica de validación | Decisión |
| :---: | :---: | :----: | :------: | :----------------------------: | :---: |
| 1 | 0,450 | 0,410 | 0,440 | 64,40 % | Best |
| 2 | 0,390 | 0,360 | 0,390 | 67,71 % | Best |
| 3 | 0,350 | 0,330 | 0,370 | 69,07 % | Best |
| 4 | 0,320 | 0,300 | 0,380 | 68,39 % | Paciencia 1/2 |
| 5 | 0,290 | 0,270 | 0,395 | 67,37 % | Paciencia 2/2: detener |

En ese ejemplo, `best.pt` corresponde al epoch 3, no al último. La caída del loss de entrenamiento y el aumento del loss de validación son una señal compatible con sobreajuste al corpus de entrenamiento.

El incremento de la media geométrica del 64,40 % al 69,07 % describe la predicción de tokens del corpus, no la exactitud Top 1 ni la probabilidad de victoria.

### Comparar dos losses

Si un modelo obtiene $L_C$ y otro $L_K$ sobre exactamente los mismos tokens de evaluación, la mejora relativa de la media geométrica es:

$$\frac{e^{-L_K}}{e^{-L_C}}=e^{L_C-L_K}.$$

Por ejemplo, para $L_C=0,45$ y $L_K=0,35$, la razón vale $e^{0,10}\approx1,10517$. La media geométrica aumenta un 10,52 % relativo, de 63,76 % a 70,47 % (6,70 puntos porcentuales aproximadamente). La perplejidad se reduce en $1-e^{-0,10}\approx9,52\%$.

No equivale a una mejora del 10,52 % en la potencia predictiva.

La comparación requiere igual tokenizer, formato, contexto, conjunto y ponderación de tokens. Comparar un loss de la documentación histórica de KinGPT con el loss del nuevo corpus mixto sin controlar estas condiciones sería metodológicamente incorrecto.

### Métricas para determinar si un modelo es mejor que otro

La finalidad del proyecto no es completar texto de ajedrez sino seleccionar candidatos útiles para el verificador. Por ello, el loss global debe complementarse con métricas de política y de juego.

Dado un conjunto de posiciones de evaluación con una etiqueta UCI de referencia $a_i^*$, definimos:

$$L_{\mathrm{move}}=-\frac{1}{N}\sum_{i=1}^{N}\ln\pi_\theta(a_i^*\mid s_i).$$

Esta métrica utiliza la distribución legal normalizada y asigna a cada posición el mismo peso, independientemente de la longitud del FEN. Es más directamente relevante que el loss global para la función de selección de candidatos.

No es el loss que muestra actualmente la telemetría de `train.py`. Sería una métrica complementaria de evaluación, calculable usando las jugadas de referencia ya almacenadas, sin ejecutar una búsqueda de Stockfish por cada registro.

Dado un número objetivo de respuestas mas prioritarias (top K)

$$C_K=\frac{1}{N}\sum_{i=1}^{N}\mathbf{1}\left[a_i^*\in\operatorname{TopK}(\pi_\theta,s_i)\right].$$

Esta medición indica la frecuencia con que la jugada de referencia sobrevive al filtrado neuronal. Cuando hay menos de K jugadas legales, se incluyen todas. Conviene informar también la cobertura sobre el subconjunto donde hay más de K movimientos, puesto que en el resto el acierto es automático.

Para una selección aleatoria uniforme de K candidatos, la cobertura esperada es:

$$C_K^{\mathrm{azar}}=\frac{1}{N}\sum_{i=1}^{N}\frac{\min(K,n_i)}{n_i},$$

donde $n_i$ es el número de jugadas legales de cada posición (no terminal). Esta referencia permite medir si el modelo realmente contiene conocimiento útil para ordenar movimientos.

### Pérdida potencial en centipeones

Si $v_i(a)$ es la evaluación del maestro de una jugada, expresada desde la perspectiva del jugador al turno y de forma comparable dentro de la posición:

$$\Delta_{K,i}=\max_{a\in D(s_i)}v_i(a)-\max_{a\in\operatorname{TopK}(\pi_\theta,s_i)}v_i(a).$$

Esta cantidad representa la pérdida potencial causada exclusivamente por la exclusión de candidatos según la evaluación de referencia. No mide necesariamente la pérdida de la jugada que finalmente emite el verificador a otra profundidad.

Deben informarse media, mediana, percentiles y frecuencia de errores superiores a umbrales como 50 o 100 cp. Los scores de mate se evalúan por separado; no corresponde asignarles arbitrariamente una cantidad finita de centipeones. Tampoco debe confundirse el `score` del binpack con la evaluación individual de cada alternativa: el registro original solo aporta una evaluación y un movimiento, no un ranking completo de alternativas.

### Validación competitiva

| Indicador | Pregunta que responde |
| :-------: | :-------------------: |
| Loss global | ¿Predice mejor los caracteres del corpus? |
| Loss de jugada | ¿Asigna más probabilidad a las jugadas de referencia? |
| Cobertura Top 1, 5 y 10 | ¿Conserva mejores candidatos? |
| Pérdida potencial CP | ¿Qué consecuencias tiene excluir alternativas? |
| Calibración y masa legal | ¿Es fiable la confianza declarada? |
| Bratko-Kopec | ¿Resuelve posiciones tácticas y estratégicas del benchmark? |
| Partidas a igualdad de condiciones | ¿Juega mejor efectivamente? |

Para evaluar el objetivo incremental de Kraken, se debe comparar contra los pesos intactos de Chimera sobre las mismas posiciones y con idéntica configuración de inferencia y verificación. El corpus reservado del 20 % permite comparar ambos modelos en el dominio mixto, pero los ejemplos de Chimera original reutilizados allí pueden haber sido vistos por el checkpoint histórico. Por ello, esa validación no es completamente inédita para Chimera. Es necesario informar por separado las fuentes y mantener una evaluación independiente, particularmente para la preservación táctica y la capacidad de generalización.

La pérdida global y el loss específico de jugada pueden medirse con etiquetas existentes. La pérdida CP requiere evaluaciones de alternativas comparables; puede utilizarse la auditoría ya disponible o una muestra acotada de nuevas posiciones, sin reevaluar masivamente millones de registros.

### Conclusiones

1. Para una observación individual con entropía cruzada de etiqueta única, $p_y=e^{-\ell}$ expresa exactamente la probabilidad asignada a la referencia.
2. Para el loss promedio, $e^{-L}$ expresa la media geométrica de probabilidades, no la exactitud ni la certidumbre de una respuesta completa.
3. La probabilidad de una jugada UCI en un modelo autorregresivo es el producto de las probabilidades condicionales de sus caracteres, incluido el delimitador definido por el backend.
4. El loss actual de Kraken cubre toda la representación textual del corpus. Un loss bajo puede coexistir con una política de movimientos mediocre.
5. La confianza del modelo debe contrastarse con resultados empíricos; el hecho de que un movimiento sea legal o probable no demuestra que sea el mejor.
6. El criterio de aceptación de Kraken debe combinar loss, cobertura Top K, calidad de candidatos y rendimiento competitivo, manteniendo Chimera intacto como referencia.

La conclusión operativa es que **el loss es un indicador necesario para seguir el entrenamiento, pero insuficiente para certificar el conocimiento ajedrecístico de la red**. Una mejora especialmente interesante para el proyecto sería conseguir con Kraken y K=5 la calidad de selección que ofrece Chimera con K=10, sin incrementar el coste de inferencia y sin perder capacidad táctica.

### Referencias y alcance

- Fundamento matemático: regla de la cadena de la probabilidad, función softmax, máxima verosimilitud, entropía cruzada de Shannon y perplejidad. Las identidades se derivan en la nota y no dependen de valores experimentales.
- Implementación examinada: `akkad_kraken_trainchain_patch_v0.1.32.zip`, archivos `nanoGPT/src/backend.py`, `nanoGPT/tools/train/prepare.py`, `nanoGPT/tools/train/kraken_common.py` y `nanoGPT/tools/train/validate.py`; versión de `nanoGPT/tools/train/train.py` incluida en `akkad_kraken_telemetry_patch_v0.1.33.zip`. Los parches v0.1.34 y v0.1.35 no reemplazan estos archivos de entrenamiento o inferencia.
- Ejemplo empírico: `nanoGPT_audit(1).json`, sesión `ce9f195d-f5b7-4ceb-9401-4990c4fd7140`, registro `6483a5b5-ff4c-445b-a1a4-303f55b6310c`. Los valores provienen de `comparison.moves` y `game.move`; la masa legal y acumulada se calcularon a partir de los registros originales.
- Los restantes valores numéricos son ejemplos didácticos, no resultados de un entrenamiento realizado de Kraken. No se han modificado los programas, pesos ni archivos del proyecto.


<!-- ============================================================ -->
<!-- CAP 11 - USO DE MECANISMOS RAG                         -->
<!-- ============================================================ -->

<div class="chapter-cover">

<div class="chapter-number">
CAP 11
</div>

<hr class="chapter-rule">

<h1 class="chapter-title" id="cap11">
Aumentando la realidad, mecanismo RAG
</h1>

<div class="chapter-description">
Como aumentar las capacidades externamente.
</div>

<div class="chapter-image">
<img src="images/CAP11.jpg" alt="Mecanismo RAG">
</div>

<div class="chapter-quote">
«Recuperar pares de jugadas candidatas y justificaciones anotadas desde una base de conocimiento vectorial a partir de la posición actual (FEN), filtrándolas según la dinámica del tablero, obliga al modelo generativo a abandonar las alucinaciones y adoptar un razonamiento estratégico alineado con la realidad de la partida»  Rationale Reranking for RAG (Chu, Wang, Zhu & Yao)
</div>

<div class="chapter-author">
Dr. Pedro E. Colla
</div>

<hr class="chapter-footer">

</div>

<!-- ============================================================ -->
<!-- FIN PORTADA CAP 11 - MECANISMO RAG                   -->
<!-- ============================================================ -->
# CAP 11 Aumentando la realidad (RAG)


<!-- ============================================================ -->
<!-- CAP 12 - AGENTES                                 -->
<!-- ============================================================ -->

<div class="chapter-cover">

<div class="chapter-number">
CAP 12
</div>

<hr class="chapter-rule">

<h1 class="chapter-title" id="cap12">
Agentes
</h1>

<div class="chapter-description">
Uso de agentes para implementar el juego de ajedrez
</div>

<div class="chapter-image">
<img src="images/CAP12.jpg" alt="Agentes de IA">
</div>

<div class="chapter-quote">
«El problema no es diseñar una máquina que juegue al ajedrez perfecto, sino una que tome decisiones razonables por sí misma frente a la complejidad del tablero». Claude Shannon (1950)
</div>

<div class="chapter-author">
Dr. Pedro E. Colla
</div>

<hr class="chapter-footer">

</div>

<!-- ============================================================ -->
<!-- FIN PORTADA CAP 12 - AGENTES                   -->
<!-- ============================================================ -->
# CAP 12 Agentes

<!-- ============================================================ -->
<!-- CAP 13 - Model context Protocol (MCP)                        -->
<!-- ============================================================ -->

<div class="chapter-cover">

<div class="chapter-number">
CAP 13
</div>

<hr class="chapter-rule">

<h1 class="chapter-title" id="cap13">
Model Context Protocol (MCP)
</h1>

<div class="chapter-description">
Model Context Protocol (MCP) es un estándar abierto (impulsado originalmente por Anthropic) que actúa como un "puerto USB-C" universal para conectar modelos de lenguaje (LLM) con fuentes de datos, herramientas y sistemas externos.
</div>

<div class="chapter-image">
<img src="images/CAP13.jpg" alt="Model Context Protocol (MCP)">
</div>

<div class="chapter-quote">
«Ningún hombre es una isla entera por sí mismo; cada hombre es una pieza del continente, una parte del todo». John Donne (1624)
</div>

<div class="chapter-author">
Dr. Pedro E. Colla
</div>

<hr class="chapter-footer">

</div>

<!-- ============================================================ -->
<!-- FIN PORTADA CAP 13 - MCP                                     -->
<!-- ============================================================ -->
# CAP 13 Model Context Protocol (MCP)

<!-- ============================================================ -->
<!-- ============================================================ -->
<!--                                                              -->
<!-- SECCION III - Los motores                                    -->
<!--                                                              -->
<!-- ============================================================ -->
<!-- ============================================================ -->

<div class="section-cover" id="section02">

<div class="section-label">
SECCIÓN
</div>

<div class="section-number">
III
</div>

<hr class="section-rule">

<h1 class="section-title">
Los motores
</h1>

<div class="section-description">
Un motor de ajedrez es un programa informático especializado que analiza millones de posibles jugadas futuras y evalúa cada posición del tablero para encontrar el mejor movimiento óptimo.
</div>

<div class="section-image">
<img src="images/seccion_03.png" alt="Motores de ajedrez">
</div>

<div class="section-quote">
«Hay que jugar un ajedrez sólido y posicional, porque cualquier error será castigado por la máquina con mucha más severidad que por un jugador humano» Kasparov (1996)
</div>

<div class="section-author">
— Dr. Pedro E. Colla
</div>

<hr class="section-footer">

</div>

<!-- ============================================================ -->
<!-- FIN PORTADA SECCION II                                       -->
<!-- COMIENZO DE LOS CAPITULOS DE LA SECCION                       -->
<!-- ============================================================ -->

<!-- ============================================================ -->
<!-- CAP 14 - MICROCHESS                                 -->
<!-- ============================================================ -->

<div class="chapter-cover">

<div class="chapter-number">
CAP 14
</div>

<hr class="chapter-rule">

<h1 class="chapter-title" id="cap14">
Microchess (1976)
</h1>

<div class="chapter-description">
El amanecer de los motores.
</div>

<div class="chapter-image">
<img src="images/CAP14.jpg" alt="Algoritmos genéticos">
</div>

<div class="chapter-quote">
«Era un programa para darle vida al KIM-1; algo para mostrarles a amigos y familiares que no era solo un juguete ni un montón inútil de cables y luces LED parpadeantes, sino una computadora poderosa capaz de jugar al ajedrez», Peter R. Jennings (1976) 
</div>

<div class="chapter-author">
Dr. Pedro E. Colla
</div>

<hr class="chapter-footer">

</div>

<!-- ============================================================ -->
<!-- FIN PORTADA CAP 14 - INTRODUCCION                   -->
<!-- ============================================================ -->
# CAP 14 Microcess (1979)

Microchess, desarrollado por Peter Jennings en 1976 y distribuido por Micro-Ware Ltd., fue uno de los primeros programas comerciales de ajedrez para microcomputadoras. Escrito en ensamblador 6502 para el MOS KIM-1, su código original ocupaba 924 bytes y funcionaba con aproximadamente 1 KB de RAM. Su importancia radica en haber demostrado la viabilidad del análisis ajedrecístico bajo restricciones extremas de memoria [1–4].

## Arquitectura

- **Representación:** almacenamiento compacto de las posiciones de las piezas, sin mantener copias completas del tablero.
- **Generación de movimientos (GNM):** recorrido secuencial por pieza, dirección y distancia, con comprobación de obstáculos y límites.
- **Control (JANUS/STATE):** máquina de estados que reutiliza GNM para examinar candidatos, movilidad, amenazas, respuestas adversarias e intercambios.
- **Gestión de posiciones:** aplicación y restauración de movimientos mediante una pila.
- **Evaluación (STRATGY):** función heurística que integra las magnitudes obtenidas durante el análisis.

## Estrategia de juego y algoritmos

Microchess selecciona la jugada de mayor valoración entre los candidatos examinados. Para cada movimiento, modifica temporalmente la posición, analiza las posibilidades propias y adversarias, estudia los intercambios de material, calcula la puntuación estratégica y restaura el estado original.

Su evaluación considera tres perspectivas: la posición precedente (`P`), las oportunidades propias (`W`) y las respuestas adversarias (`B`). Las principales magnitudes son `MOB` (movilidad, con ponderación doble de los movimientos de dama), `MAXC` (valor máximo de captura), `CC` (valor acumulado de las amenazas) y `CAP0`, `CAP1` y `CAP2` (distintas etapas del análisis de capturas).

La función STRATGY documentada en el manual [2] puede expresarse, tras reagrupar términos y multiplicar por cuatro, como:

$$
\begin{aligned}
4V={}&16WCAP0+5WCAP1\\
&+3(WMAXC+WCC)\\
&+WMOB+WCAP2\\
&-12BMAXC-8BCC-5BCAP1\\
&-(PMAXC+PCC+PMOB\\
&\quad+BCAP0+BCAP2+BMOB)
\end{aligned}
$$

Esta transformación es algebraicamente equivalente a la fórmula publicada, que contiene dos términos BMAXC; no presupone su implementación literal en ensamblador. La evaluación incorpora también bonificaciones por centralización y desarrollo, además de tratamientos especiales de ilegalidad y mate.

La búsqueda es selectiva: profundiza en intercambios tácticos, hasta tres capturas por bando, para evitar valorar favorablemente ganancias materiales aparentes. Este procedimiento anticipa conceptualmente la búsqueda de *quiescence*, sin constituir una implementación de ésta ni de minimax de profundidad fija.

El diseño privilegia la memoria sobre el tiempo de cálculo. Su horizonte táctico, evaluación posicional y reglas eran limitados: la primera versión omitía enroque, captura al paso y promoción. En Akkad, estas ideas permiten contrastar experimentalmente las heurísticas históricas con la búsqueda y evaluación contemporáneas.

## Ventajas

**Eficiencia de memoria.** Su principal innovación fue realizar análisis ajedrecístico con una cantidad extraordinariamente pequeña de memoria.

**Reutilización algorítmica.** La rutina GNM servía para generar movimientos y recopilar diferentes tipos de información estratégica.

**Arquitectura compacta.** JANUS/STATE permitía compartir código entre distintas etapas del análisis.

**Evaluación interpretable.** La función STRATGY utilizaba características explícitas y coeficientes conocidos, lo que facilitaba comprender y modificar su comportamiento.

**Análisis selectivo.** La exploración de capturas permitía dedicar trabajo adicional a situaciones tácticamente importantes sin recorrer uniformemente todo el árbol.

**Adaptabilidad.** El programa estaba documentado para permitir modificaciones y experimentos con nuevas heurísticas.

## Desventajas

**Fuerza de juego limitada.** Su capacidad táctica y estratégica era reducida frente a motores que podían explorar árboles de búsqueda más profundos.

**Horizonte de análisis restringido.** Las secuencias tácticas largas podían escapar a su evaluación.

**Dependencia de coeficientes manuales.** Los pesos no eran producto de entrenamiento estadístico ni de optimización exhaustiva.

**Evaluación posicional incompleta.** No incorporaba modelos sofisticados de estructura de peones, seguridad del rey, finales o coordinación de piezas.

**Reglas incompletas.** La primera versión no implementaba todas las reglas del ajedrez.

**Costo de generación repetida.** Ahorrar memoria obligaba a repetir operaciones que otros motores podían acelerar almacenando estructuras auxiliares.

**Arquitectura altamente especializada.** Su diseño estaba estrechamente condicionado por el hardware original, lo que dificulta trasladarlo literalmente a arquitecturas modernas sin modificar sus compromisos.


## Bibliografía

1. Jennings, P. (1976). [*Microchess: A Chess Playing Program for the 6502 Microcomputer*](https://www.computerhistory.org/chess/doc-431614f6d8478/). Micro-Ware Ltd.
2. Jennings, P. (1976). [*Microchess Programmer's Manual*](https://archive.computerhistory.org/resources/access/text/2018/02/102775100-05-01-acc.pdf).
3. Jennings, P. [*History of Microchess*](https://www.benlo.com/microchess/).
4. Computer History Museum. [*Microchess Source Code, Version 1.0 (1976)*](https://www.computerhistory.org/chess/sft-431e19dae0914/).
5. Computer History Museum. [*Early Microcomputer Chess*](https://www.computerhistory.org/chess/early-microcomputer-chess/).
6. Computer History Museum (2005). [*Oral History of Peter Jennings*](https://archive.computerhistory.org/projects/chess/related_materials/oral-history/jennings.oral_history.2005.102630656/jennings.oral_history_transcrit.2005.102630656.pdf).




<!-- ============================================================ -->
<!-- CAP 15 - SARGON, THE OLD BUDDY                              -->
<!-- ============================================================ -->

<div class="chapter-cover">

<div class="chapter-number">
CAP 15
</div>

<hr class="chapter-rule">

<h1 class="chapter-title" id="cap15">
Sargon (1978), **"the old buddy"**
</h1>

<div class="chapter-description">
Descripción del problema, la solución de batallas.
</div>

<div class="chapter-image">
<img src="images/CAP15.jpg" alt="Algoritmos genéticos">
</div>

<div class="chapter-quote">
«El ajedrez fue nuestra puerta de entrada a la informática doméstica» Kathe Spracklen, cocreadora de Sargon (1978)
</div>

<div class="chapter-author">
Dr. Pedro E. Colla
</div>

<hr class="chapter-footer">

</div>

<!-- ============================================================ -->
<!-- FIN PORTADA CAP 15 - SARGON THE OLD BUDDY                 -->
<!-- ============================================================ -->
# CAP 15 Sargon (1978), the old buddy

SARGON I, desarrollado por Dan y Kathe Spracklen en 1978, ganó el torneo de ajedrez para microcomputadoras de la segunda West Coast Computer Faire con cinco victorias en cinco partidas. Escrito en ensamblador Z80 para el Wave-Mate Jupiter III, requería aproximadamente 8 KB de memoria. El libro publicado por sus autores ese mismo año documentó su arquitectura y código fuente completo [1]. Este capítulo se limita a la versión original de 1978.

## Arquitectura

- **Tablero:** *mailbox* de 120 posiciones (10 × 12), con 64 casillas útiles y borde artificial `FF`. Una casilla válida se codifica como $s=21+10r+f$, con $0\leq r,f\leq7$.
- **Generación y legalidad:** `GENMOV`, `MPIECE`, `PATH` e `INCHK`; contemplan enroque, captura al paso y promoción.
- **Gestión de posiciones:** `MOVE` y `UNMOVE` permiten explorar variantes sobre un único tablero.
- **Evaluación:** `POINTS`, `ATTACK`, `PINFND`, `XCHNG` y `LIMIT`.
- **Búsqueda:** `FNDMOV`, `SORTM`, `EVAL` y `ASCEND`.
- **Control y apertura:** `DRIVER` y `BOOK`.

## Estrategia de juego y algoritmos

SARGON utiliza búsqueda minimax con poda alfa-beta y profundidad configurable de uno a seis *plies*. Su estrategia privilegia la conservación y ganancia de material, incorporando control del tablero, desarrollo y seguridad táctica. `SORTM` ordena los candidatos mediante `EVAL`, que aplica cada movimiento, comprueba su legalidad, actualiza las clavadas, evalúa la posición y la restaura. `FNDMOV` explora las variantes en ese orden y selecciona la mejor jugada según las respuestas adversarias. `BOOK` proporciona un repertorio mínimo para la primera jugada.

### Evaluación de material

La tabla histórica `PVALUE` asigna a peón, caballo, alfil, torre, dama y rey, respectivamente:

$$
v=(1,3,3,5,9,10)
$$

La diferencia material, desde la perspectiva de las blancas, es:

$$
M(P)=\sum_p v_p[n_{W,p}(P)-n_{B,p}(P)]
$$

Aquí $n_{c,p}(P)$ es la cantidad de piezas de tipo $p$ del color $c$. El valor 10 del rey es una constante interna y no sustituye el tratamiento especial del mate.

### Evaluación posicional e intercambios

`ATTACK` determina los atacantes y defensores de cada casilla. El control del tablero se puede expresar mediante la diferencia acumulada de ataques:

$$
C(P)=\sum_{s\in B}[A_W(P,s)-A_B(P,s)]
$$

`PINFND` identifica clavadas contra el rey o la dama. `XCHNG`, con ayuda de `NEXTAD`, examina capturas y recapturas sucesivas a partir de los atacantes, defensores y sus valores materiales, estimando pérdidas o ganancias potenciales en una casilla [3]. La técnica es un antecedente de la evaluación estática de intercambios (SEE).

La rutina `POINTS` combina estos términos con el desarrollo $D(P)$ y los ajustes tácticos $X(P)$. `LIMIT` restringe las contribuciones posicionales para evitar que predominen sobre el material:

$$
\begin{aligned}
E(P)={}&M(P)+X(P)\\
&+\operatorname{clip}(C(P)+D(P),-L,L)
\end{aligned}
$$

La fórmula es una síntesis conceptual, no una transcripción exacta del ensamblador. El listado contiene bonificaciones de seis unidades por determinadas condiciones de enroque y penalizaciones de dos unidades relacionadas con el desarrollo, en la escala interna del programa. No se atribuye un valor numérico a $L$ sin evidencia específica.

## Ventajas y limitaciones

**Ventajas:** economía de memoria, arquitectura modular, generación de movimientos con reglas especiales, evaluación interpretable, reconocimiento de clavadas e intercambios y ordenación eficiente de candidatos.

**Limitaciones:** profundidad reducida por los recursos disponibles, efecto horizonte, evaluación posicional relativamente elemental, coeficientes manuales, análisis de intercambios fundamentalmente local y repertorio de aperturas mínimo. No incorpora aprendizaje ni redes neuronales.

## Bibliografía

1. Spracklen, D. y Spracklen, K. (1978). [*Sargon: A Computer Chess Program*](https://openlibrary.org/books/OL4747033M/Sargon_a_computer_chess_program). Hayden Book Company. ISBN 0-8104-5155-4.
2. Computer History Museum. [*Sargon: A Computer Chess Program*](https://www.computerhistory.org/chess/sft-431614f63c4c/).
3. Spracklen, D. y Spracklen, K. (1978). [*An Exchange Evaluator for Computer Chess*](https://www.worldradiohistory.com/Archive-Byte/70s/Byte-1978-11.pdf). BYTE, noviembre.
4. Computer History Museum (1978). [*First Steps in Computer Chess Programming*](https://www.computerhistory.org/chess/doc-431614f6da6d4/). BYTE Publications.
5. Computer History Museum. [*Micros Become Masters*](https://www.computerhistory.org/chess/micros-become-masters/).
6. Forster, B. [*Retro Sargon*](https://github.com/billforsternz/retro-sargon).
7. ChessBase. [*Sargon — A Chess Program from the Past*](https://en.chessbase.com/post/sargon-a-che-program-from-the-past/820).


<!-- ============================================================ -->
<!-- CAP 16 - BELLE                                 -->
<!-- ============================================================ -->

<div class="chapter-cover">

<div class="chapter-number">
CAP 16
</div>

<hr class="chapter-rule">

<h1 class="chapter-title" id="cap16">
Belle "El poder de la fuerza bruta"
</h1>

<div class="chapter-description">
Descripción del problema, la solución de batallas.
</div>

<div class="chapter-image">
<img src="images/CAP16.jpg" alt="Algoritmos genéticos">
</div>

<div class="chapter-quote">
«Estaba construida con componentes comerciales estándar y su único uso militar posible sería arrojarla desde un avión; así tal vez podrías matar a alguien», bromeó Ken Thompson (cocreador de UNIX y diseñador de Belle junto a Joe Condon en Bell Labs) en 1982, cuando la aduana estadounidense confiscó la máquina por considerarla tecnología de exportación restringida
</div>

<div class="chapter-author">
Dr. Pedro E. Colla
</div>

<hr class="chapter-footer">

</div>

<!-- ============================================================ -->
<!-- FIN PORTADA CAP 16 - BELLE, EL PODER DE LA FUERZA BRUTA      -->
<!-- ============================================================ -->
# CAP 16 Belle, el poder de la fuerza bruta

Belle, desarrollada en los Bell Laboratories a partir de finales de la década de 1970, fue una de las primeras computadoras de ajedrez que combinaron la búsqueda convencional con circuitos especializados. Inspirada en la estrategia de fuerza bruta de Chess 4.5, trasladó al hardware las operaciones de mayor costo computacional. Su arquitectura constituyó un antecedente de ChipTest, Deep Thought y Deep Blue [1–4].

## Arquitectura

- **Control:** procesador LSI-11 y unidad de microcódigo de 1K × 64 bits, destinada al control de la búsqueda.
- **Generación:** 64 circuitos combinatorios asociados a las casillas del tablero.
- **Evaluación:** cuatro placas especializadas en la valoración material y posicional.
- **Memoria:** tabla de transposición asociada a una RAM de 1 MB.

## Estrategia de juego y algoritmos

Belle utilizaba minimax con poda alfa-beta y búsqueda de quietud. Su innovación no consistía en modificar sustancialmente estos algoritmos, sino en acelerar su ejecución mediante la especialización del hardware, alcanzando profundidades habituales del orden de ocho *plies*.

### Generación y ordenación de movimientos

Los circuitos generaban movimientos en paralelo y establecían una prioridad física para las capturas: primero la víctima de mayor valor y, entre ellas, el atacante de menor valor. Este criterio, conocido actualmente como MVV-LVA, corresponde al orden lexicográfico descendente de:

$$
K(m)=(v(\mathrm{víctima}),-v(\mathrm{atacante}))
$$

La expresión representa el criterio de prioridad, no una puntuación numérica específica documentada de Belle. La ordenación favorecía los cortes tempranos de alfa-beta.

### Evaluación

La valoración consideraba el material, la estructura de peones, la movilidad y la posición y seguridad del rey según la fase de la partida. La evaluación incremental actualizaba los términos afectados por cada movimiento sin recalcular íntegramente el tablero. La evaluación diferida (*lazy evaluation*) reducía el trabajo cuando una estimación parcial permitía decidir que no era necesario calcular los restantes términos.

### Transposiciones y quietud

La tabla de transposición almacenaba resultados de posiciones previamente examinadas, permitiendo reutilizarlos cuando fueran aplicables a la búsqueda actual.

La búsqueda de quietud extendía selectivamente el análisis de capturas más allá de la profundidad prevista para reducir el efecto horizonte. Belle podía aprovechar su generador especializado y la evaluación incremental para acelerar esta fase. El texto de referencia no aporta documentación primaria suficiente para atribuirle una implementación concreta de *stand-pat* o poda por delta.

## Ventajas y limitaciones

**Ventajas:** elevada velocidad de generación y evaluación, ordenación de capturas integrada en el hardware, mayor profundidad de búsqueda y reutilización de resultados.

**Limitaciones:** costo y escasa flexibilidad del hardware especializado, dependencia de heurísticas predefinidas y persistencia del efecto horizonte. La búsqueda de quietud lo atenúa, pero no garantiza una evaluación exacta.

## Bibliografía

1. George Washington University. [*Chess: Computer Chess Algorithms*](https://www2.seas.gwu.edu/~simhaweb/champalg/chess/chess).
2. Chess Programming Wiki. [*Belle*](https://chessprogramming.org/Belle).
3. Wikipedia. [*Belle (chess machine)*](https://en.wikipedia.org/wiki/Belle_(chess_machine)).
4. IEEE Spectrum. [*In 1983, This Bell Labs Computer Was the First Machine to Become a Chess Master*](https://spectrum.ieee.org/in-1983-this-bell-labs-computer-was-the-first-machine-to-become-a-chess-master).
5. British Computer Society. [*Chess Engines and the Evolution of AI Systems*](https://www.bcs.org/articles-opinion-and-research/chess-engines-and-the-evolution-of-ai-systems/).
6. [*IBM's Deep Blue Chess Grandmaster Chips*](https://www.scribd.com/document/444491656/ARTICULO-1-IBM-S-DEEP-BLUE-CHESS-GRANDMASTER-CHIPS). Copia en Scribd.
7. Giddon, K. [*Computer Chess Endgames*](https://www.kylegiddon.com/computer-chess-endgames/).
8. Chess.com. [*Computers and Chess — A History*](https://www.chess.com/article/view/computers-and-chess---a-history).

<!-- ============================================================ -->
<!-- CAP 17 - Monte Carlo Tree Search                             -->
<!-- ============================================================ -->

<div class="chapter-cover">

<div class="chapter-number">
CAP 17
</div>

<hr class="chapter-rule">

<h1 class="chapter-title" id="cap17">
Monte Carlo Tree Search (MCTS)
</h1>

<div class="chapter-description">
La evaluación Monte Carlo consiste en estimar una posición promediando el resultado de varias continuaciones aleatorias, y puede servir como función de evaluación en las hojas de un árbol min-max
</div>

<div class="chapter-image">
<img src="images/CAP17.jpg" alt="AlphaZero (MCTS)">
</div>

<div class="chapter-quote">
«Incluso si me convierto en el número uno, ya no estoy en la cima. Existe una entidad que no puede ser derrotada» Lee Sedol al anunciar su retiro profesional del Go (noviembre de 2019)
</div>

<div class="chapter-author">
Dr. Pedro E. Colla
</div>

<hr class="chapter-footer">

</div>

<!-- ============================================================ -->
<!-- FIN PORTADA CAP 17 - MCTS                   -->
<!-- ============================================================ -->
# CAP 17 Monte Carlo Tree Search (MCTS)


**Antecedentes:** Monte Carlo Tree Search (MCTS), 2006; AlphaGo, 2015–2016; AlphaGo Zero y AlphaZero, 2017–2018.  
**Autores de referencia:** Rémi Coulom; Levente Kocsis y Csaba Szepesvári; David Silver, Demis Hassabis y colaboradores de DeepMind.  
**Arquitectura de AlphaZero:** Búsqueda Monte Carlo guiada por redes neuronales profundas de política y valor.  
**Método de aprendizaje:** Aprendizaje por refuerzo mediante autojuego.  
**Lenguaje de implementación:** No prescrito por el algoritmo.  
**Plataformas históricas:** Sistemas de computación de alto rendimiento con CPU y aceleradores neuronales TPU.  
**Categoría:** Algoritmo de decisión secuencial basado en exploración selectiva del árbol de estados, estimación estadística de valores y mejora iterativa de políticas.

*Monte Carlo Tree Search*, abreviado **MCTS**, es una familia de algoritmos destinada a resolver problemas de decisión secuencial mediante la construcción progresiva de un árbol de búsqueda.

Su principio consiste en dedicar esfuerzo computacional a las regiones del espacio de decisiones que parecen más prometedoras, sin desarrollar exhaustivamente todas las posibilidades.

En ajedrez, cada nodo representa un estado del juego y cada arista representa una jugada legal que conduce a otro estado.

A diferencia de una búsqueda minimax convencional, MCTS mantiene estadísticas asociadas a las acciones examinadas.

Estas estadísticas permiten combinar dos objetivos:

- **Explotación:** continuar investigando movimientos que parecen producir buenos resultados.
- **Exploración:** asignar recursos a movimientos insuficientemente examinados que podrían resultar mejores.

La combinación de ambos mecanismos determina cómo evoluciona el árbol de búsqueda.

En las implementaciones modernas utilizadas por AlphaZero, la exploración es guiada por las probabilidades proporcionadas por una red neuronal de política y la evaluación de posiciones se realiza mediante una red neuronal de valor.

Ambas funciones se calculan normalmente mediante una única red con dos salidas.

El resultado es un sistema en el que la red orienta la búsqueda y la búsqueda produce decisiones que pueden ser mejores que las obtenidas mediante la red aislada.

Durante el entrenamiento, esa política mejorada se utiliza para entrenar nuevamente la red.

Esta interacción constituye el fundamento de AlphaZero.

Los métodos Monte Carlo utilizan muestreo para estimar magnitudes difíciles de calcular directamente.

Si una variable aleatoria $X$representa un resultado de interés, su esperanza puede aproximarse mediante:

$$E[X]\approx\frac{1}{n}\sum_{i=1}^{n}X_i$$

Bajo condiciones estadísticas apropiadas, el estimador converge a la esperanza al aumentar el número de muestras.

En juegos, una aplicación temprana consistía en simular partidas desde una posición y utilizar sus resultados para estimar la calidad de las decisiones.

Sin embargo, MCTS no exige que todas las simulaciones lleguen hasta el final de una partida.

## Algoritmos UCB y UCT

En 2002, Auer, Cesa-Bianchi y Fischer formalizaron resultados importantes para estrategias de selección mediante límites superiores de confianza.

Posteriormente, Kocsis y Szepesvári presentaron UCT, *Upper Confidence Bounds applied to Trees*, en 2006.

UCT adapta el problema de los *multi-armed bandits* a la selección progresiva de acciones dentro de un árbol.

Durante el mismo período, Rémi Coulom desarrolló métodos Monte Carlo para planificación y juegos, contribuyendo al surgimiento de MCTS moderno.

## AlphaGo

AlphaGo integró búsqueda Monte Carlo con redes neuronales profundas.

El sistema combinaba estimaciones neuronales con búsqueda para seleccionar movimientos.

En marzo de 2016, AlphaGo derrotó a Lee Sedol por cuatro partidas a una.

Este acontecimiento mostró que una combinación de aprendizaje profundo y búsqueda selectiva podía alcanzar un nivel extraordinario en Go, juego donde los métodos tradicionales de búsqueda exhaustiva habían encontrado dificultades importantes.

## AlphaGo Zero

AlphaGo Zero eliminó la necesidad de utilizar partidas humanas como fuente inicial de aprendizaje.

El sistema aprendía mediante autojuego, utilizando las reglas del juego y una red neuronal inicialmente no entrenada.

La búsqueda MCTS generaba políticas mejoradas que después eran utilizadas para actualizar la red.

## AlphaZero

En diciembre de 2017, DeepMind presentó AlphaZero, una generalización del enfoque para ajedrez, shogi y Go.

El artículo definitivo fue publicado en *Science* en diciembre de 2018.

AlphaZero utilizaba un mismo esquema general:

1. Una representación del estado.
2. Una red neuronal de política y valor.
3. Una búsqueda MCTS guiada mediante PUCT.
4. Autojuego para generar datos.
5. Entrenamiento para mejorar la red.
6. Repetición del ciclo.

En el experimento publicado, AlphaZero alcanzó un nivel competitivo superior al de los motores de referencia utilizados bajo las condiciones de evaluación especificadas.

Esto no implica que una búsqueda MCTS sea universalmente superior a alfa-beta ni que cualquier implementación de AlphaZero supere a Stockfish.

Los resultados dependen de redes, presupuesto, hardware y metodología experimental.

## El hito 

<div align="center" style="break-inside: avoid;">
  <img src="images/alphago-sedol.jpg" alt="alphago vs. Sedol" style="width: 400px; height: 300px; object-fit: contain;">
</div>

El hito de AlphaGo ocurrió 2016, contra Lee Sedol y no fue en Ajedrez sino en Go,
un juego considerado por muchos aún mas dificil que el Ajedrez. AlphaZero apareció posteriormente, en 2017.

La distinción histórica puede resumirse así:

| Año | Sistema | Acontecimiento |
|---|---|---|
| 1997 | Deep Blue | Derrota a Garry Kasparov |
| 2006 | UCT/MCTS | Formalización moderna de búsqueda Monte Carlo en árboles |
| 2016 | AlphaGo | Derrota a Lee Sedol |
| 2017 | AlphaGo Zero | Aprendizaje mediante autojuego sin partidas humanas iniciales |
| 2017–2018 | AlphaZero | Extensión del método a ajedrez, shogi y Go |

Kasparov también comentó favorablemente los resultados de AlphaZero y su capacidad para producir estilos de juego y análisis que resultaban interesantes para los ajedrecistas humanos.

## Formulación matemática del ajedrez como proceso de decisión

Sea:

$S$ el conjunto de estados posibles del juego.

Un estado debe contener información suficiente para determinar sus movimientos legales y resultados.

En ajedrez, esto incluye:

$s=(B,c,R,EP,H, H)$

donde:

- $B$: disposición de las piezas.
- $c$: bando al turno.
- $R$: derechos de enroque.
- $EP$: condición de captura al paso.
- $H$: contador de medias jugadas.
- $H$: información histórica necesaria para reglas como repetición.

La función $A(s)$ devuelve el conjunto de acciones legales.

La transición $s'=T(s,a)$ es determinista.

No existe incertidumbre sobre qué posición resulta de una jugada, la incertidumbre aparece en las decisiones futuras de los jugadores y en las estimaciones incompletas de la calidad de las posiciones.

Para una posición terminal:

$z\in\{-1,0,+1\}$


donde:

- $+1$: victoria del jugador considerado.
- $0$: tablas.
- $-1$: derrota.

La perspectiva debe establecerse explícitamente.

En una implementación simétrica, el resultado normalmente se expresa desde el punto de vista del jugador al turno.

Cuando el turno cambia, también cambia el signo del resultado:

$z_{\text{oponente}}=-z_{\text{jugador}}$

Esta convención es esencial para actualizar correctamente el árbol.

## Política y función de valor

AlphaZero utiliza dos funciones neuronales.

La política proporciona una distribución de probabilidad sobre movimientos $p_\theta(a\mid s)$ debe satisfacer:


$p_\theta(a\mid s)\geq0$

y:

$\sum_{a\in A(s)}p_\theta(a\mid s)=1$

El valor representa la preferencia inicial de la red por cada acción.

No es la probabilidad de victoria después de esa jugada.

Por ejemplo:

$P(e2e4)=0.35$

significa que la red asigna un 35 % de su distribución de política a esa jugada dentro del conjunto considerado.

La función de valor estima el resultado esperado:

$v_\theta(s)\in[-1,1]$

Una interpretación típica es:

$v_\theta(s)\approxP(\text{victoria}\mid s)-P(\text{derrota}\mid s)$

Las tablas contribuyen con valor cero.

Por ejemplo:

$v_\theta(s)=0.40$

indica una expectativa favorable al jugador cuya perspectiva utiliza la red.

No corresponde interpretar este número como 40 centipeones.

La red produce:

$f_\theta(s)=(p_\theta(s),v_\theta(s))$

Es decir, una sola inferencia entrega:

- Un vector de probabilidades de política.
- Una estimación escalar del valor.

En arquitecturas con salida WDL, la red puede producir probabilidades de victoria, tablas y derrota, que después se transforman en un valor compatible con MCTS.

## Arquitectura neuronal

AlphaZero utilizaba una red profunda con arquitectura residual.

Su estructura conceptual comprende:

1. Codificación del estado mediante planos de características.
2. Transformaciones convolucionales.
3. Bloques residuales.
4. Cabeza de política.
5. Cabeza de valor.

Un bloque residual puede expresarse:

$h_{k+1}=h_k+F(h_k;W_k)$

donde $F$ representa una transformación neuronal.

La conexión residual facilita el entrenamiento de redes profundas.

Una posición de ajedrez no siempre puede interpretarse correctamente utilizando únicamente las piezas ocupantes.

Los derechos de enroque, la captura al paso, el contador de cincuenta movimientos y la historia de repeticiones pueden cambiar la legalidad o el valor de una posición.

Por eso, las representaciones neuronales de esta familia pueden incorporar información histórica.

Una FEN aislada no siempre representa toda la información histórica necesaria para reproducir exactamente la entrada de una red, esta distinción es especialmente importante para cachés y tablas de transposición.

## Estructura fundamental de MCTS

El árbol está compuesto por posiciones y acciones.

Una arista $(s,a)$ conecta el estado $s$ con $s'=T(s,a)$

En MCTS guiado por redes neuronales, cada arista mantiene cuatro estadísticas fundamentales:

$\boxed{P(s,a),N(s,a),W(s,a),Q(s,a)}$

Estas son las cantidades que permiten tomar decisiones.

El Prior de política

$P(s,a)=p_\theta(a\mid s)$

Representa la probabilidad inicial asignada por la red.

Es calculada durante la expansión.

No cambia por el mero hecho de visitar repetidamente la arista.

Puede modificarse experimentalmente mediante mecanismos de exploración, como ruido de Dirichlet en la raíz durante autojuego.

El número de visitas

$N(s,a)\in N_0$

Cuenta cuántas simulaciones recorrieron una arista.

Cada simulación completada que atraviesa la arista incrementa su contador.

$N_{\mathrm{nuevo}}(s,a)=N_{\mathrm{anterior}}(s,a)+1$

El valor acumulado W

$W(s,a)=\sum_{i=1}^{N(s,a)}z_i$

Cada $z_i$es el valor retropropagado correspondiente a esa arista.

Puede provenir de:

- Una evaluación neuronal de hoja.
- Un resultado terminal exacto.
- Una estimación producida por otro mecanismo de evaluación.

Todos los valores deben expresarse desde una perspectiva consistente.

El valor medio para aristas visitadas:

$Q(s,a)=\frac{W(s,a)}{N(s,a)}$

Cuando:

$N(s,a)=0$

la media no está matemáticamente definida.

Las implementaciones utilizan convenciones de inicialización, valores de primera visita o mecanismos como FPU (*First Play Urgency*).

No debe interpretarse un $Q=0$inicial como una estimación empírica obtenida de simulaciones.

Bono de exploración

La búsqueda necesita favorecer movimientos prometedores que no hayan sido examinados suficientemente.

PUCT introduce:

$U(s,a)=c_{\mathrm{puct}}P(s,a)\frac{\sqrt{\sum_bN(s,b)}}{1+N(s,a)}$

donde $c_{\mathrm{puct}}$ regula el peso de la exploración.

La regla PUCT en cada nodo se selecciona:

$\boxed{a^*=\arg\max_a\left[Q(s,a)+U(s,a)\right]}$

La regla combina explotación y exploración.

El término $Q$ favorece movimientos que han demostrado buenos resultados.

El término $U$ favorece movimientos con alta probabilidad previa y pocas visitas relativas.

Supongamos tres movimientos:

| Jugada | P | N | W | Q |
|---|---:|---:|---:|---:|
| A | 0.50 | 40 | 20 | 0.50 |
| B | 0.30 | 10 | 7 | 0.70 |
| C | 0.20 | 0 | 0 | Sin visitas |

El total de visitas es:

$N_{\mathrm{total}}=50$

Tomando:

$c_{\mathrm{puct}}=1.5$

obtenemos:

$U_A=1.5(0.5)\frac{\sqrt{50}}{41}\approx0.129$

$U_B=1.5(0.3)\frac{\sqrt{50}}{11}\approx0.289$

$U_C=1.5(0.2)\sqrt{50}\approx2.121$

Si se adopta provisionalmente $Q_C=0$:

$Q_A+U_A=0.629$

$Q_B+U_B=0.989$

$Q_C+U_C=2.121$

Por tanto, la siguiente simulación seleccionaría C.

Esto no significa que C sea la mejor jugada.

Significa que, según PUCT, merece exploración adicional.

Después de examinarla, sus estadísticas cambiarán y el algoritmo volverá a seleccionar entre todos los movimientos.

## Las cuatro fases de una simulación MCTS

Cada simulación MCTS comprende cuatro fases:

1. Selección.
2. Expansión.
3. Evaluación.
4. Retropropagación.

La variante AlphaZero sustituye normalmente las simulaciones aleatorias completas de MCTS clásico por evaluación neuronal de las hojas.

La simulación comienza en la raíz actual.

En cada nodo expandido aplica PUCT.

Supongamos:

```text id="5vb4zl"
                s0
              /    \
             A      B
            /        \
           s1         s2
          /  \
         C    D
        /
       s3
```

Si PUCT selecciona A en $s_0$y C en $s_1$, la simulación recorre:

$s_0\rightarrow s_1\rightarrow s_3$

No comienza directamente en $s_1$ni elige arbitrariamente una hoja.

Cada nueva simulación vuelve a recorrer el árbol desde la raíz actual.

Esto es importante porque las estadísticas cambiaron durante la simulación anterior.

Cuando se encuentra un estado nuevo no terminal:

$s_L$

se consulta la red:

$(p,v)=f_\theta(s_L)$

La distribución de política se restringe a movimientos legales y se normaliza.

Se crean las estadísticas asociadas a sus acciones:

$P(s_L,a)=p(a\mid s_L)$

$N(s_L,a)=0$

$W(s_L,a)=0$

Los valores $Q$ todavía no contienen evidencia de visitas.

En una implementación eficiente, no es necesario crear inmediatamente objetos completos para todas las posiciones hijas.

Puede almacenarse solamente la lista de aristas disponibles y construir los nodos hijos bajo demanda.

La red devuelve:

$v_\theta(s_L)$

Este valor estima el resultado desde la perspectiva del jugador correspondiente.

No es necesario simular una partida completa hasta jaque mate para producirlo.

Si el nodo es terminal, se utiliza el resultado exacto:

$v(s_L)=z$

El valor obtenido se propaga por las aristas recorridas.

Para cada arista:

$N\leftarrow N+1$

$W\leftarrow W+v_{\mathrm{arista}}$

$Q\leftarrow W/N$

En un juego de suma cero, la perspectiva cambia al retroceder un ply.

Por ejemplo, si el valor de hoja es:

$v_{\mathrm{hoja}}=+0.6$

desde el punto de vista de quien mueve en esa hoja, la arista que conduce a esa hoja recibe $-0.6$ desde la perspectiva del jugador que eligió la jugada anterior. Al retroceder otro nivel, el signo vuelve a invertirse.

## Diferencia entre evaluación de hoja y resultado final

Un aspecto fundamental es que una simulación no equivale a una partida completa.

Una simulación puede terminar en una posición intermedia y utilizar $v_\theta(s)$ como estimación.

El árbol no necesita conocer todavía el resultado final de esa variante.

Después de múltiples simulaciones, las medias $Q$representan agregaciones de valores de distintas hojas alcanzadas.

Esto constituye una forma de aproximación del valor de las acciones.

Sin embargo, dichas estimaciones pueden contener errores sistemáticos de la red.

Aumentar el número de simulaciones no garantiza eliminar el sesgo del evaluador.

## Diferencia con MCTS clásico

En MCTS clásico, la fase de evaluación podía consistir en una partida simulada mediante una política relativamente simple.

El resultado terminal alimentaba el backup.

En AlphaZero:

$\text{Evaluación de hoja}\approxv_\theta(s)$

Esta sustitución reduce la necesidad de ejecutar partidas aleatorias completas.

La red también orienta las decisiones antes de conocer valores empíricos.

Por tanto, AlphaZero combina dos mecanismos:

- Política neuronal que guía la exploración.
- Valor neuronal que estima el resultado de hojas.

La búsqueda modifica dinámicamente las prioridades mediante las estadísticas acumuladas.

## Crecimiento selectivo del árbol

Una propiedad central de MCTS es que el árbol crece de manera irregular.

Una representación conceptual:

```text id="7o583s"
                      raíz
                /       |       \
               A        B        C
              / \       |
             D   E      F
            /
           G
          / \
         H   I
```

La rama A puede recibir muchas más simulaciones que C.

No existe obligación de expandir uniformemente todas las ramas hasta una profundidad determinada.

La profundidad alcanzada es una consecuencia del proceso de selección, no necesariamente un parámetro fijo.

En posiciones tácticas, una rama puede concentrar numerosas simulaciones y alcanzar gran profundidad.

En posiciones estratégicas, el esfuerzo puede distribuirse entre varias alternativas.

## Política final de juego

Después de ejecutar un presupuesto de simulaciones, AlphaZero obtiene los contadores de visitas de la raíz.

La política mejorada se define como:

$
\boxed{
\pi(a\mid s)=
\frac{N(s,a)^{1/\tau}}
{\sum_bN(s,b)^{1/\tau}}
}
$

donde $\tau$es la temperatura.

Con una temperatura relativamente alta, la política conserva diversidad.

Esto resulta útil durante el autojuego para explorar diferentes variantes.

Cuando:

$\tau\rightarrow0$

la política concentra prácticamente toda la probabilidad en la jugada con mayor número de visitas.

Durante evaluación competitiva, el AlphaZero publicado seleccionaba la jugada de mayor número de visitas.

Una media $Q$alta después de una única visita puede ser poco fiable.

En cambio, una jugada que ha recibido muchas visitas ha sido seleccionada repetidamente por el equilibrio dinámico de PUCT.

Por ello, la distribución de visitas funciona como una aproximación de la política mejorada por la búsqueda.

No obstante, tampoco constituye una garantía matemática de optimalidad bajo presupuesto finito.

## Entrenamiento de AlphaZero

Durante el autojuego se generan registros:

$(s_t,\pi_t,z_t)$

donde:

- $s_t$: estado.
- $\pi_t$: política producida por MCTS.
- $z_t$: resultado final de la partida desde la perspectiva apropiada.

La red aprende a aproximar:

$p_\theta(s_t)\approx\pi_t$

La pérdida de política es:

$L_{\mathrm{policy}}=-\sum_a\pi_t(a)\log p_\theta(a\mid s_t)$

La red aprende a estimar el resultado:

$v_\theta(s_t)\approx z_t$

Con error cuadrático:

$L_{\mathrm{value}}=(z_t-v_\theta(s_t))^2$

Una formulación habitual es:

$
\boxed{
L(\theta)=
(z-v_\theta(s))^2
-\pi^\top\log p_\theta(s)
+c\|\theta\|_2^2
}
$

El último término regulariza los parámetros de la red.

La búsqueda produce una política mejorada; el entrenamiento intenta incorporarla a la red.

## Aprendizaje mediante mejora iterativa

El ciclo completo es:

```text id="28rvte"
       RED NEURONAL ACTUAL
                |
                v
         AUTOJUEGO + MCTS
                |
                v
         (posición, π, z)
                |
                v
          REPLAY BUFFER
                |
                v
       ENTRENAMIENTO DE RED
                |
                v
          NUEVOS PESOS
                |
                +----> nuevo autojuego
```

Este procedimiento se relaciona con la iteración generalizada de políticas.

La red representa una política y función de valor aproximadas.

MCTS mejora temporalmente la política para los estados visitados.

El entrenamiento intenta convertir esa mejora local en conocimiento generalizable.

## Relación con Bellman

La ecuación de Bellman para un juego de suma cero puede expresarse:

$$V^*(s)=\max_{a\in A(s)}\left[-V^*(T(s,a))\right]$$

AlphaZero no resuelve exactamente esta ecuación.

La búsqueda MCTS aproxima el valor de acciones mediante simulaciones y evaluaciones neuronales.

La red, a su vez, aprende a aproximar los resultados producidos durante el proceso de entrenamiento.

La relación puede describirse mediante:

$$
\theta_k
\longrightarrow
\text{MCTS}_{\theta_k}
\longrightarrow
 D_k
\longrightarrow
\theta_{k+1}
$$

No existe una garantía general de que la secuencia converja al equilibrio perfecto del ajedrez con recursos finitos, redes aproximadoras y entrenamiento estocástico.

## Arquitectura de almacenamiento

El almacenamiento es una de las diferencias prácticas más importantes entre MCTS y alfa-beta.

En alfa-beta clásico, el camino activo requiere una memoria aproximadamente proporcional a la profundidad.

MCTS necesita conservar estadísticas de numerosas alternativas entre simulaciones.

Por tanto, la memoria no depende solamente de la profundidad alcanzada.

Depende fundamentalmente de la cantidad de nodos y aristas mantenidos.

Es necesario distinguir tres niveles de almacenamiento:

1. Estado de la posición.
2. Estadísticas del árbol de búsqueda.
3. Parámetros y datos de entrenamiento neuronal.

Cada nivel tiene propiedades y ciclos de vida diferentes.

## Almacenamiento de la posición

Un nodo representa un estado del juego.

El estado puede incluir:

```text id="phdfbz"
Position
    piezas
    turno
    derechos de enroque
    captura al paso
    contador de medias jugadas
    información de repetición
    clave hash
    datos reversibles
```

Una representación mediante bitboards puede utilizar varias palabras de 64 bits.

La posición también puede representarse mediante una estructura mailbox o un arreglo de casillas.

El algoritmo MCTS no exige una representación específica.

Hay dos estrategias principales.

* **Almacenamiento completo**

Cada nodo conserva una posición independiente.

Ventaja: acceso rápido y sencillo.

Desventaja: mayor consumo de memoria.

* **Reconstrucción mediante movimientos**

El árbol conserva movimientos y estadísticas.

La posición se reconstruye a partir de la raíz aplicando las jugadas del camino.

Ventaja: evita duplicar estados completos.

Desventaja: aumenta el costo de reconstrucción y requiere gestionar cuidadosamente los datos históricos.

Una implementación puede combinar ambas estrategias y conservar posiciones completas solamente en determinados nodos.

## Almacenamiento de nodos y aristas

Las estadísticas principales de AlphaZero son conceptualmente propiedades de las aristas.

Una estructura posible es:

```text id="fxyn6u"
Node
    position_key
    state
    expanded
    terminal
    edges[]
    visit_count
```

Y cada arista:

```text id="fcxqzv"
Edge
    move
    prior P
    visits N
    value_sum W
    child_index
```

El valor $Q=W/N$ puede calcularse bajo demanda no es obligatorio almacenarlo independientemente.

El bono $U$ tampoco necesita almacenarse: se calcula durante la selección, una posición puede alcanzarse mediante varias secuencias diferentes de movimientos.

Las estadísticas $P,N,W,Q$ describen decisiones tomadas desde un estado.

Si dos caminos alcanzan el mismo estado, no necesariamente resulta correcto fusionar indiscriminadamente todas las estadísticas de las aristas que conducen a él.

El nodo puede representar el estado.

Las aristas representan decisiones específicas de sus respectivos padres.

Esta separación facilita la implementación de transposiciones sin confundir el valor del estado con el historial de selección de una acción.

## Modelo de memoria detallado

Sea:

- $n$ : número de nodos almacenados.
- $e$ : número de aristas almacenadas.
- $S_N$ : tamaño de cada nodo.
- $S_E$ : tamaño de cada arista.
- $M_{\mathrm{otros}}$ : memoria auxiliar.

El consumo aproximado es:

$$\boxed{M=nS_N+eS_E+M_{\mathrm{otros}}}$$

La memoria auxiliar incluye:

- Raíz y estructuras de control.
- Pilas de simulación.
- Acumuladores de inferencia.
- Cachés de posición.
- Reservas del asignador.
- Sincronización entre hilos.

Una estructura C++ hipotética podría ser:

```cpp
struct Edge {
    uint32_t child;
    uint32_t visits;
    float value_sum;
    float prior;
    uint16_t move;
    uint16_t flags;
};

struct Node {
    uint64_t position_key;
    uint32_t first_edge;
    uint16_t edge_count;
    uint16_t flags;
    uint32_t visits;
    uint32_t reserved;
};
```

En una disposición típica sin padding adicional, estas estructuras podrían ocupar aproximadamente:

$$S_E=20\text{ bytes}$$

$$S_N=24\text{ bytes}$$

Los tamaños deben confirmarse con `sizeof` en el compilador y plataforma elegidos.

La estructura no representa el código exacto del AlphaZero original.

Es un ejemplo de diseño compacto.

Supongamos:

$n=100000$

$e=250000$

Entonces:

$M_N=100000(24)=2.4\text{ MB}$

$M_E=250000(20)=5\text{ MB}$

La memoria estructural aproximada sería:

$M\approx7.4\text{ MB}$

sin contar posiciones completas, alineación adicional, índices, cachés ni memoria neuronal.

Si cada nodo conserva además una posición de 128 bytes:

$$M_{\mathrm{posiciones}}=12.8\text{ MB}$$

La diferencia es significativa.

En sistemas embebidos, puede determinar si la implementación resulta viable.

## Almacenamiento perezoso de hijos

Una optimización fundamental consiste en no construir todos los nodos hijos durante la expansión.

Cuando se expande una posición, la red proporciona probabilidades para todas las jugadas legales.

Es posible almacenar solamente:

$P(s,a)$

junto con el movimiento y estadísticas iniciales.

El nodo hijo completo se crea solamente cuando una simulación selecciona esa arista.

Ejemplo:

```text id="kvg0ym"
Nodo raíz expandido
    e2e4: P=0.35, N=0, child=null
    d2d4: P=0.30, N=0, child=null
    g1f3: P=0.20, N=0, child=null
    c2c4: P=0.15, N=0, child=null
```

Después de seleccionar `e2e4`:

```text id="y5qoa1"
e2e4:
    P=0.35
    N=1
    child=Node(42)
```

Los restantes hijos continúan sin materializarse.

Esta técnica reduce la memoria asignada a posiciones que todavía no fueron examinadas.

Debe distinguirse entre:

- Arista disponible.
- Arista visitada.
- Nodo hijo materializado.
- Nodo hijo expandido.

Estos cuatro conceptos no son equivalentes.

## Visitas de nodo versus visitas de aristas

Un error habitual consiste en suponer que $N(s)=\sum_aN(s,a)$ siempre representa el número total de veces que el nodo fue alcanzado, pero esto depende de la convención de implementación.

Un nodo puede haber sido alcanzado y evaluado durante su primera expansión sin que ninguna de sus aristas salientes haya sido recorrida.

Por ejemplo:

$$N_{\mathrm{nodo}}(s)=1$$

mientras:

$$\sum_aN(s,a)=0$$

Esto no constituye necesariamente un error.

El contador del nodo registra llegadas o evaluaciones.

Los contadores de aristas registran elecciones de acciones salientes.

Es fundamental documentar qué significa cada contador, especialmente para calcular el denominador del bono PUCT.

## Inicialización de un nodo

Supongamos que una posición nueva tiene tres movimientos legales.

La red devuelve:

$$P=(0.50,0.30,0.20)$$

El nodo se expande creando tres aristas:

$$N_i=0$$

$$W_{i}=0$$

El sistema debe establecer cómo seleccionar su primer movimiento en una futura visita.

Con la expresión PUCT básica:

$$U_i=cP_i\frac{\sqrt{N_{\mathrm{total}}}}{1+N_i}$$

si:

$$N_{\mathrm{total}}=0$$

todos los bonos resultan cero.

Las implementaciones deben adoptar una convención.

Entre las alternativas se encuentran:

- Utilizar el contador de visitas del nodo.
- Incorporar un desplazamiento en el total.
- Inicializar mediante prioridades de política.
- Aplicar FPU.
- Resolver empates explícitamente.

No existe una única política obligatoria para todos los motores MCTS.

## Almacenamiento de Q: explícito o derivado

Por definición:

$$Q=\frac WN$$

Almacenar simultáneamente $W$, $N$ y $Q$ introduce redundancia.

Ventajas:

- Menor redundancia.
- Actualización directa.
- Mayor consistencia.
- Posibilidad de recalcular Q.

Desventaja:

- Requiere una división durante la consulta.

La media puede actualizarse incrementalmente:

$$Q_{n+1}=Q_n+\frac{v-Q_n}{n+1}$$

Ventaja:

- Consulta directa de Q.
- No requiere almacenar W.

Desventaja:

- Acumulación de errores de redondeo.
- Mayor cuidado en concurrencia.
- Posibles diferencias numéricas según el orden de actualizaciones.

Ventaja:

- Consulta rápida.
- Facilita ciertos esquemas de concurrencia.

Desventaja:

- Más memoria.
- Necesidad de mantener consistencia entre tres campos.

Para una implementación compacta monohilo, almacenar $W$ y $N$ suele ser una solución razonable.

## Arenas de memoria

Una estrategia eficiente consiste en reservar nodos dentro de un arreglo o arena.

En vez de solicitar memoria individualmente para cada nodo:

```cpp
Node* n = new Node();
```

se utiliza un arreglo:

```cpp
Node nodes[MAX_NODES];
```

Los nodos se identifican mediante índices enteros.

Por ejemplo:

```text id="4f740d"
root = 0
child_A = 12
child_B = 37
```

- Menor fragmentación.
- Reserva predecible.
- Mejor localidad de memoria.
- Menor costo de asignación.
- Facilita la implementación embebida.
- Capacidad máxima fija, si no se permite crecimiento.
- Necesidad de gestionar índices libres.
- Problemas al compactar o reutilizar nodos.
- Posibilidad de agotamiento durante una búsqueda.

Los índices permiten reducir tamaños.

Si:

$$MAX_NODES<2^{16}$$

un índice de 16 bits puede representar cualquier nodo.

Para capacidades mayores pueden utilizarse índices de 32 bits.

Los punteros de 64 bits requieren ocho bytes por referencia.

En árboles grandes, esta diferencia puede resultar importante.

## Reutilización de memoria mediante pools

Un pool administra un conjunto de nodos reutilizables.

Cuando una rama deja de resultar relevante, sus nodos pueden volver a una lista libre.

Conceptualmente:

```text id="owg0ag"
Pool:
    usados
    libres
    capacidad
```

La asignación extrae un nodo libre.

La liberación devuelve su índice al pool.

Esto evita realizar numerosas llamadas al asignador general del sistema.

Sin embargo, el mecanismo debe evitar referencias colgantes.

Si una arista conserva el índice de un nodo liberado y dicho índice es reutilizado, podría apuntar a una posición completamente diferente.

Se requieren invariantes estrictas de propiedad y validez de referencias.

## Reutilización del árbol después de una jugada real

Supongamos que MCTS ha investigado:

```text id="tjzd92"
             raíz
          /    |    \
         A     B     C
        / \
       D   E
      /
     F
```

Si el motor elige A, la posición resultante pasa a ser la nueva raíz.

El árbol puede transformarse conceptualmente en:

```text id="d9ck82"
        nueva raíz
           / \
          D   E
         /
        F
```

Las ramas B y C dejan de ser relevantes para el juego actual.

Esto permite conservar el trabajo de búsqueda ya realizado bajo A.

- Se conservan estadísticas previas.
- Disminuye la cantidad de inferencias repetidas.
- Se puede continuar profundizando un subárbol conocido.
- Mejora la eficiencia durante partidas consecutivas.

La reutilización requiere verificar:

- Identidad de la posición.
- Bando al turno.
- Derechos de enroque.
- Captura al paso.
- Información relevante de repeticiones.
- Contador de cincuenta movimientos.
- Compatibilidad con la red neuronal utilizada.

Si cambia la red neuronal o su representación de entradas, las estadísticas anteriores pueden dejar de corresponder al mismo evaluador.

La operación de cambiar la raíz no libera automáticamente la memoria de sus antiguos hermanos.

Debe existir una política explícita:

- Liberación recursiva.
- Recolección de nodos accesibles.
- Compactación.
- Reinicio de arena.
- Reutilización mediante pool.

## Estrategias de descarte del árbol

Existen varias alternativas.

Ventajas:

- Implementación simple.
- Estado limpio.
- Ausencia de referencias antiguas.

Desventajas:

- Pierde información de búsqueda.
- Repite inferencias.
- Aumenta el costo de decisiones posteriores.

Ventajas:

- Reutiliza información.
- Controla el crecimiento.
- Mantiene continuidad durante una partida.

Desventajas:

- Requiere gestión de memoria.
- Puede complicarse si existen transposiciones compartidas.

Ventajas:

- Posibilidad de reutilizar resultados en muchas posiciones.
- Mayor persistencia de información.

Desventajas:

- Consumo creciente.
- Gestión compleja de referencias.
- Riesgo de mezclar estadísticas incompatibles.
- Problemas de antigüedad de red y contexto.

La tercera alternativa no constituye un requisito del AlphaZero original.

## Transposiciones

Dos secuencias de jugadas pueden conducir a una misma posición.

Si:

$$T(s,a_{1},a_{2})=T(s,b_{1},b_{2})$

puede existir una transposición.

En un árbol puro, ambas secuencias generan nodos independientes.

En una implementación con transposiciones, ambos caminos pueden referirse a un mismo nodo de estado.

Esto transforma conceptualmente el árbol en un grafo dirigido.

Una tabla hash  puede almacenar:

$$H(K(s))\rightarrow \text{índice de nodo}$$

La clave debe identificar suficientemente el estado.

No basta necesariamente con un hash de la disposición de piezas.

Supongamos que dos padres distintos conducen al mismo nodo.

Las estadísticas de selección:

$$N(s,a),W(s,a),P(s,a)$$

están asociadas a la decisión desde el padre.

No corresponde necesariamente combinar sus contadores de visitas de manera indiscriminada.

Una política prudente es compartir información invariante del estado y conservar separadas las estadísticas de sus aristas de entrada.

Compartir también los resultados de búsqueda requiere una definición matemática más cuidadosa.

En ajedrez, dos tableros visualmente iguales pueden representar estados diferentes debido a la repetición de posiciones o al contador de cincuenta movimientos.

Además, algunas redes utilizan una secuencia de estados anteriores.

Por tanto:

$$K(B)\neq K(s_{\mathrm{completo}})$$

Una clave que solamente codifique las piezas puede producir reutilizaciones incorrectas.

## Caché neuronal

MCTS puede evaluar repetidamente posiciones equivalentes.

Una caché de inferencia puede almacenar:

$$K(s,\theta)\rightarrow(p_\theta(s),v_\theta(s))$$

donde la clave identifica el estado y la versión de la red.

Ventajas

- Evita inferencias repetidas.
- Reduce consumo computacional.
- Acelera la exploración de transposiciones.

Desventajas

- Requiere memoria adicional.
- Puede introducir datos obsoletos si cambian los pesos.
- Necesita una clave compatible con el historial neuronal.
- Exige una política de reemplazo.

La caché almacena resultados de la red.

El árbol almacena resultados de la búsqueda.

No deben confundirse.

La red produce:

$$(p,v)$$

MCTS produce:

$$(N,W,Q,\pi)$$

Estos datos tienen significados y ciclos de vida diferentes.

## Memoria durante inferencia

La red neuronal requiere memoria para:

- Parámetros.
- Activaciones.
- Tensores intermedios.
- Entradas codificadas.
- Buffers de ejecución.
- Resultados de inferencia.

El consumo total de un motor puede expresarse:

$$
M_{\mathrm{total}}=
M_{\mathrm{red}}
+
M_{\mathrm{árbol}}
+
M_{\mathrm{inferencia}}
+
M_{\mathrm{caché}}
+
M_{\mathrm{auxiliar}}
$$

Una red grande puede consumir mucha más memoria que el árbol.

En otros casos, una búsqueda prolongada puede provocar que el árbol sea el principal consumidor.

La relación depende de la arquitectura de red, tamaño de lote y política de almacenamiento.

## Batching

Los aceleradores neuronales suelen procesar mejor lotes de posiciones que evaluaciones individuales.

Si el motor reúne $B$hojas para inferencia:

$$\{s_1,\ldots,s_B\}$$

puede ejecutar:

$$\{(p_i,v_i)\}_{i=1}^{B}=f_\theta(\{s_i\})$$

El batching mejora potencialmente el rendimiento total de inferencia.

Sin embargo, introduce necesidades adicionales de almacenamiento:

- Cola de hojas pendientes.
- Estados de simulaciones suspendidas.
- Buffers de entrada.
- Resultados por posición.
- Identificadores de solicitudes.

En una implementación monohilo estrictamente secuencial, cada simulación puede evaluarse inmediatamente.

En una implementación paralela, varias simulaciones pueden alcanzar hojas diferentes y requerir coordinación.

## Virtual Loss

Cuando varios hilos recorren el árbol, podrían seleccionar simultáneamente la misma rama.

Virtual loss introduce temporalmente una penalización para reducir esa concentración.

Conceptualmente:

$$N'(s,a)=N(s,a)+v_N$$

$$W'(s,a)=W(s,a)-v_W$$

donde $v_N$ y $v_W$ representan ajustes temporales.

Después de completar la inferencia, las contribuciones virtuales se retiran y se aplican los resultados reales.

El mecanismo exacto depende de la implementación.

Requiere sincronización y una gestión correcta de cancelaciones y errores.

## Almacenamiento persistente y memoria de entrenamiento

Es fundamental distinguir dos formas de memoria.

Contiene:

$$P,N,W,Q$$

y estructuras asociadas.

Su finalidad es elegir una jugada.

Puede descartarse después de una decisión o partida.

La memoria de entrenamiento contiene ejemplos:

$$(s,\pi,z)$$

Su finalidad es actualizar los parámetros neuronales.

Normalmente se conserva en un buffer o repositorio de entrenamiento.

El cambio permanente de comportamiento se produce al modificar:

$$\theta$$

No por el simple hecho de conservar indefinidamente las estadísticas de un árbol.

El replay buffer de entrenamiento contiene ejemplos generados durante autojuego.

Conceptualmente:

```text id="qzxntf"
TrainingSample
    encoded_state
    policy_target
    game_result
    metadata
```

Si se almacenan políticas densas, cada ejemplo puede ocupar mucho espacio.

Para una política "*densa*" con $A$ acciones posibles y valores float32:

$$M_\pi=4A$$

Si:

$A=4672$

entonces:

$$M_\pi=18688\text{ bytes}$$

por ejemplo.

Este tamaño corresponde solamente al vector de política.

En una posición de ajedrez, el número de movimientos legales suele ser mucho menor que la dimensión total de la política.

Puede almacenarse:

```text id="qup9mt"
[(move_index, visit_count), ...]
```

El objetivo se reconstruye mediante:

$$\pi_i=\frac{N_i}{\sum_jN_j}$$

Este esquema puede reducir mucho el tamaño de los registros.

Debe conservarse la correspondencia entre índices de política y jugadas legales.

Los ejemplos pueden comprimirse mediante:

- Representaciones compactas del tablero.
- Enteros para contadores de visitas.
- Política dispersa.
- Bloques comprimidos.
- Almacenamiento por partidas.
- Deltas entre posiciones consecutivas.

La compresión reduce espacio a cambio de trabajo adicional al guardar y recuperar registros.

## Persistencia de árboles completos

Guardar un árbol MCTS completo a disco es técnicamente posible.

Podrían persistirse:

- Estados.
- Aristas.
- Estadísticas.
- Relaciones de parentesco.
- Claves hash.
- Identificador de red.
- Metadatos de simulaciones.

Sin embargo, esto no significa que el motor aprenda de manera permanente.

Si se restauran estadísticas producidas con una red anterior:

$$
\theta_{\mathrm{viejo}}\neq\theta_{\mathrm{nuevo}}
$$

las medias acumuladas pueden dejar de ser consistentes con el evaluador actual.

Además, los valores $Q$ reflejan la distribución de hojas exploradas bajo una política concreta.

Por lo tanto, la persistencia requiere control de versiones y reglas de invalidación.

Una base de datos global de árboles no es un sustituto del entrenamiento neuronal.

## Políticas de memoria limitada

Supongamos que el motor dispone de:

$$M_{\max}$$

bytes para el árbol.

Debe garantizar:

$$M_{\mathrm{árbol}}\leq M_{\max}$$

Cuando alcanza el límite, puede aplicar distintas políticas.

No se crean nuevos nodos.

Las simulaciones restantes utilizan estructuras ya presentes.

La limitación es que la búsqueda puede dejar de descubrir nuevas posiciones.

Pueden eliminarse subárboles con estadísticas de menor prioridad.

Es necesario evitar perder información que todavía podría resultar relevante.

Puede conservarse la raíz y un conjunto seleccionado de ramas.

Las demás se liberan.

Una arena circular reutiliza regiones antiguas cuando se agota la capacidad.

Debe emplearse con gran cuidado: sobrescribir nodos que todavía son referenciados destruye la integridad del árbol.

Puede impedirse el crecimiento adicional cuando se alcanza cierto número de nodos.

Esta política facilita mantener un uso de memoria predecible.

## Propuesta de diseño compacto

Para un motor experimental con recursos limitados, una arquitectura posible sería:

```text id="rdfkpy"
MCTS Engine
    RootPosition

    NodeArena
        Node[]
        FreeList

    EdgeArena
        Edge[]

    SimulationStack
        PathEntry[]

    NeuralEvaluator
        Network
        InputBuffers

    OptionalCache
        PositionKey -> NetworkOutput
```

* Node

Conserva:

- Índice inicial de aristas.
- Cantidad de aristas.
- Visitas propias, si se necesitan.
- Estado de expansión.
- Condición terminal.
- Referencia o clave de posición.

* Edge

Conserva:

- Movimiento.
- Prior.
- Visitas.
- Suma de valores.
- Índice de hijo.

* SimulationStack

Durante cada simulación conserva el camino recorrido:

$$[(n_{0},a_{0}),(n_{1},a_{1}),\ldots]$

No es necesario conservar permanentemente esta pila después del backup.

*  Reutilización

Después de una jugada real puede conservarse el subárbol correspondiente.

Los índices liberados se devuelven al pool.

Esta estrategia ofrece una relación razonable entre costo de implementación, consumo de memoria y eficiencia.

Supongamos que la raíz contiene tres jugadas.

Después de varias simulaciones:

```text id="hl1a88"
Node 0: raíz
    Edge 0: e2e4
        P=0.50
        N=50
        W=30.0
        child=1

    Edge 1: d2d4
        P=0.30
        N=30
        W=12.0
        child=2

    Edge 2: g1f3
        P=0.20
        N=20
        W=6.0
        child=3
```

Sus medias son:

$Q(e2e4)=0.60$

$Q(d2d4)=0.40$


$Q(g1f3)=0.30$

La política final con temperatura 1 es:

$ \pi= (0.50,0.30,0.20) $

La coincidencia con los priors es accidental en este ejemplo.

En general:

$\pi\neq P$

Cuando el motor ejecuta `e2e4`, puede transformar Node 1 en la nueva raíz.

Los nodos 2 y 3 pueden liberarse junto con sus descendientes, salvo que existan referencias compartidas cuya gestión requiera conservarlos.

## Complejidad temporal

El costo de una simulación depende de:

- Profundidad alcanzada.
- Cantidad de acciones examinadas en selección.
- Costo de actualización de estadísticas.
- Costo de generación legal.
- Costo de inferencia neuronal.

Si una simulación recorre un camino de longitud $d$y cada selección examina $b_i$aristas:

$
T_{\mathrm{selección}}
=
O\left(\sum_{i=1}^{d}b_i\right)
$

El backup requiere aproximadamente:

$O(d)$

La evaluación neuronal añade:

$$T_{\mathrm{red}}$$

Por tanto:

$$T_{\mathrm{sim}}
\approx
T_{\mathrm{selección}}
+
T_{\mathrm{expansión}}
+
T_{\mathrm{red}}
+
T_{\mathrm{backup}}$$

En motores neuronales, el costo de inferencia puede dominar ampliamente el resto.

En motores con redes muy pequeñas, la selección y administración del árbol pueden adquirir mayor importancia relativa.

## MCTS frente a alfa-beta

| Característica | Alfa-beta | MCTS / AlphaZero |
|---|---|---|
| Principio | Búsqueda adversarial con cotas | Búsqueda selectiva estadística |
| Selección de ramas | Ordenación y heurísticas | PUCT |
| Profundidad | Controlada y selectiva | Variable, inducida por visitas |
| Memoria principal | Pila y tabla de transposición | Árbol de nodos y aristas |
| Evaluación | Heurística o NNUE | Red de valor |
| Política previa | No necesaria | Red de política |
| Resultado de raíz | Mejor valor de búsqueda | Distribución de visitas |
| Reutilización | Principalmente tablas hash | Subárboles y cachés |
| Paralelismo | División o exploración cooperativa | Simulaciones concurrentes |
| Fortalezas típicas | Táctica concreta y eficiencia CPU | Exploración guiada y conocimiento neuronal |
| Riesgos | Podas y efecto horizonte | Sesgos de valor y exploración insuficiente |

No debe suponerse que una arquitectura sea universalmente superior a la otra.

La elección depende del evaluador, presupuesto computacional, características del juego y restricciones de implementación.

## Ventajas de MCTS

* Asignación adaptativa de recursos

El algoritmo concentra simulaciones donde las estadísticas indican mayor potencial.

* Integración natural con política neuronal

La política inicial facilita orientar la búsqueda antes de disponer de valores empíricos.

* Profundidad no uniforme

Permite investigar profundamente determinadas variantes sin imponer la misma profundidad a todas.

* Política interpretable mediante visitas

La distribución de visitas permite observar cómo se distribuyó el esfuerzo de búsqueda.

*  Reutilización del árbol

El subárbol de la jugada elegida puede servir de punto de partida para decisiones posteriores.

*  Compatibilidad con autojuego

La búsqueda genera políticas que pueden utilizarse como objetivos de entrenamiento.

* Paralelismo

Es posible ejecutar varias simulaciones concurrentes y agrupar evaluaciones neuronales.

## Desventajas de MCTS

* Consumo de memoria

Debe conservar estadísticas de numerosos nodos y aristas.

* Costo de inferencia

Cada expansión no terminal puede requerir una evaluación neuronal.

* Dependencia de la red

Una política o valor incorrecto puede orientar la búsqueda hacia variantes equivocadas.

* Dificultades tácticas

Con presupuestos limitados, una variante táctica estrecha puede recibir pocas simulaciones si su prior es reducido.

* Sesgo de las hojas

Las medias acumuladas pueden heredar errores del evaluador.

* Complejidad de concurrencia

Virtual loss, batching, transposiciones y sincronización introducen riesgos de errores.

* Gestión de memoria

La reutilización de árboles requiere políticas correctas de liberación y mantenimiento de referencias.

* Ausencia de garantía de optimalidad

Con recursos finitos, no existe garantía de que el movimiento más visitado sea el mejor bajo juego perfecto.

### Comparación histórica con Microchess, SARGON y Stockfish

| Característica | Microchess | SARGON | Stockfish | AlphaZero |
|---|---|---|---|---|
| Inicio | 1976 | 1978 | 2008 | 2017 |
| Búsqueda | Estratégica selectiva | Minimax alfa-beta | Alfa-beta avanzado | MCTS/PUCT |
| Evaluación | STRATGY | POINTS | NNUE | Red de política y valor |
| Representación | Compacta por piezas | Mailbox 120 | Bitboards | Depende de implementación |
| Estadísticas de aristas | No | No | No como mecanismo principal | Sí |
| Árbol persistente entre simulaciones | No equivalente | No equivalente | TT | Sí |
| Entrenamiento neuronal | No | No | Externo para NNUE | Autojuego |
| Política aprendida | No | No | No requerida | Sí |
| Resultado de decisión | Mayor valor estratégico | Mejor minimax | Mejor búsqueda | Mayor visita de raíz |
| Principal fortaleza | Memoria mínima | Búsqueda estructurada | Eficiencia táctica | Búsqueda guiada por aprendizaje |

**[1] Coulom, Rémi (2006).** *Efficient Selectivity and Backup Operators in Monte-Carlo Tree Search.* International Conference on Computers and Games. Trabajo fundamental sobre selectividad y actualización de estadísticas en MCTS.

[1](https://doi.org/10.1007/978-3-540-75538-8_7)

**[2] Kocsis, Levente; Szepesvári, Csaba (2006).** *Bandit Based Monte-Carlo Planning.* European Conference on Machine Learning. Introducción de UCT.

[2](https://doi.org/10.1007/11871842_29)

**[3] Browne, Cameron B., et al. (2012).** *A Survey of Monte Carlo Tree Search Methods.* IEEE Transactions on Computational Intelligence and AI in Games, 4(1), 1–43.

[3](https://doi.org/10.1109/TCIAIG.2012.2186810)

**[4] Silver, David, et al. (2016).** *Mastering the Game of Go with Deep Neural Networks and Tree Search.* Nature, 529, 484–489.

[4](https://doi.org/10.1038/nature16961)

**[5] Silver, David, et al. (2017).** *Mastering the Game of Go without Human Knowledge.* Nature, 550, 354–359. Describe AlphaGo Zero.

[5](https://doi.org/10.1038/nature24270)

**[6] Silver, David, et al. (2017).** *Mastering Chess and Shogi by Self-Play with a General Reinforcement Learning Algorithm.* Prepublicación de AlphaZero.

[6](https://arxiv.org/abs/1712.01815)

**[7] Silver, David, et al. (2018).** *A General Reinforcement Learning Algorithm that Masters Chess, Shogi, and Go through Self-Play.* Science, 362(6419), 1140–1144.

[7](https://doi.org/10.1126/science.aar6404)

**[8] IBM.** *Deep Blue.* Historia del sistema que derrotó a Garry Kasparov en 1997.

[8](https://www.ibm.com/history/deep-blue)

**[9] Campbell, Murray; Hoane, A. Joseph Jr.; Hsu, Feng-Hsiung (2002).** *Deep Blue.* Artificial Intelligence, 134(1–2), 57–83.

[9](https://research.ibm.com/publications/deep-blue)

**[10] DeepMind (2018).** *AlphaZero: Shedding New Light on Chess, Shogi, and Go.* Explicación institucional del método y resultados.

[10](https://deepmind.google/blog/alphazero-shedding-new-light-on-chess-shogi-and-go/)

**[11] Pascutto, Gian-Carlo; Linscott, Gary y colaboradores.** *Leela Chess Zero.* Implementación abierta de búsqueda neuronal MCTS y redes compatibles con LC0.

[11](https://github.com/LeelaChessZero/lc0)

**[12] Chaslot, Guillaume, et al. (2008).** *Parallel Monte-Carlo Tree Search.* Computers and Games. Trabajo sobre paralelización de MCTS.

<!-- ============================================================ -->
<!-- CAP 18 - Stockfish                                           -->
<!-- ============================================================ -->

<div class="chapter-cover">

<div class="chapter-number">
CAP 18
</div>

<hr class="chapter-rule">

<h1 class="chapter-title" id="cap18">
Stockfish, "the beast"
</h1>

<div class="chapter-description">
Motor stockfish, descripción, funcionamiento, avances.
</div>

<div class="chapter-image">
<img src="images/CAP18.jpg" alt="Stockfish">
</div>

<div class="chapter-quote">
«No tengo ninguna oportunidad contra el motor de mi teléfono» Magnus Carlsen en una entrevista con JRE.
</div>

<div class="chapter-author">
Dr. Pedro E. Colla
</div>

<hr class="chapter-footer">

</div>

<!-- ============================================================ -->
<!-- FIN PORTADA CAP 18 - STOCKFISH                               -->
<!-- ============================================================ -->
# CAP 18 Stockfish, the beast

Stockfish surgió en 2008 como una derivación de Glaurung, creada por Marco Costalba a partir del motor de Tord Romstad, con la posterior incorporación de Joona Kiiski. El proyecto evolucionó hacia un motor comunitario de código abierto (GPLv3), escrito en C++ y optimizado para procesadores convencionales. En 2020 incorporó la evaluación neuronal NNUE. La versión de referencia de este capítulo es Stockfish 19, de septiembre de 2026, que utiliza la arquitectura SFNNv16 [1, 2, 12].

## Arquitectura

- **Representación:** bitboards de 64 bits, tablas de ataques indexadas por ocupación, generación legal por categorías y estado reversible con claves Zobrist.
- **Búsqueda:** negamax, alfa-beta, PVS, profundización iterativa y ventanas de aspiración.
- **Selectividad:** ordenación de movimientos, historiales, SEE, reducciones, extensiones y podas.
- **Evaluación:** NNUE incremental, cuantización entera y correcciones contextuales.
- **Recursos:** tabla de transposición, finales Syzygy, Lazy SMP, gestión NUMA y optimizaciones SIMD.
- **Control:** presupuesto computacional, gestión de tiempo y comunicación UCI.

El flujo funcional se resume en el siguiente esquema:

```text
          UCI / Tiempo
                |
        Búsqueda iterativa
                |
    Movimientos / TT / Heurísticas
                |
       Quiescence / NNUE
                |
             Bestmove
```

## Estrategia de juego y búsqueda

Stockfish combina búsqueda adversarial explícita con evaluación neuronal. No selecciona movimientos directamente mediante una red de política: la decisión surge de las variantes examinadas y de las respuestas estimadas del adversario.

La característica distintiva es la distribución adaptativa del esfuerzo de cálculo. Las ramas prometedoras reciben mayor profundidad, mientras que las de menor prioridad pueden sufrir reducciones, podas o búsquedas de verificación. La decisión final corresponde a la mejor jugada encontrada dentro del presupuesto disponible, no a una solución exacta del juego.

La implementación [3–5] combina:

- **Ordenación de movimientos:** prioridad de la jugada almacenada en la tabla de transposición, SEE, historial de capturas, historial de movimientos y de continuaciones.
- **Reducciones y podas:** LMR, Null Move Pruning, ProbCut y otras decisiones dependientes de profundidad, evaluación estática, tipo de nodo e historial.
- **Verificación:** nuevas búsquedas cuando una variante reducida presenta un resultado inesperadamente favorable; restricciones contextuales ante riesgos tácticos y de *zugzwang*.
- **Quiescence:** integrada con SEE y estadísticas para controlar el costo de profundizar en posiciones tácticamente inestables.

Los márgenes, reducciones y coeficientes se ajustan empíricamente y varían entre versiones. La profundidad nominal no implica que todas las variantes hayan recibido el mismo análisis.

## Evaluación neuronal SFNNv16

Stockfish 19 utiliza una única red NNUE, eliminando la red secundaria pequeña de versiones anteriores. La arquitectura SFNNv16 [2, 7] incorpora características especializadas relacionadas con piezas, casillas, reyes, amenazas y pares de peones. Los parámetros de dimensiones declarados en su pila neuronal son:

$$
L_1=1024,\qquad L_2=32,\qquad L_3=32
$$

Estas dimensiones no describen por sí solas toda la topología, que contiene combinaciones y concatenaciones de activaciones.

### Actualización incremental

La transformación inicial opera sobre características dispersas $x(P)$. Para pesos $W$ y sesgo $b$, el acumulador es:

$$
a(P)=b+\sum_{i:x_i(P)=1}W_i
$$

Al ejecutar una jugada, el acumulador se actualiza incorporando las características agregadas $A$ y eliminando las retiradas $R$:

$$
a(P')=a(P)+\sum_{i\in A}W_i-\sum_{j\in R}W_j
$$

Si $N$ es la cantidad total de características, $H$ el ancho del acumulador y $k$ la cantidad modificada, el trabajo de actualizar características escala como $O(kH)$ frente a $O(NH)$ para una transformación densa completa. Cuando cambia una característica que invalida el acumulador, se requiere una reconstrucción más amplia.

### Activaciones y cuantización

SFNNv16 combina variantes de ClippedReLU y SqrClippedReLU. En escala normalizada pueden representarse por:

$$
\phi(x)=\min(1,\max(0,x))
$$

$$
\psi(x)=\phi(x)^2
$$

La implementación utiliza aritmética entera, escalas, desplazamientos y saturación, aprovechando instrucciones SIMD. Stockfish 19 incorpora *Quantization-Aware Training* para considerar durante el entrenamiento los efectos de la cuantización de inferencia.

Los pesos se entrenan externamente sobre grandes conjuntos de posiciones, evaluaciones y resultados. Una reducción de la pérdida de entrenamiento no garantiza una mayor fuerza de juego: el resultado debe verificarse con la búsqueda y bajo un presupuesto común.

### Escalado y Correction History

La evaluación neuronal no constituye directamente el valor definitivo utilizado por la búsqueda. Su escalado considera material, regla de cincuenta movimientos, contexto y optimismo:

$$
\begin{aligned}
E_0(P)=S(&E_{\mathrm{NNUE}}(P),M(P),\\
         &R_{50}(P),O(P))
\end{aligned}
$$

La rutina *Correction History* incorpora correcciones estadísticas de la evaluación obtenidas durante el análisis:

$$
E_c(P)=E_0(P)+C(P)
$$

La corrección $C(P)$ utiliza historiales asociados a estructuras de peones, piezas menores, material no peón y continuaciones. Su adaptación local compensa sesgos sistemáticos de la evaluación sin modificar los pesos de NNUE. Requiere escalado y saturación para limitar ajustes excesivos.

Estas dos expresiones sintetizan las relaciones descritas en el evaluador [6] y no reproducen sus coeficientes ni operaciones enteras exactos.

Stockfish distingue la evaluación interna de la puntuación UCI. Los centipeones comunicados no representan necesariamente una diferencia literal de material ni una probabilidad directa de victoria. En Akkad debe normalizarse explícitamente la perspectiva cuando se requiera una puntuación referida siempre a blancas.

## Recursos y presupuesto computacional

La tabla de transposición conserva valores exactos o cotas, profundidad, jugadas recomendadas y datos para el reemplazo de entradas. Los resultados se reutilizan entre iteraciones e hilos. Las tablas Syzygy proporcionan WDL y DTZ para finales cubiertos de hasta siete piezas cuando las bases correspondientes están disponibles.

**Lazy SMP:** varios hilos exploran variantes parcialmente redundantes y comparten principalmente la tabla de transposición. Su escalabilidad está condicionada por memoria, caché, trabajo repetido y arquitectura NUMA.

**Gestión de tiempo:** el presupuesto por jugada depende del tiempo restante, incremento, estabilidad de la mejor variante, cambios de valoración y esfuerzo de búsqueda. Conceptualmente:

$$
t_m=t_{\mathrm{base}}\,
f_{\mathrm{est}}\,
f_{\mathrm{val}}\,
f_{\mathrm{esf}}
$$

Los factores representan estabilidad, valoración y esfuerzo; no son la fórmula literal de una implementación. El motor respeta los límites UCI, devolviendo la mejor decisión obtenida hasta la interrupción.

## Validación experimental: Fishtest

La evolución de Stockfish se apoya en Fishtest [10], infraestructura distribuida de enfrentamientos que utiliza pruebas estadísticas secuenciales (SPRT) para decidir si las modificaciones aportan fuerza ajedrecística reproducible. Se validan cambios de búsqueda, heurísticas y redes mediante resultados de partidas, no exclusivamente por profundidad nominal, NPS o error neuronal.

## Ventajas y limitaciones

**Ventajas:** elevada fuerza práctica, búsqueda adaptativa eficiente, evaluación neuronal incremental de bajo costo, aprovechamiento de CPU multinúcleo, finales exactos dentro del dominio de Syzygy, código abierto y validación experimental sistemática.

**Limitaciones:** complejidad y acoplamiento entre evaluación y búsqueda; dependencia de parámetros ajustados empíricamente; riesgo de omitir variantes por selectividad; efecto horizonte residual; limitada interpretabilidad neuronal; sensibilidad a recursos de cómputo y costo de entrenamiento. No existe garantía de optimalidad global ni proporcionalidad entre capacidad de hardware y fuerza.

## Bibliografía

1. Stockfish Developers. [*Stockfish: Official Source Code*](https://github.com/official-stockfish/Stockfish).
2. Stockfish Developers (2026). [*Stockfish 19*](https://stockfishchess.org/blog/2026/stockfish-19/).
3. Stockfish Developers (2026). [*Stockfish 19 — search.cpp*](https://github.com/official-stockfish/Stockfish/blob/sf_19/src/search.cpp).
4. Stockfish Developers (2026). [*Stockfish 19 — position.cpp*](https://github.com/official-stockfish/Stockfish/blob/sf_19/src/position.cpp).
5. Stockfish Developers (2026). [*Stockfish 19 — movepick.cpp*](https://github.com/official-stockfish/Stockfish/blob/sf_19/src/movepick.cpp).
6. Stockfish Developers (2026). [*Stockfish 19 — evaluate.cpp*](https://github.com/official-stockfish/Stockfish/blob/sf_19/src/evaluate.cpp).
7. Stockfish Developers (2026). [*Stockfish 19 — nnue_architecture.h*](https://github.com/official-stockfish/Stockfish/blob/sf_19/src/nnue/nnue_architecture.h).
8. Stockfish Developers. [*NNUE PyTorch*](https://github.com/official-stockfish/nnue-pytorch).
9. Stockfish Developers. [*Stockfish Documentation*](https://official-stockfish.github.io/docs/stockfish-wiki/).
10. Stockfish Developers. [*Fishtest*](https://github.com/official-stockfish/fishtest).
11. Chess Programming Wiki. [*Alpha-Beta, Principal Variation Search, Late Move Reductions, Quiescence Search, Static Exchange Evaluation*](https://www.chessprogramming.org/).
12. Romstad, T.; Costalba, M.; Kiiski, J. y colaboradores. [*Stockfish Project History*](https://stockfishchess.org/about/).

<!-- ============================================================ -->
<!-- CAP 19 - LC0                                 -->
<!-- ============================================================ -->

<div class="chapter-cover">

<div class="chapter-number">
CAP 19
</div>

<hr class="chapter-rule">

<h1 class="chapter-title" id="cap19">
Leela Chess Zero (LC0)
</h1>

<div class="chapter-description">
Leela Chess Zero: un esfuerzo distribuido y de código abierto para reproducir el AlphaZero de DeepMind.
</div>

<div class="chapter-image">
<img src="images/CAP19.jpg" alt="Leela Chess Zero (LC0)">
</div>

<div class="chapter-quote">
«Aprendió ajedrez únicamente jugando contra sí misma sin sesgos humanos, desarrollando una comprensión profunda de la estrategia a largo plazo y las estructuras de peones» manifiesto del proyecto Lc0
</div>

<div class="chapter-author">
Dr. Pedro E. Colla
</div>

<hr class="chapter-footer">

</div>

<!-- ============================================================ -->
<!-- FIN PORTADA CAP 19 - LEELA CHESS ZERO (LC0)                 -->
<!-- ============================================================ -->
# CAP 19 Leela Chess Zero (LC0)


Leela Chess Zero (Lc0) nació en 2018, impulsado por Gary Linscott y una comunidad internacional, a partir de AlphaZero de DeepMind y de la experiencia de Leela Zero para Go. Constituye una reimplementación abierta y distribuida de los principios de AlphaZero, no una publicación de su código ni de sus pesos originales. El proyecto desarrolló infraestructura pública de autojuego, entrenamiento y evaluación, y evolucionó más allá del modelo inicial mediante mejoras propias en redes, búsqueda e inferencia [1, 2, 8].

## Arquitectura

Lc0 separa tres componentes fundamentales:

- **Motor:** `lc0.exe`, en C++, compatible con UCI y responsable de la búsqueda.
- **Red neuronal:** pesos intercambiables, habitualmente en formato Protocol Buffers comprimido (`.pb.gz`).
- **Infraestructura de entrenamiento:** clientes distribuidos de autojuego, servidor, datos públicos y herramientas de aprendizaje.

El motor admite distintos backends para CPU y GPU, entre ellos BLAS, DNNL, CUDA, ONNX Runtime, DirectML y Metal, según plataforma y compilación. Desde v0.32 dispone de interfaces desacopladas de búsqueda y evaluación, con modalidades como `classic`, `dag-preview`, `policyhead` y `valuehead` [3–7]. Al 4 de noviembre de 2026, v0.32.1 era estable y v0.33.0-rc0, una versión preliminar.

## Estrategia de juego

A diferencia de Stockfish, Lc0 no depende de una búsqueda alfa-beta con evaluación estática NNUE. Su red proporciona simultáneamente una estimación de valor y una distribución de preferencias entre jugadas. La búsqueda MCTS/PUCT, descrita en los capítulos de algoritmos, combina ambas salidas con estadísticas de visitas. La política neuronal orienta el árbol hacia variantes prometedoras, mientras que el valor estima sus resultados.

Para una posición $s$ con historial suficiente y pesos $\theta$, la interfaz neuronal puede caracterizarse por:

$$
f_\theta(s)=(p_\theta,v_\theta,m_\theta)
$$

Los términos representan la política de jugadas legales, el valor y, cuando la red dispone de esa cabeza, las jugadas restantes. El formato histórico de entrada utiliza 112 planos de 8 × 8. Su codificación exacta depende de `InputFormat` y del historial, por lo que una posición FEN aislada puede ser insuficiente.

Muchas redes ofrecen una distribución WDL (victoria, tablas, derrota), no sólo un escalar. Desde la perspectiva del jugador al turno:

$$
W+D+L=1,\qquad Q=W-L
$$

$$
W=\frac{1-D+Q}{2},\qquad
L=\frac{1-D-Q}{2}
$$

La reconstrucción sólo es válida cuando $Q$ y $D$ tienen efectivamente esa semántica. El valor neuronal, WDL y los centipeones UCI no son magnitudes equivalentes.

## Evolución de las redes

Lc0 pasó de redes convolucionales residuales a variantes *Squeeze-and-Excitation* (SE), cabezas de política de atención y Transformers especializados en ajedrez. Las redes CNN se distinguen por bloques y filtros; los Transformers, por capas, ancho y cabezas.

Una característica distintiva de los Transformers Chessformer es su atención geométrica: las 64 casillas son tokens, y el sesgo $B_{\mathrm{geom}}$ representa relaciones espaciales ajedrecísticas [11, 12]:

$$
A=\operatorname{softmax}\left(
\frac{QK^\top}{\sqrt{d_k}}+B_{\mathrm{geom}}
\right)V
$$

| Familia | Características |
|---|---|
| T40, T60, T7x | CNN residuales; T60 alcanza 30 bloques × 384 filtros. |
| T80 | CNN de 15 × 512 con política de atención. |
| BT3, BT4, T82 | Transformers de gran capacidad; BT4 posee aproximadamente 190 millones de parámetros. |
| T1 | Transformers destilados, incluyendo 10 capas × 256 de ancho. |

La arquitectura, formato de pesos y backend deben ser compatibles. La posibilidad de escoger distintas redes permite adaptar el compromiso entre fuerza, latencia, memoria y capacidad computacional, sin reemplazar necesariamente el buscador [9, 10, 16–18, 21].

## Entrenamiento distribuido y creación de pesos

La infraestructura comunitaria es uno de los elementos más distintivos de Lc0. Los participantes aportan capacidad de cómputo para generar partidas de autojuego. Los datos se recopilan y utilizan para entrenar redes candidatas, que se prueban, publican y redistribuyen para nuevos ciclos de autojuego.

Los registros de entrenamiento incluyen posición, distribución de visitas y resultado. Las redes aprenden política y valor; en las que tienen cabezas WDL y jugadas restantes, una formulación conceptual de la pérdida conjunta es:

$$
\begin{aligned}
\mathcal L={}&L_{\mathrm{policy}}+
\lambda_v L_{\mathrm{WDL}}\\
&+\lambda_m L_{\mathrm{moves}}+
\lambda_r\|\theta\|_2^2
\end{aligned}
$$

Los objetivos, ponderaciones y procedimientos varían entre entrenamientos; la expresión no es una función única e inmutable de Lc0. Además del aprendizaje por refuerzo mediante autojuego, las familias recientes emplean aprendizaje supervisado sobre datos previos y destilación. El repositorio de entrenamiento contiene procedimientos históricos de TensorFlow y herramientas más recientes basadas en JAX [15, 25, 26].

El ecosistema público de datos, redes y checkpoints facilita reproducir experimentos o entrenar arquitecturas independientes. Las redes se comparan mediante fuerza a tiempo constante, calibración, latencia y rendimiento de inferencia, no únicamente por pérdida de entrenamiento.

## API de evaluación e integración

La red de Lc0 puede reutilizarse independientemente de su búsqueda, lo que constituye una ventaja particular para Akkad.

| Interfaz | Función |
|---|---|
| UCI (`lc0.exe`) | Integra el motor completo como subproceso. |
| C++ `NetworkComputation` | Inferencia neuronal directa mediante la interfaz histórica. |
| C++ `Backend::EvaluateBatch` | Evalúa lotes de posiciones y devuelve resultados de la red. |
| Python `lczero.backends` | Acceso programático a la inferencia, según compilación. |
| ONNX Runtime | Ejecuta modelos exportados con codificación y decodificación compatibles. |

El backend recibe posiciones, historial y jugadas legales; sus resultados pueden incluir `q`, `d`, `m` y `p`, sujetos a las capacidades de la red. La evaluación por lotes permite amortizar la ejecución en GPU. UCI, en cambio, entrega resultados de búsqueda: un `score cp` no equivale a la evaluación neuronal pura.

El adaptador de evaluación puede esquematizarse así:

```text
Motor anfitrión
       ↓
Adaptador: estado e historial
       ↓
Backend Lc0 / ONNX
       ↓
Q, D, M, policy, network_id
```

La API C++ es interna y no garantiza un ABI estable ni una DLL universal. Una integración robusta debe fijar versión, formato, perspectiva, identidad de los pesos y semántica de salida. Los bindings Python y ONNX ofrecen alternativas para independizar parcialmente el evaluador del motor anfitrión [13, 17, 19, 20].

## Derivados y ecosistema

La disponibilidad pública de pesos y datos permite proyectos con objetivos diferentes:

- **Leelenstein y redes J/SV:** entrenamientos comunitarios independientes.
- **Maia 1:** redes orientadas a reproducir decisiones humanas por nivel Elo, normalmente mediante la política sin búsqueda extensa.
- **Maia-2 y Maia-3/Chessformer:** modelos humanos y arquitecturas especializadas; sus pesos no son necesariamente compatibles con Lc0.
- **Ceres:** motor independiente en C# que reutiliza redes Lc0 con una búsqueda MCTS alternativa.
- **Investigación de interpretabilidad:** análisis de atención y mecanismos internos de anticipación en redes de ajedrez.

Estos desarrollos evidencian la separación entre conocimiento neuronal, arquitectura de inferencia y algoritmo de decisión [23, 24, 27–31].

## Ventajas y limitaciones

**Ventajas:** evaluación abierta y evolutiva inspirada en AlphaZero; aprendizaje distribuido; redes intercambiables; salidas de política y WDL; especialización para GPU; acceso a inferencia independiente del buscador y amplia comunidad de investigación.

**Limitaciones:** costo del entrenamiento y la inferencia; sensibilidad al backend, memoria y hardware; compatibilidad no universal; necesidad de historial fiel; calibración heterogénea; interfaces internas sujetas a cambios y ausencia de garantía de optimalidad. Una red superior aisladamente no implica necesariamente mayor fuerza dentro de otro algoritmo de búsqueda.

## Bibliografía

1. Silver, A. (2018). [*Entrevista a Gary Linscott*](https://en.chessbase.com/post/leela-chess-zero-alphazero-for-the-pc/1). ChessBase.
2. Leela Zero. [*Repositorio histórico del proyecto Go*](https://github.com/leela-zero/leela-zero).
3. Lc0. [*Developer Overview*](https://lczero.org/dev/overview/).
4. Lc0. [*Getting Started*](https://lczero.org/dev/wiki/getting-started/).
5. Lc0. [*Releases*](https://github.com/LeelaChessZero/lc0/releases).
6. Lc0. [*Changelog*](https://github.com/LeelaChessZero/lc0/blob/master/changelog.txt).
7. Lc0. [*The lc0 engine*](https://lczero.org/dev/lc0/).
8. Silver et al. (2017). [*Mastering Chess and Shogi by Self-Play with a General Reinforcement Learning Algorithm*](https://arxiv.org/abs/1712.01815).
9. Lc0. [*Project History*](https://lczero.org/dev/wiki/project-history/).
10. Lc0. [*Legacy Networks*](https://lczero.org/play/networks/legacy/).
11. Monroe et al. (2026). [*Chessformer: A Unified Architecture for Chess Modeling*](https://arxiv.org/abs/2605.19091).
12. Chessformer. [*ICLR 2026 proceedings*](https://proceedings.iclr.cc/paper_files/paper/2026/hash/3d167db04a90885ad5208fe8b273668b-Abstract-Conference.html).
13. Lc0. [*`src/neural/network.h`*](https://github.com/LeelaChessZero/lc0/blob/master/src/neural/network.h).
14. Lc0. [*Technical Explanation of Lc0*](https://github-wiki-see.page/m/LeelaChessZero/lc0/wiki/Technical-Explanation-of-Leela-Chess-Zero).
15. Lc0. [*Training repository*](https://github.com/LeelaChessZero/lczero-training).
16. Lc0. [*Networks and Runs*](https://lczero.org/play/networks/).
17. Lc0. [*Backend and weights format*](https://lczero.org/dev/backend/).
18. LeelaChessZero. [*Modelos públicos en Hugging Face*](https://huggingface.co/LeelaChessZero).
19. Lc0. [*README: build and Python bindings*](https://github.com/LeelaChessZero/lc0/blob/master/README.md).
20. Lc0. [*`backend.cc`: EvaluateBatch*](https://github.com/LeelaChessZero/lc0/blob/master/src/neural/backend.cc).
21. Lc0. [*Best Networks*](https://lczero.org/play/networks/bestnets/).
22. Lc0. [*FAQ: BT5/BT4*](https://lczero.org/es/play/faq/).
23. Lc0. [*Human Sparring Networks*](https://lczero.org/play/networks/sparring-nets/).
24. Microsoft Research. [*Project Maia*](https://www.microsoft.com/en-us/research/project/project-maia/).
25. Lc0. [*Training architecture JAX*](https://github.com/LeelaChessZero/lczero-training/blob/master/docs/architecture.md).
26. Lc0. [*Training tools and procedure*](https://github.com/LeelaChessZero/lczero-training/blob/master/docs/README.md).
27. Lc0 (2021). [*Announcing Ceres*](https://lczero.org/blog/2021/01/announcing-ceres/).
28. CSSLab (2024). [*Maia-2*](https://github.com/CSSLab/maia2).
29. Microsoft Research. [*Maia technical deep dive*](https://www.microsoft.com/en-us/research/project/project-maia/technical-deep-dive/).
30. Jenner et al. (2024). [*Evidence of Learned Look-Ahead in a Chess-Playing Neural Network*](https://arxiv.org/abs/2406.00877).
31. Lin et al. (2026). [*Tracing the Thought of a Grandmaster-level Chess-Playing Transformer*](https://arxiv.org/abs/2604.10158).
32. Lc0. [*Training server*](https://training.lczero.org/).
33. Lc0. [*Almacenamiento público del proyecto*](https://storage.lczero.org/).

<!-- ============================================================ -->
<!-- ============================================================ -->
<!--                                                              -->
<!-- SECCION IV - La plataforma experimental Akkad                -->
<!--                                                              -->
<!-- ============================================================ -->
<!-- ============================================================ -->

<div class="section-cover" id="section01">

<div class="section-label">
SECCIÓN IV
</div>

<div class="section-number">
IV
</div>

<hr class="section-rule">

<h1 class="section-title">
La plataforma experimental -Akkad-
</h1>

<div class="section-description">
Plataforma de evaluación de arquitecturas y desarrollo de paradigmas.
</div>

<div class="section-image">
<img src="images/akkad.png"  alt="Plataforma de evaluación y desarrollo Akkad">
</div>

<div class="section-quote">
"En Akkad convergieron las lenguas y los saberes de todos los confines, haciendo de su barro el crisol donde la humanidad forjó su primer gran imperio del conocimiento."

<hr class="section-footer">

</div>
</div>

<!-- ============================================================ -->
<!-- FIN PORTADA SECCION II                                       -->
<!-- COMIENZO DE LOS CAPITULOS DE LA SECCION                       -->
<!-- ============================================================ -->

<!-- ============================================================ -->
<!-- CAP 20 - Arquitectura AkkadN                                 -->
<!-- ============================================================ -->

<div class="chapter-cover">

<div class="chapter-number">
CAP 20
</div>

<hr class="chapter-rule">

<h1 class="chapter-title" id="cap20">
Arquitectura Akkad, principales componentes
</h1>

<div class="chapter-description">
Como generar un ecosistema de evaluación de algoritmos y motores.
</div>

<div class="chapter-image">
<img src="images/crisol.png" alt="Cruce de tendenciasAkkad">
</div>

<div class="chapter-quote">
«Lo que llamamos azar es nuestra ignorancia de la compleja maquinaria de la causalidad» Jorge Luis Borges
</div>

<hr class="chapter-footer">

</div>

<!-- ============================================================ -->
<!-- FIN PORTADA CAP 20 - Arquitectura Akkad                   -->
<!-- ============================================================ -->
# CAP 20 Arquitectura Akkad



Al completar la retrospectiva de los capítulos anteriores es legítimo, e inevitable, preguntarse que es posible agregarles que además tenga algún grado de novedad. ¿Cual es la contribución que una plataforma de experimentación puede aportar?

Los motores podernos tienen amplias posibilidades de integración, pueden conectarse en forma flexible con clientes de distinto tipo mediante protocolos como **UCI** e integrarse en plataformas donde pueden ser evaluados jugando con muchos otros motores
de distinto tipo para evaluar su potencia ajedrecistica.

Estas plataformas, mas notablemente **stockfish** y **leela chess zero (lc0)** son además abiertas, soportadas por una amplia comunidad de usuarios, constructores y desarrolladores.

>El Imperio acadio (o simplemente Akkad) fue el primer imperio de la historia de la humanidad, fundado en la antigua Mesopotamia hacia el siglo XXIV a. C. (en torno al año 2334 a. C.) por Sargón de Acad (Sargón el Grande). Surgido entre los ríos Tigris y Éufrates —la verdadera cuna de la civilización y el saber antiguo—, este imperio unificó el mundo sumerio y potenció avances clave como la escritura cuneiforme, la astronomía, las matemáticas y el derecho, consolidando el legado intelectual que sentó las bases de las sociedades posteriores

El proyecto Akkad es, fundamentalmente, una experiencia de aprendizaje sobre un tema vasto y complejo como son las estructuras de decisión para resolver problemas, y en particular el uso de técnicas de inteligencia artificial para hacerlo.

Al mismo tiempo es la exploración de una intuición sobre que quizás existan oportunidades no totalmente exploradas en la intersección entre sistemas muy pequeños, en la tradición de *microChess* o *Sargón*, que puedan tener una performance ajedrecistica aún así digna en un ambiente moderno. Está claro que es imposible batir a *AlphaZero* o *Stockfish* sin, en cierta medida, replicarlos. Y la escala del esfuerzo necesaria para replicarlos es enorme, y además inútil.

Aún asi queda pendiente explorar dos cuestiones que la revisión de la bibliografía muestra que no están completamente abordadas:

1. ¿Pueden los algoritmos base de programas como *microChess* y *Sargon* ser adaptados a la tecnología moderna basada en redes neurales u otras técnicas de inteligencia artificial modrena?
2. ¿Pueden los algoritmos base de programas como *AlphaZero* o mecanismos de motor de jugadas *SearchLess* ser adaptados para correr en ambientes muy restringidos de recursos de CPU y memoria?

¿Pueden, en resumen, desarrollarse motores que implementados en ambientes muy pequeños tengan una performance ajustada a los recursos disponibles (memoria y CPU) que sea razonble?

Para contestar esas preguntas la implementación del proyecto **Akkad** debería brindar los recursos para, dentro de cierto
rigor experimental, contestarlas. Es importante seleccionar la arquitectura que se utilizará para desplegarla, el esquema para la misma puede verse en la siguiente figura.

<div  style="break-inside: avoid;">
  <img src="images/sargon-nnue.png" alt="Arquitectura Akkad" style="width: 400px; height: 300px; object-fit: contain;">
</div>

Los distintos jugadores y evaluadores configurados pueden, en su gran mayoría, interactuar entre si. La interfaz común permite que los evaluadores entreguen su resultado en la forma de **bestmove** y **evaluación en centipeones** además de información de telemetría tal como la profunidad alcanzada, el tiempo insumido y la cantidad de nodos procesados.

Para comunicar un dado par jugador-evaluador se implementan también distintos canales, en general implementaciones del protocolo UCI, tanto en su versión local (entrada/salida estándar) como TCP/IP. Estos y otros componentes de infraestructura serán descriptos en una sección posterior.

En la arquitectura se resume todo lo que tiene que tener una plataforma, y también lo que no va a tener nunca. Es en cierta medida el contrato intelectual y técnico de lo que se quiere conseguir con un desarrollo. Y ciertamente no siempre es sencillo encontrarla en el primer intento.

Varios intentos fallidos rápidamente fueron definiendo los requerimientos, algunos contrapuestos, que deberían satisfacerse, a saber.

1. Disponer de los algoritmos tal como fueron utilizados por sus respectivas implementaciones.
2. Evaluar iniciativas para la mejora de esos algoritmos con ideas cruzadas desde otros.
3. Generar híbridos donde el algoritmo de juego y la determinación de valor provengan desde distintos enfoques.
4. Tratar de integrar viejos enfoques con técnicas modernas de inteligencia artificial.
5. Probar algoritmos híbridos con viejas heurísticas de determinación de valor.
6. Comparar la performance de los resultantes entre si y con motores externos (como Stockfish o Leela Chess Zero).
7. Poder evaluar la performance y la capacidad ajedrecistica de los bloques resultantes.
8. Inspeccionar la capacidad de portar una dada combinación de estrategia de juego y de evaluación a ambientes mas pequeños.
9. Eventualmente permitir integrar los programas resultantes en plataformas abiertas de competición como **lichess** o **freechess**.

Lograr éstos objetivos permitirán considerar el resultado un aporte original. La plataforma combina motores de ajedrez, con sistemas embebidos, con técnicas avanzadas de optimización. En muchos casos será *un perro que canta tangos* , no es maravilloso lo bien que lo hace, sino el mero hecho que lo haga.

## La arquitectura flexible: Akkad

Distintos intentos, fallidos, mostraron cuales eran los factores críticos de éxito para el tipo de arquitectura exploratoria que se intentaba conseguir, éstos son:

1. Debe abordarse con un enfoque modular, cada función un componente, alta cohesión y bajo acomplamiento.
2. Los motores están compuestos por jugadores (*players*) y evaluadores (*evaluators*) independientes entre si. La comunicación ocurren a traves de un API estandarizado. De esa manera es posible implementar un jugador con un algoritmo (ej. Sargon) que utilice la evaluación de posición dado por otro (ej. Stockfish).
3. En todos los casos que los evaluadores usen redes concretas, éstas se almacenan en forma externa, para poder operar un evaluador determinado con redes provenientes de distintos orígenes o distintas lineas de base propias.
4. Si bien la arquitectura tiene por objetivo desarrollar tanto jugadores como evaluadores experimentales también es importante que puedan interactuar con programas externos que puedan se utilizados como jugadores, evaluadores o ambos en forma integrada.
5. El proceso de entrenamiento puede requerir recursos computacionales no disponibles, por lo tanto no será el objetivo desarrollar motores con grandes redes creadas desde cero. Se usará en cambio estrategias alternativas tales como:
   
   * *Aumento* : Partir de una red entrenada y continuar su entrenamiento.
   * *Destilación* : Utilizar el resultado de evaluación de un mecanismo de evaluación para derivar otra.
   * *Cuantización* : Tomar una red y **cuantizar** sus pesos en forma controlada para obtener una red mas pequeña.

El ambiente donde se implementan en forma consolidada todas las funciones se denomina *Nurse * y termina siendo un módulo del proyecto *Akkad*


Las plataformas para el desarrollo son modestas, y el objetivo es desarrollar motores razonablemente competitivos en hardware muy reducido puesto que el objetivo general es tratar de, como resultado final, obtener versiones que puedan correr en plataformas muy pequeñas para proporcionar una métrica de *bit por punto ELO* significativa las distintas estrategias utilizadas serán suficientes.

Las principales plataformas consideradas serán:

1. Raspberry Pi 4 ARM Cortex-A72 quad-core 64 bits (ARM v8) Clock 1.5 GHz.
2. Varias placas Raspberry Pico (1W/2W) ARM Cortex-M0+ de doble núcleo (32 bits RISC) clockhasta 133 MHz (rutinariamente llevado a 220 MHz con overclock), RAM/SRAM 264 KB, ROM 16 KB de ROM memoria Flash 2 MB. 

No obstante, durante el desarrollo, y sobre todo durante el entrenamiento, puede ser necesario contar con plataformas mas potentes 
puesto que la investigación profunda en entrenamiento de redes no triviales requiere potencia de hardware, potencia que dispongo solo en forma muy limitada. Siendo principalmente:

Para poder concentrar los esfuerzos en un aspecto de la implementación, por ejemplo la red o el algoritmo de aplicación, la arquitectura permite también apalancar el esfuerzo de otras plataformas para:

* importar redes de otros motores
* implementar redes propias
* destilar redes propias desde
  * Otras redes
  * Mecanismos de evaluación propios.
  * Mecanismos externos de evaluación.

Esta flexibilidad permite evaluar la potencia relativa de una determinada linea de base de red o una red externa independientemente del motor que la use.

En la arquitectura se usa extensivamente ésta facilidad para evaluar, en distintos momentos, algoritmos que utilicen redes
tales como 

* Red Leela Zero, distintos formatos y tamanos.
* Red Transformacional Keras, tamaños pequeño y medio.
* Red miniMind, tamaño grande.

Pero también se desarrollan redes de diseño propio, mas pequeñas, tales como:

* Red NNUE media (npz).
* Red NNUE pequeña (bashful).
* Red NNUE derivadas de algoritmos genéticos.

A su vez se generan representaciones de las redes con pesos expresados como números de punto flotante (fp32) y enteros (int64,int32,int16,int8 e int4).

### Brains (Cerebros)

La capacidad de combinar, casi indiscriminadamente, algoritmos con evaluadores, y a su vez cada uno de ellos con sus propios parámetros de funcionamiento y archivos externos, lleva rápidamente a una explosión de posibles configuraciones que debe ser
gestionada.

Siendo que uno de los objetivos es poder medir, en forma lo mas rigurosa posible, como es la performance relativa de cada *"experimento"* (combinación de player+evaluador+parámetros) se introduce en la arquitectura el concepto de *brain*.

Como pudo verse en la descripción de los capítulos correspondientes a los algoritmos y los motores, una determinada configuración no necesariamente es mas poderosa, en términos de capacidad ajedrecistica, por el mero hecho de tener redes neurales mas grandes o analizar las partidas en un horizonte de mas profundidad. Es por eso necesario realizar pruebas de distinto tipo de la performance de juego (capacidad de análisis), caracteristicas de juego (benchmark) y potencia relativa respecto a otros motores.

A cada combinación *"player+evaluador+parámetros"* se lo denomina un *"brain"* y se le asigna un nombre, figurando de tal manera en los distintos elementos de configuración y registros de distinto tipo. De esa manera se establece una trazabilidad clara, y sencilla, sobre la configuración con la que se hizo una determinada corrida.

Se crea un repositorio único llamado *"brains.json"* donde se almacenan todas las configuraciones, una configuración típica será:


```text
{
  "schema_version": 1,
  "brains": {
    "buddy": {
      "evaluator": "classic",
      "player": "sargon",
      "depth": 2,
      "qdepth": 0,
      "tmax": 15000,
      "boost": 0,
      "turbo": 0,
      "rating_elo": 974.4
    },
    "sophie": {
      "player": "alphazero",
      "evaluator": "lc0",
      "lc0-weights": "../data/runs/lc0/t1-256x10-distilled-swa-2432500.pb.gz",
      "lc0-backend": "onnx-dml",
      "lc0-backend-options": "gpu=0",
      "az-simulations": 1200,
      "az-cpuct": 1.5,
      "tmax": 10000,
      "rating_elo": 1474.37
    },
    ....
    "cerebrum": {
      "evaluator": "cerebrum-1.1",
      "network": "../data/runs/cerebrum/epoch-11-q.txt",
      "player": "cerebrum",
      "depth": null,
      "qdepth": 3,
      "tmax": 15000,
      "boost": 0,
      "turbo": 0,
      "cerebrum-a": null,
      "cerebrum-b": null,
      "rating_elo": 618.3
    }
  }
}
'''

## API y arquitectura

Para poder interactuar entre si el "mundo exterior" comunica al motor la necesidad que evalúe una movida, normalmente eso lo 
hará mediante alguna variante del protocolo **UCI**.

El **Player** recibe una posición legal, decide la jugada, informa `MoveChoice` (movimiento, score, profundidad/nodos/tiempo y origen) y controla la búsqueda o delegación. El **Evaluator** actúa como un servicio externo al player y proporciona un valor de posición, normalmente un entero en centipeones desde el punto de vista blanco, o una interfaz especial `evaluate_pv` con política y valor. 

Al momento de solicitar una determinada mezcla en una configuración de **brain** se invoca a una **factory** que valida que la combinación de player y evaluador esté soportada, compone ambos y valida restricciones. El «brain» JSON es la instancia parametrizada de esa composición.

Para una evaluación escalar, el contrato típico es

$e(s)>0\iff\text{ventaja blanca},\qquad e(s)<0\iff\text{ventaja negra}.$

En buscadores negamax, el signo interno se convierte al punto de vista del bando que mueve: $v_{stm}(s)=\sigma(s)e(s)$, con $\sigma=+1$ para blancas y $-1$ para negras. Mate/tablas deben prevalecer sobre una inferencia estática, y algunas reglas (repetición, enroque, en passant) dependen del historial. Los adaptadores MCTS usan $P(s,a)$ y $Q(s)$, no solamente centipeones.

El camino de configuración es:

```text
brains.json -> inyector de opciones CLI -> factory.build_engine
                                        |-> create_evaluator(kind, network, ...)
                                        `-> create_player(kind, evaluator, ...)
                                               |-> busqueda interna
                                               `-> motor UCI/TCP externo
```

La factory construye primero un `NullEvaluator` para los jugadores delegados, pero eso  es una convención que indica que otro proceso posee la política de juego.

Los jugadores (players) disponibles son:

| ID en `player` | Implementación efectiva | Algoritmo / control | Evaluador | Parámetros principales | Evidencia de brain |
|---|---|---|---|---|---|
| `sargon` | `SargonHistoricalPlayer` | alpha–beta histórico, profundidad fija, sin TT ni qsearch | escalar no nulo | `depth`, `tmax`, `seed`; `qdepth` ignorado | `buddy` |
| `sargon-plus` | `SargonPlusPlayer` | búsqueda alpha–beta moderna, profundización, optimizaciones BOOST/TURBO | escalar no nulo | `depth`, `qdepth`, `tmax`, `boost`, `turbo` | `aegir`, `classic`, `alien` |
| `cerebrum` | `CerebrumPlayer` | evaluación de todos los movimientos a 1 ply; qsearch opcional | escalar; ideal Cerebrum 1.1 | `qdepth`; `depth` se reduce a 1 | `cerebrum` |
| `microchess` | `MicrochessPlayer` | generación GNM, ordenación y búsqueda alpha–beta con qsearch acotada | escalar no nulo | `depth`, `qdepth`, `tmax` | `proteo`, `arneo` |
| `doc` | `DocPlayer` | negamax alpha–beta con TT, killer/history, selectividad y qsearch | escalar no nulo | `depth`, `qdepth`, `tmax`; TT interna | — |
| `bellman` | `BellmanPlayer` | política estadística BellmanR si hay evidencia; búsqueda alpha–beta/Grumpy de respaldo | **sólo** `bellmanR` | `depth`, `qdepth`, `tmax`, `bellman-*` | `belly` |
| `keras` | `KerasPlayer` | minimax full-width; evaluación de hojas por lotes cuando se ofrece | escalar no nulo | **`nodes` = plies** (>=1) | `keras`, `argos`, `odiseo` |
| `alphazero` | `AlphaZeroPlayer` | MCTS con PUCT y backups WDL/valor | sólo `lc0`, `tinygyal`, `znpz`, `zclassic` | `az-simulations`, `az-cpuct`, `tmax` | `sophie`, `alphie`, `smallAlpha` |
| `random` | `RandomPlayer` | selección uniforme de jugada legal (con semilla) | **sólo** `null` | `seed` | `messy` |
| `stockfish` | `StockfishUCIPlayer` | búsqueda/evaluación propias del Stockfish externo vía UCI | **sólo** `null` | `engine-path`, `depth`, `nodes`, `elo`, threads/hash/timeout | `stockfish` |
| `lc0` | `LC0UCIPlayer` | MCTS/búsqueda del `lc0` externo vía UCI | **sólo** `null` | binario, pesos, backend, NN cache, límites UCI | `locus` |
| `sunfish` | `ExternalUCIPlayer` | motor UCI genérico; interfaz etiquetada Sunfish | según factory: no nulo (restricción incompleta) | `engine-path`, `movetime`, `timeout` | — |
| `external` | `TCPExternalUCIPlayer` | delegación a listener UCI TCP `host:port` | **sólo** `null` | `url`, `timeout` | `picoAlpha`, `circe`, `picoSargon`, `manon` |
| `picosargon` | `PicoSargonUCIPlayer` | ejecutable picoSargon local UCI | **sólo** `null` | `engine-path`, `network`, `depth`, `qdepth`, `tmax` | `tinySargon`, `fastSargon` |
| `picoalpha` | `PicoAlphaUCIPlayer` | ejecutable picoAlpha local UCI | **sólo** `null` | `engine-path`, `network`, `model`, simulaciones/PUCT | `badGyal`, `tinyAlpha` |
| `picokeras` | `PicoKerasUCIPlayer` | ejecutable picoKeras local UCI | **sólo** `null` | `engine-path`, `network`, `tmax`, `timeout` | `penelope` |
| `alphazero-x86` | `AlphaZeroX86UCIPlayer` | motor AlphaZero C++ externo vía UCI, no MCTS Python | **sólo** `null` | ejecutable, pesos, backend, simulaciones/PUCT | `emma`, `amelie`, `daphne` |

### Sargon y Sargon Avanzado (Sargon-Plus)
Dado que se utiliza como referencia para la evaluación la performance un motor respecto al algoritmo Sargón original éste es implementado con el algoritmo MiniMax con podas $\alpha\geq\beta$ y orden natural de las jugadas del generador. Usa exactamente la profundidad solicitada, no implementa ninguna de las optimizaciones posibles. Es en realidad una **aproximación histórica**, explícitamente no una emulación ciclo a ciclo del código Z80 original. 

$$V(s,d)=\begin{cases}e(s),&d=0\text{ o terminal}\\\max_{a\in A(s)} V(T(s,a),d-1),&\text{juegan blancas}\\\min_{a\in A(s)} V(T(s,a),d-1),&\text{juegan negras}.\end{cases}$$

Al mismo tiempo uno de los experimentos es introducir en el algoritmo original de Sargón técnicas adicionales de búsqueda y optimización  tales como  profundización, qsearch, ordenación, memoria de transposiciones y mecanismos selectivos configurados por máscaras. Para poder evaluar individualmente el impacto de cada una se introducen dos máscaras (**BOOST**) afecta decisiones internas de búsqueda mientras que  **TURBO** administra heurísticas basadas en la exploración de niveles siguientes basados en presupuestos de tiempo.

Uno de los principales esfuerzos realizados fue la, exitosa, integración de una red de tipo NNUE pequeña al proceso de evaluación de Sargón en lugar de la heurística de evaluación posicional histórica fija, ese tipo de redes recibio el nombre de red tipo **Grumpy** inicialmente y **Bashful** en una versión posterior.

### Cerebrum

Uno de los primeros intentos de integrar un evaluador externo consistió en integrar un proceso evaluador que utilice la red de la plataforma Cerebrum, en la misma se evalúa cada hijo legal y selecciona el de mayor valor para blancas o menor para negras. Su profundidad principal **está fijada en 1 ply** aunque reciba `depth>=1`; `qdepth` permite una búsqueda táctica adicional. Cuando el evaluador expone detalle incremental, aprovecha acumuladores padre–hijo. Con un evaluador ordinario hace `evaluate(board)`. Esta posibilidad genérica es relevante: el nombre del player no obliga formalmente a usar pesos Cerebrum.

### MicrochessPlayer

Reproduce elementos conceptuales del Microchess histórico mediante estructura GNM para generación/selección de candidatas y mecanismos asociados a JANUS y a la estimación de intercambios del módulo evaluador; conserva legalidad con `python-chess`. Soporta búsqueda limitada por profundidad, qsearch y tiempo. No es una implementación binaria del Microchess 6502 de 2 KB, sino una reconstrucción extensible con interfaz `Player` moderna. La evaluación final es inyectable, por lo que `microchess/grumpy` está implementado y configurado.

### BellmanPlayer y BellmanR

Un experimento interesante fue entrenar un espacio de política de selección de jugada y evaluación de posición mediante una arquitectura basada en la ecuación de Bellman pura. Antes de recurrir al árbol, consulta estadísticas históricas para movimientos legales del estado actual. `BellmanR` valida contadores $N,W,D,L,R$ y descarta acciones con $N<n_{min}$; si no hay evidencia utilizable o el mejor valor medio regularizado es negativo, devuelve un estado de ausencia de decisión. `BellmanPlayer` utiliza entonces su buscador alpha–beta y evaluación alternativa **Grumpy**. Por ello la configuración operacional exige `network` estadística y `alternate-network` neuronal. La selección combina explotación y confianza estadística sin convertir automáticamente cada estado en un escalar neuronal.

### KerasPlayer

Explora el árbol full-width por minimax hasta `nodes` plies; en los niveles hoja agrupa posiciones y llama `evaluate_batch(boards)` cuando el evaluador lo soporta, o `evaluate` una por una. No ejecuta poda alpha–beta en el código inspeccionado. Importante para benchmarking: **`nodes` no significa número máximo de nodos visitados** en este player, sino profundidad. Su clase acepta cualquier evaluador con contrato escalar, si bien sólo el evaluador Keras ofrece explícitamente batch neural en la implementación actual.

### AlphaZeroPlayer

Implementa MCTS/PUCT en Python. Para una arista $a$ desde $s$ selecciona aproximadamente

$$a^*=\arg\max_a\left[Q(s,a)+c_{puct}P(s,a)\frac{\sqrt{\sum_bN(s,b)}}{1+N(s,a)}\right].$$

Expande con `evaluate_pv(board)`, que devuelve prioridades legales y WDL/valor, acumula visitas y selecciona la jugada raíz. La factory reconoce exactamente `lc0`, `tinygyal`, `zclassic` y `znpz`. No debe confundirse este player con `alphazero-x86`, que invoca un motor C++ independiente.

### RandomPlayer

Obtiene una jugada legal sin evaluación posicional; sirve como baseline. `depth`, `qdepth`, redes y ELO no alteran su política. Permite semilla para repetir experimentos según el estado del generador. Este jugador, que no realiza evaluación alguna, no tiene ninguna chance de conducir una partida exitosa, pero es una referencia buena, incluso necesaria, para hacer evaluaciones de la respuesta comparada con una respuesta al azar.

### Motores delegados

Son motores externos incorporados a la arquitectura pero que poseen su propia evaluación

- **Stockfish UCI:** el Stockfish externo busca y evalúa. Acepta límites UCI de nodos/profundidad, Elo operativo y recursos; la red NNUE de Stockfish no está disponible como un evaluator de Python por declarar `player=stockfish`.
- **Lc0 UCI:** proceso independiente con sus pesos/backend, cache y parámetros UCI. La evaluación escalar `LC0Evaluator` de Python es otro camino y no se utiliza al seleccionar `player=lc0`.
- **external:** conecta por TCP a un listener UCI remoto, es un mecanismo utilizado para soportar la conexión de un motor, independientemente de su algoritmo, autónomo.


## Inventario de evaluators

| ID canónico (`evaluator`) | Tipo de información | Modelo/dato externo | Salida e interfaz | Observaciones críticas |
|---|---|---|---|---|
| `classic` | heurística explícita | ninguno | `evaluate`: CP blancos | material, actividad, estructura de peones y seguridad del rey |
| `npz` | NN densa entrenada | `.npz` | CP blancos | arquitectura exacta 781→64→1 y corrección halfmove |
| `cerebrum-1.1` | NNUE/accumuladores | pesos Cerebrum 1.1 | CP blancos; detalle e incremental | optimización incremental si el player la usa |
| `cerebrum-2` | NNUE cuantizada | `.txt` o `.nn` | CP blancos | 2 perspectivas 768→256; 512→32→1; formato no intercambiable con v1.1 |
| `grumpy` | NNUE-like compacta entera | `grumpy.bin` | CP blancos | 8 unidades por perspectiva; cabecera y SHA256 verificados |
| `microchess` | reglas históricas/heurísticas | ninguno | CP blancos y `evaluate_candidate` | GNM/JANUS, intercambios y métricas WCAP/BCAP |
| `stockfish` | evaluación NNUE de motor externo | binario Stockfish; red opcional | CP blancos | proceso externo, parsing y cache; **no** búsqueda StockfishPlayer |
| `lc0` | red neural policy/value | pesos Lc0, backend | `evaluate_pv` WDL+P; `evaluate` CP aproximados | binding Python `lczero.backends`, historial y cache LRU |
| `tinygyal` | red policy/value pequeña | pesos `.pb.gz` de familia TinyGyal | `evaluate_pv` WDL+P; CP | ruta de inferencia específica y configuración de historia |
| `zclassic` | adaptador heurístico a P/V | ninguno | `evaluate_pv` + CP delegados | crea política uniforme o softmax de CLASSIC |
| `znpz` | adaptador neuronal a P/V | `.npz` | `evaluate_pv` + CP delegados | crea política uniforme o softmax de NPZ |
| `keras` | red TensorFlow/Keras | modelo TensorFlow indicado en `network` | `evaluate_batch`, `evaluate` CP | batches adecuados para KerasPlayer |
| `bellmanR` | política estadística + fallback | JSON Bellman y red Grumpy | `lookup[_with_stats]`; `evaluate` de respaldo | requiere `alternate-network`; no política LC0 P/V |
| `null` | ausencia de evaluador Python | ninguno | no evaluación neuronal utilizada | marcador para players monolíticos/externos |


## Evaluadores basados en funciones de valor

Los distintos evaluadores implementados configuran una determinada estrategia de obtener el valor de una posición para una configuración dada del tablero.

### Classic
Evalúa material, actividad, estructura de peones y seguridad del rey. No aprende ni almacena pesos. Un modelo descriptivo es $e_{classic}=e_{material}+e_{activity}+e_{pawns}+e_{king}$, que coincide con la descomposición observada en `classic.py`. Es ideal como control determinista, sin afirmar superioridad táctica.

### NPZ 
Codificación dispersa de 781 características: 768 pares pieza–casilla–color, 4 derechos de enroque, 8 archivos de captura en passant y 1 indicador de turno. La red aplica

$$h=\mathrm{ReLU}\Big(b_h+\sum_{i\in\mathcal A(s)}W_{ih}[i,:]\Big),\qquad
r=hW_{ho}+b_o+\frac{hmc(s)}{50}w_{hm},\qquad e_{cp}=\mathrm{int}(400r).$$

`w_ih` tiene dimensiones 781×64 y `w_ho` 64×1. Un checkpoint antiguo 781×32×1 es rechazado. `allow_new_npz` permite iniciar pesos si no existe el archivo: para experimentos competitivos conviene mantenerlo desactivado, porque una red aleatoria produciría comparaciones sin significado.

### Cerebrum-1.1
Mantiene acumuladores que pueden actualizarse al pasar de estado padre a hijo, reduciendo trabajo en búsquedas con muchos descendientes compartiendo material posicional. La compatibilidad incremental la determina la API del evaluador; `boost` no transforma automáticamente NPZ o CLASSIC en incrementales. Sus pesos no son intercambiables con Cerebrum-2.

### Cerebrum-2
Clase `CerebrumEvaluator`, arquitectura cuantizada fija `2×(768→256)→32→1`. Acepta exportación textual o imagen binaria `.nn`. Valida encabezados, tamaños y parámetros antes de cargar; su salida es convertida a centipeones blancos.

### Grumpy/Bashful 
Modelo muy compacto con aritmética entera y acumuladores de 8 componentes por perspectiva; toma exactamente el formato de red `GRMP0001` con 105 palabras de 12 bytes más 44 bytes de cabecera. Verifica hash del payload, descomprime pesos y agrega características de piezas por color/posición. Si bien es una red NNUE en arquitectura tiene diferencias con un checkpoint `.npz` por lo que se lo denomina formato *grumpy*, o su versión con mayor entrenamiento *bashful* (si, por los enanos gruñones de la película Blancanieves).

### Microchess
El módulo contiene `PieceTable`, funciones de medidas `mob`, `mx`, capturas amenazadas, `Janus` y `ExchangeResult`, y una interfaz de evaluación de candidatos. Su `evaluate(board)` devuelve valor estático basado en material/actividad, mientras `evaluate_candidate` permite aplicar heurísticas de movimiento. Esto reproduce ideas históricas sin restringirse a la memoria del 6502 original.

### StockfishEvaluator
Inicia una instancia de Stockfish para extraer una evaluación de posición, con opciones `stockfish-path`, red opcional, timeout, profundidad de chequeo y cache. No confundir `stockfish` evaluador con `stockfish` player: el segundo escoge jugada; el primero proporciona un escalar a la búsqueda interna de otro player. El parsing de mate, el signo y estados terminales requieren tratamiento especial.

### KerasEvaluator
Carga el modelo TensorFlow solicitado por `network` y permite evaluar lotes de posiciones. El código transforma una salida normalizada $v\in(-1,1)$ mediante una función log-odds aproximadamente $\mathrm{cp}=\ln((1+v)/(1-v))/0.00368208$; cerca de extremos hay saturación. El costo real depende del modelo y de la disponibilidad de TensorFlow en la plataforma.

### LC0Evaluator
Carga un checkpoint Lc0 mediante bindings Python y backend (`eigen`, `onnx-dml`, etc., si instalados). `evaluate_pv` construye $P(s,a)$ sobre jugadas legales y $(W,D,L)$ desde el bando que mueve; $Q=W-L$. Para reutilizar una red LC0 en alpha–beta se convierte a CP mediante la transformación **heurística**

$$e_{cp}(s)=\sigma(s)\,2c\text{atanh}(\text{clip}(W-L,-0.999,0.999)),\quad c=400\text{ por defecto}.$$

La equivalencia con CP calibrados no está garantizada; no usa el árbol MCTS de `lc0.exe`. Se controla historial para los planos de entrada y cache LRU neuronal independiente del árbol.

### TinyGyalEvaluator
Utiliza inferencia específica de red pequeña, decodificación de planos/slots de política, WDL y CP compatibles con MCTS. La clase es distinta del player `picoalpha` que controla un ejecutable; por ello `alphazero/tinygyal` es una combinación Python válida, mientras `picoalpha/tinygyal` es rechazada como combinación de fábrica (debe usar `null`).

### ZClassicEvaluator / ZNpzEvaluator
Son envoltorios `ValuePolicyEvaluator` que convierten un evaluador de valor scalar a interfaz P/V. La normalización de valor puede describirse por $v(s)=\tanh(e_{turn}(s)/\text{z-value-scale})$. Con `z-policy=uniform`, $P(s,a)=1/|A(s)|$; con `softmax`, la política se obtiene evaluando sucesores:

$$P(s,a)=(1-\epsilon)\frac{\exp(q_a/\tau)}{\sum_b\exp(q_b/\tau)}+\frac{\epsilon}{|A(s)|}.$$

Los parámetros son `z-temperature`, `z-value-scale`, `z-uniform-mix`, `z-policy`. Este experimento **no demuestra** que la política aprendida de LC0 esté disponible: es una prior derivada de valores, y puede ser más costosa por expansión.

### BellmanR

Tabla de acciones y resultados. Para cada jugada admisible verifica $N=W+D+L$ y $R=W-L$, impone $N\geq n_{min}$ y calcula una estimación regularizada $\mu=(W-L)/(N+3\alpha)$; una función `score(...)` adicional incorpora los parámetros de decisión ($\alpha,\lambda$). No se debe equiparar el número histórico de visitas $N$ con nodos evaluados en esta búsqueda. `evaluate(board)` utiliza el evaluador Grumpy alternativo, no el $Q$ de la acción seleccionada.

### NULL
No se usa para jugar deliberadamente con un «valor igual a cero». Señala solamente que la evaluación será realizada por el programa externo llamado como motor (típicamente Stockfish, Lc0 u otro motor delegado) los que asumen la responsabilidad de evaluar. En el caso del jugador  `random` expresa que no se realizan consultas de valor, simplemente el motor elige al azar una jugada legal para la configuración del tablero.

## Matriz de admisibilidad

En general se trata que se puedan cruzar casi con arbitrariedad motores y evaluadores, pero algunas condiciones de borde pueden restringir las opciones o el tipo de interfaz que deben ser utilizadas en la comunicación.

| Player | `classic` | `npz` | `cerebrum-1.1` | `cerebrum-2` | `grumpy` | `microchess` | `stockfish` | `keras` | `lc0` | `tinygyal` | `zclassic` | `znpz` | `bellmanR` | `null` |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| `sargon` | S | S | S | S | S | S | S | S | S | S | S | S | ! | — |
| `sargon-plus` | S | S | S | S | S | S | S | S | S | S | S | S | ! | — |
| `cerebrum` | S | S | S | S | S | S | S | S | S | S | S | S | ! | — |
| `microchess` | S | S | S | S | S | S | S | S | S | S | S | S | ! | — |
| `doc` | S | S | S | S | S | S | S | S | S | S | S | S | ! | — |
| `bellman` | — | — | — | — | — | — | — | — | — | — | — | — | B | — |
| `keras` | S | S | S | S | S | S | S | S | S | S | S | S | ! | — |
| `alphazero` | — | — | — | — | — | — | — | — | P | P | P | P | — | — |
| `random` | — | — | — | — | — | — | — | — | — | — | — | — | — | N |
| `stockfish` | — | — | — | — | — | — | — | — | — | — | — | — | — | N |
| `lc0` | — | — | — | — | — | — | — | — | — | — | — | — | — | N |
| `sunfish` | ! | ! | ! | ! | ! | ! | ! | ! | ! | ! | ! | ! | ! | — |
| `external` | — | — | — | — | — | — | — | — | — | — | — | — | — | N |
| `picosargon` | — | — | — | — | — | — | — | — | — | — | — | — | — | N |
| `picoalpha` | — | — | — | — | — | — | — | — | — | — | — | — | — | N |
| `picokeras` | — | — | — | — | — | — | — | — | — | — | — | — | — | N |
| `alphazero-x86` | — | — | — | — | — | — | — | — | — | — | — | — | — | N |

En la tabla **S** indica aceptado  por factory con evaluador escalar; **P** que exige interfaz `evaluate_pv` es decir que se utiliza una evaluación de doble cabeza (valor y política), para el caso de doble cabeza específico de la ecuación de Bellman se utiliza **B**, finalmente  **N** indica  `null`

Si bien los motores y evaluadores pueden ser intercambiables sus propias lógicas le asignan un significado semántico no necesariamente uniforme a los conceptos de profundidad, nodos, tiempo de proceso y rendimiento.

## Reglas de `factory.build_engine`

1. El identificador del player se normaliza a minúsculas; se crea el evaluador **antes** del player.
2. Si el player es `alphazero`, el evaluador por defecto es `lc0`, y se admiten únicamente `lc0`, `tinygyal`, `znpz`, `zclassic`.
3. Si el player está en `{stockfish, random, lc0, picosargon, external, picoalpha, alphazero-x86, picokeras}`, el evaluador implícito es `null` y cualquier otro nombre es rechazado.
4. Para los otros players el evaluador por defecto es `classic`, y el literal `null` es rechazado; `bellman` agrega la exigencia `bellmanR`.
5. `boost`/`turbo` distintos de cero se rechazan fuera de `sargon-plus` y sus alias.
6. `player=keras` recibe `nodes` como profundidad; `stockfish` interpreta `nodes` como presupuesto de nodos UCI. El mismo campo posee semánticas distintas.
7. `player=cerebrum` recibe `qdepth` del resolver general (por defecto 2), aunque su propio constructor define 0; por ello el default real de factory no coincide con el default de clase ni necesariamente con el texto antiguo.
8. `player=sargon` recibe profundidad y qdepth generales, pero fuerza internamente qdepth=0 e `iterative_deepening=False`. Configurar `qdepth>0` genera advertencia y **no** prolonga su árbol.
9. `player=sunfish` queda fuera del conjunto monolítico del punto 3: fábrica deja crear un evaluador aunque `ExternalUCIPlayer` no lo necesite.
10. Los alias de evaluator se aplican en `create_evaluator`, después de ciertas restricciones que operan por cadena literal en factory. Esto impide afirmar que todos los alias son válidos en todas las posiciones.

## Implementaciones de alta performance

La implementación experimental está basada en el uso de una plataforma desplegada en Python, esto hace que sea sencillo de integrar, probar, modificar y evaluar. También es mucho mas facil para capturar condiciones especiales y errores de lógica.

En ocasiones, la performance estará dada por la implementación del motor externo real, tales son los casos de stockfish y leela chess zero, que son motores nativos compilados para una determinada plataforma (por ejemplo Windows o Mac).

Pero para los motores experimentales el uso real implica utilizar presupuestos de tiempo, usualmente definidos con el 
parámetro **tmax**, y siendo Python un lenguaje interpretado es posible que la potencia real ajedrecistica se vea restringida
si se acota el tiempo máximo disponible.

Por eso cuando se obtiene un algoritmo de buena fuerza ajedrecistica, medido mediante el test de Bratko-Posek o mediante cálculo de ELO al jugar con otros motores, pero sin restricción de tiempo es necesario mantener su competitividad generando una implementación de alta performance, y eso se logra mediante la creación de versiones en formato ejecutable.

Eso se nota particularmente en las plataformas mas pequeñas, como por ejemplo las placa Raspberry Pico, donde si bien existe una implementación del interprete Python (TinyPython), la misma es dos órdenes de magnitud mas lenta que una versión del mismo algoritmo implementado en forma de binario nativo.

La estrategia de implementación consiste en implementar versiones especiales de alta performance de los distintos algoritmos siguiendo un esquema repetitivo:

1. Se evalúa el algoritmo con una arquitectura jugador-evaluador operando en la plataforma nurse.
   1. Evaluación de performance cruda mediante benchmark contra el set Bratko-Posek.
   2. Evaluación de performance ajedrecistica contra motor de referencia.
2. Se genera un proyecto separado de Nurse donde se crean los sources dedicados, las herramientas necesarias para entrenamiento, construcción y ejecución además de los archivos de configuración y **assets** (típicamente redes).
3. Se genera una versión de alta performance, usualmente en C++, con jugador y evaluador integrado, esta versión sigue utilizando redes externas (igual que la versión nurse), usualmente se generan las versiones Windows, Linux  MacOS.
4. Para el caso de Raspberry Pico la red puede integrarse dentro del código, en algunos casos previo un proceso de cuantización de pesos para pasar de fp32 a INT8, INT4 o incluso BIT. Esta versión se identifica usualmente con versión ARM.

## AlphaZero (C++)

La implementación `AlphaZero` es un motor de ajedrez autónomo escrito en C++17, que combina una búsqueda Monte Carlo Tree Search (MCTS), guiada mediante PUCT, con los mecanismos de inferencia neuronal de Leela Chess Zero (Lc0).

Si bien el nombre es igual que el motor original de DeepMind no se basa estrictamente en el mismo para ser implementado, solo se trata de una razonable implementación de los algoritmos en base a información pública disponible.

La característica arquitectónica más importante es que AlphaZero no utiliza `lc0.exe` como motor de juego. Reutiliza directamente componentes C++ de Lc0 para representar posiciones, generar movimientos legales y ejecutar las redes neuronales, pero implementa su propio algoritmo de búsqueda y su propio protocolo UCI.

La auditoría del código permite establecer cinco conclusiones:

1. Windows x86-64 y Debian ARM64 utilizan esencialmente el mismo código C++ del motor. Las diferencias principales están en el sistema de compilación, la arquitectura del procesador y los backends de inferencia.
2. Windows dispone de aceleración GPU mediante ONNX Runtime y DirectML, además de una alternativa CPU basada en Eigen.
3. Debian ARM64, particularmente Raspberry Pi, utiliza el backend CPU Eigen con OpenBLAS. La configuración actual no incorpora aceleración GPU equivalente a DirectML.
4. No existe una obligación de usar redes neuronales distintas entre plataformas. Ambas pueden utilizar el mismo archivo de pesos LC0 compatible, aunque el backend, el rendimiento y las posibles diferencias numéricas cambien.
5. En Nurse  deben distinguirse dos jugadores: `alphazero`, implementado en Python, y `AlphaZero-X86`, que invoca el motor C++ externo. Sus contratos de evaluación son diferentes.

### Comparación de las implementaciones

| Característica          | AlphaZero Python               | AlphaZero C++ Windows | AlphaZero C++ Debian/RPi |
| ----------------------- | ------------------------------ | --------------------- | ------------------------ |
| Player Nurse       | `alphazero`                    | `AlphaZero-X86`       | `AlphaZero-X86`          |
| Lenguaje de búsqueda    | Python                         | C++17                 | C++17                    |
| Algoritmo               | MCTS/PUCT                      | MCTS/PUCT             | MCTS/PUCT                |
| Evaluación neuronal     | Evaluador Python seleccionable | LC0 C++ integrado     | LC0 C++ integrado        |
| Comunicación con Sargon | Llamadas internas              | UCI externo           | UCI externo              |
| Backend típico          | Depende del evaluador          | ONNX-DirectML         | Eigen/OpenBLAS           |
| Aceleración             | Depende del evaluador          | GPU o CPU             | CPU                      |
| Archivo de pesos        | Depende del evaluador          | LC0 `.pb.gz`          | LC0 `.pb.gz`             |

### Arquitectura interna del programa C++

El archivo principal de la implementación es:

`AlphaZero/src/akkad_alphazero_main.cc`

Está organizado alrededor de cuatro clases o estructuras fundamentales.

* Nurse 
  * Factory → AlphaZeroX86UCIPlayer
  * Protocolo UCI
  * Engine (C++17)
  * Estado UCI · opciones · posiciones · hilo de búsqueda
* MCTS + Node
  * Selección PUCT · expansión · retropropagación · decisión
* LC0Inference
  * BackendManager → EvaluateBatch()
* Windows
  * ONNX / DirectML / GPU
* Debian ARM64
  * Eigen / OpenBLAS / CPU

La clase `Engine` administra el estado del motor, incluyendo `Settings`, `PositionHistory`, la instancia de `LC0Inference`, un hilo de búsqueda y una bandera atómica de cancelación.

Implementa los comandos `uci`, `isready`, `ucinewgame`, `setoption`, `position`, `go`, `stop` y `quit`.

La búsqueda se ejecuta en un `std::thread`, lo que permite recibir `stop` mientras se realiza la búsqueda. Las salidas UCI se serializan mediante un `std::mutex`.

Una particularidad importante: cuando cambia una opción mediante `setoption`, se invalida la instancia neuronal, que debe construirse nuevamente. Además, `ucinewgame` libera el backend y no conserva el árbol MCTS previo.

`LC0Inference` es utilizada para la evaluación neuronal, esta clase constituye el punto de integración entre el algoritmo MCTS propio de Akkad y las bibliotecas C++ de Lc0.

Utiliza:

```
SharedBackendParams::Populate(&parser_);

backend_ = BackendManager::Get()->CreateFromName(
    s.backend,
    parser_.GetOptionsDict()
);
```

Para evaluar una posición prepara un objeto `EvalPosition` y llama:

```
backend_->EvaluateBatch(
    std::span<const EvalPosition>(&pos, 1)
);
```

Este detalle es fundamental: la implementación llama a la API de evaluación por lotes, pero actualmente envía un lote de una sola posición.

Por consiguiente, no está explotando la capacidad de inferencia masiva que podría mejorar el rendimiento de algunas GPU.

La evaluación entrega:

- Un valor $$q$$, desde la perspectiva del jugador que debe mover.
- Un vector de probabilidades de política $$p_i$$, asociado a los movimientos legales.

La implementación sanea valores de política negativos o no finitos, normaliza las probabilidades y, si todas son nulas, utiliza una distribución uniforme.

Cada nodo mantiene cinco estructuras principales:

| Campo      | Tipo C++                   | Función                       |
| ---------- | -------------------------- | ----------------------------- |
| `moves`    | `vector<Move>`             | Movimientos legales           |
| `priors`   | `vector<float>`            | Probabilidades neuronales     |
| `visits`   | `vector<int>`              | Visitas de cada arista        |
| `sums`     | `vector<double>`           | Suma de resultados acumulados |
| `children` | `vector<unique_ptr<Node>>` | Descendientes                 |
| `expanded` | `bool`                     | Estado de expansión           |

No se almacenan tablas de transposición ni estadísticas persistentes entre búsquedas. El árbol se crea para cada llamada a `go` y se destruye al finalizar.

La clase `MCTS` implementa cuatro operaciones: selección, expansión, evaluación y retropropagación.

Su diseño es semejante al del player Python `alphazero.py`, pero no es una traducción completamente equivalente en sus límites de recursos y tratamiento de estados.

### Implementación del algoritmo

Una red compatible con la interfaz de Lc0 representa una función:

$$f_\theta(s)=(\mathbf p_\theta(s),v_\theta(s))$$

donde:

- $s$ representa una posición con su historial relevante.
- $\theta$ representa los parámetros entrenados de la red.
- $\mathbf p_\theta(s)$ es la política de movimientos.
- $v_\theta(s)$ es la estimación del resultado de la partida.

Para redes con una cabeza WDL (victoria, tablas, derrota), el valor puede representarse como:

$$v(s)=P(W\mid s)-P(L\mid s)$$

y queda normalmente restringido a:

$$-1\le v(s)\le 1$$

En `LC0Inference::eval`, Akkad utiliza el campo `q` que devuelve Lc0, sin reconstruir manualmente WDL. Esto permite que el backend gestione las particularidades de la representación neuronal.

La distribución de política se normaliza sobre los movimientos legales:

$$P(a_i\mid s)= \frac{\max(0,p_i)} {\sum_{j\in A(s)}\max(0,p_j)}$$

con un tratamiento adicional para valores no finitos y suma nula.

La selección mediante *PUCT* ocasiona que el algoritmo seleccione la jugada que maximiza:

$$a^\*=\arg\max_a \left[ Q(s,a)+U(s,a) \right]$$

donde:

$$Q(s,a)= \begin{cases} \dfrac{W(s,a)}{N(s,a)}, & N(s,a)>0\\\ 0, & N(s,a)=0 \end{cases}$$

y:

$$U(s,a)= c_{\mathrm{puct}}P(s,a) \frac{\sqrt{\max(1,\sum_b N(s,b))}}{1+N(s,a)}$$

El parámetro `Cpuct` determina la importancia de explorar movimientos poco visitados pero prometedores según la red.

Un valor elevado favorece la exploración. Un valor reducido aumenta la explotación de las ramas que ya presentan buenos resultados.

En la configuración C++ actual:

$$c_{\mathrm{puct}}=1.5$$

La implementación utiliza un PUCT relativamente sencillo, con una constante fija. No reproduce necesariamente todas las heurísticas modernas del buscador oficial de Lc0, como las diversas formas de ajuste de exploración, procesamiento por lotes o reutilización sofisticada de información.

Si el nodo seleccionado no está expandido:

1. Se generan los movimientos legales con las clases de ajedrez de Lc0.
2. Se solicita una evaluación neuronal.
3. Se almacenan los priors y se inicializan las estadísticas.
4. Se devuelve el valor $$v(s)$$ para retropropagar.

La expansión inicial de la raíz se efectúa antes de comenzar el contador de simulaciones.

Si una posición es terminal, el código devuelve:

$$v_{\text{terminal}}= \begin{cases} +1 & \text{si ganó el jugador que debe mover}\\ 0 & \text{si hay tablas}\\ -1 & \text{si perdió el jugador que debe mover} \end{cases}$$

La interpretación se realiza mediante el resultado de partida calculado sobre `PositionHistory`.

Al retroceder desde un nodo descendiente al padre (retropropagación), se invierte el signo del valor:

$$v_{\text{padre}}=-v_{\text{hijo}}$$

Luego:

$$N(s,a)\leftarrow N(s,a)+1$$

$$W(s,a)\leftarrow W(s,a)+v_{\text{padre}}$$

Esto es necesario porque el valor neuronal está expresado desde la perspectiva del jugador que debe mover. En un juego de suma cero, el beneficio de un jugador es el perjuicio de su adversario.

Al finalizar, no se elige necesariamente el movimiento con mayor valor neuronal.

Se prioriza, lexicográficamente:

$$a^*=\arg\max_a \left(N(s,a),Q(s,a),P(s,a)\right)$$

Es decir, primero las visitas, luego el valor medio y finalmente la probabilidad de política.

Si ninguna arista fue visitada, se selecciona el movimiento con mayor prior neuronal.

Esto distingue al algoritmo MCTS de un evaluador que simplemente elige:

$$a^*=\arg\max_a v(s_a)$$

El motor transforma el valor $q$ en una puntuación aproximada expresada en *centipeones*

$cp=400, \text{atanh}(q)$

equivalentemente:

$$cp=200\ln\left(\frac{1+q}{1-q}\right)$$

Antes de la conversión restringe $q$ al intervalo $[-0.999,0.999]$.

Esto sirve para presentar una puntuación compatible con la telemetría UCI, pero no convierte la evaluación neuronal en una medida material de centipeones equivalente a la de Stockfish.

La función tampoco representa una calibración experimental universal de fuerza o probabilidad de victoria.

### Parámetros de ejecución y límites de la implementación

Los valores siguientes proceden de `AlphaZero/src/config.h` de la línea de base examinada.

| Parámetro        | Valor C++ predeterminado | Interpretación                           |
| ---------------- | ------------------------ | ---------------------------------------- |
| `WeightsFile`    | Vacío                    | Es obligatorio proporcionar una red      |
| `Backend`        | `onnx-dml`               | Backend predeterminado del fuente        |
| `BackendOptions` | `gpu=0`                  | Selección de GPU DirectML                |
| `Simulations`    | 1000                     | Presupuesto de simulaciones              |
| `MaxTreeNodes`   | 0                        | Sin límite explícito de nodos expandidos |
| `Cpuct`          | 1.5                      | Constante PUCT                           |
| `TMax`           | 10000 ms                 | Presupuesto temporal                     |
| `Timeout`        | 60000 ms                 | Techo de tiempo configurado              |
| `Verbose`        | 1                        | Opción de verbosidad                     |

Algunas observaciones importantes.

1.  `go nodes N` se interpreta como presupuesto de simulaciones, no como cantidad de posiciones expandidas. Por ello, el campo `nodes` de la telemetría se corresponde con simulaciones realizadas. El número de nodos expandidos aparece por separado como `tree_nodes`.

2. `go movetime N` modifica el presupuesto temporal de esa búsqueda. El código aplica después el límite `Timeout` si corresponde.

3. el límite temporal no interrumpe una inferencia neuronal que ya se encuentra ejecutándose. Además, el código comprueba el tiempo entre simulaciones y permite que la primera termine.

4. `MaxTreeNodes` limita expansiones del árbol, pero no es una medición estricta del total de memoria consumida por la búsqueda. Es un control lógico de nodos, no un allocator con presupuesto exacto.

5. la clase `MCTS` es esencialmente secuencial. El hilo creado por `Engine` permite gestionar la comunicación UCI durante la búsqueda, pero no convierte la propia búsqueda en MCTS paralelo.

Por tanto, el programa es un motor inspirado en AlphaZero que utiliza los evaluadores neuronales de Lc0, no una copia de la implementación integral de DeepMind ni del buscador completo de Leela Chess Zero.

## picoSargon (C++)

La implementación de `picoSargon` es un motor de ajedrez escrito en C++, concebido para combinar un algoritmo de búsqueda de la familia Sargon-Plus con una red neuronal compacta derivada de Grumpy/Bashful.

A diferencia de AlphaZero, que utiliza MCTS y una red con salidas de política y valor, picoSargon utiliza búsqueda Negamax con poda alfa-beta, donde la red neuronal desempeña exclusivamente la función de evaluación estática.

1. Las versiones Windows x86-64 y Debian ARM64 comparten prácticamente el mismo núcleo de búsqueda, representación del tablero y evaluación Grumpy.
2. La versión para microcontroladores ARM incorpora modificaciones específicas de memoria, firmware, comunicación TCP/Wi-Fi y paralelismo.
3. Las tres plataformas utilizan exactamente los mismos pesos Grumpy/Bashful en la línea de base examinada.
4. La NNUE tiene 8 neuronas acumuladoras por perspectiva, características factorizadas por casilla y tipo de pieza, y 8 conjuntos de parámetros de salida seleccionados según la cantidad de piezas.
5. La modalidad ARM `TWINS` reparte los movimientos de la raíz entre ambos núcleos en el caso del procesador Raspberry Pico y utiliza una cota alfa compartida para reducir búsquedas innecesarias. No realiza balanceo dinámico de tareas mediante una cola de trabajo.
6. Los pesos comprimidos están embebidos en Flash en ARM, pero la implementación actual descomprime cada red a 1.680 bytes de RAM. Por tanto, no cumple literalmente el objetivo de mantener todos los pesos exclusivamente en Flash.

La red NNUE utilizada utiliza una representación considerablemente más compacta, que examinaremos matemáticamente.

El núcleo se organiza en tres clases principales: `Board`, `Grumpy` y `Engine`.

Interfaz UCI
Windows/Linux: consola · Pico ARM: TCP/Wi-Fi
Engine — búsqueda
    Iterative deepening · Negamax · α-β · PVS · LMR · TT · Quiescence
Board
    Mailbox 120 · movimientos · legalidad · repetición
Grumpy
    Características · acumuladores enteros · salida neuronal
Infraestructura de plataforma
    Memoria · reloj · sistema operativo · núcleos

En `board.hpp`, la clase `Board` contiene:

```
std::array<uint8_t,120> cells{};
int turn=1, ep=-1, halfmove=0, fullmove=1;
uint8_t castling=15;
```

La representación es un tablero mailbox 120: una matriz conceptual de 10 columnas y 12 filas, donde las 64 casillas de ajedrez ocupan una región interior rodeada de casillas de protección.

La transformación de una casilla de índice $$s$$, entre 0 y 63, a su representación mailbox es:

$$m(s)=21+10\left\lfloor\frac{s}{8}\right\rfloor+(s\bmod8)$$

Este modelo facilita comprobar movimientos mediante desplazamientos constantes, evitando que los recorridos salgan inadvertidamente de los límites del tablero.

La clase también mantiene el estado de enroque, captura al paso, contador de medio movimiento, número de jugada y un historial de posiciones que permite comprobar repeticiones.

En ARM, la variante `TWINS` agrega una interfaz para reutilizar buffers de movimientos legales y candidatos, reduciendo asignaciones dinámicas durante la búsqueda.

El motor utiliza una búsqueda de suma cero. Su ecuación fundamental es:

$$V(s,d)=\max_{a\in A(s)}[-V(T(s,a),d-1)]$$

con evaluación neuronal al alcanzar una hoja.

La poda alfa-beta mantiene dos cotas:

$$\alpha\le V(s,d)\le\beta$$

Cuando se demuestra que una rama no puede mejorar el resultado del jugador actual, se interrumpe su exploración.

La implementación combina varias heurísticas:

| Técnica                | Objetivo                                        | Implementada   |
| ---------------------- | ----------------------------------------------- | -------------- |
| Iterative deepening    | Buscar sucesivamente a mayor profundidad        | Sí             |
| Negamax alfa-beta      | Reducir el árbol explorado                      | Sí             |
| PVS                    | Buscar alternativas con ventanas estrechas      | Sí             |
| Quiescence             | Resolver continuaciones tácticas en las hojas   | Sí             |
| LMR                    | Reducir la profundidad de jugadas tardías       | Sí             |
| Check extension        | Extender determinadas posiciones con jaque      | Sí, acotada    |
| Reverse futility       | Evitar ramas poco prometedoras                  | Sí             |
| Tabla de transposición | Reutilizar evaluaciones previamente calculadas  | Sí             |
| Killer moves           | Mejorar el ordenamiento                         | Sí             |
| History heuristic      | Priorizar movimientos históricamente favorables | Sí             |
| Aspiration windows     | Buscar alrededor de la evaluación anterior      | Con `STEROIDS` |
| SEE                    | Estimar intercambios de material                | Con `STEROIDS` |
| Razoring               | Reducir determinadas búsquedas superficiales    | Con `STEROIDS` |

El código define una tabla de transposición de 256 entradas por instancia de `Engine`, con clave, profundidad, puntuación, tipo de cota y mejor movimiento.

Esta tabla es deliberadamente pequeña frente a las utilizadas por motores de escritorio. La decisión reduce memoria, aunque aumenta las colisiones y limita la reutilización de posiciones.

Cuando se alcanza profundidad cero, el motor no evalúa siempre inmediatamente la posición.

Si el rey no está en jaque, calcula primero una evaluación estática (stand pat) y continúa explorando capturas y promociones mientras exista presupuesto quiescence.

En forma simplificada:

$$Q(s,\alpha,\beta)= \max\left( E(s), \max_{a\in A_{\text{tácticas}}(s)} [-Q(T(s,a),-\beta,-\alpha)] \right)$$

Esta formulación requiere un tratamiento especial cuando el rey está en jaque, porque no es válido quedarse inmóvil o considerar exclusivamente capturas.

El código contempla esa situación generando las evasiones legales.

La opción de compilación `STEROIDS` agrega tres mecanismos principales:

- Aspiration windows: alrededor del resultado de la profundidad anterior, iniciando con un margen de 60 unidades de puntuación y ampliándolo cuando la búsqueda falla por arriba o por abajo.
- SEE (Static Exchange Evaluation): estima secuencias legales de recapturas sobre una misma casilla, con límite de profundidad, para mejorar el ordenamiento de capturas.
- Razoring: ante ciertas posiciones superficiales cuyo valor está suficientemente por debajo de alfa, utiliza una búsqueda quiescence para comprobar si corresponde evitar la búsqueda completa.

Estas técnicas cambian el coste de cada nodo y el árbol explorado. No representan modificaciones de la red neuronal.

La red empleada es una función neuronal compacta de valoración de posiciones, con dos perspectivas de características y aritmética entera.

No es una NNUE convencional de gran dimensión como las empleadas por Stockfish moderno. Es una arquitectura NNUE-like reducida, optimizada para almacenamiento y cálculo en dispositivos con recursos limitados.

El archivo de la red propiamente dicha ( `grumpy.bin` o `bashful.bin`) contiene 1.304 bytes.

Su distribución es:

| Segmento     | Bytes | Contenido                       |
| ------------ | ----- | ------------------------------- |
| Firma        | 8     | `GRMP0001`                      |
| Contador     | 4     | 105 grupos                      |
| Hash SHA-256 | 32    | Integridad del payload          |
| Payload      | 1.260 | Parámetros comprimidos a 6 bits |
| Total        | 1.304 | Archivo completo                |

Cada grupo de 12 bytes representa 96 bits, suficientes para almacenar 16 valores de 6 bits.

Por tanto:

$$105\times16=1680$$

El resultado de descomprimir la red son 1.680 parámetros, cada uno almacenado en un byte.

La estructura efectiva es:

| Parámetros                       | Cantidad | Función                               |
| -------------------------------- | -------- | ------------------------------------- |
| Transformador de características | 1.536    | Pesos factorizados por fila y columna |
| Bias de las 8 neuronas           | 8        | Inicialización de acumuladores        |
| Pesos de salida                  | 128      | 8 buckets × 16 entradas               |
| Bias de salida                   | 8        | Uno por bucket                        |
| Total                            | 1.680    | Parámetros de 6 bits                  |

La representación considera las combinaciones de:

- 2 colores.
- 6 tipos de pieza.
- 64 casillas.

Esto produce $2\times6\times64=768$ características posibles.

En lugar de almacenar una matriz densa de \$768\times8=6144\$ pesos independientes, Grumpy factoriza las contribuciones espaciales.

Para una característica $f=(c,p,r,k)$, el peso que recibe la neurona $$j$$ se reconstruye como:

$$w_{f,j}=w^{\text{fila}}_{c,p,r,j} +w^{\text{columna}}_{c,p,k,j}$$

donde $$r$$ es la fila y $$k$$ la columna de la pieza. Cada combinación de color y tipo de pieza necesita $(8+8)\times8=128$ parámetros. Como existen 12 combinaciones de color y tipo $12\times128=1536$. Esta factorización reduce los 6.144 pesos de una matriz densa equivalente a 1.536 valores almacenados: una reducción del 75 %. La operación reconstruye los pesos cuando los necesita, evitando mantener una matriz densa en memoria. El evaluador construye dos vectores $\mathbf a,\mathbf c\in\mathbb Z^8$
Uno corresponde a la disposición de piezas observada desde una perspectiva y el otro a su representación transformada. Para cada pieza ocupante se acumulan las contribuciones correspondientes:

$$a_j=b_j+\sum_{f\in F(s)}w_{f,j}$$
$$c_j=b_j+\sum_{f\in F'(s)}w_{f,j}$$

La segunda perspectiva utiliza una transformación de orientación expresada en C++ mediante:

```
f1 = (...) ^ 56;
```

En la numeración de casillas utilizada, el XOR con 56 invierte la orientación vertical del tablero. Se mantienen ocho neuronas para cada perspectiva, es decir, 16 valores disponibles para la salida. Aunque la representación permite una estrategia de actualización incremental, el código actual reconstruye los acumuladores recorriendo todas las piezas en cada llamada a `evaluate()`. No conserva acumuladores actualizados a través de `push()` y `pop()`. Esto es una diferencia importante frente a una NNUE incremental de mayor complejidad. La red utiliza una activación acotada:

$$\phi(x)=\min(32,\max(0,x))$$

Es una variante de ReLU recortada. Su principal ventaja es que opera exclusivamente con enteros y limita las amplitudes utilizadas en la capa de salida. La arquitectura utiliza ocho grupos de pesos de salida (buckets). La selección depende del número total de piezas $$n$$: 

$$b=\left\lfloor\frac{n-2}{4}\right\rfloor$$

para el rango permitido por el evaluador. Por ejemplo:

| Piezas en el tablero | Bucket |
| :------------------: | :----: |
| 2–5                  | 0      |
| 6–9                  | 1      |
| 10–13                | 2      |
| 14–17                | 3      |
| 18–21                | 4      |
| 22–25                | 5      |
| 26–29                | 6      |
| 30–32                | 7      |

Esto permite utilizar distintos coeficientes de evaluación según la fase aproximada de la partida, sin tener que ejecutar ocho redes completas. Para el bucket \$b\$, el cálculo es:

$$z_b = 8\beta_b+ \sum_{j=0}^{15}v_{b,j}\phi(h_j)$$

donde $$h_j$$ concatena los ocho acumuladores de ambas perspectivas, comenzando por la correspondiente al jugador que mueve.

La salida neuronal se escala:

$$E_{\text{NN}}= \text{trunc}\left(\frac{400z_b}{1024}\right)$$

La división utiliza aritmética entera y truncamiento hacia cero. Grumpy no depende exclusivamente de su salida neuronal. El código agrega una evaluación material:

$$E(s)=E_{\text{NN}}(s)+E_{\text{material}}(s)$$

El material se obtiene de una constante empaquetada de 64 bits:

```
constexpr uint64_t packed = 0x3847D12C4B064ULL;
```

Para cada tipo de pieza se extrae un campo de 10 bits:

$$m_p=(packed\gg 10p)\ \&\ 1023$$

La combinación de evaluación neuronal y material proporciona una función escalar que `Engine` convierte a la perspectiva del jugador que mueve antes de usarla en Negamax. El evaluador NPZ de Nurse  incluye características de estado adicionales, como enroques, captura al paso y turno, mientras que Grumpy concentra la parte neuronal en la ubicación de las piezas y la perspectiva. 
Los derechos de enroque y otras condiciones siguen estando presentes en la representación del tablero y en las reglas de búsqueda de picoSargon, pero no forman parte de las características de entrada de Grumpy. La principal ventaja de esta arquitectura es el coste de almacenamiento. Su principal limitación es su capacidad de representación, considerablemente menor que la de redes densas y NNUE más grandes. La integración de Grumpy en memoria Flash es uno de los aspectos más importantes de la portación al RP2350. En Windows y Debian el programa carga `grumpy.bin` desde el sistema de archivos.

En ARM se utiliza el script:

`picoSargon/tools/scripts/embed_grumpy.py`

Este transforma los 1.304 bytes binarios en una cabecera C++:

`picoSargon/ARM/include/generated_grumpy.hpp`

El resultado incluye:

```
inline constexpr uint8_t GRUMPY_DATA[] = {
    // 1304 bytes de la red comprimida
};

inline constexpr size_t GRUMPY_LENGTH =
    sizeof(GRUMPY_DATA);
```

Al tratarse de datos constantes, el compilador puede ubicarlos en una sección de solo lectura del firmware, normalmente `.rodata`, enlazada en la región Flash de ejecución XIP (Execute In Place) del RP2350. En ese caso, la CPU puede acceder a los datos a través del espacio de direcciones mapeado a Flash, sin copiarlos previamente a SRAM. El origen de los pesos deja de ser un archivo externo: pasan a formar parte de la imagen del firmware.
Además, el compilador y el enlazador pueden realizar optimizaciones de deduplicación sobre constantes. Para confirmar la ocupación física definitiva de Flash es necesario inspeccionar el archivo `.map` generado al enlazar.

El archivo `twins_grumpy.hpp` declara dos arreglos constantes:

```
static const uint8_t TWINS_GRUMPY_A[] = { ... };
static const uint8_t TWINS_GRUMPY_B[] = { ... };
```

Ambos contienen los mismos pesos.

Durante la inicialización:

```
neural.load_blob(TWINS_GRUMPY_A, TWINS_GRUMPY_BYTES);
twin_neural.load_blob(TWINS_GRUMPY_B, TWINS_GRUMPY_BYTES);
```

Esto crea dos instancias independientes del evaluador.  No se duplican los pesos porque cada núcleo necesite una red distinta. Se duplican porque la implementación organiza dos objetos de evaluación independientes, uno asociado a cada motor. La arquitectura de Grumpy ofrece una oportunidad interesante. Como los parámetros de entrada están cuantizados a seis bits y la red es pequeña, se podría modificar `Grumpy` para conservar únicamente un puntero a los datos comprimidos en Flash:

```
class Grumpy {
    const uint8_t* compressed_ = nullptr;
};
```

Después, cada peso se reconstruirá directamente desde Flash mediante una función de extracción de seis bits. Una segunda opción sería generar durante la compilación una tabla de 1.680 bytes ya descomprimida y declarada `const`, evitando la descompresión en el arranque.

| Estrategia                                  | Flash por red | RAM de pesos       | Coste de evaluación                                   |
| ------------------------------------------- | ------------- | ------------------ | ----------------------------------------------------- |
| Actual: comprimida + descompresión a RAM    | 1.304 B       | 1.680 B            | Menor                                                 |
| Lectura comprimida directamente desde Flash | 1.304 B       | Prácticamente cero | Mayor                                                 |
| Tabla descomprimida `const` en Flash        | 1.680 B       | Prácticamente cero | Comparable al actual, con posible coste de acceso XIP |

En TWINS, los pesos neuronales no son necesariamente el mayor consumidor de SRAM.

Cada instancia de `Engine` contiene, entre otras estructuras:

- Una tabla de transposición de 256 entradas.
- Heurísticas de movimientos killer.
- Una tabla de historial de movimientos.
- Buffers persistentes para movimientos y candidatos.
- Estructuras temporales de búsqueda.
- Contadores y funciones de control.

La tabla de historial tiene:

$$2\times64\times64$$

entradas de 16 bits, lo que representa:

$$2\times64\times64\times2=16384\text{ bytes}$$

por `Engine`, sin contar alineación ni otros miembros.

Con dos motores independientes, solamente sus tablas de historial suman 32 KiB.

Además, el firmware reserva explícitamente un stack de 16 KiB para el segundo núcleo:

```
alignas(8) uint32_t twin_stack[4096];
```

Esto explica por qué el análisis de SRAM debe considerar tanto los pesos de la red como el estado completo de búsqueda. Optimizar 3.360 bytes de parámetros es útil, pero no elimina los costes de duplicar el motor.

### TWINS: algoritmo multinúcleo ARM

El RP2350 dispone de dos núcleos Cortex-M33. La implementación `TWINS` aprovecha ambos para distribuir la búsqueda alfa-beta.

La arquitectura está implementada principalmente en:

- `picoSargon/ARM/src/pico_main.cpp`
- `picoSargon/ARM/src/engine.cpp`
- `picoSargon/ARM/include/engine.hpp`

El punto central es que no se comparte un árbol de búsqueda mutable. Cada núcleo posee su propia instancia del motor, tablero, tabla de transposición y evaluador. Únicamente se comparte determinada información de coordinación. Posición inicial y movimientos legales 

Ordenación por mejor jugada de la profundidad anterior

Core 0

Movimientos 0, 2, 4, 6…

Engine A + Grumpy A + TT A

Core 1

Movimientos 1, 3, 5, 7…

Engine B + Grumpy B + TT B

Cota alfa compartida

`std::atomic<int> twin_alpha`

Publicación de valores verificados

Barrera al finalizar la profundidad

Sincronización · comparación de resultados · siguiente iteración

En cada profundidad se construye la lista de movimientos legales de la raíz.

Si la mejor jugada de la profundidad anterior está disponible, se coloca en la primera posición.

Después, los movimientos se distribuyen alternadamente:

```
for (size_t i = 0; i < all.size(); ++i)
    (i & 1 ? right : left).push_back(all[i]);
```

Por tanto:

$$A_0={a_0,a_2,a_4,\ldots}$$

$$A_1={a_1,a_3,a_5,\ldots}$$

Esto produce un reparto estático de cantidad de movimientos aproximadamente equilibrado.

Sin embargo, la carga computacional de cada movimiento puede ser muy diferente.

Una jugada puede requerir 50.000 nodos y otra solamente 500. Por consiguiente, distribuir el mismo número de movimientos no implica distribuir el mismo trabajo.

Para cada profundidad $$d$$:

1. El núcleo 0 ordena los movimientos de la raíz.
2. Divide la lista entre los dos núcleos.
3. Inicializa `twin_alpha` a un valor equivalente a menos infinito.
4. Prepara el tablero, la profundidad y la fecha límite del segundo núcleo.
5. Publica el trabajo mediante `twin_job`.
6. Ambos núcleos ejecutan `search_partition()`.
7. El núcleo 0 espera a que termine el segundo núcleo.
8. Si ambas particiones se completaron, compara los resultados y publica la mejor jugada.
9. Se inicia la profundidad siguiente, salvo que se haya alcanzado un límite.

La sincronización utiliza operaciones atómicas con semánticas `release` y `acquire`, evitando que un núcleo observe un trabajo incompleto.

La mejora fundamental respecto de dos búsquedas completamente independientes consiste en que ambos núcleos pueden publicar resultados suficientemente buenos para descartar candidatos inferiores.

Se utiliza:

```
std::atomic<int> twin_alpha{-1000000};
```

Supongamos que el núcleo 0 encuentra una jugada con puntuación:

$$V(a_0)=+80$$

Publica:

$$\alpha_{\text{global}}=80$$

Cuando el núcleo 1 comienza una nueva jugada, puede realizar una búsqueda con ventana estrecha para determinar si esa jugada supera 80.

En términos generales, la prueba consiste en:

$$V(a)>\alpha_{\text{global}}?$$

Si no supera la cota, no es necesario calcular su valor exacto para decidir si mejora la mejor jugada conocida.

La función `search_partition()` utiliza una búsqueda preliminar con una ventana de amplitud mínima.

El código relevante es:

```
value = -negamax(
    b,
    depth-1,
    qdepth_,
    -threshold-1,
    -threshold,
    1,
    false
);
```

En Negamax, la negación de los límites aparece porque la búsqueda pasa a la perspectiva del adversario. El scout busca establecer si una rama supera el valor conocido. Si no lo supera, puede descartarse como candidata a mejor movimiento global. Si potencialmente lo supera, debe realizarse una búsqueda de verificación con una ventana más amplia:

```
value = -negamax(
    b,
    depth-1,
    qdepth_,
    -INF,
    -lo,
    1,
    true
);
```

Solamente después de esa verificación se publica el resultado en `twin_alpha`. Esta distinción es esencial: una búsqueda de ventana nula puede producir una cota, no necesariamente el valor exacto de la posición. Publicar indiscriminadamente una cota como si fuera una evaluación exacta puede ocasionar podas incorrectas. El código utiliza `compare_exchange_weak` para publicar una mejora. Conceptualmente implementa:

$$\alpha_{\text{global}}\leftarrow \max(\alpha_{\text{global}},v_{\text{verificado}})$$

La operación es atómica, de manera que ambos núcleos pueden intentar actualizar la cota sin perder una mejora concurrente. La información compartida es pequeña: no hace falta copiar árboles ni sincronizar miles de posiciones. Conviene ser preciso: TWINS realiza distribución estática del trabajo con cooperación dinámica mediante alfa compartida. No implementa balanceo dinámico de carga por migración de tareas.

| Mecanismo                                         | TWINS  |
| ------------------------------------------------- | ------------ |
| División de movimientos raíz                      | Sí           |
| Reparto alternado entre núcleos                   | Sí           |
| Reordenación por mejor jugada anterior            | Sí           |
| Alfa compartida                                   | Sí           |
| Poda cooperativa                                  | Sí           |
| Cola global de trabajos pendientes                | No           |
| Work stealing                                     | No           |
| Migración de ramas entre núcleos                  | No           |
| Reparto por coste estimado                        | No           |
| Reasignación del trabajo cuando un núcleo termina | No           |

Esto tiene una consecuencia importante. Si el núcleo 0 termina en 25 ms y el núcleo 1 termina en 80 ms, el primero debe esperar al segundo antes de continuar a la siguiente profundidad. El tiempo de pared aproximado de una iteración es:

$$T_d\approx \max(T_{0,d},T_{1,d})+T_{\text{sincronización}}$$

No es:

$$T_d=\frac{T_{\text{secuencial}}}{2}$$

El rendimiento depende de la distribución del coste de las ramas, la efectividad de las podas y la sincronización.

Para dos núcleos, el speedup ideal es:

$$S_2=\frac{T_1}{T_2}=2$$

pero el tiempo real incluye trabajo secuencial, sincronización y desequilibrio. Una aproximación mediante la ley de Amdahl sería:

$$S_2\le \frac{1}{f+\frac{1-f}{2}}$$

donde $f$ representa la fracción del trabajo que no puede paralelizarse.

En alfa-beta existe otra complicación: la cantidad de nodos explorados depende del orden en que se conocen los resultados y se actualizan las cotas.

Dos ejecuciones paralelas pueden explorar más o menos nodos que la ejecución secuencial, incluso a la misma profundidad. Por eso el rendimiento no debe evaluarse únicamente contando nodos. El núcleo 0 espera a que `twin_job` indique que terminó el trabajo del núcleo 1:

```
while (twin_job.load(std::memory_order_acquire) != 2) {
    service();

    if (request_stop || request_quit ||
        !connected || deadline_expired)
        twin_stop.store(true, std::memory_order_release);

    tight_loop_contents();
}
```

Durante esta espera se continúan atendiendo el watchdog, las tareas de Wi-Fi y el control del LED. La barrera es necesaria para comparar resultados consistentes. Sin embargo, también es una fuente de ineficiencia cuando las cargas asignadas a los núcleos están muy desequilibradas.

Cada instancia de `Engine` mantiene:

- Su propia tabla de transposición.
- Sus heurísticas killer e history.
- Sus buffers temporales.
- Su estado de profundidad y contadores.
- Su propio objeto Grumpy.

Esta organización reduce la necesidad de bloqueos sobre estructuras complejas, a cambio de duplicar memoria.

La separación es especialmente razonable en un microcontrolador de dos núcleos, donde los mutex y las estructuras compartidas pueden introducir contención. La variante TWINS agrega buffers reutilizables por nivel de recursión. En `engine.hpp` se definen 56 estructuras `TwinFrame`, cada una con vectores para movimientos legales, candidatos y movimientos ordenados. El código intenta reservar capacidad de forma anticipada, evitando que las llamadas recursivas realicen continuamente asignaciones y liberaciones de memoria. Para ordenar movimientos utiliza inserción estable en los casos configurados, en lugar de depender de `std::stable_sort` y sus posibles necesidades de memoria auxiliar. También reserva historial para 128 plies por tablero de búsqueda.
La telemetría informa las reservas o crecimientos instrumentados, pero no mide todas las operaciones de asignación que pueden ocurrir en el firmware.

### Adaptaciones específicas de cada plataforma

La versión Windows se encuentra en:

`picoSargon/x86/picoSargon/`

Utiliza CMake con MSVC para compilar `host_main.cpp`, `board.cpp`, `engine.cpp` y `grumpy.cpp`.

El ejecutable carga el archivo `grumpy.bin` desde el sistema de archivos. También acepta obtener su ruta desde una entrada de `brains.json`.

La búsqueda se configura mediante comandos UCI:

```
setoption name QDepth value 2
position startpos
go depth 6 movetime 15000
```

En cada búsqueda se crea una instancia de `Engine`. La versión actual no implementa TWINS ni comparte búsquedas entre hilos.

En el `CMakeLists.txt` Windows de la línea de base, `STEROIDS` está desactivado por defecto.

La implementación Debian se encuentra en:

`picoSargon/debian/picoSargon/`

Su `CMakeLists.txt` utiliza directamente los archivos fuente del directorio Windows:

```
set(SHARED_HOST
    "${CMAKE_CURRENT_SOURCE_DIR}/../../x86/picoSargon")
```

Esto evita mantener dos copias divergentes del algoritmo.

Las diferencias son principalmente de infraestructura: GCC en lugar de MSVC, ejecutable ELF, identificación del sistema Linux, medición de memoria mediante `/proc/meminfo` y scripts Bash de construcción y ejecución.

La configuración Debian activa `STEROIDS` por defecto.

La carga de pesos continúa haciéndose desde `grumpy.bin`, como en Windows.

No existe una optimización NEON específica en el evaluador C++ examinado. Su aritmética entera puede beneficiarse de optimizaciones del compilador, pero no contiene una implementación SIMD ARM explícita.

La tercera variante es sustancialmente distinta en infraestructura.

Se encuentra en:

`picoSargon/ARM/`

Utiliza el Pico SDK, CMake, Ninja y ARM GNU Toolchain.

Sus particularidades son:

| Componente          | Implementación ARM                        |
| ------------------- | ----------------------------------------- |
| Interfaz principal  | Servidor TCP UCI                          |
| Red                 | CYW43, lwIP                               |
| Configuración Wi-Fi | Compilada en el firmware                  |
| Modelo neuronal     | Embebido mediante cabecera C++            |
| Procesamiento       | Cortex-M33                                |
| Paralelismo         | TWINS opcional                            |
| Stack de Core 1     | 16 KiB explícitos                         |
| Watchdog            | Activado                                  |
| mDNS                | Opcional por compilación                  |
| LED                 | Indicador de estados                      |
| Búsqueda            | Profundidad y timeout fijados en firmware |
| Salida              | `.uf2`                                    |

La compilación predeterminada del script ARM utiliza Pico 2 W, `STEROIDS=ON` y `TWINS=ON`.

El firmware mantiene el servicio TCP y Wi-Fi desde el núcleo 0, mientras que el segundo núcleo se dedica a su partición de búsqueda.

La línea de base presenta una inconsistencia que conviene conservar documentada hasta corregirla: `ARM/CMakeLists.txt` declara la versión `0.2.33`, pero `pico_main.cpp` contiene un identificador UCI literal `v0.2.21` y `config.h` contiene otro identificador anterior.

Asimismo, los valores visibles en `config.h` de la base examinada son:

| Parámetro    | Valor                       |
| ------------ | --------------------------- |
| `DEPTH`      | 4                           |
| `QDEPTH`     | 2                           |
| `TIMEOUT_MS` | 15000                       |
| `PLL_SYS`    | 220 MHz                     |
| `DEBUG`      | true                        |
| `UCI`        | true                        |
| `TWINS`      | ON por defecto en el script |
| `STEROIDS`   | ON por defecto en el script |

Esto importa porque los parámetros declarados por un brain de Nurse  para Windows o Debian no se transmiten automáticamente al firmware ARM. En ARM, la versión actual del servidor UCI no utiliza `go depth N` para modificar el límite compilado.
La implementación ARM tiene diferencias respecto de Windows/Debian en el manejo de estados de tablas, buffers, paralelismo y algunas condiciones de búsqueda. La red neuronal, sin embargo, es la misma. Un aspecto adicional de validación es que el evaluador Python `GrumpyEvaluator` comprueba el hash SHA-256 interno del archivo comprimido, mientras el lector C++ comprueba tamaño, firma y contador, pero no verifica ese hash durante `load_blob()`. En ARM, donde los pesos se generan durante la construcción del firmware, la integridad puede verificarse en la etapa de generación. Sería conveniente hacer explícita esa verificación antes de compilar.

### Performance ajedrecistica

En comparación con otros motores locales el algoritmo Sargón corriendo en una placa Raspberry Pi Pico 1W un comportamiento excelente batiendo a todos los algoritmos basados en búsqueda minimax básica.

Puesto a competir en la plataforma *lichess.org* alcanza una performance promediando  1700-1800 en forma consistente.

<div align="center" style="break-inside: avoid;">
  <img src="images/lichess_picoSargon.png" alt="Performance lichess.org" style="width: 400px; height: 300px; object-fit: contain;">
</div>

### Evaluación cooperativa (*picoPixie*)

`picoPixie/ARM` es un firmware para **Raspberry Pi Pico 2 W** que expone un motor UCI sobre TCP y usa la conexión Wi-Fi para consultar una API HTTPS. La decisión central es **reutilizar el núcleo existente de picoSargon** y agregar un adaptador remoto específico.

```text
Cliente UCI (red TCP, puerto 6210)
            |
            v
picoSargon/ARM/src/pico_main.cpp
  - UCI, estado de sesión, tablero, Wi-Fi, mDNS
  - hook PICOSARGON_CLOUD_HOOK
            |
            v
picoPixie/ARM/src/picolichess_adapter.cpp
  - FEN, movimiento legal, selección, fallback
  - CloudPolicy: control global de cadencia
            |
            v
picoPixie/ARM/src/cloud_https.cpp
  - DNS / TLS / HTTPS / HTTP / JSON
       |                       |
       +--> Lichess GET         +--> Chess-API POST (predeterminado)

Si hay fallback permitido:
picoSargon/ARM/src/{board,engine,grumpy}.cpp
  - NNUE local, búsqueda y TWINS en dos núcleos
```

La Pico funciona como **servidor TCP/UCI** y como **cliente HTTPS saliente**. Los dos enlaces son independientes. No hay conexión entrante desde Chess-API o Lichess al motor.

El flujo de consulta es el siguiente

1. El cliente envía `position` y `go`; el núcleo UCI reconstruye el tablero (incluidas jugadas posteriores a `startpos`).
2. El hook llama a `cloud_evaluate`, con acceso a la posición, una marca de tiempo, intervalo de cadencia y callbacks de servicio/cancelación.
3. Una instancia **estática** de `CloudPolicy` y otra de `CloudHttps` sobreviven a reconexiones TCP/UCI. Su persistencia está destinada a la **tasa de consultas**; no es una caché de evaluaciones.
4. La función espera si la política de cadencia no habilita consultar; durante la espera sigue atendiendo Wi-Fi y cancelaciones.
5. Se construye una copia de tablero para obtener movimientos legales. Se genera el FEN; en Chess-API se normaliza la casilla al paso cuando el motor la considera no capturable.
6. `CloudHttps::start` comprueba elegibilidad, libera la conexión anterior, **limpia `received_`**, reinicializa `result_`, arma GET o POST, crea el contexto TLS, resuelve DNS y conecta al puerto 443.
7. Los datos recibidos se acumulan mediante callback lwIP. El cliente especifica `Connection: close` y termina la recepción cuando el extremo remoto cierra. Acepta hasta **12.288 bytes** de respuesta completa (encabezados incluidos).
8. Se interpreta el código HTTP, se separan encabezados y cuerpo, y se descodifica `Transfer-Encoding: chunked` cuando existe.
9. En Lichess se analizan PV; en Chess-API se acepta exclusivamente un JSON cuyo `type` sea `bestmove` y cuyo `move` tenga sintaxis UCI.
10. El adaptador filtra la respuesta contra las jugadas legales y elige candidata; si se cumplen las condiciones de fallback, activa la búsqueda local.
11. La respuesta final al rival llega por TCP/UCI como `info ...` y `bestmove ...`.

El parser que analiza las respuesta HTTP/JSON se implementa mediante búsquedas de campos en cadenas, no mediante un analizador JSON completo con validación de estructura y anidamientos. En consecuencia, el código no asegura una validación integral del documento JSON; un cuerpo malformado o varios objetos concatenados pueden generar errores de análisis. Tampoco se observa una comparación estricta del `fen` de respuesta con el FEN de solicitud cuando el proveedor lo incluye.

Los motores de evaluación disponibles, con API pública, son particularmente vulnerables a los ataques informáticos del tipo [*Denial of Service (DoD)*](https://es.wikipedia.org/wiki/Ataque_de_denegaci%C3%B3n_de_servicio). Es natural que observen con atención frecuencias altas de uso provenientes de una misma locación. Se establece entonces un auto-control denominado *THROTTLE* que regula cual es el tiempo mínimo que debe transcurrir entre dos consultas sucesivas al motor.

La regla funcional es que el temporizador que controla los límites de *THROTTLE* comienza **cuando termina la respuesta HTTP** tras lo cual continúa la partida envíando `bestmove`, esperando a continuación la acción del adversario y solo al disponer de otra posición considera emitir una nueva solicitud.

Sean:

- $$r_i$$: instante de finalización de la respuesta HTTP de la consulta $i$.
- $$g_{i+1}$$: instante en que el siguiente `go` deja preparada la nueva posición.
- $$T$$: `THROTTLE`, en milisegundos.
- $$s_{i+1}$$: instante de inicio de la consulta siguiente.

Entonces, si no hay un bloqueo de tasa adicional:

$$s_{i+1}=\max\big(g_{i+1},\ r_i+T\big)$$

El requisito regulatorio es $$s_{i+1}-r_i\ge T$$, es decir garantizar que no se realizará un nuevo pedido al motor externo hasta que hubiera transcurrido el tiempo estipulado, si la cadencia de la interacción con el oponente (humano o bot) es tal que se consume ese tiempo ser hará la jugada inmediatamente, pero si la cadencia es tal que al finalizar el ciclo de interacción con el oponente no hubiera transcurrido el tiempo mínimo indicado por *THROTTLE* entonces se esperará hasta que transcurra.

**Ejemplo T = 2000 ms:** una consulta inicia en 0 ms, finaliza a los 900 ms, el adversario responde a los 2400 ms y la posición queda lista entonces; la próxima consulta empieza a los **2900 ms**. Si el adversario respondiera a los 4100 ms, la consulta podría arrancar a los **4100 ms**.

`CloudPolicy` reconstruido contiene `last_response_`, `has_response_`, `in_flight_` y `blocked_until_`. Su método `finish(status, now)` registra el instante de respuesta cuando `status > 0`; un fallo de DNS/TLS sin estado HTTP (`status=0`) **no reinicia** el temporizador. La política evita consultas simultáneas.

En el caso del motor *lichess* existe una política expresa que si el motor contesta con response 429 o 426 debe evitarse realizar una nueva consulta hasta transcurrido al menos un minuto (60000 msecs) y aún así no se garantiza que entonces el motor responda, para honrar ésta política la implementación calcula un bloqueo adicional de entre 60 y 180 segundos (pseudoaleatorio), respetando un `Retry-After` numérico mayor cuando está disponible. Por tanto:


$$s_{i+1}\ge \max\big(g_{i+1},\ r_i+T,\ \texttt{blocked_until}\big).$$

La cadencia es global para la placa incluso si se desconecta y vuelve a conectar un cliente UCI; no es un temporizador independiente por partida.

De acuerdo a la plataforma consultada las respuestas pueden variar:

* Lichess
    El cliente conserva varias PV legales, las compara por puntuación desde el punto de vista del jugador que debe mover y sortea empates de puntuación. Para mate, el comparador `score()` prioriza victoria forzada sobre evaluación centipeón, mate más corto sobre mate más largo ganado y retraso del mate perdido sobre una derrota más rápida.

* Chess-API
  El cliente solo genera **una `CloudPV`** a partir del campo `move` de la respuesta final. Aunque pide `variants=5`, **no consume cinco alternativas para escoger entre ellas**: `variants` modifica el análisis remoto, pero la jugada usada es el `bestmove` que el servicio informa. El motor local comprueba legalidad y no recalcula el árbol remoto. `san` y `lan` son datos de contexto, no las fuentes de movimiento.

La función `CloudOutcome` devuelve `move`, `cp` y `depth`. La ruta UCI vigente envía `score cp`, pero **no** `score mate`, aunque el parser puede detectar mate; tampoco propaga al rival todas las estadísticas del servidor. En el núcleo compartido inspeccionado la cadena `source=lichess-cloud` aparece **fija** incluso al utilizar Chess-API: esa etiqueta no refleja correctamente el proveedor predeterminado, y no debe usarse como evidencia independiente del modo ejecutado.

LOs motores son seleccionados con una configuración específica

| Parámetro | Valor |
|---|---|
| Motor | `stockfish` |
| URL | `https://stockfish.online/api/s/v2.php` |
| Profundidad | 15 |
| `throttle` | 3.000 ms |
| `timeguard` | 60.000 ms |
| `thinking_time` | 1.000 (valor del catálogo, no enviado a esta API) |
| Variantes | 1 |
| Telemetría detallada | Activada |

El servicio participa en una cadena de selección priorizada:

```text
chess-api
    |
    v
stockfish
    |
    v
lichess
    |
    v
native (NNUE local)
```

Cada motor constituye un *slot* independiente.

Si un servicio devuelve una respuesta inválida, falla la comunicación o no proporciona una jugada legal, picoPixie continúa con el siguiente motor.

El `throttle` establece el intervalo mínimo entre solicitudes a un mismo motor.

El `timeguard` inhibe temporalmente un motor después de un intento fallido.

Estos controles son independientes para cada slot, evitando que un fallo de Stockfish bloquee permanentemente el funcionamiento de los demás motores.

Se registran las solicitudes, respuestas y decisiones de selección de motores.

Ejemplo representativo:

```text
REMOTE request slot=1 processor=stockfish method=GET ...
REMOTE response slot=1 processor=stockfish http=200 depth=15 pvs=1 ...
```

Si la respuesta es satisfactoria, el adaptador convierte la información recibida a la representación interna del motor y emite la jugada mediante el protocolo UCI.

El tiempo de búsqueda registrado corresponde al tiempo transcurrido en la transacción remota.

En esta integración, Stockfish Online no suministra estadísticas de nodos explorados ni NPS mediante el formato de respuesta interpretado, por lo que picoPixie no debe inventar esos valores.

Los errores de red, las respuestas JSON incorrectas y las jugadas ilegales se consideran fallos de evaluación y provocan el paso al siguiente motor configurado.


La finalidad del fallback no es acelerar el motor de nube ante cualquier latencia, sino obtener una jugada cuando la evaluación remota es inadecuada en una condición reconocida o no hay respuesta (por ejemplo por pérdida de conectividad).

| Situación observada por el adaptador | Acción actual del código reconstruido |
|---|---|
| HTTP 200 + `bestmove`/PV legal | Emite jugada remota; no activa NNUE |
| HTTP 200 + `type=error` o sin jugada final | `fallback` a NNUE para **esa posición** |
| HTTP 200 + jugada sintácticamente válida pero ilegal | Registra rechazo y activa NNUE |
| HTTP 404 | Fallback NNUE para esa búsqueda |
| HTTP 429 o 426 | Bloquea temporalmente la API y activa NNUE |
| HTTP 5xx u otro estado no tratado | Registra y **reintenta**, no siempre hace fallback inmediato |
| Error DNS/TLS, sin respuesta HTTP | Reintento; no representa respuesta del servidor |
| `stop`, `quit`, desconexión o pérdida de Wi-Fi | Cancelación de la consulta según callback; no se interpreta como evaluación remota |
| Espera normal de `THROTTLE` | **Espera**, no autoriza fallback por sí misma |

Una vez establecido `outcome.fallback=true`, `pico_main.cpp` entra en el motor local. El presupuesto configurado es `TIMEOUT_MS=15000` ms, profundidad máxima configurada 32 y `QDEPTH=2`, con TWINS en dos núcleos y su NNUE de picoSargon. Al cumplirse el plazo, puede devolver la mejor jugada procedente del último nivel terminado, tal como muestran las trazas de búsqueda.

Eventualmente puede recurrirse a un fallback, que es la evaluación mediante una red NNUE del tipo *Grumpy/Bashful*, este fallback solo opera como excepción cuando ningún otro medio de evaluación fue exitoso para asegurar que siempre exista una respuesta a un pedido de posición. En un `go` posterior el adaptador puede consultar de nuevo, sujeto a THROTTLE y a la política global de suspensión. Esto es distinto del comportamiento observado de 404 consecutivos en Lichess, que puede reflejar ausencia de entradas en su base.

Ejemplos de líneas generadas por el código, sin implicar que esta secuencia completa se haya observado en hardware:

```text
CHESS_API request method=POST url=https://chess-api.com/v1 fen=... variants=5 depth=18 maxThinkingTime=100 searchmoves=empty throttle_ms=2000
CLOUD response http=200 depth=18 pvs=1 elapsed_ms=...
CHESS_API response http=200 type=bestmove depth=18 bestmoves=1
CHESS_API json begin bytes=...
{ ... }
CHESS_API json end
UCI >> info ply ... depth 18 score cp ... string source=lichess-cloud
UCI >> bestmove ...
```

- `VERBOSE=true` imprime el **cuerpo JSON completo** de Chess-API, no una línea individual estructurada para cada campo; `false` suprime ese volcado completo, pero mantiene los resúmenes.
- Ante HTTP distinto de 200 se escribe `CLOUD raw-response begin ... / end`, con los bytes HTTP capturados, incluidos encabezados y cuerpo.
- Cuando `type=error` se registra `CHESS_API server-error` con código, mensaje y FEN.
- Se diagnostican esperas por intervalo, limitaciones de tasa, ausencia de jugada o jugada ilegal, y la actividad del NNUE local.
- El tiempo `elapsed_ms` informa duración de la transacción según el punto de medición del adaptador; no debe confundirse con `maxThinkingTime` ni con `THROTTLE`.

La telemetría física por USB y la información UCI enviada por TCP tienen canales y destinatarios distintos; la presencia del texto `UCI >>` en consola USB indica el rastro de un mensaje transmitido por TCP.

## Implementación de algoritmo genético

La principal diferencia consiste en el el proceso de entrenamiento, la ejecución se hace tanto mediante sendos jugadores/evaluadores en el ambiente nurse como mediante código especializado de alta performance.

La construcción opera en dos fases, la creación de un evaluador posicional y el de una red NNUE, ambos operan en forma exclusiva y no se usan simultaneamente.

### Evaluador posicional (`genPST.py`)

1. Abre la base en lectura y consulta posiciones con etiqueta Stockfish y `teacher_uci`.
2. Opcionalmente realiza un muestreo de reservorio reproducible mediante `--max-positions`; el valor 0 significa **usar todas** las filas elegibles.
3. Valida FEN, jugada objetivo y referencia numérica.
4. Para cada tablero calcula el vector fijo y las 34 características $\phi(s)$.
5. Para cada jugada legal prepara asimismo las características de la posición sucesora. Esta preparación permite reutilizar los mismos datos entre cromosomas.
6. Genera la población aleatoria de 224 bits.
7. Evalúa en cada generación el valor y el acierto de jugada de cada individuo; calcula fitness, selecciona, cruza y muta.
8. Conserva el mejor cromosoma global y escribe el JSON especificado en `--out`.

En PST, antes de comenzar la evolución se materializa una matriz de características para todas las jugadas legales de todas las posiciones seleccionadas. Con millones de posiciones puede consumir cantidades impracticables de memoria. Además, el costo de comparar elecciones por posición y cromosoma crece con el número total de sucesores. Una fase exploratoria con `--max-positions` es indispensable.

### Evaluador de red NNUE (`genNNUE.py`)

1. Lee posiciones que tengan valoración Stockfish.
2. Valida FEN y convierte la referencia a centipeones desde blancas.
3. Construye la matriz de índices activos `N×32` y sus máscaras.
4. Inicializa $P$ genomas INT8 de 12.321 coordenadas.
5. Para cada generación calcula la inferencia de cada genoma sobre todos los tableros y su MSE.
6. Ordena por MSE, guarda la élite, elige padres del subconjunto superior, cruza cada gen al 50 % y muta al 2 % con desplazamientos enteros pequeños.
7. Conserva el mejor genoma global, escribe el `.npy` e informa RMSE final.

A diferencia de PST, la NNUE no utiliza las jugadas `teacher_uci` para su fitness: **sólo aproxima valores**. Tampoco existe optimización de probabilidad de jugadas ni aprendizaje por refuerzo en esta versión.

### Integración en Nurse

El parche Nurse v0.1.2 incorpora un evaluador `GENUS` configurable desde `brains.json`:

```json
{
  "player": "sargon-plus",
  "evaluator": {
    "evaluator": "GENUS",
    "tipo": "pst",
    "coefficient": "../../../picoGenus/assets/genus_pst.json"
  }
}
```

O bien:

```json
{
  "player": "sargon-plus",
  "evaluator": {
    "evaluator": "GENUS",
    "tipo": "nnue",
    "network": "../../../picoGenus/assets/genus_nnue.npy"
  }
}
```

El evaluador devuelve **centipeones con signo desde blancas** y se integra con la misma construcción de `Worker` que atiende `listen`, `match`, `rally` y `benchmark`. Esa integración permite comparar los dos predictores bajo el **mismo algoritmo de búsqueda** y separar mejor la contribución de los pesos de la contribución de la búsqueda. La compatibilidad funcional entre programas todavía requiere pruebas integrales con pesos reales y partidas completas.

## Inventario de redes neuronales del proyecto Akkad

Las principales topologías utilizadas se resumen en el siguiente cuadro

| Programa | Red | Tipo | Arquitectura | Parámetros | Volumen | Origen |
|---|---|---|---|---:|---|---|
| picoSargon | Bashful | NNUE compacta | Dos perspectivas, 8 unidades por perspectiva, 8 buckets de salida | 1.680 | 1.304 B, 6 bits | GRMP0001; pesos incluidos |
| picoSargon / Nurse | Grumpy | NNUE compacta | Igual a Bashful | 1.680 | 1.304 B, 6 bits | GRMP0001; pesos incluidos |
| picoGen / Nurse | Grumpy FP32 | NNUE compacta | Equivalente a GRMP0001 | 1.680 | 6.720 B FP32 | Entrenamiento propio PGPE |
| picoGen / Nurse | Genus-NNUE | NNUE simple | 768 → 16 → 1 | 12.321 | 49.284 B FP32 | Entrenamiento genético propio |
| picoAlpha / Nurse MCTSE | Dalia / Dalma | NNUE de valor y política | 780 → 16 → (1 + 64 + 64) | 14.544 | 14.580 B binario INT8 | Desarrollo propio |
| Nurse | Luminex | NNUE simple | 768 → 32 → 1 | 24.641 | 49.307 B binario INT16 | Hugging Face, changcheng967 |
| Nurse | Nurse  NPZ | MLP de evaluación | 781 → 64 → 1, más coeficiente halfmove | 50.114 | 403.020 B FP64; 53.228 B INT8 | Entrenamiento propio, Stockfish como teacher |
| picoBit | NNUE-FP32 | MLP con Batch Normalization | 781 → 64 → 64 → 1 | 54.401 | 217.604 B FP32 | Entrenamiento propio |
| picoBit / Nurse | Bullet | NNUE de doble perspectiva | 2 × (768 → 128) → 256 → 1 | 98.689 | 394.756 B FP32 | Bullet; entrenamiento propio |
| picoBit / Nurse | picoBit-BNN | CNN binarizada residual | 8×8×13 → Conv64 → Conv64 → Dense256 → 1 | ≈ 1,09 millones | Según representación y exportación | Desarrollo propio |
| picoKeras / Nurse | Chess-ViT-Optimized | Vision Transformer | 64 tokens, dimensión 256, 4 cabezas, FFN 512, 5 bloques | 2.655.745 | 2.871.888 B TFLite cuantizado | Keras/TFLite; autor no confirmado |
| AlphaZero / Hive / Nurse | T1-256x10-distilled | Transformer de política y valor | 256×10 según identificador | No verificado | .pb.gz externo | Leela Chess Zero |


Lagunas redes adicionales también utilizadas en distintos experimentos

| Programa | Red | Tipo | Arquitectura | Parámetros | Volumen | Origen |
|---|---|---|---|---:|---|---|
| Nurse | Cerebrum 1.1 | NNUE doble perspectiva | 2 × (768 → 128) → 32 → 2 | 106.722 | Variable; texto cuantizado | Cerebrum |
| Nurse | Cerebrum 2.0 | NNUE doble perspectiva | 2 × (768 → 256) → 32 → 1 | 213.313 | 410.689 B INT16/INT8, sin padding | Cerebrum |
| Nurse | TinyGyal-8 | CNN residual con Squeeze-and-Excitation | 112×8×8, 16 filtros, 2 bloques residuales, política y valor | No verificado | .pb.gz LINEAR16 | LCZero |
| Nurse | Sargon-AZ histórico | MLP política y valor | 782 → 128 → 64 → (4.672 + 1) | 412.225 | 1.648.900 B teóricos FP32 | Nurse  propio |
| Nurse | Keras genérico | Configurable | 8×8×12 → escalar | Variable | Variable | TensorFlow externo |
| Nurse / motores UCI | Stockfish NNUE | NNUE configurable | Según versión | Variable | Externo o embebido | Stockfish |
| Nurse / motores UCI | LCZero genérico | CNN residual o Transformer | Según modelo | Variable | .pb.gz externo | Leela Chess Zero |

Los checkpoints con idéntica topología son instancias de una misma arquitectura. La presencia de un evaluador histórico no implica su utilización en los perfiles actuales.

### Archivos neuronales (Assets)

| Archivo | Localización | Volumen |
|---|---|---:|
| bashful.bin | `picoSargon/ARM/assets/` | 1.304 B |
| grumpy.bin | `picoSargon/ARM/assets/` | 1.304 B |
| model.tflite | `picoKeras/ARM/assets/` | 2.871.888 B |
| best.npz | `nurse/assets/` | 403.020 B |

<div align="center" style="break-inside: avoid;">
  <img src="images/volumen_archivos.png" alt="Archivos neuronales" style="width: 400px; height: 300px; object-fit: contain;">
</div>

### Correspondencia entre programas y arquitecturas

| Programa | Redes | Función |
|---|---|---|
| picoSargon | Grumpy, Bashful | Evaluación en alfa-beta |
| picoGen | Genus-NNUE, Grumpy FP32 e INT8 | Optimización genética, PGPE, exportación |
| picoBit | BNN, NNUE-FP32, Bullet | Experimentación neuronal |
| picoAlpha | Dalia / Dalma | Valor y política para MCTS |
| picoKeras | Chess-ViT y TensorFlow compatibles | Evaluación de posiciones |
| picoPixie | Grumpy/Bashful | Evaluación local, alternativa a motores remotos |
| AlphaZero | Redes compatibles con LCZero | Política y valor para MCTS |
| Nurse | Redes anteriores, Luminex y Cerebrum | Experimentación y evaluadores intercambiables |
| Hive | Redes de motores subordinados | Distribución cooperativa, sin red propia |
| Challenger | Redes de jugadores participantes | Comparación de motores |
| FICS-UCI | Red del motor UCI conectado | Interfaz de juego, sin inferencia propia |

### Aspectos técnicos relevantes

La red tipo Grumpy/Bashful tiene tres representaciones posibles dependiendo del nivel de cuantización

| Representación | Pesos | Formato completo |
|---|---:|---:|
| 6 bits empaquetados | 1.260 B | 1.304 B |
| INT8 | 1.680 B | 1.840 B |
| FP32 | 6.720 B | Según contenedor |

El formato INT8 exportado por picoGen v0.1.59 tiene un contrato binario diferente del cargador GRMP0001 de picoSargon y escalas de cuantización por grupos. Reemplazar directamente `bashful.bin` por `best.int8.bin` no basta: se requiere adaptar el evaluador.

### picoKeras: Transformer

El inventario identifica `Chess-ViT-Optimized`, con entrada 8×8×12, 64 tokens, embedding 256, cuatro cabezas de atención de dimensión 64, cinco bloques, feed-forward 256 → 512 → 256, normalización por capas, Global Average Pooling y salida escalar. Pesos predominantemente INT8 y determinados biases INT32.

### BNN y NNUE

La BNN emplea convoluciones y pesos binarizados. NNUE-FP32 utiliza capas densas y ClippedReLU; Bullet usa acumuladores de doble perspectiva y SCReLU. `ResidualNNUE` aprende el residuo respecto de Sargon clásico, sin que ello implique conexiones residuales entre capas.

## Arquitectura de colmena (hive)

La idea de reunir varios motores de ajedrez adquiere un significado concreto cuando es necesario decidir cómo ponerlos en funcionamiento, cuánto trabajo confiar a cada uno y cómo transformar sus resultados en una sola jugada. Hive resuelve estas cuestiones mediante una arquitectura de coordinación escrita en Python. No incorpora una función propia de evaluación ajedrecística: su especialidad consiste en administrar recursos, distribuir problemas y reunir respuestas. Cada motor conserva la libertad de utilizar sus propios algoritmos, redes neuronales y estructuras de datos.

La implementación que se describe aquí corresponde a Hive 0.2.23, desarrollado dentro del proyecto Akkad. Su organización se expresa mediante un archivo YAML, de modo que cambiar la composición de la colmena no requiere modificar el programa. Una misma instalación puede funcionar como motor individual compuesto por procesos locales o convertirse en parte de una organización distribuida que abarca varias computadoras.

### La configuración de los motores

Hive distingue tres clases de recursos: procesos locales (`uci`), motores accesibles por red (`tcp`) y equipos de evaluación conjunta (`team`). Los tres ocupan el mismo lugar en el mecanismo de asignación de trabajo, aunque internamente se comportan de manera diferente.

Un proceso local se inicia a partir de un ejecutable. Hive establece canales de entrada y salida estándar, inicia el diálogo UCI y espera que el motor indique que está preparado. Un recurso TCP funciona de manera semejante, salvo que el proceso ya está ejecutándose en otro lugar y Hive establece una conexión con él. El equipo, en cambio, reúne dos o más motores para estudiar conjuntamente cada movimiento que recibe.

<div align="center" style="break-inside: avoid;">
  <img src="images/05-recursos.png" alt="Recursos de una colmena" style="width: 400px; height: 300px; object-fit: contain;">
</div>


*Figura 5. Los procesos locales, los motores TCP y los equipos constituyen unidades de asignación de trabajo. Los miembros de un equipo no participan por separado en el reparto global.*

El siguiente ejemplo combina una instancia de Stockfish y un picoSargon remoto. Las rutas y direcciones son ilustrativas y deben corresponder a la instalación donde se ejecute Hive.

```yaml
name: Hive-local
master: false
broadcast: 5
tcp_port: 6250
udp_port: 6251
engines:
  - name: SF_001
    type: uci
    path: C:/Chess/stockfish.exe
    args: ''
    core: 4
    kmin: 0.20
    kmax: 0.85
    options:
      Threads: 4
      Hash: 128
  - name: picoSargon-remoto
    type: tcp
    host: 192.168.1.50
    port: 6210
    kmin: 0.10
    kmax: 0.60
```

El nombre identifica al recurso dentro de la colmena. Nada impide iniciar varias instancias del mismo ejecutable con nombres diferentes: SF_001 y SF_002 pueden ser dos procesos independientes de Stockfish, cada uno con su memoria y sus opciones. Esto permite comparar distintas configuraciones del mismo motor o repartir el trabajo entre varias instancias.

La diferencia entre `args` y `options` es importante. Los argumentos se entregan al ejecutable en el momento de iniciarlo; las opciones se transmiten después mediante comandos UCI `setoption`. Por ejemplo, un AlphaZero local puede recibir en su línea de comandos la selección de backend, la red neuronal y el número de simulaciones. Stockfish, en cambio, suele recibir parámetros como Threads y Hash por UCI. Hive no impone un vocabulario común para los argumentos específicos de cada programa.

```yaml
  - name: AZ_001
    type: uci
    path: C:/Akkad/AlphaZero/X86/build/AlphaZero.exe
    args: >-
      --cores 4 --backend onnx-dml
      --simulations 1200 --cpuct 1.5
      --tmax 15000 --timeout 60000
      --weights C:/Akkad/AlphaZero/assets/t1-256x10-distilled-swa-2432500.pb.gz
    kmin: 0.30
    kmax: 1.0
```

Este fragmento puede incorporarse a la lista `engines` del ejemplo anterior. En una máquina con GPU, AlphaZero puede efectuar la inferencia neuronal mediante su backend mientras otros procesos exploran posiciones utilizando CPU. Hive no necesita conocer el funcionamiento de la GPU ni de las redes involucradas.

| Parámetro | Función |
|---|---|
| `name` | Identificación única dentro de la lista de recursos. |
| `type` | `uci`, `tcp` o `team`. |
| `path` | Ruta al ejecutable de un motor local. |
| `args` | Cadena de argumentos de arranque; aplicable a procesos locales. |
| `options` | Mapa de opciones UCI enviadas después de `uciok`; admite motores locales y TCP. |
| `host`, `port` | Dirección y puerto de un motor TCP; `ip` es alias de `host`. |
| `core` | Cantidad solicitada de procesadores lógicos para afinidad de un proceso local; por defecto 0, sin reserva. |
| `kmin` | Fracción mínima del trabajo continuo; por defecto 0. |
| `kmax` | Fracción máxima del trabajo continuo; por defecto 1. |
| `members` | Lista de integrantes de un equipo. |
| `fusion` | Método de integración de evaluaciones; actualmente `mean`. |
| `reliability` | Peso de confianza de un integrante dentro de su equipo. |

La afinidad de procesadores agrega otra dimensión al reparto. Con `core: 4`, Hive solicita cuatro procesadores lógicos para el proceso local y procura evitar superponer esa asignación con las reservas de otros procesos administrados por él. Esto no modifica automáticamente Threads ni `--cores`: conviene configurar ambos parámetros de manera coherente. Tampoco constituye aislamiento frente a otros programas del sistema operativo. En Windows y Linux se intenta aplicar afinidad; cuando no se dispone del mecanismo —como en macOS— o no existen recursos suficientes, Hive puede funcionar con asignación parcial o sin restricciones.

La distribución de movimientos aprovecha la capacidad de cálculo de diferentes motores, pero no necesariamente su diversidad de juicio. Si Stockfish estudia una jugada y Leela estudia otra, cada movimiento tendrá una sola perspectiva. Para obtener una opinión conjunta es necesario que ambos examinen la misma alternativa. Esa es la función del equipo.

La siguiente configuración representa un equipo que reúne Stockfish local y Leela mediante TCP. El conjunto recibe una participación mínima del 30 % en el reparto general. Dentro del conjunto, Stockfish aporta el 60 % de la evaluación y Leela el 40 %.

```yaml
  - name: SF-LC0
    type: team
    kmin: 0.30
    kmax: 1.0
    fusion: mean
    members:
      - name: stockfish
        type: uci
        path: C:/Chess/stockfish.exe
        core: 4
        reliability: 0.60
        options:
          Threads: 4
      - name: leela
        type: tcp
        host: 192.168.1.60
        port: 6200
        reliability: 0.40
```

Los pesos `reliability` pertenecen exclusivamente a la combinación de evaluaciones. No representan tiempo, cantidad de procesadores ni porcentaje de movimientos. Deben ser números entre cero y uno cuya suma sea uno. El equipo necesita al menos dos miembros, todos de tipo UCI o TCP; no se admiten equipos anidados. Los límites Kmin y Kmax que determinan el reparto global son los del equipo, no los de sus integrantes.

Cuando recibe una lista de movimientos, el equipo los estudia sucesivamente. Para cada uno, inicia en paralelo a todos sus miembros con la misma posición y una única jugada permitida mediante `searchmoves`. El tiempo restante se divide por el número de alternativas aún pendientes. De este modo se busca obtener una evaluación de cada perspectiva antes de pasar al movimiento siguiente.

La fusión es una media ponderada. Si los motores proporcionan las evaluaciones $s_i$ y sus pesos son $r_i$, el resultado es:

$$S(m)=\operatorname{round}\left(\sum_i r_i s_i(m)\right),\qquad \sum_i r_i=1.$$

Supongamos que dos jugadas reciben las siguientes evaluaciones, expresadas en centipeones:

| Jugada | Stockfish (0,60) | Leela (0,40) | Evaluación conjunta |
|---|---:|---:|---:|
| A | +80 | +20 | +56 |
| B | +30 | +110 | +62 |

Stockfish prefiere A, Leela prefiere B y el equipo, con los pesos establecidos, prefiere B. No se trata de una votación por mayoría: importa la magnitud de cada evaluación. Cambiar los pesos puede modificar la elección. La posibilidad de realizar estas experiencias convierte al equipo en una herramienta para investigar el valor relativo de diferentes formas de evaluar una posición.

La combinación exige una puntuación exacta de todos los integrantes para una determinada jugada. Una cota de búsqueda no equivale a una evaluación puntual y, si falta una respuesta, no se calcula una media parcial. Si un integrante pierde su conexión, el equipo se retira como unidad y se restablece conjuntamente. Esto mantiene el significado de los pesos, a costa de reducir la disponibilidad del conjunto ante fallos individuales.

También hay una diferencia entre combinar evaluaciones y combinar probabilidades de victoria. Hive opera sobre puntuaciones UCI: una indicación de mate se convierte internamente en un valor numérico próximo a ±100.000, mientras que la media resultante se expresa como centipeones, nunca como una afirmación de mate forzado. No hay todavía una normalización WDL ni un ajuste estadístico entre escalas de evaluación. Una red neuronal y un motor clásico pueden atribuir significados diferentes al mismo +100. Por ello, la elección de los pesos puede ser tan importante como la elección de los motores.

### Calibración de capacidades 

El proceso de calibración transforma una colección heterogénea de motores en un conjunto de recursos comparables desde la perspectiva operativa de Hive. Cuando se establece una conexión, el coordinador envía una posición testigo y solicita el análisis de una sola jugada. Por defecto se utiliza la posición inicial, el movimiento e2e4, profundidad 3, profundidad de quiescencia 2 y un presupuesto máximo de 3.000 milisegundos. Estos valores pueden reemplazarse en el YAML.

```yaml
test:
  fen: 'rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1'
  move: e2e4
  depth: 3
  qdepth: 2
  movetime_ms: 3000
recalibration_min: 30
recalibration_max: 60
```

La medida decisiva es el tiempo transcurrido desde Hive, `wall_test_ms`, obtenido con un reloj monotónico de alta resolución. Incluye el coste de comunicación y del tratamiento de la petición. El programa registra también el tiempo declarado por el motor, los nodos, NPS, evaluación y, cuando están disponibles, las simulaciones MCTS. Sin embargo, no utiliza NPS para ponderar capacidades: un nodo de Monte Carlo no equivale necesariamente a un nodo de una búsqueda alfa-beta.

Un equipo realiza la misma prueba como unidad. Sus miembros estudian e2e4 concurrentemente y la medición comprende el tiempo de la operación conjunta. Así, el coste de exigir varias opiniones queda reflejado en el reparto de trabajo.

Si $T_i$ representa el tiempo de la prueba del recurso i, su capacidad nominal es proporcional a $1/T_i$. Hive comienza asignando los mínimos configurados y distribuye el remanente entre todos los recursos que aún tienen margen hasta su máximo, proporcionalmente a esas capacidades. Cuando alguno alcanza su máximo, el excedente se distribuye de nuevo. El proceso termina cuando la suma de participaciones es uno.

$$K_i\leftarrow K_{min,i},\qquad R=1-\sum_i K_i.$$

$$K_i\leftarrow\min\left(K_{max,i}, K_i+R\frac{1/T_i}{\sum_{j\in A}1/T_j}\right)$$

Aquí A es el conjunto de recursos que todavía pueden recibir trabajo. El remanente se recalcula en cada iteración. Para que exista solución deben cumplirse las siguientes condiciones:

$$0\le K_{min,i}<K_{max,i}\le 1,\qquad \sum_i K_{min,i}\le 1\le\sum_i K_{max,i}.$$

Consideremos tres recursos: A tarda 10 ms, B 20 ms y C 40 ms. A tiene un mínimo de 20 % y un máximo de 45 %; B tiene un mínimo de 10 % y C un mínimo de 10 %. El remanente inicial es 60 %. En una primera distribución se intenta repartir en proporción 4:2:1, pero A alcanza su límite de 45 %. El excedente pasa a B y C en proporción 2:1. El resultado final es A=45 %, B=33,33 % y C=21,67 %.

Para treinta movimientos, las cuotas teóricas son 13,5, 10 y 6,5. Hive toma primero las partes enteras y entrega las jugadas restantes a los mayores residuos fraccionarios, utilizando el nombre del recurso como desempate determinista. Con los nombres A, B y C, el reparto queda en 14, 10 y 6. Esto explica por qué un límite porcentual continuo no siempre puede cumplirse exactamente cuando hay pocas alternativas legales. Incluso un recurso con participación positiva puede quedar sin una jugada.

La prueba testigo es una aproximación a la capacidad, no una medida de fuerza ajedrecística. Un motor puede resolver rápidamente la posición inicial y ser menos eficaz ante una posición táctica compleja. Tampoco existe garantía de que los tiempos medidos por separado se mantengan al ejecutar todos los motores concurrentemente, especialmente si comparten memoria, CPU o GPU. Los límites configurables permiten compensar parcialmente estos efectos y reservar una participación a motores cuya perspectiva se considera valiosa.

Una colmena puede cambiar mientras está funcionando. Un proceso puede terminar, un equipo remoto puede desconectarse y una computadora puede comenzar a ejecutar otras aplicaciones. Por eso Hive no considera que la medición de arranque sea permanente.

Cuando cambia la composición de recursos, se conserva la medición de quienes permanecen conectados y se mide al que se incorpora o restablece su conexión. El reparto se calcula nuevamente. Una calibración periódica completa, en cambio, vuelve a medir los recursos locales y motores TCP ordinarios secuencialmente, sin interferir con búsquedas activas. Las colmenas remotas descubiertas aportan sus propias mediciones mediante sus anuncios.

El intervalo `recalibration_min` determina cuándo puede comenzar una calibración voluntaria si no existe trabajo pendiente. Si llega una orden de búsqueda durante esa calibración, se cancela la prueba y se recuperan las mediciones anteriores de los recursos aún disponibles. El intervalo `recalibration_max` determina cuándo se debe impedir temporalmente el ingreso de nuevas búsquedas, esperar que concluyan las activas y efectuar una recalibración obligatoria. Con `recalibration_max: -1` solo se calibra durante períodos de inactividad. Los dos intervalos se expresan en minutos.

Este mecanismo permite elegir entre mantener una capacidad estimada más reciente o evitar que las tareas de mantenimiento se interpongan en la utilización de la colmena. El instante de la última calibración completa se actualiza únicamente cuando esta ha finalizado satisfactoriamente.

### Colmenas en cascada: una red de recursos de cálculo

El protocolo UCI tiene una propiedad particularmente útil: una colmena completa puede presentarse ante otra como si fuera un motor convencional. Así, una instalación distribuida puede reunir recursos de distintas máquinas sin exigir que el coordinador principal conozca los ejecutables, pesos neuronales y opciones de todos ellos.

En la versión descrita, la cascada se organiza en dos niveles de Hive: un maestro y uno o varios subordinados. Cada subordinado administra sus motores y equipos, pero no incorpora otras colmenas descubiertas ni reanuncia capacidades ajenas. No es una malla entre iguales ni una jerarquía arbitrariamente profunda. Esta restricción evita ciclos de delegación y el doble cómputo de recursos anunciados.

<div align="center" style="break-inside: avoid;">
  <img src="images/06-cascada.png" alt="Cascada de colmena" style="width: 400px; height: 300px; object-fit: contain;">
</div>

*Figura 6. El maestro recibe la posición y distribuye trabajo entre sus recursos propios y los Hive subordinados. Cada subordinado subdivide independientemente los movimientos recibidos.*

La configuración del maestro puede ser tan sencilla como la siguiente:

```yaml
name: Hive-principal
node_id: '11111111111111111111111111111111'
master: true
listen_ip: '0.0.0.0'
advertise_ip: '192.168.1.10'
tcp_port: 6250
udp_port: 6251
broadcast: 5
engines:
  - name: SF-local
    type: uci
    path: C:/Chess/stockfish.exe
    options:
      Threads: 4
    kmin: 0.30
    kmax: 1.0
```

En otra computadora se configura un Hive subordinado:

```yaml
name: Hive-trabajador
node_id: '22222222222222222222222222222222'
master: false
listen_ip: '0.0.0.0'
advertise_ip: '192.168.1.20'
tcp_port: 6250
udp_port: 6251
broadcast: 5
engines:
  - name: SF-remoto
    type: uci
    path: /usr/local/bin/stockfish
    options:
      Threads: 2
    kmin: 0.10
  - name: Sargon-remoto
    type: tcp
    host: 192.168.1.30
    port: 6210
```

Son configuraciones independientes, no fragmentos que deban concatenarse. Los ejemplos utilizan identificadores ficticios; en una instalación real cada nodo debe tener un UUID hexadecimal único de 32 caracteres. Si se omite `node_id`, Hive genera uno al arrancar; conservarlo en el archivo permite identificar la misma instalación tras un reinicio. El puerto UDP debe coincidir en todos los participantes. El TCP puede coincidir en máquinas diferentes, pero debe ser distinto cuando dos procesos escuchan en la misma dirección de una misma computadora.

El parámetro `advertise_ip` permite seleccionar explícitamente la dirección que los otros nodos deben utilizar para conectarse. Es especialmente útil en computadoras con varias interfaces de red. `listen_ip: 0.0.0.0` significa que Hive escucha en todas las interfaces locales. Debe existir exactamente un maestro por grupo de descubrimiento. Cada Hive debe poder formar una asignación válida con sus recursos configurados al arrancar: el maestro no puede iniciarse vacío confiando exclusivamente en el descubrimiento posterior.

### El protocolo de descubrimiento

La incorporación de una computadora comienza antes de que se le encomiende una jugada. Hive transmite datagramas UDP IPv4 a la dirección de difusión `255.255.255.255`, normalmente en el puerto 6251. Cada anuncio contiene un objeto JSON que identifica al nodo y describe sus recursos. Los anuncios se realizan al iniciar, cuando cambia la capacidad publicada y periódicamente, con un intervalo configurable mediante `broadcast` en minutos.

Un anuncio simplificado de un trabajador tiene esta forma:

```json
{
  "protocol": "HIVE",
  "version": 1,
  "event": "STARTUP",
  "node_id": "22222222222222222222222222222222",
  "boot_id": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
  "sequence": 1,
  "name": "Hive-trabajador",
  "ip": "192.168.1.20",
  "tcp_port": 6250,
  "master": false,
  "engines": [
    {"name": "SF-remoto", "effective_ms": 12.5},
    {"name": "Sargon-remoto", "effective_ms": 50.0}
  ]
}
```

Además del identificador persistente del nodo, el anuncio contiene un identificador de arranque (`boot_id`) y un número de secuencia creciente. La pareja de identificadores permite reconocer una nueva ejecución y descartar anuncios duplicados o recibidos fuera de orden. Un nodo ignora sus propios anuncios.

| Evento | Significado |
|---|---|
| `STARTUP` | El nodo ha iniciado su servicio y dispone de capacidad calibrada. |
| `RESPONSE` | Respuesta de los otros nodos a un anuncio de inicio. |
| `UPDATE` | Cambio en la capacidad publicada o liberación de una conexión de maestro. |
| `HEARTBEAT` | Renovación periódica del anuncio. |
| `SHUTDOWN` | Aviso de cierre, cuando puede transmitirse, con lista de capacidades vacía. |

El anuncio UDP sirve para encontrar un recurso, no para enviarle búsquedas. Solamente el maestro inicia una conexión TCP con un subordinado descubierto. En lugar del saludo UCI ordinario, envía `uci (master)` como primer comando no vacío. El trabajador reserva esa sesión como su enlace de coordinación y devuelve las identificaciones UCI, entre ellas `HiveNodeID`, que el maestro compara con el identificador anunciado. Finalmente se intercambian `isready` y `readyok`.

<div align="center" style="break-inside: avoid;">
  <img src="images/07-descubrimiento.png" alt="Stockfish image" style="width: 400px; height: 300px; object-fit: contain;">
</div>

*Figura 7. El descubrimiento usa UDP; la conexión, la identificación y las búsquedas utilizan TCP y comandos UCI.*

Un subordinado rechaza un segundo enlace de maestro mientras mantiene uno activo. Los maestros no se incorporan entre sí, y los subordinados no toman la iniciativa de conectar con otros subordinados. Un conflicto de dos maestros se informa, pero el protocolo no elige automáticamente un líder. La exclusividad se refiere al enlace maestro: un cliente UCI ordinario puede seguir utilizando el servicio según la disponibilidad de sus recursos. Los enlaces entre Hive deben surgir del descubrimiento; la detección de `HiveNodeID` impide incorporarlos como motores TCP estáticos ordinarios.

Los anuncios actualizan la capacidad de un nodo conocido sin obligar a abrir una nueva conexión. Si se pierde el TCP, su capacidad se retira del conjunto utilizable; un nuevo anuncio puede facilitar la reincorporación. El nombre anunciado se emplea en la telemetría, mientras que el identificador interno mantiene la identidad del recurso aunque cambie su nombre visible. El protocolo está pensado para redes locales de confianza: no incluye autenticación criptográfica y la difusión IPv4 normalmente no atraviesa routers. Los puertos correspondientes deben estar habilitados en los cortafuegos de la red local.

### Cómo se anuncia la capacidad de una colmena

La integración de recursos remotos no necesita repetir las pruebas de sus motores. Cada trabajador conoce los tiempos testigo y las participaciones que determinó su propio optimizador. A partir de ellos construye una representación compacta de su capacidad nominal.

Sea $T_i$ el tiempo de calibración de un recurso del trabajador y $K_i$ su participación local, calculada con sus propios mínimos y máximos. Hive define:

$$C=\sum_i\frac{1}{T_i},\qquad T_{ef,i}=\frac{1}{K_i C}.$$

Los tiempos efectivos no son nuevos tiempos medidos. Son una transformación algebraica que incorpora la política de reparto local y conserva la suma de capacidades. Cuando $K_i=0$, se anuncia `null` y esa contribución se interpreta como capacidad nula. El maestro obtiene una sola capacidad para el trabajador:

$$C_{remoto}=\sum_{i:K_i>0}\frac{1}{T_{ef,i}},\qquad T_{remoto}=\frac{1}{C_{remoto}}.$$

Por ejemplo, si dos motores tardan 10 y 40 ms, su capacidad total nominal es 0,125 ms⁻¹. Si los límites locales establecen participaciones de 0,64 y 0,36, los tiempos efectivos serán 12,5 y aproximadamente 22,22 ms. El tiempo equivalente de la colmena será 8 ms. La suma de capacidades se conserva, aunque cambia la manera en que el trabajador reparte internamente los movimientos.

El maestro incorpora ese nodo como un recurso único con Kmin=0 y Kmax=1. Sus límites locales continúan siendo respetados por el optimizador global. Si el maestro dispone de un motor propio cuyo tiempo testigo es 20 ms, sin otros límites el reparto sería aproximadamente 28,57 % para el motor local y 71,43 % para el trabajador. Si se exige al local un mínimo del 30 %, el algoritmo parte de ese 30 % y distribuye el 70 % restante proporcionalmente: el resultado pasa a 50 % y 50 %. El trabajador subdividirá las jugadas que reciba según sus propias participaciones.

Esta representación no implica que el rendimiento físico sea exactamente aditivo. Es una medida nominal que permite integrar capacidades sin transmitir detalles de cada búsqueda ni realizar una segunda calibración sobre los recursos del subordinado. El tráfico de coordinación permanece pequeño frente al cálculo realizado en cada máquina.

### El recorrido de una búsqueda completa

Cuando el cliente envía `position`, Hive conserva la posición y verifica las alternativas legales mediante su representación del tablero. Una orden `go` inicia una sesión de búsqueda. El cliente también puede restringir explícitamente la lista mediante `searchmoves`, lo que permite que una colmena subordinada trabaje solamente sobre las alternativas asignadas por su maestro.

La sesión reserva los recursos disponibles y obtiene sus participaciones. Si otra sesión tiene recursos ocupados, Hive puede calcular un reparto temporal sobre el subconjunto libre, siempre que los límites lo permitan. También puede crear instancias locales adicionales independientes cuando existe contención; esas instancias utilizan los límites por defecto y pasan por su propia calibración. No se mezclan comandos de búsquedas diferentes sobre una misma conexión UCI.

El reparto entero se realiza por mayores residuos y las jugadas se intercalan entre los recursos según sus cuotas, en lugar de asignar bloques contiguos. Cada motor recibe su posición y un comando como:

```text
position startpos
go depth 8 movetime 1500 searchmoves e2e4 g1f3
```

Si el destinatario es otro Hive, este repite el mismo procedimiento sobre las dos jugadas recibidas. Si el destinatario es un equipo, se efectúan dos evaluaciones conjuntas sucesivas. En todos los casos, las búsquedas de recursos independientes se ejecutan concurrentemente.

Hive recoge las líneas `info` que contienen una evaluación, profundidad y variante principal. Conserva las evaluaciones utilizables de las jugadas asignadas y prefiere las puntuaciones exactas frente a las cotas de búsqueda. Cuando solo existen cotas, la selección es provisional. Elige el máximo de la puntuación numérica, considerando el punto de vista del bando al turno, y devuelve una línea `info` consolidada y `bestmove`. Los mates de un motor individual se ordenan mediante valores extremos, favoreciendo el mate favorable más corto y retrasando el desfavorable. La ponderación de `reliability` ocurre dentro de equipos; Hive no multiplica la puntuación de una jugada por la cuota computacional K del motor que la analizó.

Hay un detalle importante: la lista de jugadas asignadas no garantiza que un motor convencional devuelva una evaluación separada para cada una. Depende de las líneas `info` que produzca, por ejemplo con MultiPV si se configura y el motor lo soporta. Hive compara las evaluaciones que efectivamente recibe. El equipo evita esta ambigüedad solicitando una única alternativa por operación.

### El control del tiempo y la operación

Una organización distribuida tiene que respetar el mismo reloj que un motor individual. Hive admite `go depth`, `go movetime`, `go searchmoves`, los campos `wtime`, `btime`, `winc`, `binc`, `movestogo` y la extensión `qdepth`. Esta última también puede configurarse mediante la opción UCI `QDepth` por sesión; solo se transmite a motores que anuncian esa capacidad. Los parámetros de profundidad y tiempo de una orden pueden reducir los límites establecidos en el archivo de configuración.

Cuando recibe el tiempo restante del reloj, estima un presupuesto utilizando el horizonte de movimientos pendientes (30 si no se especifica) y tres cuartos del incremento. Si hay `movetime` explícito, utiliza ese presupuesto en vez de la estimación, siempre sujeto a los límites. Mantiene además una reserva de seguridad para transporte y entrega de la respuesta: entre 10 y 250 ms según el tiempo restante. La fecha límite asociada al reloj incluye la espera por recursos. Sin información de reloj, la espera por un motor TCP ocupado puede extenderse más allá del tiempo de búsqueda solicitado; el presupuesto comienza al adquirir el recurso.

Ante `stop` o vencimiento de una búsqueda, se interrumpen los trabajadores pendientes y se intenta recuperar la respuesta mediante el diálogo `stop`, `bestmove`, `isready`, `readyok`. Si una transacción no puede resincronizarse, se descarta el transporte para impedir que una respuesta tardía se confunda con la jugada siguiente. Las evaluaciones ya recibidas pueden utilizarse; cuando ninguna es válida, Hive devuelve `bestmove 0000` en lugar de inventar una jugada analizada. La pérdida de un trabajador no provoca en esta versión una redistribución automática de todas sus ramas durante la misma búsqueda. La composición se actualiza para las siguientes asignaciones.

Los principales controles generales del archivo YAML son:

| Parámetro | Valor por defecto del código | Función |
|---|---:|---|
| `name` | Hive | Nombre anunciado por el nodo. |
| `node_id` | UUID generado | Identidad persistente si se especifica. |
| `master` | false | Habilita la incorporación de subordinados descubiertos. |
| `listen_ip` | 0.0.0.0 | Interfaces donde escucha TCP. |
| `tcp_port` | 6250 | Puerto UCI por TCP. |
| `udp_port` | 6251 | Puerto común de descubrimiento; alias `broadcast_port`. |
| `advertise_ip` | Automática | Dirección IPv4 publicada. |
| `broadcast` | 5 | Intervalo de anuncios periódicos, en minutos; número positivo. |
| `depth` | 8 | Profundidad máxima general. |
| `qdepth` | 2 | Profundidad de quiescencia solicitada. |
| `timeout_ms` | 15000 | Presupuesto máximo de búsqueda, en ms. |
| `search_grace_s` | 1,5 | Margen de espera de respuestas, sujeto al reloj. |
| `retry_seconds` | 5 | Intervalo de reintento de conexiones y mantenimiento. |
| `connect_timeout_s` | 3 | Límite de establecimiento TCP, en segundos. |
| `handshake_timeout_s` | 5 | Límite del diálogo inicial UCI, en segundos. |
| `recalibration_min` | 30 | Intervalo mínimo de recalibración voluntaria, en minutos. |
| `recalibration_max` | 60 | Umbral obligatorio, en minutos; -1 lo desactiva. |
| `verbose` | 1 | Nivel de telemetría. |
| `test` | Posición inicial, e2e4 | Parámetros de la prueba testigo. |
| `engines` | Lista vacía | Recursos; debe configurarse un conjunto viable para arrancar. |

Los valores presentes en un YAML particular pueden diferir de estos valores por defecto. Algunos campos de configuraciones antiguas, como `hive_network`, `broadcast_seconds` y `max_hive_probe_jobs`, permanecen reconocidos pero ya no gobiernan el descubrimiento ni la calibración de colmenas remotas. En particular, `broadcast` ya no es un booleano.

Desde la raíz de Akkad, una instalación Python con las dependencias del proyecto permite iniciar el coordinador con:

```bash
python -m pip install -r hive/requirements.txt
python hive/src/hive.py --hive hive/etc/hive_mombee.yml --verbose 1
```

Se deben adaptar los ejecutables, argumentos y direcciones del archivo a cada máquina. El programa ofrece simultáneamente UCI por entrada/salida estándar y un servicio TCP. Con `--verbose 0` se preserva la conversación UCI sin telemetría rutinaria; el nivel 1 proporciona resúmenes de conexiones, asignaciones y calibraciones, y el nivel 2 permite observar el detalle del protocolo, incluidos los anuncios JSON. Los símbolos 📡, ⚖️ y 🕛 permiten reconocer respectivamente anuncios, participaciones calculadas y recalibraciones. La telemetría ayuda a distinguir una colmena que dispone de pocos recursos de otra que los posee pero no consigue emplearlos eficazmente.

### Una arquitectura para experimentar con la cooperación

La implementación permite modificar por separado tres aspectos del sistema: qué recursos participan, qué fracción del problema se confía a cada uno y qué influencia tienen las opiniones cuando se decide estudiar una alternativa conjuntamente. El descubrimiento añade una cuarta dimensión: la composición de la organización puede cambiar sin reconstruir el motor.

Esta separación convierte a Hive en un instrumento experimental. Se puede comparar una colmena homogénea de varios Stockfish con otra que incorpore redes neuronales y búsqueda de Monte Carlo; estudiar el efecto de reservar movimientos a un motor pequeño; variar la confianza de un equipo sin cambiar su participación global; o incorporar una computadora y medir cuánto contribuye realmente al rendimiento. El objetivo no es maximizar indiscriminadamente el número de motores, sino descubrir qué organización produce mejores decisiones bajo un presupuesto dado de tiempo y recursos.

La contrapartida es que la arquitectura introduce costes nuevos: comunicación, esperas, competencia por hardware, sensibilidad a los parámetros de calibración y discrepancias en las escalas de evaluación. Estos costes no desaparecen al aumentar el número de participantes. Precisamente por ello los mecanismos de control son parte esencial del diseño. La inteligencia distribuida no consiste solamente en disponer de más capacidad, sino en decidir cuándo conviene repartirla, cuándo conviene reunirla y cómo interpretar sus resultados.

## Large Language Models (nanoGPT)

**nanoGPT** es una implementación compacta de un modelo de lenguaje autorregresivo basado en Transformers. En vez de construir una función de evaluación ajedrecística mediante reglas explícitas o entrenar una red para aproximar una puntuación de Stockfish, Akkad utiliza esta arquitectura para aprender una distribución de probabilidad de movimientos condicionada por la posición. El problema se convierte en una tarea de aprendizaje supervisado: dado un tablero, producir una jugada en notación UCI. La representación de entrada es una variante expandida de FEN y la salida consiste en dos coordenadas y, cuando corresponde, una pieza de promoción.

Esta versión utiliza un Transformer denso de 12 capas, dimensión interna 768, ocho cabezas de atención, cuatro cabezas de claves y valores y un vocabulario fijo de 100 símbolos. Tiene 88.571.904 parámetros entrenables. Una capa simbólica externa enumera los movimientos legales; la red puntúa sus secuencias completas y el motor elige una de ellas. No realiza búsqueda minimax, MCTS ni evaluación neuronal del valor de la posición. La calidad de su juego se mide mediante validación independiente, el test Bratko-Kopec y comparaciones contra Stockfish.

### Implementación y uso de GPU

El entrenador utiliza PyTorch, con selección de CUDA, XPU, MPS o CPU. En el entorno de trabajo se confirmó PyTorch `2.14.0+xpu` e Intel Arc 140V con memoria informada de 16 GB. Para garantizar que no haya fallback a CPU se puede configurar `$Device = 'xpu'` en el lanzador. La memoria de esta GPU integrada es compartida con el sistema; no debe interpretarse como VRAM dedicada.

La implementación documentada utiliza FP32. Una posible mejora es AMP BF16, previa verificación del soporte efectivo y comparación de precisión y velocidad; no está incorporada en v0.1.9. BF16 no equivale a cuantizar permanentemente los pesos. No se dispone todavía de una medición validada de throughput de la ejecución de producción.

### Verificación ajedrecística

La evaluación interna separa métricas de token y de movimiento. Sea $N$ la cantidad de posiciones de una muestra y $m_i$ la jugada objetivo:

$$
\text{TopK}=\frac1N\sum_{i=1}^{N}\mathbf 1[m_i\in R_i^{(K)}],
$$

siendo $R_i^{(K)}$ los K primeros movimientos legales ordenados por probabilidad. La tasa de movimientos legales de la red sin filtro se define:

$$
\text{LegalAcc}=\frac1N\sum_i\mathbf 1[\widehat m_i\in\mathcal A(s_i)].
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

<div align="center" style="break-inside: avoid;">
  <img src="images/14-auditoria.png" alt="Verificación de potencia ajedrecistica" style="width: 400px; height: 300px; object-fit: contain;">
</div>

*Figura 19. Evaluaciones complementarias: resolución de posiciones, calidad según un motor de referencia y resultados de partidas completas.*

### Bratko-Kopec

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

### Stockfish como evaluador de calidad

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

### Stockfish como adversario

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
Una red útil debe reducir la pérdida VALID sin degradar evaluaciones independientes, aumentar el porcentaje de movimientos legales sin filtro, mejorar el ranking de soluciones de referencia y disminuir los errores contra Stockfish. Ninguna métrica aislada demuestra conocimiento completo. El objetivo final no es reproducir el máximo número de movimientos humanos, sino seleccionar decisiones de calidad en posiciones nuevas.


<!-- ============================================================ -->
<!-- CAP 21 - EVALUACION                                 -->
<!-- ============================================================ -->

<div class="chapter-cover">

<div class="chapter-number">
CAP 21
</div>

<hr class="chapter-rule">

<h1 class="chapter-title" id="cap21">
Evaluación
</h1>

<div class="chapter-description">
¿Como evaluar la performance ajedrecistica de un motor?
</div>

<div class="chapter-image">
<img src="images/CAP21.jpg" alt="Evaluación">
</div>

<div class="chapter-quote">
"El proceso de puntuar a los jugadores puede compararse con medir la posición de un corcho que sube y baja en la superficie de un agua agitada, con una regla atada a una cuerda que se balancea con el viento." Arpad Elo (Chess Life, 1962)
</div>

<hr class="chapter-footer">

</div>

<!-- ============================================================ -->
<!-- FIN PORTADA CAP 21 - EVALUACION                   -->
<!-- ============================================================ -->
# CAP 21 Evaluación

Está claro que la plataforma *Akkad* provee la flexibilidad necesaria para explorar y experimentar en las distintas etapas de formación de un jugador automatizado de ajedrez, probablemente como excusa de indole práctica para estudiar y comprender
los modelos matemáticos que le subyacen.

Para lograr ese propósito hay que contar con herramientas de evaluación que permitan abordar en forma sistemática la performance un determinado algoritmo o mecanismo de evaluación.

El problema es notoriamente intangible. ¿Cuando una plataforma es mejor que otra? ¿Cuando es **mucho** mejor? 

Para tener una visión holística es necesario incorporar varios ingredientes:

1. Que efectivamente el resultado contra una plataforma de referencia sea superior, consistentemente. La medición de ELO es un buen indicador al cabo de un número significativo de partidas para medir éste aspecto.
2. Que las caracteristicas de juego sean adecuadas para un determinado enfoque ajedrecistico. ¿El comportamiento es táctico o estratégico? El test de *Bratko-Posek* es utilizado con éste propósito.
3. La performance de la implementación no limita los horizontes que debe alcanzar en los tiempos razonables para el tipo de partida que se plantea como objetivo. A los efectos del cálculo se utiliza 15000 mSeg por movida en ajedrez clásico y 1500 mSeg por movida en un ajedrez *blitz*.


La referencia utilizada es arbitraria pero el objetivo es obtener motores que sean competitivos respecto al algoritmo Sargón
clásico, en las restricciones de tiempo de un modo de ajedrez y con un ELO por bit de procesamiento alto.


## Benchmark 

Pero parte de los objetivos consiste en poder evaluar si una determinada estrategia de juego o evaluación de posición es o no efectiva en términos de su capacidad real de jugar ajedrez.

Es relativamente facil medir la performance relativa entre dos diferentes estrategias de combinación *brain* (jugador+evaluador+parámetros), se plantea a "contrincantes" un conjunto de estados de juego y se le pide computar la performance relativa para 
resolverlo.

La siguiente es una secuencia típica de comparación, se confrontan un motor formado por el player *Sargon-plus* (Sargón con optimizaciones) y una red neural NNUE nativa *npz* como evaluador contra un player y evaluador *Sargón clasico*. 

<div>
🧠 SARGON BENCHMARK v0.6.134 | mode=positions rounds=1 positions=6 warmup=1
📁 C:\Users\pedro\github\Bobby\Akkad\Nurse \data\benchmark\bench_v0.6.134_20261104_133305_402798900

[1/2] aegir (sargon-plus | npz | default)
   Calentamiento: 1 jugada(s), no medidas
    1 W f1b5      4623.99 ms nodes=17542 OK
    2 W c4d5      4680.26 ms nodes=17700 OK
    3 B g8f6      2085.72 ms nodes=8316 OK
    4 W b1c3      3143.52 ms nodes=13060 OK
    5 B d8h4      3171.59 ms nodes=13782 OK
    6 W b1c3      4589.49 ms nodes=17587 OK

[2/2] buddy (sargon | classic | default)
   Calentamiento: 1 jugada(s), no medidas
    1 W b1c3       351.45 ms nodes=862 OK
    2 W c4d5       414.80 ms nodes=1016 OK
    3 B g8f6       240.68 ms nodes=633 OK
    4 W g1f3       291.31 ms nodes=713 OK
    5 B b8c6       334.40 ms nodes=804 OK
    6 W b1c3       341.80 ms nodes=866 OK

📊 Resumen:
🧠 (aegir) ⚙️ (npz)     [6/6] 📈[avg 3715.8 msec/P95 4680.3 msec] ⏳(0.3 msec/nodo)
🧠 (buddy) ⚙️ (classic) [6/6] 📈[avg  329.1 msec/P95  414.8 msec] ⏳(0.4 msec/nodo)

📊 Tiempo por nodo (menor es mejor):
🧠 (aegir) ⚙️ (npz)     ⏳ ████████████████         0.3 msec/nodo
🧠 (buddy) ⚙️ (classic) ⏳ ████████████████████████ 0.4 msec/nodo

📊 Nodos por segundo (mayor es mejor):
🧠 (aegir) ⚙️ (npz)     ⏳ ████████████████████████ 3,947.4 nps
🧠 (buddy) ⚙️ (classic) ⏳ ████████████████         2,488.1 nps
✅ CSV detalle: moves.csv
✅ CSV resumen: summary.csv
✅ Configuración: manifest.json
</div>

El sargón clásico se configura para una profundidad 2 (2 ply) típica de las implementaciones de la época mientras que el motor local *Sargón-Plus* se lo define como un algoritmo altamente optimizado con exploración de profundidad 4 y Quiesce 2 (qdepth), si bien los motores no compiten entre si es posible observar que la respuesta a algunas de las posiciones es la misma pero la cantidad de nodos evaluados en el mismo tiempo límite de 15 segundos es prácticamente dos ordenes de magnitud mas grande en la implementación optimizada.

Esta medición sirve para comprender si un algoritmo es suficientemente eficiente en cuanto a la organización y uso de los recursos al margen de su potencia para el juego propiamente dicho

>El programa *sargon-benchmark.py* calcula el test de Bratko-Kopec indicando el perfil de cada motor evaluado
>y la comparación entre todos los participantes en el benchmark

## Evaluación de las coincidencias

La coincidencia entre las jugadas de dos motores no puede evaluarse correctamente suponiendo que todas las jugadas legales son equiprobables.

Más aún, necesitamos distinguir dos fenómenos:

1. Coincidencia de resultados: ambos motores eligen la misma jugada.
2. Coincidencia de razonamiento: ambos motores llegan a ella mediante procesos de evaluación y búsqueda semejantes.

Lo primero es observable. Lo segundo no puede deducirse directamente de lo primero.

Tenemos 10 posiciones de ajedrez, $$P_1,\ldots,P_{10}$$, y dos motores A y B.

Para cada posición:

- Ambos reciben exactamente el mismo tablero.
- Existen entre 5 y 30 movimientos legales.
- Cada motor selecciona su mejor jugada.
- Registramos si ambos seleccionaron el mismo movimiento.

Definimos:

$$X_i=\begin{cases} 1 & \text{si A y B eligen la misma jugada}\\ 0 & \text{en caso contrario} \end{cases}$$

El número de coincidencias es:

$$K=\sum_{i=1}^{10}X_i$$

El problema es determinar:

$$P(K\geq k\mid H_0)$$

Donde $$H_0$$ debe representar un modelo razonable de motores que actúan independientemente, pero que están sujetos a las preferencias que naturalmente impone cada posición de ajedrez.

La dificultad no es calcular esa probabilidad, sino construir una hipótesis nula válida.

### Una formulación matemática más apropiada

Supongamos que, para cada posición $$P_i$$, conocemos la distribución de elecciones de una población de motores independientes y suficientemente diversos.

Denominemos:

$$p_i(m)=P(\text{un motor elige }m\mid P_i)$$

Si los dos motores se comportaran como extracciones independientes de esa población, la probabilidad de coincidencia sería:

$$\boxed{q_i=\sum_{m\in M_i}p_i(m)^2}$$

Donde $$M_i$$ es el conjunto de movimientos legales.

La expresión mide la concentración de las preferencias colectivas de los motores.

Cuando prácticamente todos prefieren el mismo movimiento, $$q_i$$ se acerca a 1.

Cuando las preferencias están repartidas entre muchos movimientos, $$q_i$$ disminuye.

Esto permite considerar la dificultad real de cada posición, no solamente su factor de ramificación.

Es un modelo de referencia poblacional, Si A y B pertenecen a familias de motores con preferencias distintas, deberíamos usar sus respectivas distribuciones en lugar de una distribución común.

### Diseño de Experimento (DoE)

Se trata de construir un test de coincidencia ajustado por dificultad de posición.

* Paso 1. Seleccionar las 10 posiciones

Utilizar posiciones con distinta dificultad, evitando que predominen mates evidentes, jugadas forzadas o posiciones procedentes de libros de aperturas.

* Paso 2. Construir una población de referencia

Ejecutar diferentes motores de ajedrez, preferentemente de arquitecturas y evaluadores diversos, sobre esas mismas posiciones. Mantener condiciones de búsqueda comparables.

* Paso 3. Estimar las probabilidades

Calcular para cada posición la frecuencia con que los motores de referencia seleccionan cada movimiento. A partir de estas frecuencias, estimar $$q_i$$, incluyendo la incertidumbre por el tamaño limitado de la muestra.

* Paso 4. Calcular la significación

Comparar las coincidencias de los dos motores investigados contra las coincidencias esperadas entre motores de referencia independientes.

Si podemos tratar las coincidencias en las diez posiciones como independientes, la distribución exacta se calcula mediante:

$$G(z)=\prod_{i=1}^{10}\left[(1-q_i)+q_i z\right]$$

El coeficiente de $$z^j$$ es la probabilidad de exactamente $$j$$ coincidencias. Sumando los coeficientes desde $$k$$$ hasta 10 obtenemos el valor p.

Si hay dependencias entre posiciones o entre familias de motores, conviene utilizar simulaciones con pares completos de motores en lugar de esta factorización.

Supongamos, solo para ilustrar, que las diez posiciones presentan una probabilidad aproximadamente constante de coincidencia entre motores independientes.

Probabilidad de 10 coincidencias sobre 10 posiciones

| Coincidencia por posición | 10 de 10            |
| ------------------------- | ------------------- |
| 5%                        | 0,0000000000097656% |
| 20%                       | 0,00001024%         |
| 50%                       | 0,097656%           |
| 80%                       | 10,737%             |
| 95%                       | 59,874%             |

La diferencia con un 5 % de probabilidad por posición, diez coincidencias serían extraordinariamente raras. Pero si la coincidencia esperable es del 95 %, las diez coincidencias se producirían aproximadamente en el 60 % de los experimentos.

Por tanto, sin una estimación de las preferencias, no se puede asignar un valor p (*p-value*) fiable a las diez coincidencias.

Las coincidencias no necesariamente muestran que la evaluación fue la misma. Incluso si las coincidencias resultaran estadísticamente extraordinarias, eso demostraría una similitud de comportamiento difícil de explicar mediante el modelo nulo elegido, no que los motores realizaron el mismo análisis.

> La probabilidad resultante indica probabilidad que la $H_0$ sea cierta, es decir que los parecidos se traten de una cuestión de azar. Por lo tanto cuanto mas alta es esa probabilidad mas alta es la probabilidad que los motores elijan sus jugadas como resultado de una evaluación similar de la ventaja de una respuesta determinada. 

## Match entre algoritmos

El benchmark aporta parte de las respuestas, el jugador *random* es órdenes de magnitud mas rápido que cualquier otro, pero su capacidad ajedrecistica es nula, hay otros algoritmos que son mas efectivos en elegir la jugada correcta en una determinada
configuración del tablero, pero tardan demasiado en lograrlo.

La restricción de tiempo es una manera explícita de establecer restricciones de recursos. En las evaluaciones de los motores se utilizó 15000 mSegs por jugada como límite máximo. En las formas clásicas de juego se dispone de aproximadamente 30 minutos como tiempo máximo de partida, a 15 segundos por jugada eso dá espacio para 120 jugadas, quizás algo más si algunas posiciones se lograron resolver en menor tiempo que el máximo.

El equilibrio es claro, todos los algoritmos pueden encontrar mas y mejores variantes con mas tiempo de evaluación, solo que el tiempo es un recurso escaso.

Ese límite no es práctico para las modalidades como *blitz* o *bullet* porque no dan tiempo suficiente para desarrollar una partida y por lo tanto no importa que tan bueno sea el motor pierde siempre por tiempo, es necesario realizar la evaluación con 
restricciones de tiempo acordes (usualmente un 10% del tiempo asignado a la modalidad clásica).

Esto puede ser evaluado haciendo competir en varias rondas dos *brain* entre si, hay un programa al efecto llamado *sargon_match.py* 


```text
🧠 SARGON MATCH v0.6.168
🔄 Game(1) ⚪ (classic) ⚫ (aegir)   ♟️ -- ⏱️ --.-s (IN_PROGRESS)
🔄 Game(1) ⚪ (classic) ⚫ (aegir)   ♟️  96 ⏱️  327.7s (1/2-1/2) (THREEFOLD_REPETITION) ⌛A(75) ⌛B(252)
🔄 Game(2) ⚪ (aegir)   ⚫ (classic) ♟️ -- ⏱️ --.-s (IN_PROGRESS)
🔄 Game(2) ⚪ (aegir)   ⚫ (classic) ♟️  52 ⏱️  178.1s (1/2-1/2) (THREEFOLD_REPETITION) ⌛A(47) ⌛B(130)
📊 Final Games(2) Moves(148) (classic) (1.0 | 1.0) (aegir) ⏰(506.1 secs) ❌(0) ⌛A(122) ⌛B(383)
```


En ésta partida ejemplo un motor *Sargon-plus* con heuristica aumentada y red neural NNUE de tipo npz muestra un juego equilibrado con un motor *Sargon* conevaluación clásica. Dos juegos son insuficientes para mostrar cualquier supremacía
y de hecho en series mas largas hay, en promedio, cierta superioridad del motor mas reciente respecto al clásico.Este tipo de evaluación permite calibrar el poderío relativo entre motores con cierta rigurosidad estadística.

## Torneo entre algoritmos (rally)

Las pruebas individuales uno contra uno pueden ocultar ciertas capacidades o evitar mostrar debilidades entre motores.

Una forma de abordar un mecanismo posible de evaluar es generar *"torneos*" o rallies entre motores donde todos enfrentan a todos un número de veces, usualmente dos como en los torneos reales.

En estos casos es útil tener implementado los algoritmos de referencia para comparar la performance relativa entre motores respecto a ellos. Al mismo tiempo es posible hacer participar jugadores especiales como el *random* o directamente motores externos 
como *Stockfish*.

```text
🏆 Final INCOMPLETE 🏁 107 ⌛ 17755.6 secs
🥇 #1  flash      19.0 pts  🏁 20 ✅ 18 🟰  2 ❌  0 ⏰(0)
🥈 #2  sophie     17.0 pts  🏁 18 ✅ 16 🟰  2 ❌  0 ⏰(1)
🥉 #3  beavys     13.5 pts  🏁 20 ✅ 13 🟰  1 ❌  6 ⏰(0)
📜 #4  subzero    12.5 pts  🏁 17 ✅ 10 🟰  5 ❌  2 ⏰(2)
📜 #5  butthead   11.5 pts  🏁 20 ✅  9 🟰  5 ❌  6 ⏰(0)
📜 #6  aegir       8.0 pts  🏁 20 ✅  6 🟰  4 ❌ 10 ⏰(0)
📜 #7  stockfish   8.0 pts  🏁 20 ✅  4 🟰  8 ❌  8 ⏰(0)
📜 #8  buddy       6.5 pts  🏁 20 ✅  4 🟰  5 ❌ 11 ⏰(0)
📜 #9  classic     6.5 pts  🏁 20 ✅  3 🟰  7 ❌ 10 ⏰(0)
📜 #10 alien       4.5 pts  🏁 19 ✅  2 🟰  5 ❌ 12 ⏰(1)
📜 #11 messy       0.0 pts  🏁 20 ✅  0 🟰  0 ❌ 20 ⏰(0)
```

Entre los distintos motores se encuentran algunos de referencia tales como *stockfish* (con su configuración ELO mas reducida), *buddy* (old Sargon) y *messy* (random), siendo el resto combinaciones de distinto tipo entre players/evaluadores/parámetros.

Estas competencias pueden traducirse en términos de ELO a fortaleza relativa entre disintos *brain*, por ejemplo, tomando como base la performance de *buddy* (Sargón histórico) que debe tener aproximadamente un ELO de 1000 se puede calcular el 
del resto en función de como fueron los resultados entre ellos y entre si.

## Competencia abierta

Para realmente evaluar la performance es interesante la posibilidad de competir con otros *bot* en alguna plataforma abierta.
Para tal evaluación elegí dos, *lichess.org* y *freeChess.org*, cada una presenta sus particularidades y atractivos.

### lichess.org

Es necesario abrir una cuenta, y declararla como *bot*, para lo que aplicarán restricciones a la cantidad de partidas que podrá jugar por día. La apertura y 
disponibilidad de la cuenta es inmediata, el acceso en su versión básica no tiene costo.

*lichess.org* ofrece un API basado en el protocolo *UCI* que puede ser aprovechado mediante un paquete denominado [*lichess-bot*](https://github.com/lichess-bot-devs/lichess-bot) que realiza la interfaz con el sitio web.

En términos locales requiere un programa ejecutable en la plataforma en que se
esté corriendo que sea capaz de recibir el stream de jugadas y realizar las respuestas ambas en protocolo UCI por medio de su entrada/salida estándar.

Como la forma de comunicar con el motor *Nurse * es por TCP/IP, aunque en formato UCI* se implementa un adapter-proxy E/S estándar-TCP/IP denominado *sargon_bridge.py*.

La configuración de lichess-bot es simple, se especifica la cuenta en el portal *lichess.org*, las credenciales de seguridad, la configuración del bridge y las modalidades de juego tales como tiempos, modalidades, timeouts, etc.

Una vez establecida la conexión el *bot* lanza desafíos periodicamente con un máximo de 100 por día. 

Luego de un período de calibración la plataforma comienza a calcular el ELO en función de los resultados obtenidos y del ELO de los oponentes.

### freeChess.org (FICS)

Una alternativa es el portal de juego de ajedrez *freeChess.org* quien alberga el que probablemente es el portal mas antiguo de Internet.

Es relativamente facil abrir una cuenta para personas, no lo es tanto para *bot*. 

Las cuentas para *bot* son adjudicadas a partir de un pedido específico y luego de un período de antiguedad de la cuenta que lo solicita, el que en principio es de un par de meses.

Sin embargo se puede conectar un bot en forma inmediata a condición que se lo haga con una cuenta *guest* genérica, la misma permite competir con otros bots y personas pero el usuario varía de conexión en conexión (asigna un usuario tipo guest**xxxx** siendo **xxxx** un string aleatorio). En esas condiciones el bot no es elegible para acumular puntos ELO o participa en torneos.

Sin embargo, es posible jugar con otros *bots* y sacar estadísticas de triunfos y derrotas que permite obtener una estimación del *ELO* relativo.

Por ejemplo, la participación de un bot tipo *AlphaZero* produce las siguientes estadísticas. 


```text
ESTIMACION ELO - BLITZ (ELO propio de referencia: 1000)
MOTOR                            RIVAL                     PJ  ELO RIVAL   ELO EST.     AJUSTE
------------------------------------------------------------------------------------------
amelie                           GriffySr                 252       1984     2943.9    +1943.9
amelie                           GriffyJr                 176       1913     2713.0    +1713.0
amelie                           marquisce                160       1764     2275.5    +1275.5
amelia                           GriffyJr                  39       1919     2092.5    +1092.5
amelie                           walpurti                  22       2306     2274.3    +1274.3
amelia                           TheTroubleman              1       1608     2408.0    +1408.0
------------------------------------------------------------------------------------------
ELO propio estimado ponderado: 2633.1
Ajuste ELO ponderado: +1633.1 (partidas con ELO: 657; excluidas: 199)
```

El protocolo que utiliza FICS (Free Internet Chess Server) en una sesión de telnet se conoce simplemente como el protocolo ICS (Internet Chess Server protocol).

[1](https://github.com/freechessclub/icsgo)

Este protocolo no está formalmente estandarizado, sino que funciona como una variante directa y simplificada sobre texto plano del protocolo estándar TELNET. A través de él, los comandos y movimientos se envían en notación algebraica de texto, y el servidor responde de la misma manera. 
[1](https://www.ibm.com/docs/es/aix/7.1.0?topic=protocols-telnet-protocol), 
[2](https://www.freechess.org/QuickGuide/), 
[3] (https://github.com/freechessclub/icsgo)

Dentro de esta comunicación, existen elementos técnicos clave a destacar:

* *Style 12 (Estilo 12)*:
   Cuando juegas de forma nativa en telnet, el tablero se dibuja con caracteres ASCII. Sin embargo, si utilizas una interfaz gráfica (como BabasChess, WinBoard o Jin), dicha interfaz activa el comando set style 12 en la sesión de fondo. Este formato condensa toda la información de la partida en una sola línea de texto plano para que el programa cliente la procese y dibuje un tablero gráfico. [1](https://bbs.archlinux.org/viewtopic.php?id=95910), [2](https://en.wikipedia.org/wiki/Free_Internet_Chess_Server), [3](https://www.freechess.org/Help/HelpFiles/interfaces.html)
* *Timeseal*:
   No es un protocolo en sí, sino un mecanismo o software complementario muy utilizado en estas sesiones para ajustar el reloj de juego y compensar la latencia de la conexión a internet. [1] (https://translate.google.com/translate?u=https://en.wikipedia.org/wiki/Free_Internet_Chess_Server&hl=es&sl=en&tl=es&client=sge), [2] (https://www.freechess.org/Help/HelpFiles/interfaces.html)

Ese protocolo es implementado por otro *adapter/proxy* denominado *fics-uci.py* quien configuración de la cuenta mediante establece la conexión *telnet* con el servidor e interactúa con una instancia accesible de un *brain* utilizando TCP/IP y protocolo UCI, hacia el servidor FICS se utiliza el protocolo *Style 12* que requiere.


<div style="page-break-after: always;"></div>

# CAP 22 Entrenamiento

<!-- ============================================================ -->
<!-- CAP 22 - ENTRENAMIENTO                                 -->
<!-- ============================================================ -->

<div class="chapter-cover">

<div class="chapter-number">
CAP 22
</div>

<hr class="chapter-rule">

<h1 class="chapter-title" id="cap23">
Entrenamiento
</h1>

<div class="chapter-description">
Los mecanismos de entrenamiento, estrategias.
</div>

<div class="chapter-image">
<img src="images/CAP23.jpg" alt="Algoritmos genéticos">
</div>

<div class="chapter-quote">
"Partiendo de cero y con solo las reglas del juego, se convirtió en la mayor entidad ajedrecística que jamás haya existido en apenas 9 horas."
— Demis Hassabis (sobre el autoentrenamiento de AlphaZero, 2017)
</div>

<hr class="chapter-footer">

</div>

<!-- ============================================================ -->
<!-- FIN PORTADA CAP 23 - ENTRENAMIENTO                   -->
<!-- ============================================================ -->
# CAP 22 Entrenamiento

Para el entrenamiento de los elementos a partir de algoritmos genéticos el mecanismo compartido ambos entrenadores utilizan `gen_dataset_split.py`: semilla predeterminada `42`, hasta todas las posiciones (`--max-positions 0`) y objetivo de validación del `20%`. La separación se realiza por `game_id` **sin repartir posiciones de una misma partida** entre entrenamiento y validación. Se emite un identificador SHA-256 `split_id` que incorpora registros, etiquetas y pertenencia a cada subconjunto.

PST y NNUE deben reportar el **mismo `split_id`** para que su comparación experimental sea defendible. La validación no participa en la selección genética de progenitores ni élites.

El orquestador ejecuta `genSample.py` (`--in`, `--out`, `--sample`) y también `genBP.py` para construir una base etiquetada desde `bratko_kopec.epd` con Stockfish (en el script revisado, profundidad 10). Sus artefactos pueden ser:

| Artefacto | Formato | Propósito |
|---|---|---|
| `sample_history.pb` / `genus.pb` | SQLite | Muestra de posiciones de la historia PGN |
| `bratko_kopec.epd` | Texto EPD | Posiciones de prueba y jugadas `bm` |
| `Bk.pb` | SQLite | Posiciones posteriores a `bm` y evaluaciones de Stockfish |

No debe suponerse que una posición PGN y una posición EPD son intercambiables: el corpus determina el alcance de lo que aprenderán los modelos.

La rama PST genera un archivo JSON como `assets/genus_pst.json`. El algoritmo inspeccionado representa sus parámetros como un cromosoma binario codificado en **Gray**; el diseño de 35 términos descrito en v0.1.15 mantiene un peón fijado en 100 cp, **34 coeficientes evolucionables** y **224 bits** de representación.

<div align="center" style="break-inside: avoid;">
  <img src="images/02_cromosoma_pst.png" alt="Cromosoma PST" style="width: 400px; height: 300px; object-fit: contain;">
</div>

**Figura 2.** Representación conceptual de los coeficientes; los rectángulos **no** representan una distribución exacta de bits por grupo.

Un evaluador heurístico puede describirse en general mediante:

$$\hat y_{\mathrm{PST}}(s;\boldsymbol\theta)=\sum_{j=1}^{m}\theta_j\,\phi_j(s),$$


siendo `φ_j(s)` características (material, posición, seguridad del rey, peones, actividad de torres, etc.) y `θ_j` sus pesos. Esta expresión **es una abstracción matemática**: algunas características de la implementación incluyen condiciones y multiplicadores, por lo que no debe interpretarse como garantía de linealidad global.

La función objetivo utilizada en el parche numérico v0.1.32 es:


$$\mathrm{MSE}_{train}(\theta)=\frac1N\sum_{i=1}^{N}\bigl(\hat y_{\mathrm{PST}}(s_i;\theta)-y_i\bigr)^2,
\quad \mathrm{RMSE}=\sqrt{\mathrm{MSE}}.$$

La aptitud para selección por ruleta es:

$$F(\theta)=\frac{1}{\left(1+\mathrm{RMSE}_{train}(\theta)\right)^2},\qquad
p_k=\frac{F_k}{\sum_j F_j}.$$

Los operadores documentados son 

* **elitismo** (se conserva un mejor individuo), 
* **cruzamiento uniforme** con probabilidad `0,75`  
* **mutación de bits** con probabilidad `0,005` por bit. 

Los estados de generación se almacenan en JSON; el formato de checkpoint PST reciente se identifica como `picogenus-sargon3-pst-v3`.

### Entrenamiento genético NNUE

El archivo `genNNUE.py` evoluciona una red pequeña con arquitectura **768 → 16 → 1**. La representación de la posición consta de `12 × 64 = 768` indicadores binarios de presencia de pieza/color/casilla. No incluye explícitamente turno, derechos de enroque ni captura al paso.

<div align="center" style="break-inside: avoid;">
  <img src="images/03_red_nnue_genética.png" alt="Red NNUE genética" style="width: 400px; height: 300px; object-fit: contain;">
</div>

**Figura 3.** NNUE con activaciones acotadas y salida en centipeones; los pesos aprendidos son enteros `int16`.

Para una posición con índices activos `I(s)`:

$$h_j(s)=\operatorname{clip}\!\left(b_j+\sum_{k\in I(s)}W_{kj},\,0,\,127\right),\qquad j=1,\ldots,16,$$

$$\boxed{\hat y_{\mathrm{NNUE}}(s)=b_o+\sum_{j=1}^{16}v_j h_j(s)}.$$

Número de parámetros:

$$768\cdot16+16+16+1=\boxed{12\,321}.$$

Cada individuo es un vector de **12.321 genes `int16`**. La población inicial usa valores enteros uniformes entre −15 y +15. La función de aptitud reproduce el contrato de `train.py`:

$$F(g)=-\frac1N\sum_{i=1}^{N}(\hat y_g(s_i)-y_i)^2=-\mathrm{MSE}_{train}(g).$$

**Reproducción genética:** cinco élites, padres elegidos uniformemente entre los 20 mejores, cruzamiento de **un punto** y mutación independiente de cada peso con probabilidad `0,03`, sumando un entero entre −6 y +6 y limitando el resultado a `[−127,127]` (almacenado como `int16`). No se calculan derivadas ni se utiliza PyTorch como entrenador de estos pesos.

La red nueva produce directamente **centipeones, sin dividir por 256**. Los modelos `int8` anteriores se leen excepcionalmente con la escala histórica `/256` para compatibilidad de inferencia. Reinterpretar pesos `int16` nuevos como `int8` generaría resultados incorrectos.

### Archivos de salida

| Archivo | Contenido | Uso |
| :-----: | :-------: | :-: |
| `genus_pst.json` | Coeficientes PST, metadatos, RMSE y cromosoma | Evaluador heurístico |
| `genus_nnue.npy` | Vector NumPy de 12.321 pesos `int16` | Evaluador NNUE |
| `*.genNNNNN.json` | Población, métricas, generación, RNG y procedencia (según rama y versión) | Checkpoint / reanudación |
| `*.active.json` | Referencia a la red activa y su representación | Carga segura del modelo |
| `audit.json` | Errores por método, métricas y casos | Auditoría |

En los parches inspeccionados, los **checkpoints son versionados** y pueden no ser reanudables entre esquemas previos. El esquema NNUE tras la partición compartida es `picogenus-nnue-generation-v5`; los archivos del formato v4 no deben asumirse equivalentes. La serialización `.npy` guarda un arreglo NumPy, **no** un `state_dict` de PyTorch.

La telemetría relevante es: error inicial, mejor y promedio RMSE, validación RMSE/MAE, saturación de neuronas en 0 y 127, diversidad genética, mutaciones efectivas, semilla, `split_id` y checkpoints. Evitar medir únicamente la mejor puntuación de entrenamiento: ésta puede mejorar mientras empeora la validación.

### Auditoría

El proceso `genAudit.py` recibe PST, NNUE, archivo Bratko–Kopec EPD, la correspondiente base `Bk.pb` y la ruta del reporte. Para cada entrada `bm`, **aplica la jugada del EPD primero** y verifica que el registro SQLite etiquetado corresponda exactamente a esa posición resultante. A continuación obtiene evaluaciones numéricas comparables desde perspectiva blanca de:

1. `PST` entrenada;
2. `NNUE` genética;
3. `CLASSIC`, el evaluador canónico portado de Akkad, **no** la supuesta heurística histórica exacta de Sargon III.

<div align="center" style="break-inside: avoid;">
  <img src="images/04_auditoria.png" alt="Auditoría" style="width: 400px; height: 300px; object-fit: contain;">
</div>

**Figura 4.** Los tres evaluadores se comparan contra **las mismas etiquetas de Stockfish**; además se mide el alejamiento respecto de CLASSIC.

Con diferencias `e_i = pred_i − Stockfish_i`, las métricas incluyen:


$$\mathrm{MAE}=\frac1N\sum_i|e_i|,\qquad
\mathrm{RMSE}=\sqrt{\frac1N\sum_i e_i^2},\qquad
\mathrm{Bias}=\frac1N\sum_i e_i.$$

El reporte v0.1.33 usa formato `picogenus-post-bm-numeric-audit-v3` e incorpora también correlación, tiempo por posición, errores máximos y comparación `versus_classic`. Es importante separar:

- **Cercanía a Stockfish**: calidad de la aproximación numérica en ese conjunto.
- **Distancia a CLASSIC**: cuánto difieren entre sí los evaluadores.
- **Fortaleza Elo**: rendimiento competitivo en partidas, **no inferible directamente** del RMSE.

Desde `picoGenus/tools/train`, con rutas configuradas y dependencias disponibles:

```powershell
.\run_genesis.ps1 --mon 1 --sample 5000 --population 100 --generations 100
```

En el script examinado, los valores `--mon` válidos son `1..4`; al completar correctamente una etapa incrementa MON hasta 5. Se puede reanudar manualmente en la etapa siguiente. **El ejemplo reproduce los parámetros y el flujo visibles en la versión examinada; no se afirma que corresponda sin cambios a cualquier edición posterior del script.**

### Controles

1. **Identidad del corpus.** El script v0.1.30 usa `Bk.pb` en las etapas activas de entrenamiento, aunque construye `SampleDb`; confirmar intencionalidad antes de atribuir resultados a partidas PGN.
2. **Separación por partida.** Exigir el mismo SHA-256 de partición para PST y NNUE; de lo contrario la comparación entre ramas no es homogénea.
3. **Coherencia de perspectiva y escala.** Comprobar `teacher_cp` desde blancas, recorte ±2000 y salida NNUE `int16` sin `/256`.
4. **Fitness vs. métrica secundaria.** El entrenamiento optimiza error numérico; las coincidencias de jugadas y las partidas completas son evaluaciones distintas.
5. **Generalización.** Una baja RMSE en posiciones EPD o en entrenamiento no garantiza desempeño en posiciones de partidas reales.
6. **Versiones de PST.** No mezclar David-35, Sargon III experimental y CLASSIC como si fueran la misma heurística.

### Conclusión

`picoGenus` construye **dos evaluadores por evolución genética**, uno interpretable mediante parámetros heurísticos y otro basado en una NNUE de pesos enteros. Ambos procuran aproximar los centipeones de Stockfish usando datos comparables; el control de validación y la auditoría posterior permiten distinguir mejora de entrenamiento, generalización y divergencia frente a CLASSIC. **Próximo paso recomendado:** fijar corpus, `split_id`, versión de cada evaluador y checkpoint; luego efectuar auditoría numérica y partidas Elo independientes antes de publicar un modelo como superior.


## picoSargon: NNUE compacta

El desarrollo de la red compacta NNUE utilizada por picoSargon requiere una cadena de creación y entrenamiento. El objetivo no es fabricar una NNUE genérica y comprimirla después, sino **optimizar una función que puede ser evaluada con la aritmética y el formato binario originales de picoSargon**. El circuito se divide en aprendizaje continuo con parámetros FP32, ajuste consciente de cuantización (QAT), selección del mejor modelo **cuantizado real** y auditoría contra las etiquetas de Stockfish de un SQLite.

El mecanismo general de entrenamiento es partir de un dominio de partidas cuyos movimientos han sido evaluadas por un
*teacher* adecuado, tomando como tal el programa *stockfish*.

Los resultados de la ejecución analizada, 

<div align="center" style="break-inside: avoid;">
  <img src="images/arquitectura_grmp0001.png" alt="Arquitectura NNUE" style="width: 400px; height: 300px; object-fit: contain;">
</div>

La red tiene por propósito  reemplazar la función heurística de evaluación del motor picoSargon. Recibe una posición ajedrecística —piezas, color y casillas ocupadas, cantidad de piezas y jugador al turno— y devuelve **una evaluación escalar de la posición en centipeones desde la perspectiva de las blancas**. No es una red de política: no predice probabilidades de movimientos. La elección de jugadas corresponde al buscador de picoSargon y no al evaluador.

Se conserva el término de material **fijo**, que se suma a la contribución neuronal. Esto significa que la red aprende principalmente una corrección posicional condicionada por las características y por la ocupación, en vez de aprender libremente todos los valores materiales.

La denominación *NNUE* describe la familia conceptual de redes ligeras para evaluación ajedrecística, pero **esta implementación no debe confundirse con las arquitecturas HalfKP/Stockfish ni presuponer que dispone de actualización incremental de acumuladores**. La función inspeccionada en `picoSargon/x86/src/grumpy.cpp` construye los acumuladores al evaluar una posición; cualquier afirmación sobre actualización incremental necesita comprobar otra ruta de ejecución.

Cada pieza aporta una característica codificada por: **color de la pieza, tipo de pieza y casilla**. Hay 2 colores × 6 tipos × 64 casillas = **768 características posibles**. Para cada característica se utilizan **dos pequeñas tablas aditivas**:

- un conjunto dependiente de la fila (*rank*);
- otro dependiente de la columna (*file*).

Cada tabla aporta **8 componentes**. Se construyen dos acumuladores de 8 componentes, uno por perspectiva de color, con inversión geométrica de filas para la perspectiva opuesta. En la salida, el acumulador del jugador al turno ocupa los primeros ocho canales y el del adversario los ocho siguientes. No se ingresa un vector denso de 768 números a una matriz tradicional: se realizan **búsquedas y sumas de coeficientes** para las piezas efectivamente presentes.

Si `f` es el índice de característica, `c ∈ {0,…,7}` el canal y `square = f mod 64`, la descomposición en el archivo se corresponde con:

```text
bloque = floor(f / 64) * 128
índice_fila(f,c)    = bloque + floor(square / 8) * 8 + c
índice_columna(f,c) = bloque + 64 + (square mod 8) * 8 + c
```

En cada acumulador se suman las dos contribuciones. El diseño **separable fila/columna** ahorra coeficientes, pero restringe su capacidad expresiva respecto de una tabla independiente por cada combinación de casilla y canal.

La distribución de los coeficientes será en éste formato:

| Índices | Cantidad | Función |
|---|---:|---|
| 0–1535 | 1.536 | Tablas de características (12 bloques tipo/color × 128 pesos de fila/columna) |
| 1536–1543 | 8 | Sesgo compartido de los acumuladores |
| 1544–1671 | 128 | Ocho cabezas de salida, 16 coeficientes por cabeza |
| 1672–1679 | 8 | Sesgo escalar de cada cabeza o *bucket* |
| **Total** | **1.680** | **Parámetros cuantizados** |

Los acumuladores resultan en **16 activaciones** que se limitan por saturación (*clipped ReLU*):


$$h_i = \min(32,\max(0,a_i)),\quad i=0,\ldots,15.$$


Hay **8 buckets**, seleccionados por el número total de piezas presentes:


$$b=\left\lfloor\frac{N_{\mathrm{piezas}}-2}{4}\right\rfloor,\qquad 0\le b\le 7.$$

Por ejemplo, de 2 a 5 piezas se utiliza el bucket 0; de 30 a 32, el bucket 7. Para cada bucket se calcula la suma ponderada de las 16 activaciones y un sesgo multiplicado por 8:


$$T=\sum_{i=0}^{15}h_i w_{b,i}+8\beta_b.$$

En la implementación entera, la contribución neuronal se escala aproximadamente como $400T/1024$, **truncando hacia cero**. Se añade después el material fijo, con los ajustes de signo necesarios para devolver el resultado desde blancas. La escala y la saturación forman parte del contrato del evaluador; cambiar cualquiera de ellas modificaría la función que se pretende aprender.

La red se almacena en un binario de **1.304 bytes**. Las operaciones principales durante la inferencia son accesos a tablas y sumas enteras por pieza/canal, una activación limitada y un producto escalar de 16 términos; no se necesita PyTorch en producción. El archivo `.h` incorpora los mismos bytes como un arreglo C++ `constexpr` y permite ubicar el modelo en memoria de programa/flash si el compilador y el enlazador de la plataforma lo soportan. **La ubicación efectiva en flash y la RAM empleada deben medirse por plataforma; no las garantiza por sí sola la palabra `constexpr`.**

El archivo tiene una estructura fija:

| Desplazamiento | Longitud | Contenido |
| :--------|--- :| :------: | :-------: |
| 0 | 8 bytes | Firma ASCII `GRMP0001` |
| 8 | 4 bytes | Entero little-endian: 105 bloques |
| 12 | 32 bytes | SHA-256 del *payload* |
| 44 | 1.260 bytes | 105 bloques × 12 bytes |
| **Total** | **1.304 bytes** | |

Cada bloque de 12 bytes contiene **16 códigos de 6 bits** (16 × 6 = 96 bits), empaquetados en orden little-endian. La decodificación es:

$$w = (\mathrm{code6}\;\&\;63)-31.$$

Por tanto, el rango formal exacto es **−31 a +32**. No debe confundirse con `int8`; los pesos no son bytes independientes ni existe una escala `int8` aprendida. En la exportación observada de Dopey, los valores efectivamente utilizados estuvieron entre **−3 y +3**, con 324 coeficientes negativos, 736 cero y ninguna saturación reportada.

`export.py` valida tamaño, firma, SHA-256 y equivalencia de los coeficientes releídos tras escribir el archivo. `grumpy.bin` se mantiene como modelo de referencia en solo lectura: el exportador produce otro nombre de red, por ejemplo `dopey.bin` y `dopey.h`.

### Datos de entrenamiento y convención de perspectiva

La fuente es una base **SQLite con tabla `positions`**, originada en el pipeline de picoAlpha y etiquetada con Stockfish. Los campos necesarios son `id`, `game_id`, `fen`, `teacher_cp`, `teacher_value` y `teacher_mate`. Para entrenar se incluyen únicamente posiciones con un centipeón numérico y sin etiqueta de mate.

La convención de picoAlpha es:

$$v_{\mathrm{STM}}=\tanh\left(\frac{cp_{\mathrm{STM}}}{400}\right),$$

con `STM = side-to-move` (jugador que mueve). En cambio, el evaluador GRMP devuelve centipeones **desde blancas**. El pipeline convierte cada etiqueta mediante:


$$cp_{\mathrm{white}}=\begin{cases}
cp_{\mathrm{STM}},&\text{juegan blancas},\\
-cp_{\mathrm{STM}},&\text{juegan negras}.
\end{cases}$$


Ddurante la preparación y la auditoría se verifica que `teacher_value ≈ tanh(teacher_cp/400)` con tolerancia `1e−5`; no se toma una columna con perspectiva blanca sin demostrarlo. Una auditoría anterior del SQLite completo informó 10.088.531 registros coherentes y **cero discrepancias internas** entre las dos columnas. Esa coherencia **no certifica la procedencia externa**: si ambas etiquetas hubieran sido generadas bajo un criterio equivocado, podrían coincidir entre sí. La última prueba de procedencia sería reevaluar una muestra de FEN con Stockfish y la misma configuración original.

Stockfish **no se ejecuta en cada epoch**: su evaluación para la posición ya están almacenados en SQLite.

Con los parámetros de la corrida documentada:

```text
Universo SQLite etiquetado: 10.088.531 posiciones
Muestra sin reposición:       10.000 posiciones
Semilla:                       2026
TRAIN / VERIFY:               8.000 posiciones (7.699 partidas representadas)
VALID:                        2.000 posiciones (1.984 partidas representadas)
```

Para evitar que `ORDER BY RANDOM()` sobre millones de filas deje la consola sin actividad, `train.py` recorre los IDs elegibles y utiliza **reservoir sampling** con semilla fija; muestra una barra de avance `SAMPLE` durante el recorrido. Después carga las filas seleccionadas (`LOAD`), verifica FEN y etiquetas (`VERIFY` de datos) y guarda un manifiesto con los IDs separados. Esos IDs son la identidad real de la selección; `Audit.py` no vuelve a sortear las posiciones.

La barra `VERIFY` de la preparación significa verificar integridad de datos. El `VERIFY` por epoch significa reevaluar los **8.000 ejemplos de entrenamiento con los pesos ya congelados**. Son operaciones distintas y deben documentarse como tales.

Los grupos se separan por **posición, no por partida**. Aunque no se reutiliza un mismo ID entre entrenamiento y validación, pueden existir posiciones muy correlacionadas procedentes de una misma partida en los dos conjuntos. Para una estimación de generalización más fiable debería prepararse una separación por `game_id`, conservando un conjunto TEST independiente.

Se definió como métrica primaria el **MSE sobre el valor normalizado**, no MSE en centipeones cuadrados:

$$\mathcal{L}_{\mathrm{value}}=\frac1N\sum_{i=1}^{N}
 \left[\tanh(\widehat{cp}_i/400)-\tanh(cp_i/400)\right]^2.$$

Por ser `tanh` impar, transformar consistentemente predicción y etiqueta de STM a blancas conserva el cuadrado del error normalizado. La selección del *best* emplea `MSE(value)` de la red cuantizada en VALID; si `--validation 0`, utiliza el conjunto VERIFY e informa que no hubo validación independiente.

Se mide además el error interpretable en centipeones:


$$\mathrm{MSE}_{cp^2}=\frac1N\sum_i(\widehat{cp}_i-cp_i)^2,
 \qquad \mathrm{RMSE}_{cp}=\sqrt{\mathrm{MSE}_{cp^2}}.$$

`MSE(value)` es adimensional y comprime errores extremos por la saturación de `tanh`; RMSE está en cp y pondera fuertemente desaciertos grandes. Por eso no es correcto interpretar valores como `0,006` o `0,12` como centipeones: son pérdidas normalizadas cuya magnitud depende también de los datos y la capacidad de la red.

### Secuencia del entrenamiento

`train.py` crea exactamente **1.680 parámetros maestros FP32**, con la topología fijada por GRMP0001. En la versión documentada se inicializan de manera **independiente y reproducible** mediante una normal de media 0 y desviación típica 0,35, con semilla configurada. **No inicializa desde `grumpy.bin`**: por decisión del proyecto, ese archivo se utiliza solo en AUDIT.

Los parámetros se optimizan con **AdamW** y decaimiento de pesos `0.0` (es decir, sin penalización de peso), lote predeterminado 512, barajado reproducible de posiciones y schedule lineal de learning rate. Para la ejecución documentada:

```text
FP32 epochs = 10
lr inicial  = 0,010
lr mínimo   = 0,001
batch       = 512
```

El forward FP32 conserva la suma de características, los acumuladores, las activaciones limitadas, los buckets, la escala y el material, pero **no redondea pesos ni el resultado neuronal a enteros durante esta fase**. Eso permite gradientes continuos y evita que los pequeños cambios queden invisibles al cuantizador.

En cada epoch se realizan tres operaciones lógicamente separadas:

1️⃣ **TRAIN (8.000 posiciones):** actualización de los parámetros tras cada lote. Su MSE es un promedio *online*, calculado mientras los pesos cambian, **no** es una evaluación de un modelo único congelado.
2️⃣ **VERIFY (8.000 posiciones):** con los pesos finales del epoch ya fijos, se mide la misma muestra tanto con forward FP32 como con **evaluación entera INT6 exacta**.
3️⃣ **VALID (2.000 posiciones):** se utiliza exclusivamente la muestra reservada; se miden FP32 e INT6 de nuevo. No se calculan gradientes con estas posiciones.

El mejor `FP32` se guarda en `dopey_best_fp32.pt` según el `MSE(value)` de selección. En paralelo se evalúa la **cuantización directa** del FP32 y se conserva `dopey_best_quant.pt` cuando mejora el criterio de validación de la evaluación entera. El historial completo se guarda en `picoSargon/data/dopey_history.json`.

Es necesario adaptar el forward a 6 bits, para ello tras FP32 se recupera el **mejor checkpoint continuo**, no necesariamente el último. Comienza entonces el ajuste consciente de cuantización (*Quantization-Aware Training*):

```text
QAT epochs  = 5
lr inicial  = 0,050
lr mínimo   = 0,005
```

Los parámetros maestros **siguen siendo FP32**. En el forward se aplica *fake quantization* mediante redondeo y saturación al rango −31…+32, y se simula el truncamiento entero de la salida. En el backward, el método **Straight-Through Estimator (STE)** deja pasar una aproximación del gradiente a través de esos operadores no diferenciables. Esta es una heurística práctica, no el gradiente exacto de una función entera discontinua.

El QAT persigue que las actualizaciones FP32 se traduzcan en **una mejor evaluación del binario realmente exportable**. La medición de `VERIFY INT6` y `VALID INT6` se realiza con el evaluador entero (`eval_encoded`) y no depende de confiar en que el forward aproximado de PyTorch sea idéntico.

Se escribe un archivo `.pt` por epoch , además del correspondiente al mejor checkpoint al momento. Los checkpoints contienen coeficientes maestros, epoch/fase, manifiesto y métricas.

El archivo que debe exportarse es el que corresponde a los coeficientes cuantizados, elegido por `VALID INT6` (*MSE(value)*) y no por el mejor resultado continuo FP32. El entrenamiento falla si no consigue una red cuantizada diferente de su inicialización; esto evita declarar éxito cuando se entrenaron valores flotantes pero el binario seguiría siendo el mismo. 

### Evolución FP32 frente a INT6

Los siguientes son ejemplos de entrenamiento, validación y posterior verificación.

<div align="center" style="break-inside: avoid;">
  <img src="images/evolucion_validacion_fp32_int6.png" alt="Evolución de la validación FP32 e INT6" style="width: 400px; height: 300px; object-fit: contain;">
</div>

<div align="center" style="break-inside: avoid;">
  <img src="images/verificacion_validacion.png" alt="Verificación y validación" style="width: 400px; height: 300px; object-fit: contain;">
</div>
Los 15 epochs de la corrida adjunta presentan una mejora sostenida. Selección de puntos de control, todos en **MSE(value)**:

| Epoch | VALID FP32 | VALID INT6 | Interpretación |
|---|---:|---:|---|
| FP32 1 | 0,13072 | 0,13099 | Primer epoch de la inicialización independiente |
| FP32 5 | 0,12771 | 0,12803 | Disminuyen ambos errores |
| FP32 10 | 0,12714 | 0,12742 | Fin del entrenamiento continuo |
| QAT 1 | 0,12519 | 0,12540 | Ajuste con forward cuantizado |
| QAT 3 | 0,12077 | 0,12044 | INT6 supera ligeramente a la medición FP32 |
| QAT 5 | 0,11873 | **0,11897** | Mejor modelo exportable de esta ejecución |

Es posible que `VALID INT6` resulte mejor que `VALID FP32` en algún epoch: son dos forwards distintos con los mismos parámetros maestros; el entrenamiento QAT optimiza el comportamiento cuantizado, por lo que no hay una desigualdad matemática que obligue a FP32 a ganar.

### Exportación y forma de reutilización

El paso `MON=2` ejecuta `export.py` sobre `dopey_best_quant.pt`. Se recuperan los parámetros maestros, se hace `clip + round`, se empaquetan 16 códigos de seis bits en cada bloque de 12 bytes, se calcula SHA-256 sobre el payload y se generan:

- `picoSargon/assets/dopey.bin` — `GRMP0001`, **1.304 bytes**;
- `picoSargon/assets/dopey.h` — arreglo `constexpr` con el mismo contenido para inclusión C++.

El exportador comprueba por lectura inversa que todos los coeficientes coinciden con los del checkpoint ya cuantizados. Esta prueba verifica el *codec*, no de manera automática la fuerza de la red ni su comportamiento en todas las posiciones posibles.

Se debe usar **un nombre de red distinto** de `grumpy` para no pisar la referencia histórica. En el uso normal de picoSargon, se elige el binario externo mediante `--weights` cuando la variante del ejecutable admite esa opción.

### Auditoría

El paso `MON=3` ejecuta `Audit.py` con la red nueva , el manifiesto  y opcionalmente una red anterior utilizada como la referencia. Recorre **exactamente los IDs de validación persistidos**, reconsulta sus etiquetas en SQLite, confirma su coherencia, evalúa ambos binarios con el mismo `eval_encoded` y escribe `picoSargon/data/dopey_audit.json`, incluyendo **FEN, evaluación de Stockfish, salida y error de cada red**.

Los errores de red entrenada y referencia se miden **contra Stockfish**, no uno directamente contra el otro. Una diferencia positiva  significa que la nueva red tiende a aproximarse mejor al objetivo etiquetado.

<div align="center" style="break-inside: avoid;">
  <img src="images/audit_dopey_vs_grumpy.png" alt="Resultado de auditoría (ejemplo)" style="width: 400px; height: 300px; object-fit: contain;">
</div>

## 11. Dificultades detectadas y soluciones implementadas

| Dificultad | Intervención | Comprobación / límite |
|---|---|---|
| Muestreo SQLite aparentemente congelado | Sustituir `ORDER BY RANDOM()` por reservoir sampling con barra `SAMPLE` | Recorrido visible sobre 10,09 millones de elegibles; coste lineal de lectura |
| Etiquetas Stockfish expresadas en STM | Convertir a blancas según `fen.split()[1]`, verificar relación `teacher_value`/`teacher_cp` | Auditoría interna de 10.088.531 filas sin discrepancias; procedencia externa aún por verificar |
| Intento de optimizar directamente pesos de 6 bits con LR muy pequeño | Pesos maestros FP32 y dos fases FP32→QAT | La corrida previa con valores discretos había dejado MSE idéntico en todos los epochs |
| FP32 mejor pero cuantización degradada | Evaluación INT6 en cada epoch, QAT con STE y selección por error cuantizado real | La mejora de la red exportable se observa explícitamente en VALID INT6 |
| Confusión MSE(value) vs MSE(cp²) | Usar la pérdida normalizada de picoAlpha como criterio primario e informar RMSE/MAE(cp) | Métricas dimensionalmente distintas, no se igualan numéricamente |
| Telemetría sin actualización en consola y emojis corruptos | Barra Unicode `█░`, retorno de carro y scripts `.ps1` UTF-8 con BOM | Windows/PowerShell informado como funcional en la ejecución adjunta |
| Mezcla de TRAIN, VERIFY y VALID | Mostrar cada etapa y columnas FP32/INT6, pesos congelados en VERIFY y VALID | El MSE de TRAIN es *online*, diferente del post-epoch |
| Confusión entre referencia y conjunto de validación | Grumpy retirado de entrenamiento e inicialización, utilizado **solo** en AUDIT | Cambia la curva de aprendizaje respecto de corridas que comenzaban desde Grumpy |
| Riesgo de exportar un FP32 no representable | `best_fp32.pt` separado de `best_quant.pt`; exportación desde el segundo | Verificación del formato exacto y relectura de coeficientes |
| Diferencias potenciales Python/C++ por truncamiento y signo | Implementar evaluador entero de referencia y validar contra el C++ de picoSargon | Se informó concordancia exacta en 7 posiciones; se requieren tests adicionales y propiedades exhaustivas |

### Conclusión

La decisión técnica más importante fue **separar el aprendizaje de una función continua de la evaluación final de un entero de 6 bits**, y no dar por buena una red hasta medir exactamente el binario que ejecutará picoSargon. La cadena FP32→QAT resuelve el bloqueo por cuantización que había producido epochs sin variación efectiva y obtiene una reducción considerable del error de evaluación en los datos reservados. El paso pendiente con mayor impacto no es aumentar los epochs ni ajustar todavía más el learning rate: es **realizar una prueba ciega, separada por partidas, y medir luego el efecto sobre la fuerza de juego**.

- [`arquitectura_grmp0001.png`](images/arquitectura_grmp0001.png) — esquema de entradas, acumuladores, buckets, material y salida.
- [`evolucion_validacion_fp32_int6.png`](images/evolucion_validacion_fp32_int6.png) — 15 epochs, validación FP32 frente a INT6.
- [`verificacion_validacion.png`](images/verificacion_validacion.png) — error en el grupo de entrenamiento congelado frente al reservado.
- [`audit_dopey_vs_grumpy.png`](images/audit_dopey_vs_grumpy.png) — evaluación comparativa contra etiquetas de Stockfish.

También se incluyen versiones vectoriales `.svg` de las cuatro figuras y `picoSargon_grumpy_evolucion_mse.json` con los puntos de la curva extraídos de la telemetría aportada.

<!-- ============================================================ -->
<!-- CAP 24 - INFRAESTRUCTURA                                -->
<!-- ============================================================ -->

<div class="chapter-cover">

<div class="chapter-number">
CAP 24
</div>

<hr class="chapter-rule">

<h1 class="chapter-title" id="cap24">
Infraestructura
</h1>

<div class="chapter-description">
Infraestructura necesaria para evaluar esfuerzos computacionales
</div>

<div class="chapter-image">
<img src="images/CAP24.jpg" alt="Algoritmos genéticos">
</div>

<div class="chapter-quote">
"Los motores modernos ya no se programan; se cultivan en granjas de servidores donde millones de partidas de autojuego actúan como selección natural y filtro estadístico."
— Principio del marco de pruebas distribuidas de Stockfish (Fishtest) (sobre la infraestructura de validación continua)
</div>

<div class="chapter-author">
Dr. Pedro E. Colla
</div>

<hr class="chapter-footer">

</div>

<!-- ============================================================ -->
<!-- FIN PORTADA CAP 01 - INTRODUCCION                   -->
<!-- ============================================================ -->
# CAP 24 Infraestructura 

## Challenger

## Bridges UCI

## lichess-bot

## FreeChess (FICS)

### fics-uci
### fics-stat


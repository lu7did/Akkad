## La implementación de la colmena

La idea de reunir varios motores de ajedrez adquiere un significado concreto cuando es necesario decidir cómo ponerlos en funcionamiento, cuánto trabajo confiar a cada uno y cómo transformar sus resultados en una sola jugada. Hive resuelve estas cuestiones mediante una arquitectura de coordinación escrita en Python. No incorpora una función propia de evaluación ajedrecística: su especialidad consiste en administrar recursos, distribuir problemas y reunir respuestas. Cada motor conserva la libertad de utilizar sus propios algoritmos, redes neuronales y estructuras de datos.

La implementación que se describe aquí corresponde a Hive 0.2.23, desarrollado dentro del proyecto Akkad. Su organización se expresa mediante un archivo YAML, de modo que cambiar la composición de la colmena no requiere modificar el programa. Una misma instalación puede funcionar como motor individual compuesto por procesos locales o convertirse en parte de una organización distribuida que abarca varias computadoras.

### La configuración de los motores

Hive distingue tres clases de recursos: procesos locales (`uci`), motores accesibles por red (`tcp`) y equipos de evaluación conjunta (`team`). Los tres ocupan el mismo lugar en el mecanismo de asignación de trabajo, aunque internamente se comportan de manera diferente.

Un proceso local se inicia a partir de un ejecutable. Hive establece canales de entrada y salida estándar, inicia el diálogo UCI y espera que el motor indique que está preparado. Un recurso TCP funciona de manera semejante, salvo que el proceso ya está ejecutándose en otro lugar y Hive establece una conexión con él. El equipo, en cambio, reúne dos o más motores para estudiar conjuntamente cada movimiento que recibe.

![Recursos de una colmena](images/05-recursos.png)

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

### Los equipos: reunir perspectivas sobre una misma jugada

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

### Medir la capacidad antes de repartir el trabajo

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

### Mantener vigente la calibración

Una colmena puede cambiar mientras está funcionando. Un proceso puede terminar, un equipo remoto puede desconectarse y una computadora puede comenzar a ejecutar otras aplicaciones. Por eso Hive no considera que la medición de arranque sea permanente.

Cuando cambia la composición de recursos, se conserva la medición de quienes permanecen conectados y se mide al que se incorpora o restablece su conexión. El reparto se calcula nuevamente. Una calibración periódica completa, en cambio, vuelve a medir los recursos locales y motores TCP ordinarios secuencialmente, sin interferir con búsquedas activas. Las colmenas remotas descubiertas aportan sus propias mediciones mediante sus anuncios.

El intervalo `recalibration_min` determina cuándo puede comenzar una calibración voluntaria si no existe trabajo pendiente. Si llega una orden de búsqueda durante esa calibración, se cancela la prueba y se recuperan las mediciones anteriores de los recursos aún disponibles. El intervalo `recalibration_max` determina cuándo se debe impedir temporalmente el ingreso de nuevas búsquedas, esperar que concluyan las activas y efectuar una recalibración obligatoria. Con `recalibration_max: -1` solo se calibra durante períodos de inactividad. Los dos intervalos se expresan en minutos.

Este mecanismo permite elegir entre mantener una capacidad estimada más reciente o evitar que las tareas de mantenimiento se interpongan en la utilización de la colmena. El instante de la última calibración completa se actualiza únicamente cuando esta ha finalizado satisfactoriamente.

### Colmenas en cascada: una red de recursos de cálculo

El protocolo UCI tiene una propiedad particularmente útil: una colmena completa puede presentarse ante otra como si fuera un motor convencional. Así, una instalación distribuida puede reunir recursos de distintas máquinas sin exigir que el coordinador principal conozca los ejecutables, pesos neuronales y opciones de todos ellos.

En la versión descrita, la cascada se organiza en dos niveles de Hive: un maestro y uno o varios subordinados. Cada subordinado administra sus motores y equipos, pero no incorpora otras colmenas descubiertas ni reanuncia capacidades ajenas. No es una malla entre iguales ni una jerarquía arbitrariamente profunda. Esta restricción evita ciclos de delegación y el doble cómputo de recursos anunciados.

![Cascada de colmenas](images/06-cascada.png)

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

![Secuencia de incorporación](images/07-descubrimiento.png)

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

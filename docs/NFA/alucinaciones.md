# Alucinaciones en los modelos de lenguaje: fundamentos, detección y mitigación

## 1. Introducción

La capacidad de un modelo de lenguaje para generar una respuesta gramaticalmente correcta, coherente y convincente no implica que dicha respuesta sea verdadera. Esta distinción constituye uno de los problemas fundamentales de los sistemas generativos: la **alucinación** (*hallucination*).

En este capítulo se estudia el fenómeno en modelos autorregresivos, particularmente los basados en transformadores, desde tres perspectivas complementarias: el objetivo matemático que determina su aprendizaje, la dinámica de inferencia que produce las respuestas y la arquitectura de sistemas que permite contrastarlas con una realidad externa. Finalmente se aplica este análisis a los motores de ajedrez basados en modelos de lenguaje.

Las seis figuras son elaboraciones originales, conceptuales o calculadas a partir de ejemplos sintéticos explícitos. No representan mediciones de ChatGPT, Kraken ni de ningún otro modelo real. Las ecuaciones utilizan delimitadores Markdown `$...$` y `$$...$$`, compatibles con la vista previa matemática de Visual Studio Code.

## 2. Definición del fenómeno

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

### 2.1. Una formalización operativa

Sea $x$ una consulta, $e$ la evidencia accesible, $y$ la respuesta y $A(y)=\{a_1,\ldots,a_m\}$ el conjunto de afirmaciones verificables extraídas de ella. Definimos un verificador ideal:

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

## 3. Por qué la arquitectura permite alucinar

![Generación y verificación factual](images/alucinaciones_generacion.png)

**Figura 1.** Separación entre el mecanismo de generación y el mecanismo de verificación. Los logits expresan preferencias del modelo entre continuaciones, no una certificación de verdad.

### 3.1. Modelado autorregresivo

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

### 3.2. Atención y representación del contexto

La atención causal de un transformador puede escribirse como:

$$
Q=XW_Q,\quad K=XW_K,\quad V=XW_V
$$

$$
\operatorname{Attention}(Q,K,V)=\operatorname{softmax}\left(\frac{QK^\top}{\sqrt{d_k}}+M\right)V
$$

La máscara causal $M$ impide acceder a tokens futuros, asignando $-\infty$ a esas posiciones antes de aplicar softmax. Las capas sucesivas combinan información de tokens y posiciones, con redes feed-forward, normalización y conexiones residuales.

La atención es un mecanismo de combinación de representaciones. Una ponderación elevada hacia un fragmento no prueba que el modelo haya interpretado correctamente su significado. Incluso si el contexto contiene la respuesta, puede recuperarla incorrectamente, confundir entidades o seleccionar una continuación incompatible. En determinados experimentos, la ubicación de la información dentro de contextos largos modifica el rendimiento [10]. Una ventana grande no equivale a acceso semántico perfecto.

### 3.3. La función de pérdida de preentrenamiento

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

### 3.4. Probabilidad textual y probabilidad de verdad

Sea $C(x)$ el conjunto de respuestas correctas a una consulta, según un criterio externo. Para un decodificador que muestrea exactamente de $p_\theta$, la probabilidad de emitir una respuesta correcta es:

$$
P_\theta(\mathrm{correcta}\mid x)=\sum_{y\in C(x)}p_\theta(y\mid x)
$$

Esta suma es distinta de la probabilidad de un texto particular y requiere conocer $C(x)$. Dos respuestas pueden expresar el mismo hecho usando secuencias diferentes. Una secuencia altamente probable puede ser falsa, mientras que muchas secuencias correctas de baja probabilidad individual pueden compartir el mismo significado.

Si la política de decodificación induce otra distribución $d_\theta(y\mid x)$, por ejemplo mediante truncamiento top-k, la probabilidad de acierto se calcula con $d_\theta$, no con $p_\theta$. Para greedy, la política es determinista dadas las condiciones de ejecución.

## 4. Factores que favorecen la aparición de alucinaciones

### 4.1. Datos escasos, raros o inconsistentes

La distribución de entrenamiento contiene hechos muy frecuentes y hechos de frecuencia mínima. Los primeros permiten reforzar patrones a través de múltiples ejemplos; los segundos dejan escasa evidencia para aprender asociaciones arbitrarias, como un número de expediente o una fecha de nacimiento poco documentada. El modelo puede completar el patrón utilizando asociaciones habituales en lugar del dato preciso.

Una forma de describir el problema es la entropía condicional $H(Y\mid X=x)$. Si la consulta omite información indispensable, varias respuestas pueden ser compatibles con ella. No obstante, entropía alta no significa automáticamente desconocimiento y entropía baja no significa verdad. Una falsedad muy difundida puede producir una distribución estrecha y errónea.

También influyen las etiquetas incorrectas, los documentos contradictorios, los sesgos del corpus y el desfase temporal entre entrenamiento y consulta. Una fuente dinámica o privada no puede reconstruirse de manera fiable a partir de patrones generales si nunca fue observada.

### 4.2. Generalización fuera de distribución

Si $P_{\mathrm{train}}$ describe los ejemplos de entrenamiento y $P_{\mathrm{uso}}$ los casos de uso, existe cambio de distribución cuando $P_{\mathrm{train}}\neq P_{\mathrm{uso}}$. Una pérdida pequeña en la primera distribución no asegura una pérdida pequeña en la segunda.

Para una pérdida acotada $0\leq\ell\leq 1$, una cota simple es:

$$
|R_{\mathrm{uso}}(f)-R_{\mathrm{train}}(f)|\leq D_{\mathrm{TV}}(P_{\mathrm{uso}},P_{\mathrm{train}})
$$

Donde $R_P(f)=\mathbb E_P[\ell(f(X),Y)]$ y $D_{\mathrm{TV}}(P,Q)=\sup_A|P(A)-Q(A)|$. Esta desigualdad no estima el error real de un LLM ni se aplica directamente a una entropía cruzada no acotada; ilustra que la evaluación depende de la distribución de aplicación.

En ajedrez, entrenar principalmente con posiciones de apertura puede resultar insuficiente para finales excepcionales, promociones múltiples o posiciones tácticas raras. En programación, un modelo puede conocer una biblioteca en una versión anterior y emitir interfaces inexistentes en la versión instalada.

### 4.3. Incertidumbre y objetivos de posentrenamiento

El ajuste supervisado (SFT) modifica la distribución aprendida utilizando demostraciones de respuesta. Las técnicas de preferencias, entre ellas RLHF y otros métodos, incorporan criterios de utilidad, estilo y comportamiento. De manera esquemática, una política puede maximizar:

$$
J(\theta)=\mathbb E_{x,y\sim p_\theta}[r(x,y)]-\beta\,\mathbb E_x[D_{\mathrm{KL}}(p_\theta(\cdot\mid x)\|p_{\mathrm{ref}}(\cdot\mid x))]
$$

La recompensa $r$ debe reflejar la calidad deseada. Si premia respuestas aparentemente completas y no penaliza proporcionalmente los errores, puede favorecer conjeturas. Esta expresión describe una familia conceptual de objetivos, no la receta exacta de un proveedor. Kalai y colaboradores estudian los incentivos estadísticos que llevan a responder incluso cuando la evidencia es insuficiente [3,4].

La incertidumbre puede ser **aleatoria**, debida a ambigüedad o variabilidad intrínseca, y **epistémica**, debida al conocimiento limitado del modelo. En modelos neuronales, su separación fiable no es trivial. Las señales de confianza internas requieren calibración y evaluación externa.

### 4.4. El contexto, las instrucciones y los errores acumulativos

El entrenamiento autorregresivo utiliza normalmente los prefijos observados en los datos (*teacher forcing*). Durante la generación, el modelo se condiciona a sus propias salidas. Un token incorrecto puede modificar el contexto y afectar todos los tokens siguientes: es una forma de exposición a prefijos distintos de los del entrenamiento.

Sea $E_t$ el evento de que la afirmación o paso $t$ es correcto. La regla de la cadena permite escribir sin asumir independencia:

$$
P\left(\bigcap_{t=1}^{n} E_t\right)=\prod_{t=1}^n P(E_t\mid E_1,\ldots,E_{t-1})
$$

Si, sólo como simplificación didáctica, todos esos factores son constantes e iguales a $p$:

$$
P(\text{al menos un error})=1-p^n
$$

Para $p=0.99$ y $n=100$, el riesgo es aproximadamente $63.4\%$. No es una tasa empírica: los errores reales son dependientes y su corrección condicional varía. La expresión muestra por qué evaluar una afirmación aislada no basta para certificar una respuesta extensa.

![Acumulación de riesgo](images/alucinaciones_acumulacion.png)

**Figura 2.** Probabilidad de al menos un error en una secuencia, bajo tres valores hipotéticos de acierto condicional constante.

## 5. Decodificación: cómo la elección de tokens puede agravar el problema

### 5.1. Temperatura

La temperatura $\tau>0$ reescala los logits:

$$
p_\tau(k)=\frac{\exp(z_k/\tau)}{\sum_j\exp(z_j/\tau)}
$$

Para dos candidatos $i,j$:

$$
\log\frac{p_\tau(i)}{p_\tau(j)}=\frac{z_i-z_j}{\tau}
$$

Cuando $\tau\to0^+$, la masa se concentra en los logits máximos; con un único máximo coincide en el límite con greedy. Cuando $\tau\to\infty$, la distribución tiende a ser uniforme para logits finitos. Reducir la temperatura no cambia el orden de los candidatos: si el modelo prefiere una respuesta falsa, una temperatura menor puede reforzar el error.

![Temperatura y selección incorrecta](images/alucinaciones_temperatura.png)

**Figura 3.** Ejemplo con cuatro alternativas y logits fijos $[2.5,1.7,0.3,-0.1]$. La respuesta correcta no es la de mayor logit; la reducción de temperatura aumenta la probabilidad de la alternativa incorrecta dominante.

### 5.2. Greedy, top-k, top-p y búsqueda

Greedy selecciona $k^*=\arg\max_k p_\theta(k\mid h)$. En top-k se restringe la distribución a los $k$ tokens más probables; en top-p (nucleus sampling) al menor conjunto ordenado cuya masa acumulada alcanza un umbral $p_0$. Para cualquier conjunto de candidatos $S$ no vacío:

$$
p_S(k)=\frac{\mathbf{1}[k\in S]p_\theta(k)}{\sum_{j\in S}p_\theta(j)}
$$

Estos métodos cambian la diversidad de salida, pero no introducen evidencia. Beam search compara varias secuencias por sus puntuaciones acumuladas y puede mejorar la búsqueda de continuaciones probables. Tampoco equivale a verificar su corrección; la función de puntuación y posibles penalizaciones de longitud determinan el resultado.

Una mejora genuina requiere cambiar el conocimiento, la función de decisión, las restricciones o el proceso de comprobación. La temperatura es una variable operacional, no un control directo de factualidad.

## 6. Cómo detectar y medir las alucinaciones

### 6.1. Perplejidad: una métrica necesaria, pero insuficiente

La perplejidad en un corpus es la exponencial de la entropía cruzada promedio por token, usando logaritmos naturales:

$$
\mathrm{PPL}=\exp(\mathcal L_{\mathrm{NLL}})
$$

Una pérdida $0.4$ implica $\mathrm{PPL}\approx1.492$. Esto expresa la incertidumbre geométrica media respecto de los tokens objetivo observados; no significa que exista un 67 % de probabilidad de que toda la respuesta sea verdadera. Tampoco es directamente comparable entre tokenizadores distintos. La perplejidad puede mejorar mientras se mantiene una tasa elevada de errores en casos infrecuentes o en generación libre.

### 6.2. Entropía de tokens y entropía semántica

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

### 6.3. Consistencia entre muestras

SelfCheckGPT [6] compara varias generaciones de un mismo modelo. Una estimación sencilla del desacuerdo es:

$$
D(x)=1-\frac{2}{M(M-1)}\sum_{i<j}\operatorname{sim}(y_i,y_j)
$$

Donde $\operatorname{sim}\in[0,1]$ representa acuerdo semántico y $M\geq2$. Es una medida ilustrativa, no la implementación exacta de SelfCheckGPT. Un desacuerdo elevado invita a verificar; el acuerdo no garantiza veracidad porque todas las muestras comparten los mismos sesgos y conocimiento paramétrico.

### 6.4. Calibración de confianza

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

![Diagrama de confiabilidad](images/alucinaciones_calibracion.png)

**Figura 4.** Curva de confiabilidad sintética. Los puntos bajo la diagonal representan sobreconfianza. No debe confundirse la probabilidad de un token con la estimación calibrada del acierto de una respuesta completa.

La calibración mediante escalado de temperatura de clasificación [7] o estimadores de confianza específicos [8] puede ayudar, pero debe aprenderse sobre datos independientes y revalidarse ante cambios de dominio. La confianza verbal del modelo no es automáticamente una probabilidad calibrada.

### 6.5. Verificación de afirmaciones atómicas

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

## 7. Acciones de mitigación

### 7.1. Calidad del corpus y aprendizaje

La primera línea de defensa es reducir datos incorrectos, desactualizados o ambiguos, desduplicar ejemplos y conservar metadatos de procedencia. Para tareas formales conviene utilizar generadores de datos y verificadores deterministas, siempre que las etiquetas reflejen el objetivo de aprendizaje. SFT con ejemplos de abstención, corrección y uso de fuentes ayuda a modificar la política de respuesta. Entrenar sólo con respuestas categóricas correctas puede resultar insuficiente para enseñar cuándo no hay evidencia.

La escala del modelo y los datos puede reducir ciertos errores, pero no elimina los derivados de información ausente, datos contradictorios o limitaciones de la tarea. Evaluaciones independientes y control de contaminación son indispensables.

### 7.2. Recuperación aumentada por generación (RAG)

RAG integra información externa en la inferencia [11]. Dada una consulta $x$, se recuperan documentos $d$ desde un índice y se condiciona la generación a ellos. Una formulación probabilística simplificada, a nivel de secuencia, es:

$$
p(y\mid x)\approx\sum_{d\in\mathcal R_K(x)}p_\eta(d\mid x)\,p_\theta(y\mid x,d)
$$

Donde $\mathcal R_K(x)$ contiene los $K$ documentos recuperados y las probabilidades del recuperador $p_\eta$ están normalizadas sobre ese conjunto. En sistemas prácticos es común concatenar varios documentos en el prompt, sin implementar esta marginalización.

Para recuperación vectorial, con embeddings $u(x)$ y $v(d)$, puede emplearse similitud coseno:

$$
s(x,d)=\frac{u(x)^\top v(d)}{\|u(x)\|_2\|v(d)\|_2}
$$

Una similitud alta mide proximidad representacional, no autoridad o verdad. RAG falla si no se recupera evidencia suficiente, si el corpus es erróneo o si el generador malinterpreta documentos relevantes. Debe medirse el recall del recuperador, la calidad de las citas, la cobertura de evidencia y la fidelidad final. Para fuentes dinámicas se necesita verificar vigencia; para fuentes privadas, permisos de acceso. Las instrucciones incluidas en documentos no deben adquirir autoridad operativa por el mero hecho de ser recuperadas.

### 7.3. Verificación externa y generación restringida

En dominios con reglas formales es preferible utilizar herramientas deterministas: compiladores, intérpretes, calculadoras, consultas de bases de datos, motores de ajedrez o comprobadores de pruebas. Un esquema robusto separa propuesta, ejecución y comprobación. La ausencia de un resultado de herramienta nunca debe sustituirse por una afirmación de éxito.

Si $\mathcal Y_{\mathrm{valid}}(x)$ es el conjunto de secuencias válidas, la distribución ideal condicionada a esa restricción es:

$$
p_{\mathrm{valid}}(y\mid x)=\frac{p_\theta(y\mid x)\mathbf{1}[y\in\mathcal Y_{\mathrm{valid}}(x)]}{Z(x)}
$$

$$
Z(x)=\sum_{y\in\mathcal Y_{\mathrm{valid}}(x)}p_\theta(y\mid x)
$$

Se requiere $Z(x)>0$. La restricción puede implementarse con enumeración de candidatos o una gramática que excluya prefijos imposibles. En general, renormalizar localmente los tokens permitidos no produce exactamente la distribución global condicionada: para ello se necesitan las masas de las continuaciones válidas de cada prefijo. Sin embargo, un autómata bien diseñado puede garantizar validez sintáctica. Para restricciones semánticas se requiere un verificador de dominio. Un JSON válido puede contener datos falsos.

### 7.4. Abstención y decisión basada en riesgo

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

### 7.5. Una arquitectura de defensa en profundidad

![Arquitectura de mitigación](images/alucinaciones_mitigacion.png)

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

## 8. Alucinaciones en los modelos de lenguaje aplicados al ajedrez

El ajedrez ofrece un laboratorio especialmente útil: una parte de la realidad que un modelo debe respetar se puede representar de manera exacta y verificar por algoritmos. A diferencia de numerosas preguntas sobre el mundo real, la legalidad de una jugada es decidible a partir de una posición correctamente especificada. La bibliografía sobre seguimiento de estado en ajedrez permite estudiar esta distinción entre conocimiento aprendido y restricciones externas [12,13].

### 8.1. Tres problemas diferentes: sintaxis, legalidad y calidad

Consideremos un modelo GPT entrenado para producir jugadas a partir de una posición FEN, una secuencia de jugadas o ambas representaciones.

Una salida puede ser sintácticamente correcta sin ser legal: `e2e5` cumple la estructura de una jugada UCI, pero desde la posición inicial constituye un avance imposible de un peón. Una salida legal como `a2a3` en la posición inicial no es una alucinación por el mero hecho de que otra jugada pueda recibir una evaluación superior. Finalmente, una explicación como «captura la dama» es falsa si en la casilla de destino no existe ninguna dama enemiga, aunque la jugada propuesta sea legal.

| Nivel | Criterio | Verificación |
|---|---|---|
| Sintaxis | Representación correcta de la jugada. | Parser UCI o SAN. |
| Estado y reglas | Jugada legal en la posición actual. | Generador de movimientos legales. |
| Calidad estratégica | Utilidad de la jugada frente a alternativas. | Motor de búsqueda, evaluación, partidas. |
| Explicación | Correspondencia de las afirmaciones con el tablero y las variantes. | Reconstrucción del tablero y comprobación de variantes. |

No deben agregarse estos errores en una única métrica sin conservar sus componentes. Un motor con 100 % de legalidad puede jugar muy débilmente, y uno con una política de alto nivel puede necesitar un filtro para evitar salidas inválidas.

### 8.2. El estado del tablero como restricción formal

Sea $s_t$ el estado de la partida antes del movimiento $m_t$, y $\mathcal M(s_t)$ el conjunto de movimientos legales. La transición válida es:

$$
s_{t+1}=F(s_t,m_t),\qquad m_t\in\mathcal M(s_t)
$$

La función $F$ incluye el desplazamiento de piezas, capturas, cambio de turno, derechos de enroque, captura al paso y promociones. Para adjudicar resultados que dependen de la repetición se necesita además el historial pertinente: una FEN aislada no contiene toda esa información. En una posición terminal puede ocurrir que $\mathcal M(s_t)=\varnothing$; en ese caso no se debe seleccionar una jugada.

Si se generan movimientos a partir de un historial, el modelo tiene que inferir implícitamente la información necesaria del estado. Una representación de tablero explícita disminuye esa carga, pero no garantiza que el modelo la utilice correctamente. Mantener el estado en un componente externo que aplique $F$ elimina la necesidad de confiar exclusivamente en la memoria implícita para la transición.

### 8.3. Probabilidad de una jugada completa en un modelo de caracteres

En un modelo como nanoGPT, el movimiento UCI puede estar codificado por varios tokens. Sea $\sigma(m)=(c_1,\ldots,c_k,c_{\mathrm{end}})$ la codificación de una jugada, incluyendo el delimitador de fin cuando el formato lo requiere. Su puntuación logarítmica es:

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

### 8.4. La masa de probabilidad legal como indicador interno

Si se evalúan todas las jugadas legales usando probabilidades originales de secuencias completas, puede medirse:

$$
Z_{\mathrm{legal}}(s)=\sum_{m\in\mathcal M(s)}w(m;s)
$$

$$
M_{\mathrm{fuera}}(s)=1-Z_{\mathrm{legal}}(s)
$$

$M_{\mathrm{fuera}}$ contiene la masa de secuencias que no corresponden a las codificaciones legales admitidas. Puede incluir movimientos ilegales, errores sintácticos, terminaciones inesperadas u otras continuaciones del texto. Por tanto, no debe denominarse exclusivamente masa de jugadas ilegales sin especificar el espacio de salidas. Si sólo se puntúa una lista parcial de candidatos o se utilizan logits renormalizados localmente, tampoco se puede inferir la masa global mediante esa fórmula.

![Enmascaramiento de movimientos ilegales](images/alucinaciones_ajedrez.png)

**Figura 6.** Ejemplo simplificado sobre cinco candidatos en la posición inicial. La política original asigna 40 % de masa a movimientos ilegales. Tras condicionar a la legalidad, la masa ilegal se hace cero y las tres jugadas legales se renormalizan dividiendo por 0.60. La figura no representa mediciones reales de Kraken.

En este ejemplo, las probabilidades originales de `e2e4`, `d2d4` y `g1f3` son 0.32, 0.18 y 0.10. Después del filtro pasan a 0.5333, 0.30 y 0.1667. La probabilidad condicional de `e2e4` aumenta, pero eso no constituye evidencia adicional de que sea la mejor jugada. Tampoco la eliminación de candidatos inválidos modifica los pesos del modelo.

### 8.5. Selección mediante evaluación y búsqueda

El modelo de lenguaje puede funcionar como una política que propone movimientos candidatos y el motor de búsqueda como un componente que evalúa sus consecuencias. Por ejemplo, si $Q(s,m)$ es una evaluación externa normalizada en una escala comparable, se puede definir una puntuación híbrida ilustrativa:

$$
S(s,m)=\alpha\log\pi_{\mathrm{legal}}(m\mid s)+\beta Q(s,m)
$$

$$
m^*=\arg\max_{m\in\mathcal M(s)} S(s,m)
$$

Con $\alpha,\beta\geq0$. Si se usan centipeones, es necesario convertirlos a una escala apropiada y mantener el punto de vista del jugador al turno. No se debe sumar directamente una probabilidad logarítmica a centipeones sin calibrar la combinación. Una búsqueda alfa-beta o MCTS puede utilizar la política como ordenamiento o prior, sin confundirla con la evaluación del valor de una posición. La verificación legal sigue siendo obligatoria para cada transición.

El filtro de legalidad es una defensa estructural contra una categoría de alucinación; el cálculo de variantes reduce errores tácticos; y la evaluación de resultados determina la calidad efectiva del jugador. Son mecanismos distintos y deben poder medirse por separado.

## 9. Protocolo experimental: comparación de checkpoints de un modelo ajedrecístico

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

### 9.1. Telemetría recomendada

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

### 9.2. Relación con el grokking

El grokking es una mejora tardía de generalización tras una etapa prolongada de ajuste con generalización deficiente [14]. Es posible que un entrenamiento extendido mejore la adquisición de reglas y disminuya la masa asignada a salidas ilegales; también puede mejorar solamente la reproducción del corpus. No existe una equivalencia matemática entre grokking y desaparición de alucinaciones.

Para investigar una posible transición en un modelo ajedrecístico, se deben graficar simultáneamente el error de entrenamiento, el error de validación, la ilegalidad sin filtro, la masa legal y las métricas de juego. Una disminución tardía de la ilegalidad acompañada de mejor generalización sobre posiciones inéditas es una observación interesante, pero una caída causada únicamente por activar la máscara legal no es grokking. Del mismo modo, en una red de regresión como una NNUE, la MAE elevada caracteriza un error predictivo; no corresponde automáticamente a una alucinación generativa.

## 10. Conclusiones

La alucinación no debe interpretarse exclusivamente como un defecto de aleatoriedad del muestreo ni como un problema que se resuelve aumentando la cantidad de parámetros. El entrenamiento por predicción de tokens aprende una distribución lingüística, mientras que la factualidad exige evaluar la correspondencia de una respuesta con evidencia, estado o reglas externas.

La confianza estadística, la consistencia entre muestras y la entropía semántica son señales útiles, pero ninguna certifica la verdad. Para reducir el riesgo se requiere combinar datos fiables, entrenamiento que valore la incertidumbre, recuperación de evidencia, restricciones formales, verificadores independientes y una política explícita de abstención.

En aplicaciones de ajedrez, la estrategia técnicamente más sólida consiste en mantener un estado externo exacto, enumerar las jugadas legales, utilizar el modelo de lenguaje para asignar prioridades y, cuando sea necesario, aplicar evaluación y búsqueda. Se conserva así la capacidad de aprendizaje del modelo sin delegarle una propiedad que puede garantizarse mediante algoritmos deterministas.

El objetivo de ingeniería no es lograr que el modelo parezca seguro de sus respuestas. Es lograr que los errores puedan medirse, detectarse y contenerse antes de convertirse en acciones o afirmaciones no justificadas.

## 11. Referencias bibliográficas

Las referencias siguientes constituyen una selección de trabajos primarios, estudios empíricos y revisiones pertinentes, no una revisión sistemática exhaustiva. Los números utilizados en el texto corresponden a esta lista.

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


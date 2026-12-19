# ¿Qué es la inteligencia artificial? Una introducción histórica y conceptual

## Definir la inteligencia: el empeño por emular la mente humana

La inteligencia artificial (IA) es un campo amplio y ambicioso de la informática dedicado a crear sistemas capaces de realizar tareas que normalmente requieren inteligencia humana. Estas tareas incluyen razonar, aprender, resolver problemas, percibir, entender el lenguaje e incluso la creatividad.

Algunos investigadores aspiran a máquinas que piensen, aprendan y se adapten tan bien como las personas, o mejor. La mayor parte del trabajo en IA tiene objetivos más concretos: un sistema que haga una tarea, como reconocer el habla o recomendar una película, lo bastante bien como para ser útil.

### El test de Turing: una referencia para la inteligencia

En 1950, Alan Turing propuso una prueba sencilla pero potente para medir la capacidad de una máquina de mostrar un comportamiento inteligente equivalente al de un ser humano, o indistinguible de él. En el **test de Turing**, un evaluador humano mantiene una conversación en lenguaje natural tanto con una persona como con una máquina. Si el evaluador no puede distinguir de forma fiable la máquina de la persona, se dice que la máquina ha superado la prueba.

En 2025, un estudio de la UC San Diego realizó la prueba a tres bandas con conversaciones de texto de cinco minutos: GPT-4.5, con la instrucción de interpretar a un personaje humano, fue considerado el humano el 73 % de las veces, más a menudo que las personas reales ([Jones y Bergen, 2025](https://arxiv.org/abs/2503.23674)). El resultado dice más de la prueba que de la inteligencia: mide lo convincente que es un sistema imitando a una persona en una conversación, no si entiende o razona.


<a id="a-brief-history-of-ai"></a>

## Una breve historia de la IA

El sueño de crear seres artificiales es antiguo, pero el camino científico de la IA empezó a mediados del siglo XX.

- **1956: el taller de Dartmouth, el nacimiento de un campo**: John McCarthy acuñó el término "inteligencia artificial" en la propuesta de 1955 para un taller de verano en el Dartmouth College, celebrado en 1956. El taller reunió a los fundadores del campo y trazó su visión. El optimismo inicial era inmenso, y los pioneros predecían que las máquinas con inteligencia de nivel humano estaban a solo unas décadas.

- **1956–años ochenta: IA simbólica**: Durante sus primeras décadas, la IA significó programas que razonan con conocimiento escrito por personas: buscar entre posibilidades, aplicar reglas y extraer conclusiones lógicas. En los años ochenta, los **sistemas expertos** convirtieron esto en productos, con bases de conocimiento de cientos o miles de reglas si-entonces escritas junto a expertos humanos. La [profundización sobre IA clásica](../complementary/classical-ai/README.md) construye un pequeño ejemplo de cada una de estas ideas.

- **Los "inviernos de la IA": ciclos de euforia y desencanto**: La historia de la IA ha estado marcada por periodos de financiación y entusiasmo intensos ("veranos de la IA") seguidos de "inviernos de la IA", en los que el progreso se estancó y la financiación se agotó: el primero a mediados de los años setenta, el segundo desde finales de los ochenta, cuando se hundió el mercado de los sistemas expertos. Estos ciclos solían deberse a:
    - **Promesas exageradas**: Los primeros investigadores subestimaron la enorme dificultad de tareas como la visión por computador y la comprensión del lenguaje natural.
    - **Límites de cálculo**: El hardware de la época no bastaba para manejar la complejidad de los modelos propuestos.
    - **La explosión combinatoria**: Muchos de los primeros enfoques de la IA se basaban en explorar enormes espacios de búsqueda de posibilidades, que enseguida se volvían intratables computacionalmente.

- **2012-actualidad: la revolución del aprendizaje profundo**: El "verano de la IA" actual lo encendió la convergencia de tres factores clave:
    1.  **Big data**: La disponibilidad de conjuntos de datos enormes para entrenar modelos complejos.
    2.  **Hardware potente**: El auge de las GPU (unidades de procesamiento gráfico) aportó la capacidad de cálculo en paralelo que necesita el aprendizaje profundo.
    3.  **Mejoras algorítmicas**: La retropropagación, el método que entrena las redes neuronales, data de los años ochenta; lo que cambió hacia 2012 fueron mejoras prácticas como la activación ReLU y el *dropout*, que permitieron entrenar bien redes mucho más profundas. AlexNet, una red convolucional profunda entrenada con GPU, ganó por un amplio margen la competición de reconocimiento de imágenes ImageNet de 2012.

- **2017-actualidad: IA generativa**: La arquitectura **transformer** (2017) hizo posible entrenar modelos de lenguaje con cantidades enormes de texto. Escalados y después entrenados para seguir instrucciones, se convirtieron en los asistentes conversacionales que llegaron al público con ChatGPT en noviembre de 2022, y las mismas ideas generan ahora imágenes, audio y código.

El aprendizaje automático ya había desplazado a los sistemas basados en reglas para la mayoría de los problemas desde los años noventa; el aprendizaje profundo lo hizo dominante, con sistemas que aprenden directamente de los datos.

## Aprendizaje automático frente a inteligencia artificial

Aunque a menudo se usan como sinónimos, el **aprendizaje automático** (*machine learning*, ML) es un subcampo de la IA más fácil de definir. Se centra en construir sistemas que pueden **aprender de los datos**, identificar patrones y tomar decisiones con una intervención humana mínima.

<img src="img/ai_hierarchy.png" width="200" style="margin: 20px;">

En lugar de programarse explícitamente con reglas para resolver un problema, un modelo de aprendizaje automático **se ajusta a los datos**: un algoritmo de aprendizaje ajusta los parámetros del modelo hasta que captura los patrones que relacionan entradas y salidas. Más datos y mejores suelen dar un modelo mejor, hasta los límites del propio modelo y de la calidad de los datos.

Un par de definiciones clásicas:

> [El aprendizaje automático es el] campo de estudio que da a los ordenadores la capacidad de aprender sin ser programados explícitamente.
>
> — Se suele atribuir a Arthur Samuel, que popularizó el término *machine learning* en 1959; la frase es una paráfrasis posterior de su trabajo

> Se dice que un programa informático aprende de la experiencia E con respecto a una clase de tareas T y una medida de rendimiento P si su rendimiento en las tareas de T, medido por P, mejora con la experiencia E.
>
> — Tom Mitchell, 1997

### Aprendizaje profundo

El **aprendizaje profundo** (*deep learning*) es un subcampo especializado del aprendizaje automático que usa **redes neuronales artificiales** con muchas capas (de ahí "profundo"). Gracias a arquitecturas profundas, estos modelos pueden aprender patrones complejos y jerárquicos a partir de enormes cantidades de datos. Esto ha llevado a grandes avances en campos como la visión por computador y el procesamiento del lenguaje natural.

## El espectro de la IA: de la inteligencia estrecha a la general

Los sistemas de IA se suelen clasificar según lo **generales** que son sus capacidades. Una distinción diferente, entre IA **débil** y **fuerte**, trata de si una máquina tiene mente; las dos se confunden a menudo.

### IA estrecha

La **inteligencia artificial estrecha** (*Artificial Narrow Intelligence*, ANI) se refiere a los sistemas de IA diseñados y entrenados para realizar una **tarea concreta y bien definida**. Es la forma de IA que nos rodea hoy.

- **Características**:
    - **Específica de una tarea**: Destaca en un trabajo (por ejemplo, jugar al ajedrez, reconocer caras, filtrar spam), y no puede trasladar lo que hace a otro.
    - **Basada en datos**: En los sistemas de aprendizaje automático, el rendimiento depende directamente de la calidad y la cantidad de los datos de entrenamiento.

- **Ejemplos**:
    - **Motores de recomendación**: Algoritmos de Netflix o Amazon que sugieren contenido según tu historial.
    - **Filtros de spam y reconocimiento facial**: una tarea cada uno, a menudo hecha mejor que como la hacen las personas.
    - **Coches autónomos**: Sistemas muy complejos, pero que siguen centrados en la tarea de conducir.

### IA general (AGI)

La **inteligencia artificial general** (*Artificial General Intelligence*, AGI) es la inteligencia hipotética de una máquina que puede entender, aprender y aplicar su inteligencia a **cualquier tarea intelectual que pueda hacer un ser humano**: razonar, planificar, aprender de la experiencia y trasladar lo que sabe de un ámbito a otro sin ser reprogramada.

Los grandes modelos de lenguaje difuminan la línea. Un mismo modelo escribe, traduce, resume, responde preguntas y programa, así que es mucho más general que un filtro de spam; pero sigue fallando en tareas que a una persona le resultan fáciles, y si los modelos actuales son un paso hacia la AGI es una cuestión abierta y muy debatida. Según la mayoría de las definiciones, **la AGI todavía no existe**.

### IA débil y fuerte

El filósofo John Searle (1980) distinguió la **IA débil**, máquinas que *simulan* pensar, de la **IA fuerte**, la afirmación de que una máquina programada adecuadamente *tendría* realmente una mente y entendería. Su argumento de la *habitación china* sostiene que ejecutar un programa, por bien que imite la comprensión, no basta para comprender. La cuestión trata de mentes, no de capacidades, y por eso conviene mantener separadas las distinciones estrecha/general y débil/fuerte.

### Superinteligencia artificial (ASI)

La **superinteligencia artificial** (*Artificial Superintelligence*, ASI) es una forma hipotética de IA que supera la inteligencia humana en prácticamente todos los ámbitos, incluida la creatividad científica, la sabiduría general y las habilidades sociales. El desarrollo de la ASI plantea profundas cuestiones éticas y existenciales para el futuro de la humanidad.


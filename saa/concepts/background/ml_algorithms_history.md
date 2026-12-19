# Algoritmos de aprendizaje automático: una introducción histórica

## La evolución del aprendizaje automático

El aprendizaje automático, como campo, ha evolucionado a lo largo de varias décadas, con distintos algoritmos que surgieron para resolver tipos concretos de problemas. Entender el contexto histórico ayuda a apreciar por qué se desarrollaron ciertos algoritmos y cuándo usar cada uno.

El aprendizaje automático abarca tres paradigmas fundamentales:
- **Aprendizaje supervisado**: aprender de ejemplos etiquetados (pares de entrada y salida)
- **Aprendizaje no supervisado**: descubrir patrones en datos sin etiquetar
- **Aprendizaje por refuerzo**: aprender mediante la interacción y la retroalimentación

## Cronología de los algoritmos clave

### Regresión lineal (1805)

**Propósito:** Predecir un valor continuo a partir de características de entrada.

**Historia:** El método de mínimos cuadrados, que la ajusta, lo publicaron Legendre en 1805 y Gauss en 1809.

**Por qué importa:** Sentó las bases del aprendizaje supervisado, y se sigue usando mucho por su sencillez e interpretabilidad.

### Análisis de componentes principales (1901)

**Propósito:** Reducción de dimensionalidad no supervisada: resumir muchas características correlacionadas con unas pocas nuevas.

**Historia:** Lo introdujo Karl Pearson en 1901 y lo desarrolló Harold Hotelling en 1933.

**Por qué importa:** Comprime los datos, elimina redundancia y hace visibles en dos o tres dimensiones datos de alta dimensionalidad.

### Regresión logística (años cuarenta y cincuenta)

**Propósito:** Clasificación, sobre todo clasificación binaria (sí/no, verdadero/falso).

**Historia:** Aplica la función logística (sigmoide), que Pierre-François Verhulst había usado en las décadas de 1830 y 1840 para modelar el crecimiento de la población. Joseph Berkson dio nombre al *logit* en 1944, y David Cox desarrolló la regresión logística como método de regresión en 1958.

**Por qué importa:** A pesar de su nombre, es un algoritmo de clasificación: convierte una combinación lineal de las características en una probabilidad. Una neurona con activación sigmoide calcula exactamente esto.

### K vecinos más cercanos (1951–1967)

**Propósito:** Tanto clasificación como regresión mediante aprendizaje basado en la similitud.

**Historia:** Lo propusieron Evelyn Fix y Joseph Hodges en 1951, y lo analizaron Thomas Cover y Peter Hart en 1967.

**Por qué importa:** KNN introdujo el aprendizaje basado en instancias (aprendizaje perezoso, *lazy learning*): durante el entrenamiento no se construye ningún modelo explícito, y una predicción mira los ejemplos guardados más parecidos. Es intuitivo, pero predecir puede ser lento con conjuntos de datos grandes.

### Agrupamiento k-means (1957)

**Propósito:** Aprendizaje no supervisado para agrupar puntos de datos parecidos en grupos (*clusters*).

**Historia:** Stuart Lloyd ideó el algoritmo estándar en 1957 (publicado solo en 1982), y James MacQueen lo llamó *k-means* en 1967.

**Por qué importa:** Fue uno de los primeros algoritmos no supervisados de uso extendido, y sigue siendo habitual para segmentar clientes, comprimir imágenes y explorar datos.

### El perceptrón (1958)

**Propósito:** Clasificación binaria con una sola neurona artificial que aprende sus pesos a partir de ejemplos.

**Historia:** Frank Rosenblatt, 1958.

**Por qué importa:** Es el antepasado de todas las redes neuronales ([Las redes neuronales desde fuera](neural_networks.md)).

### Naive Bayes (años sesenta)

**Propósito:** Clasificación mediante el teorema de Bayes, suponiendo que las características son independientes entre sí dentro de cada clase.

**Historia:** Se usó para clasificar texto desde principios de los años sesenta; se convirtió en el filtro de spam clásico a finales de los noventa.

**Por qué importa:** Se entrena en una sola pasada por los datos y funciona sorprendentemente bien con muchas características, como las palabras de un texto, aunque su suposición de independencia casi nunca es cierta.

### Árboles de decisión (años sesenta a noventa)

**Historia:** El concepto surgió en los años sesenta, pero los algoritmos modernos se desarrollaron más tarde:
- **CART (*Classification and Regression Trees*)** (1984)
- **ID3** (1986)
- **C4.5** (1993), una mejora de ID3

**Propósito:** Tanto clasificación como regresión mediante una toma de decisiones jerárquica.

**Por qué importa:** Los árboles de decisión son muy interpretables y pueden capturar relaciones no lineales. Se convirtieron en la base de potentes métodos de ensemble como los bosques aleatorios y el gradient boosting.

### Q-learning (1989)

**Propósito:** Aprendizaje por refuerzo para la toma de decisiones secuencial mediante prueba y error.

**Historia:** Christopher Watkins, 1989.

**Por qué importa:** A diferencia del aprendizaje supervisado (que aprende de ejemplos etiquetados) o del no supervisado (que encuentra patrones), el aprendizaje por refuerzo aprende interactuando con un entorno y recibiendo recompensas o penalizaciones. Este enfoque ha resultado crucial para la robótica, los juegos y los sistemas autónomos.

**Concepto clave:** El algoritmo construye una "tabla Q" que guarda la recompensa futura esperada para cada acción en cada estado, y aprende poco a poco el comportamiento óptimo a través de la experiencia.

### Máquinas de vectores soporte (1992–1995)

**Propósito:** Clasificación (y, con variantes, regresión) encontrando la frontera que separa las clases con el mayor margen posible.

**Historia:** Bernhard Boser, Isabelle Guyon y Vladimir Vapnik añadieron el *truco del kernel* en 1992, que permite que la frontera sea curva; Corinna Cortes y Vapnik permitieron algunos ejemplos en el lado equivocado, el *margen blando*, en 1995.

**Por qué importa:** Durante una década estuvieron entre los clasificadores más exactos disponibles, y siguen funcionando bien con conjuntos de datos pequeños y medianos.

### Boosting (1995–2001)

**Propósito:** Método de ensemble que entrena muchos modelos débiles en secuencia, cada uno corrigiendo los errores de los anteriores.

**Historia:** AdaBoost de Yoav Freund y Robert Schapire (1995), y el gradient boosting de Jerome Friedman (2001), que generalizó la idea a cualquier pérdida derivable.

**Por qué importa:** Los árboles con gradient boosting (XGBoost, LightGBM, CatBoost) son hoy los modelos de propósito general más potentes para datos tabulares.

### Bosques aleatorios (2001)

**Propósito:** Método de ensemble para clasificación y regresión que mejora los árboles de decisión individuales.

**Historia:** Leo Breiman, 2001.

**Por qué importa:** Un bosque aleatorio promedia muchos árboles profundos, cada uno entrenado con una muestra aleatoria de los ejemplos y considerando un subconjunto aleatorio de las características en cada división. Cada árbol sobreajusta a su manera, así que sus errores se anulan en parte: promediar reduce la varianza de un solo árbol. (Combinar modelos *débiles* es la idea del boosting, no de los bosques aleatorios).

## A qué paradigma pertenece cada algoritmo

| Paradigma | Algoritmos de arriba | Tareas |
| --- | --- | --- |
| Supervisado | Regresión lineal | Regresión |
| Supervisado | Regresión logística, perceptrón, naive Bayes | Clasificación |
| Supervisado | KNN, árboles de decisión, SVM, bosques aleatorios, boosting | Tanto clasificación como regresión |
| No supervisado | K-means | Agrupamiento |
| No supervisado | PCA | Reducción de dimensionalidad |
| Por refuerzo | Q-learning | Decisiones secuenciales a partir de recompensas |

Los propios paradigmas, y cuándo usar cada uno, se explican en [Paradigmas del aprendizaje automático](machine_learning_paradigms.md).

## La era moderna

El panorama actual del aprendizaje automático ha evolucionado hasta incluir:
- **Aprendizaje profundo (desde 2012):** redes neuronales con muchas capas: redes convolucionales para imágenes, redes recurrentes y LSTM para secuencias
- **Métodos de ensemble avanzados:** XGBoost (2014), LightGBM y CatBoost (2017)
- **Aprendizaje por transferencia:** reutilizar modelos preentrenados para resolver problemas nuevos
- **Transformers y grandes modelos de lenguaje:** la arquitectura transformer (2017), BERT y el primer GPT (2018), y los asistentes conversacionales construidos sobre grandes modelos de lenguaje (ChatGPT, 2022; Claude, Gemini y otros desde entonces)
- **Aprendizaje por refuerzo profundo:** DQN jugando a juegos de Atari (2013–2015), AlphaGo (2016), AlphaZero (2017) y el aprendizaje por refuerzo a partir de retroalimentación humana en los asistentes conversacionales

Sin embargo, los algoritmos clásicos que estudiamos siguen siendo fundamentales porque:
- A menudo son la mejor opción para conjuntos de datos pequeños y medianos
- Varios de ellos (modelos lineales, árboles de decisión pequeños) son interpretables y explicables, lo que importa en sectores regulados
- Sirven como piezas para métodos más complejos
- Son eficientes computacionalmente y a menudo necesitan menos datos que el aprendizaje profundo
- Son esenciales para entender los conceptos modernos de ML
- Muchas soluciones punteras siguen usando estos algoritmos (por ejemplo, XGBoost se basa en árboles de decisión)

<a id="choosing-the-right-algorithm"></a>

## Elegir el algoritmo adecuado

La elección del algoritmo depende de varios factores:

| Factor | Ten en cuenta |
|--------|----------|
| **Tipo de problema** | ¿Clasificación, regresión, agrupamiento o toma de decisiones secuencial? |
| **Disponibilidad de datos** | ¿Tienes datos etiquetados? ¿Sin etiquetar? ¿O puedes definir recompensas? |
| **Tamaño de los datos** | Los conjuntos de datos pequeños favorecen modelos más sencillos; los grandes pueden aprovechar modelos complejos |
| **Interpretabilidad** | ¿Necesitas explicar las predicciones? (Usa modelos lineales, árboles de decisión) |
| **Velocidad** | Compromiso entre tiempo de entrenamiento y tiempo de predicción |
| **Requisitos de exactitud** | Los modelos sencillos pueden bastar; los problemas complejos pueden necesitar ensembles |
| **Propiedades de los datos** | Relaciones lineales o no lineales, presencia de valores atípicos, interacciones entre características |
| **Decisiones secuenciales** | Si las acciones afectan a los estados futuros, considera el aprendizaje por refuerzo |

> [Scikit-learn: elegir el estimador adecuado](https://scikit-learn.org/stable/machine_learning_map.html)

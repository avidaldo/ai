# Aprendizaje supervisado

Aprender de ejemplos etiquetados: regresión y clasificación con los algoritmos clásicos, y cómo saber si un modelo funcionará con datos que no ha visto. Aquí la evaluación no es un paso final; se enseña junto a los modelos desde el principio.

Los notebooks se agrupan según lo que enseñan: `algorithms/` (cómo aprende cada modelo), `ml-fundamentals/` (lo que comparten todos los modelos: ajustar, juzgar, controlar la complejidad), `evaluation/` (métricas y errores) y `basic-workflows/` (pequeños ejemplos completos). El itinerario recorre las carpetas en el orden en que se necesitan las ideas: síguelo a él en lugar de las carpetas.

<a id="path"></a>

## Itinerario

<a id="part-1--regression-end-to-end"></a>

### Parte 1 · Regresión, de principio a fin

| # | Nivel | Elemento | Contenido |
| --- | --- | --- | --- |
| 1 | ★ esencial | [Regresión lineal](algorithms/linear-models/linear_regression.ipynb) | Un primer modelo: ajustar una recta minimizando un error, la predicción, la regresión múltiple |
| 2 | ★ esencial | [Árboles de decisión](algorithms/tree-based/decision_trees.ipynb) | Árboles para clasificación y regresión; un modelo lo bastante flexible como para ajustarse demasiado bien a sus datos de entrenamiento |
| 3 | ★ esencial | [Sobreajuste y la división entrenamiento/prueba](ml-fundamentals/overfitting_and_the_split.ipynb) | Por qué un modelo debe juzgarse con datos que no vio; quedarse corto y sobreajustar; divisiones aleatorias y estratificadas; el conjunto de prueba representa los datos que encontrará el modelo en producción |
| 4 | ★ esencial | [Viviendas de California, paso a paso](basic-workflows/california_by_hand.ipynb) | Un primer flujo de trabajo completo, con cada paso escrito a mano: dividir, escalar, entrenar, predecir, evaluar; estimadores, transformadores y predictores |
| | proyecto | [Valoración de inmuebles](https://github.com/avidaldo/idealista18-avm), el proyecto de SAA | Haz un fork, construye su tabla con un comando (su README explica cómo), lee su exploración de los anuncios y continúa su notebook *A first model* con un flujo de trabajo como el del notebook 4: una regresión lineal y después un árbol de decisión. A partir de aquí, el grupo lo mejora paso a paso durante el curso: su [plan de trabajo](https://github.com/avidaldo/idealista18-avm/blob/main/WORK_PLAN.md) da la semana de cada paso, y el foro anuncia cada uno |
| 5 | ★ esencial | [Bosques aleatorios](algorithms/tree-based/random_forests.ipynb) | Ensembles: promediar muchos árboles que ven cada uno datos distintos |
| 6 | ★ esencial | [Gradient boosting](algorithms/tree-based/gradient_boosting.ipynb) | Árboles añadidos de uno en uno, cada uno corrigiendo los errores de los anteriores; tasa de aprendizaje y número de árboles; por qué es el primer modelo potente habitual con una tabla |
| 7 | ★ esencial | [XGBoost](algorithms/tree-based/xgboost.ipynb) | La biblioteca que usan la mayoría de los equipos para el gradient boosting: un objetivo regularizado, valores ausentes gestionados de forma nativa, parada temprana con un conjunto de validación; LightGBM y CatBoost |
| 8 | ★ esencial | [Medir el error de un modelo de regresión](evaluation/regression_metrics.ipynb) | MAE, RMSE, R², errores porcentuales (MAPE) y la proporción de predicciones dentro del 10 %; una referencia con la que comparar; qué medida responde a qué pregunta |
| | ★ esencial | [Dividir por tiempo](https://github.com/avidaldo/king-county/blob/master/03-temporal_leakage.ipynb), en el ejemplo completo de King County | Con ventas de viviendas que abarcan año y medio, una división aleatoria deja que el modelo aprenda de ventas posteriores a aquellas con las que se le prueba; dividir por fecha mide lo que hará de verdad |
| | apoyo | [Ventas de viviendas de King County](https://github.com/avidaldo/king-county), sus otros notebooks | Explorar los datos, la misma casa vendida más de una vez, el preprocesamiento paso a paso y como pipeline, modelos comparados y ajustados, y una red neuronal frente al mejor de ellos |

### Parte 2 · Vecinos y errores

| # | Nivel | Elemento | Contenido |
| --- | --- | --- | --- |
| 9 | ★ esencial | [k vecinos más cercanos](algorithms/neighbours/knn.ipynb) | Un modelo que guarda ejemplos en lugar de aprender parámetros, y predice a partir de los más parecidos; por qué importa el escalado; elegir *k* |
| | profundización | [El error de entrenamiento de k-NN](algorithms/neighbours/complementary/knn_training_error.ipynb) | Por qué el propio objetivo de cada fila de entrenamiento baja el error de entrenamiento de k-NN; dejar la fila fuera de sus propios vecinos mide el modelo de forma honesta y elige *k* sin el conjunto de prueba; validación cruzada dejando uno fuera |
| | profundización | [Pesos uniformes y por distancia](algorithms/neighbours/complementary/knn_weights.ipynb) | Cómo ponderar los vecinos por su distancia cambia la frontera de decisión, y por qué hace que la exactitud de entrenamiento no signifique nada |
| 10 | ★ esencial | [Análisis de errores: dónde falla un modelo](evaluation/error_analysis.ipynb) | Mirar los errores en lugar de su media: por grupo, en un mapa, a lo largo del tiempo, en cada dirección; convertir lo que encuentres en la siguiente característica o el siguiente modelo |

<a id="part-3--choosing-a-model-honestly"></a>

### Parte 3 · Elegir un modelo de forma honesta

| # | Nivel | Elemento | Contenido |
| --- | --- | --- | --- |
| 11 | ★ esencial | [Validación y selección de modelos](ml-fundamentals/validation_and_model_selection.ipynb) | Por qué elegir con el conjunto de prueba es una fuga; una división en tres partes; comparar modelos con el conjunto de validación y probar una vez |
| 12 | ★ esencial | [Viviendas de California con pipelines](basic-workflows/california_with_pipelines.ipynb) | El flujo de trabajo del 4 con los datos en bruto, como pipeline: `Pipeline`, `ColumnTransformer`, `FunctionTransformer`; preprocesamiento ajustado solo con los datos de entrenamiento; cuatro modelos comparados con un conjunto de validación |
| | apoyo | [Viviendas de California, de principio a fin](https://github.com/avidaldo/california_e2e), un ejemplo completo | Un proyecto completo con los distritos de los notebooks 4 y 12, desde el planteamiento del problema hasta un modelo ajustado. Su carpeta `notes/` vuelve a explicar cada paso, así que se puede leer por sí solo |
| 13 | estándar | [Controlar la complejidad: regularización](ml-fundamentals/regularization.ipynb) | La profundidad del árbol, *k* y una penalización como el mismo tipo de ajuste; Ridge (L2) y Lasso (L1) frente a una curva sobreajustada |
| 14 | ★ esencial | [Validación cruzada y búsqueda de hiperparámetros](ml-fundamentals/cross_validation_and_search.ipynb) | Validación cruzada de k pliegues y ordenada en el tiempo; búsqueda en rejilla y aleatoria; por qué la prueba final se sigue haciendo una vez |
| | apoyo | [Progresión de la diabetes](basic-workflows/complementary/diabetes_progression.ipynb) | Un flujo de trabajo de regresión con los datos de diabetes de scikit-learn: lo que dice la documentación sobre unas características que llegan ya escaladas |
| 15 | ★ esencial | [Fuga de datos](ml-fundamentals/data_leakage.ipynb) | Cuatro demostraciones breves de una puntuación mejor para una evaluación peor: preprocesar antes de dividir, una característica que contiene el objetivo, el mismo ejemplo a ambos lados, información del futuro |
| | profundización | [Ensembles más allá de los árboles](algorithms/tree-based/complementary/ensembles_beyond_trees.ipynb) | Votación, *stacking* y *bagging* de cualquier modelo, con el conjunto de validación de esta parte |
| | práctica | **¿Sobrevive a un desplazamiento?** | Entrena un clasificador, como los [k vecinos más cercanos](algorithms/neighbours/knn.ipynb), con 10.000 imágenes de entrenamiento de MNIST aplanadas. Mide su exactitud en el conjunto de prueba, y después en las mismas imágenes de prueba desplazadas 3 píxeles con la `shift_image` que escribiste en [numpy-mnist](https://github.com/avidaldo/numpy-mnist). Vuelve a entrenar añadiendo copias desplazadas al conjunto de entrenamiento, y vuelve a medir. ¿Hasta qué punto te puedes fiar de esa última cifra, y qué dice la diferencia sobre los conjuntos de prueba y las condiciones reales? Una [solución](practice/shift_solution.ipynb), para leer cuando lo hayas intentado |
| | estándar | [Preparación de datos](../data-preparation/README.md#path), sus cuatro notebooks | Valores ausentes, codificar categorías, escalar, y dónde termina la preparación de datos y empieza el modelado, cada paso dentro de los pipelines de esta parte. Su README es el siguiente paso; termina devolviéndote aquí, a la parte 4 |

<a id="part-4--classification"></a>

### Parte 4 · Clasificación

| # | Nivel | Elemento | Contenido |
| --- | --- | --- | --- |
| 16 | ★ esencial | [Descenso de gradiente](ml-fundamentals/gradient_descent.ipynb) | Ajustar un modelo bajando cuesta abajo por su error: la tasa de aprendizaje, por qué importa el escalado, pasos por lotes, estocásticos y por minilotes; la idea detrás del ajuste de la regresión logística y de toda red neuronal, que no tienen respuesta exacta |
| 17 | ★ esencial | [Regresión logística](algorithms/linear-models/logistic_regression.ipynb) | La clasificación como una probabilidad: la sigmoide, una y varias variables, la frontera de decisión, más de dos clases |
| | profundización | [Naive Bayes, del teorema a un filtro de spam](complementary/naive-bayes/README.md) | Un clasificador que aprende contando, en tres notebooks: el teorema de Bayes con una palabra; un clasificador escrito a mano, idéntico al de scikit-learn; un filtro de spam comparado con la regresión logística |
| | profundización | [Máquinas de vectores soporte](complementary/svm.ipynb) | El mayor margen entre clases, los vectores soporte, los márgenes blandos y `C`; kernels para fronteras que no son rectas; SVM para regresión |
| 18 | ★ esencial | [Evaluar un clasificador](evaluation/classification_metrics.ipynb) | Exactitud, precisión, sensibilidad, F1, la matriz de confusión, ROC y AUC; elegir una métrica |
| | apoyo | [Iris: un flujo de trabajo multiclase](basic-workflows/complementary/iris_multiclass.ipynb) | Un flujo de trabajo de clasificación con tres clases: cuatro clasificadores comparados con validación cruzada, el elegido probado una vez; la matriz de confusión y el informe para tres clases; lo que no puede mostrar un conjunto de datos pequeño y fácil |
| | profundización | [Un clasificador en profundidad (MNIST)](evaluation/complementary/mnist_classifier_in_depth.ipynb) | Un detector de dígitos entrenado por descenso de gradiente estocástico, medido con validación cruzada; un clasificador para diez clases: uno contra el resto frente a uno contra uno |
| 19 | estándar | [Cuando una clase es rara](evaluation/imbalanced_classes.ipynb) | Regiones de mamografías, el 2 % con una calcificación: la exactitud que obtiene un modelo que siempre predice "no", una referencia, curvas de precisión y sensibilidad, mover el umbral, pesos de clase |
| 20 | estándar | [Diabetes en las indias pima](basic-workflows/pima_diabetes.ipynb) | Un flujo de trabajo de clasificación con datos reales: ceros que representan valores ausentes, rellenados dentro del pipeline; un umbral elegido para el cribado; por qué hay que leer un conjunto de datos antes de escribir un pipeline |
| | estándar | [Enfermedad tiroidea](https://github.com/avidaldo/thyroid), un ejemplo completo | Clasificación con tres clases desequilibradas: métricas, referencias y boosting |

# Preparación de datos para el aprendizaje automático

Antes de que un modelo pueda aprender nada, hay que entender los datos y hacerlos utilizables: explorarlos, comprobarlos, limpiarlos, codificarlos y escalarlos. Cada notebook explica un paso, empezando por una tabla lo bastante pequeña como para verla entera y pasando a un conjunto de datos real que tiene el problema, para que puedas volver al que necesites.

El itinerario es una visión general básica de los pasos que necesita casi cualquier modelo, para leer después de la parte 3 de [Aprendizaje supervisado](../supervised-learning/README.md#path), cuyos pipelines usa. Empieza donde termina el pandas de [Python para datos: lo esencial](../../pia/python-data-essentials/README.md), con las decisiones que dependen de los datos.

<a id="path"></a>

## Itinerario

| # | Nivel | Elemento | Contenido |
| --- | --- | --- | --- |
| 1 | estándar | [Valores ausentes](missing_values.ipynb) | Por qué falta un valor cambia lo que se puede hacer al respecto; valores ausentes ocultos como 0 o "?", y valores que no existen en lugar de desconocidos; dejárselos al modelo, rellenar con un estadístico, marcar, eliminar columnas o filas; qué supone cada elección |
| 2 | estándar | [Codificar categorías](categorical_encoding.ipynb) | Codificación ordinal y *one-hot*, y cuándo es errónea cada una; categorías que solo aparecen en datos nuevos; categorías con muchos valores: agrupar las raras y la codificación por el objetivo (*target encoding*) |
| 3 | estándar | [Escalar características numéricas](feature_scaling.ipynb) | Qué modelos necesitan escalado y por qué (distancias, gradientes, penalizaciones), y cuáles no (árboles); escalado min-max, estándar, robusto y max-abs comparados en la misma columna; escalar el objetivo |
| | profundización | [Valores atípicos y valores topados](complementary/outliers.ipynb) | Un error, un caso raro o una población distinta; reglas para encontrarlos y por qué la habitual se deja engañar por los propios valores atípicos; los valores topados, que no son atípicos; conservar, recortar, transformar o marcar |
| | profundización | [Distribuciones asimétricas y la transformación logarítmica](complementary/skewed_distributions.ipynb) | Colas largas a la derecha y por qué importan a unos modelos y no a otros; las transformaciones logarítmica, de potencia y por cuantiles; tomar el logaritmo del objetivo, y qué predice entonces el modelo |
| | profundización | [Escalar imágenes](complementary/scaling_images.ipynb) | Por qué una tabla se escala columna a columna y una imagen con una media y una desviación por canal de color; imágenes aplanadas en filas |
| 4 | estándar | [Dónde termina la preparación de datos y empieza el modelado](where_preparation_ends.ipynb) | Los pasos que no aprenden nada de los datos se pueden hacer una vez, para todos, en el pipeline de datos (ETL); los que aprenden de ellos deben ajustarse solo con los datos de entrenamiento, dentro del pipeline del modelo; una fuga demostrada con una columna de puro ruido |
| | profundización | [Construir el conjunto de datos](https://github.com/avidaldo/idealista18-avm/blob/main/docs/building-the-dataset/README.md), en el proyecto de SAA | El pipeline ETL que construye la tabla del proyecto a partir de anuncios reales, explicado paso a paso: leer archivos de datos de R desde Python, nombres descriptivos y tipos explícitos, columnas decodificadas, el barrio de cada anuncio mediante una unión punto en polígono, un informe de calidad de datos que conserva todas las filas, y dónde termina el pipeline y empieza el modelado |
| | profundización | [Tipos de características](complementary/kinds_of_features.ipynb) | Qué son una fila, una característica y un objetivo; números, categorías (con y sin orden), fechas, texto, identificadores; por qué el tipo que pandas da a una columna no es su clase; columnas que no deben ser características |
| | profundización | [Explorar un conjunto de datos](complementary/exploring_a_dataset.ipynb) | Las preguntas que hacer a una tabla nueva y el resumen o gráfico que responde a cada una; qué se puede mirar antes de la división y qué solo en el conjunto de entrenamiento; anotar los hallazgos como decisiones |
| | profundización | [La correlación y lo que se le escapa](complementary/correlation.ipynb) | El coeficiente de Pearson, calculado a mano y como matriz; relaciones que no puede ver; el coeficiente de Spearman; una correlación que se invierte dentro de cada grupo |
| | profundización | [Crear características](complementary/creating_features.ipynb) | Cocientes, partes de una fecha, tiempo transcurrido, valores cíclicos, intervalos y productos; características calculadas solo a partir de cada fila, y características aprendidas de los datos |

Siguiente: volver a [Aprendizaje supervisado, parte 4](../supervised-learning/README.md#part-4--classification).

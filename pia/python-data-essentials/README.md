# Python para datos, lo esencial: NumPy y pandas

Las dos bibliotecas en las que se apoya casi cualquier proyecto de IA en Python: NumPy para arrays numéricos y pandas para tablas. Esta carpeta cubre lo que necesitas para cargar, inspeccionar, seleccionar, reorganizar y combinar los datos de tus proyectos.

## Itinerario

| # | Nivel | Elemento | Contenido |
| --- | --- | --- | --- |
| 1 | ★ esencial | [NumPy](numpy/numpy1.ipynb) | Los arrays y sus tipos de datos, crear arrays, indexación y *slicing*, cambiar la forma, números aleatorios |
| | apoyo | [Listas frente a arrays de NumPy: ejercicios](numpy/complementary/lists_nd_arrays_examples.ipynb) | Pequeñas funciones resueltas con listas normales y con NumPy |
| 2 | estándar | [NumPy para operaciones algebraicas](numpy/numpy2_algebra.ipynb) | Matrices identidad y traspuestas, operaciones con matrices, `@` y `np.dot` |
| | apoyo | [Matrices y tensores en IA](https://github.com/avidaldo/compare-python-c-efficiency/blob/main/02_matrices_in_ai.ipynb) | De números sueltos a tensores; el producto escalar y la multiplicación de matrices, y por qué la IA es sobre todo eso. Antes de los ejercicios, si una imagen de 7×7 como matriz es algo nuevo para ti |
| | proyecto | [numpy-mnist](https://github.com/avidaldo/numpy-mnist), el repositorio del que hiciste un fork en la etapa 1 | Dos docenas de ejercicios con dígitos manuscritos como un array de 60.000×28×28, con pruebas que comprueban tus respuestas |
| | apoyo | [Indexación avanzada, paso a paso](numpy/complementary/fancy_indexing_step_by_step.ipynb) | Indexar con arrays de índices, y el *broadcasting*, con arrays lo bastante pequeños como para imprimirlos, hasta tres arrays de índices que recortan una ventana distinta de cada imagen |
| | profundización | [Desplazar todas las imágenes sin un bucle](https://github.com/avidaldo/numpy-mnist/blob/main/vectorised_shift.ipynb), en numpy-mnist | El desplazamiento del ejercicio 22 vectorizado, comprobado frente al bucle y cronometrado parte por parte |
| 3 | ★ esencial | [pandas: Series y DataFrame](pandas/pandas_structures.ipynb) | Las dos estructuras de pandas y cómo se relacionan con los arrays de NumPy |
| | apoyo | [Un DataFrame a partir de distintas estructuras](pandas/complementary/df_from_structures.ipynb) | Construir un mismo DataFrame a partir de listas, diccionarios y arrays |
| 4 | ★ esencial | [Operaciones con DataFrames](pandas/pandas_dataframe_op.ipynb) | Gestionar columnas y filas, seleccionar y recortar, filtrar, ordenar, agregaciones básicas |
| 5 | ★ esencial | [Transformaciones y reorganización de DataFrames](pandas/pandas_transformations.ipynb) | `map`, `apply` y `transform`, agrupar, `assign`, reorganizar con `melt` y `pivot` |
| | proyecto | [Asistente de normativa](https://github.com/avidaldo/fp-regulations-assistant), el proyecto de PIA | Haz un fork y lee su README. Sus datos, la tabla de artículos y la bandeja de entrada limpia, se dan con dos notebooks que los leen con pandas; el grupo construye el asistente paso a paso desde la etapa 6, *Construir con modelos de lenguaje*: sus pasos y sus semanas están en su [plan de trabajo](https://github.com/avidaldo/fp-regulations-assistant/blob/main/WORK_PLAN.md) |
| | profundización | Las profundizaciones de [Preparación de datos](../../saa/data-preparation/README.md#path) | Un paso de la preparación de datos para un modelo por notebook: explorar un conjunto de datos, correlación, valores atípicos, distribuciones asimétricas…, cada uno en ese itinerario después del paso que amplía. El propio itinerario de Preparación de datos llega más tarde, con el aprendizaje supervisado |

## Referencias

- [NumPy: the absolute basics for beginners](https://numpy.org/doc/stable/user/absolute_beginners.html)
- [Chuleta de pandas](https://pandas.pydata.org/Pandas_Cheat_Sheet.pdf) (oficial)

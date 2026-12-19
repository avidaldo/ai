# La vida de un proyecto de aprendizaje automático

Entrenar un modelo es una pequeña parte de un proyecto de aprendizaje automático. La mayor parte del trabajo se va en plantear el problema, conseguir unos datos correctos y comprobar que el modelo funciona de verdad. Los pasos forman un ciclo, porque lo que aprendes en un paso a menudo te devuelve a uno anterior:

```text
plantear el problema → obtener y explorar los datos → preparar los datos → entrenar y ajustar → evaluar → desplegar y vigilar
```

## Los pasos

### Plantear el problema

- **Qué se predice exactamente,** para quién y qué decisión cambia la predicción.
- **Cómo se mide el éxito:** una medida que importe a las personas que usan el modelo, como menos préstamos impagados, y una métrica del modelo que la siga, elegida antes de entrenar ningún modelo.
- **Una referencia** (*baseline*): la respuesta más sencilla posible, como el precio medio de todas las viviendas o la clase más frecuente. Un modelo solo merece su coste si la supera claramente.
- **Si hace falta aprendizaje automático en absoluto:** si unas pocas reglas claras resuelven el problema, escribe las reglas ([reglas y sistemas expertos](../complementary/classical-ai/rules_and_expert_systems.ipynb)).

### Obtener y explorar los datos

- De dónde vienen los datos, qué significa cada columna y cómo se midió, y cuántos hay.
- **Exploración** (*exploratory data analysis*, EDA): la distribución de cada columna, las relaciones entre columnas y los problemas: valores ausentes, errores, duplicados, valores extremos. Las herramientas son las de [Python para datos: lo esencial](../../../pia/python-data-essentials/README.md).
- *Garbage in, garbage out* (si entra basura, sale basura): ningún modelo puede encontrar una respuesta que los datos no contienen.

### Preparar los datos

- **Aparta primero el conjunto de prueba,** antes de decidir nada a partir de los datos (ver [generalización](#generalisation-the-central-problem) más abajo).
- Limpia los datos, codifica las categorías como números, escala y crea las características que ayudan al modelo (*feature engineering*), decidiendo cada paso solo con los datos de entrenamiento. [Preparación de datos](../../data-preparation/README.md) recorre cada uno de ellos.

### Entrenar y ajustar

- Elige unos pocos algoritmos candidatos que encajen con la tarea y los datos ([elegir el algoritmo adecuado](ml_algorithms_history.md#choosing-the-right-algorithm)).
- Entrena cada uno y ajusta sus hiperparámetros con datos de validación, nunca con el conjunto de prueba.

### Evaluar

- Mide el modelo elegido en el conjunto de prueba, una vez, con la métrica elegida al principio, y compáralo con la referencia.
- Lee los errores: qué ejemplos fallan, y por qué. Comprueba que el modelo funciona igual de bien para los distintos grupos de personas a los que afecta.
- Si no es lo bastante bueno, vuelve atrás: más datos o mejores, otras características, otro modelo.

### Desplegar y vigilar

- **Pon el modelo donde se usa:** predicciones por lotes (cada noche, para cada cliente), bajo demanda detrás de una API web (cada vez que se envía un formulario) o en un dispositivo como un móvil. Es el tema de servir modelos *(próximamente)*.
- **Vigílalo en uso.** El mundo cambia, y un modelo entrenado con los datos del año pasado empeora poco a poco: es lo que se llama *deriva* (*drift*). Sigue su rendimiento y reentrénalo con datos recientes cuando baje.

<a id="generalisation-the-central-problem"></a>

## Generalización: el problema central

El objetivo no es ajustarse a los datos de entrenamiento, sino predecir bien para ejemplos que el modelo nunca ha visto: **generalizar**. Un modelo puede ser perfecto con sus datos de entrenamiento memorizándolos y aun así fallar con datos nuevos, así que su puntuación con los datos de entrenamiento no demuestra nada. Tres modelos que predicen el precio de una vivienda a partir de su superficie:

| Modelo | Error con sus datos de entrenamiento | Error con datos nuevos | Diagnóstico |
| --- | --- | --- | --- |
| Una recta, cuando el precio crece más rápido que la superficie | Alto | Alto | **Quedarse corto** (*underfitting*): demasiado sencillo para capturar el patrón |
| Un modelo de la complejidad adecuada | Bajo | Bajo, algo mayor | Un buen ajuste |
| Un árbol que crece hasta que cada hoja contiene una sola vivienda | Casi cero | Alto | **Sobreajuste** (*overfitting*): aprendió el ruido de sus ejemplos, no solo el patrón |

Por eso los datos se dividen en tres conjuntos:

- el **conjunto de entrenamiento**, para ajustar los parámetros del modelo;
- el **conjunto de validación**, para elegir entre modelos e hiperparámetros; la *validación cruzada* hace lo mismo por turnos con partes del conjunto de entrenamiento;
- el **conjunto de prueba**, que se mantiene aparte y se usa una vez, al final. Un conjunto de prueba que se ha usado para elegir un modelo ya no mide datos nuevos, y da una puntuación optimista.

La **fuga de datos** (*data leakage*) es el mismo error disfrazado: información que el modelo no tendrá cuando prediga se cuela en su entrenamiento. Dos ejemplos: escalar los datos con la media de todos ellos, incluido el conjunto de prueba; o predecir si se devolverá un préstamo con una característica que solo se conoce después, como la fecha en que se dio por perdido. Una puntuación que parece demasiado buena para ser verdad normalmente lo es.

Cómo medir todo esto, y cómo evitar estos errores, es el núcleo del [aprendizaje supervisado](../../supervised-learning/README.md).

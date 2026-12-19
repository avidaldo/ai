# Paradigmas del aprendizaje automático

El aprendizaje automático permite a los sistemas aprender de los datos, identificar patrones y tomar decisiones con una intervención humana mínima. A diferencia de la programación tradicional, donde los programas se diseñan con reglas explícitas, el ML construye modelos aprendiendo de los datos.

> [Modelos para entender una realidad caótica | DotCSV](https://www.youtube.com/watch?v=Sb8XVheowVQ) (en español)

Un **modelo** es una descripción abstracta y articulada de una realidad. En aprendizaje automático, los modelos son lo que **entrenamos** con datos usando un algoritmo de aprendizaje. El modelo aprende a ajustarse a un gran número de ejemplos y después se usa para predecir la respuesta correcta para datos de entrada nuevos que no ha visto.

El vocabulario que se usa durante todo el curso:

- Un **ejemplo** (también *instancia* o *muestra*) es una fila de datos: una vivienda, un correo, una imagen.
- Sus **características** (*features*) son las entradas que ve el modelo: la superficie y la ubicación de la vivienda, las palabras del correo, los píxeles de la imagen.
- El **objetivo** (*target*, o *etiqueta*) es la respuesta que hay que predecir: el precio de la vivienda, *spam* o *no spam*.
- Los **parámetros** son los números que el algoritmo de aprendizaje ajusta durante el entrenamiento, como los pesos de un modelo lineal. Los **hiperparámetros** son las elecciones hechas antes del entrenamiento, como cuánto puede crecer en profundidad un árbol.
- El **conjunto de entrenamiento** son los datos de los que aprende el modelo; el **conjunto de prueba** son datos que se mantienen aparte para medir lo bien que lo hace con ejemplos que nunca ha visto.
- La **inferencia** es usar el modelo entrenado para predecir para ejemplos nuevos.

La forma en que aprende un modelo la define su paradigma de aprendizaje, que se clasifica según el tipo de supervisión o retroalimentación que recibe durante el entrenamiento.

> [¿Qué es el Aprendizaje Supervisado y No Supervisado? | DotCSV](https://www.youtube.com/watch?v=oT3arRRB2Cw) (en español)

Los dos paradigmas más habituales, cruzados con el tipo de salida que producen sus tareas principales:

| Salida | Supervisado (ejemplos con sus respuestas) | No supervisado (ejemplos sin respuestas) |
| --- | --- | --- |
| Una categoría | **Clasificación**: a qué clase pertenece un ejemplo | **Agrupamiento** (*clustering*): en qué grupo de ejemplos parecidos cae |
| Un número | **Regresión**: el valor de un objetivo continuo | **Reducción de dimensionalidad**: coordenadas continuas nuevas, y menos, para cada ejemplo |

En el aprendizaje supervisado la salida es una predicción de un objetivo conocido. El aprendizaje no supervisado no tiene objetivo: su salida es una estructura que el método encuentra en los datos.

El aprendizaje supervisado es el paradigma más usado en la práctica: la mayoría de los modelos construidos a partir de datos predicen una respuesta conocida, como un precio, un diagnóstico o si un pago es un fraude.

Cada tarea de abajo viene con un recuadro que describe una aplicación típica: sus datos, las respuestas que vienen con los datos, lo que se aprende y para qué se usa.

## Aprendizaje supervisado

En el aprendizaje supervisado, el conjunto de datos de entrenamiento está **etiquetado con la respuesta correcta**. El algoritmo de aprendizaje recibe un conjunto de datos de entrenamiento y, conociendo la respuesta correcta para cada ejemplo, infiere un modelo que genera esa respuesta. Esto le da la vuelta a la programación tradicional: en lugar de escribir las reglas y obtener respuestas, damos los datos y las respuestas, y obtenemos las reglas.

```mermaid
flowchart LR
    subgraph traditional ["Programación tradicional"]
        direction LR
        data1["Datos"] --> program["Un programa escrito a mano"]
        rules1["Reglas"] --> program
        program --> answers1["Respuestas"]
    end
    subgraph learning ["Aprendizaje automático"]
        direction LR
        data2["Datos"] --> algorithm["Un algoritmo de aprendizaje"]
        answers2["Respuestas"] --> algorithm
        algorithm --> rules2["Reglas: un modelo entrenado"]
    end
```

### Clasificación

Una tarea típica de aprendizaje supervisado es la **clasificación**. Piensa en un filtro de spam: un algoritmo puede aprender examinando muchos ejemplos de correos ya etiquetados como "spam" o "no spam". Puede inferir que ciertas palabras van casi siempre asociadas al spam, mientras que los correos de ciertos remitentes nunca son spam. Cuantos más ejemplos etiquetados se usen para entrenar el algoritmo, mejor filtra el spam.

> [!NOTE]
> **Leer dígitos manuscritos**
>
> - **Datos:** imágenes de dígitos manuscritos, cada una una cuadrícula de valores de píxeles
> - **Respuestas dadas:** el dígito, del 0 al 9, escrito en cada imagen
> - **Qué aprende:** a asignar los píxeles de una imagen nueva a uno de los diez dígitos
> - **Para qué se usa:** leer códigos postales en cartas e importes en cheques bancarios

Tipos de clasificación:

- **Binaria**: La salida tiene dos clases (por ejemplo, spam/no spam, positivo/negativo).
- **Multiclase**: La salida tiene más de dos clases (por ejemplo, reconocimiento de dígitos, clasificación de imágenes).
- **Multietiqueta**: A una instancia se le pueden asignar varias etiquetas (por ejemplo, etiquetar música con géneros).

<a id="regression"></a>

### Regresión

En los problemas de **regresión**, el objetivo es predecir un **valor continuo**. Por ejemplo, predecir el precio de una vivienda a partir de sus características (número de habitaciones, tamaño del jardín, ubicación, etc.). En este caso, en lugar de una etiqueta de clase, cada ejemplo está etiquetado con un valor numérico (el precio de la vivienda).

> [!NOTE]
> **Valorar una vivienda**
>
> - **Datos:** viviendas que se han vendido, descritas por su superficie, habitaciones, ubicación, antigüedad…
> - **Respuestas dadas:** el precio por el que se vendió cada una
> - **Qué aprende:** cómo depende el precio de esas características, para predecir el precio de cualquier otra vivienda
> - **Para qué se usa:** las valoraciones automáticas de los portales inmobiliarios, y las comprobaciones que hace un banco antes de conceder una hipoteca

### Dos formas de aprender de los ejemplos

La clasificación y la regresión dicen *qué* predice un modelo. Esta sección trata de otra pregunta: *cómo* usa sus ejemplos para predecir, sea cual sea la tarea. Pasar de ejemplos particulares a una regla general es la *inducción*, lo contrario de la *deducción*, que aplica reglas generales a un caso particular. Todo modelo supervisado aprende por inducción, porque tiene que responder para casos que no están entre sus ejemplos. Puede hacerlo de dos formas, y el nombre de *aprendizaje inductivo*, en la terminología clásica de la IA, se refiere solo a la primera. Cada forma puede hacer cualquiera de las dos tareas:

| | Clasificación | Regresión |
| --- | --- | --- |
| **Aprendizaje inductivo** | Un filtro de spam aprende qué palabras indican spam, y después las busca en cada correo nuevo | Un modelo aprende cuánto suma cada característica, como la superficie o la ubicación, al precio de una vivienda, y después las suma para una vivienda nueva |
| **Razonamiento basado en casos** | Un correo nuevo recibe la etiqueta de los correos ya etiquetados más parecidos | Una vivienda se valora a partir de los precios de las viviendas más parecidas vendidas cerca |

El **aprendizaje inductivo** construye la regla general de forma explícita, por adelantado, durante el entrenamiento, y después responde solo con la regla. Un algoritmo de árbol de decisión, por ejemplo, prueba cada característica con cada umbral, se queda con la pregunta que divide los ejemplos en los dos grupos con respuestas más uniformes, y vuelve a preguntar dentro de cada grupo; después elimina las preguntas que no mejoran sus predicciones para ejemplos reservados del entrenamiento. La regla con la que termina podría haberse programado a mano, pero nadie la escribió: el algoritmo eligió las preguntas y los umbrales a partir de los datos. Esa es la mitad de aprendizaje automático del diagrama de arriba: entran datos y respuestas, salen reglas. El filtro de spam de arriba, el modelo de *scoring* de crédito de un banco aprendido a partir de qué préstamos pasados se devolvieron, y un modelo lineal que predice precios de viviendas también se inducen, aunque normalmente en muchos pesos en lugar de unas pocas preguntas. Una regla inducida encaja con los ejemplos de los que salió, pero puede seguir equivocándose con el siguiente caso, y por eso un modelo siempre se juzga con ejemplos que no vio durante el entrenamiento.

> [!NOTE]
> **Clasificar pacientes por riesgo**
>
> - **Datos:** mediciones de pacientes anteriores, tomadas al ingresar en el hospital: edad, tensión arterial, frecuencia cardiaca…
> - **Respuestas dadas:** si cada paciente sobrevivió
> - **Qué aprende:** un árbol de decisión, unas pocas preguntas con umbrales que el algoritmo elige a partir de los datos, como `high_risk = lowest_systolic_pressure <= 91 or (age > 62.5 and sinus_tachycardia)`
> - **Para qué se usa:** clasificar a los pacientes nuevos por riesgo, con una regla que los médicos pueden leer y comprobar

El **razonamiento basado en casos**, en cambio, guarda los ejemplos, como **casos**, y resuelve un problema nuevo a partir de los pasados más parecidos, reutilizando o adaptando sus soluciones. Las personas razonan así constantemente: un tasador valora un piso a partir de los precios de pisos parecidos vendidos cerca, y un abogado argumenta a partir de las sentencias de casos parecidos anteriores. También lo hacen muchos sistemas: una tienda que recomienda lo que compraron clientes parecidos, o un asistente que responde a una pregunta nueva a partir de las preguntas más parecidas respondidas antes. En IA, es la alternativa a escribir a mano las reglas de los [sistemas expertos](../complementary/classical-ai/rules_and_expert_systems.ipynb): los casos son el conocimiento. Su forma más sencilla en aprendizaje automático son los **k vecinos más cercanos**, que se explican en [aprendizaje supervisado](../../supervised-learning/algorithms/neighbours/knn.ipynb).

Un sistema basado en casos sigue generalizando: los casos guardados, junto con la forma en que mide la similitud, dan una respuesta para cualquier problema nuevo. Pero esa regla queda implícita, elaborada de nuevo para cada pregunta y solo en torno a ella, y nunca se escribe.

> [!NOTE]
> **Un servicio de soporte que recuerda**
>
> - **Datos:** incidencias de soporte pasadas, cada una la descripción de un problema
> - **Respuestas dadas:** la solución que resolvió cada incidencia
> - **Qué aprende:** nada por adelantado. Para una incidencia nueva, recupera las incidencias pasadas más parecidas y reutiliza, o adapta, su solución; una vez resuelta, la incidencia nueva se suma a los casos
> - **Para qué se usa:** soporte técnico y resolución de averías, donde los problemas se repiten pero nadie ha escrito las reglas para resolverlos

## Aprendizaje no supervisado

En el aprendizaje no supervisado, el conjunto de datos de entrenamiento **no está etiquetado**. El objetivo es descubrir patrones ocultos o estructuras intrínsecas en los datos.

<img src="img/supervised_vs_unsupervised.png" width="500" alt="Izquierda: puntos grises sin etiquetar agrupados en cinco grupos de colores. Derecha: puntos etiquetados verdes y rojos separados por una frontera de decisión">

*El aprendizaje no supervisado (a) encuentra grupos en ejemplos sin etiquetas; el aprendizaje supervisado (b) aprende una frontera entre clases etiquetadas. Figura: Morimoto y Ponton, [Virtual reality in biology: could we become virtual naturalists?](https://doi.org/10.1186/s12052-021-00147-x), 2021, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).*

### Agrupamiento

El **agrupamiento** (*clustering*) consiste en agrupar puntos de datos en grupos según su similitud. Un ejemplo es la segmentación de clientes, donde los clientes se agrupan en segmentos parecidos para adaptar mejor los productos y servicios. Se usa en sistemas de recomendación, marketing y más.

> [!NOTE]
> **Agrupar noticias en historias**
>
> - **Datos:** miles de noticias, cada una descrita por las palabras que usa
> - **Respuestas dadas:** ninguna
> - **Qué aprende:** grupos de noticias que usan palabras parecidas, que tienden a contar la misma historia
> - **Para qué se usa:** los agregadores de noticias, que muestran cada historia una vez, con todas las noticias sobre ella

### Minería de reglas de asociación

Mientras que el agrupamiento agrupa instancias (como clientes), la **minería de reglas de asociación** descubre relaciones entre artículos. Por ejemplo, identificar que los clientes que compran pan también tienden a comprar mantequilla ("análisis de la cesta de la compra").

> [!NOTE]
> **Cestas de la compra**
>
> - **Datos:** los artículos de cada cesta en las cajas de un supermercado
> - **Respuestas dadas:** ninguna
> - **Qué aprende:** reglas como "las cestas con pasta y salsa de tomate suelen contener también queso rallado", con la frecuencia con que se cumple cada una
> - **Para qué se usa:** colocar los productos en las estanterías, diseñar ofertas y sugerir productos que a menudo se compran juntos

### Reducción de dimensionalidad

La **reducción de dimensionalidad** busca reducir el número de variables (características) de un conjunto de datos. Es útil con datos de alta dimensionalidad en los que algunas características pueden ser redundantes o irrelevantes. Puede reducir el tiempo de entrenamiento y mejorar la exactitud del modelo. Una técnica habitual es el **análisis de componentes principales (PCA)**.

> [!NOTE]
> **Describir caras con unos pocos números**
>
> - **Datos:** fotos de caras; una foto de 100 × 100 píxeles es una lista de 10.000 números
> - **Respuestas dadas:** ninguna
> - **Qué aprende:** con PCA, un pequeño conjunto de *eigenfaces* (caras propias), imágenes fantasmales que capturan en qué difieren más las caras; cualquier cara se parece a una mezcla ponderada de ellas
> - **Para qué se usa:** describir cada cara por sus pocos pesos en lugar de miles de píxeles, lo que hace las caras más rápidas de comparar, guardar y representar

### Detección de anomalías

Esta tarea se centra en identificar puntos de datos o patrones inusuales que se desvían significativamente de lo normal. Se usa en detección de fraude, monitorización de sistemas y seguridad para señalar datos que podrían indicar errores o ataques.

> [!NOTE]
> **Detectar un pago con tarjeta inusual**
>
> - **Datos:** los pagos con tarjeta de un cliente: importe, tienda, lugar y hora
> - **Respuestas dadas:** ninguna
> - **Qué aprende:** cómo son los pagos habituales del cliente; un pago muy alejado de ellos se señala
> - **Para qué se usa:** retener un pago sospechoso hasta que el cliente lo confirme. Los bancos la combinan con clasificadores entrenados con fraudes conocidos: la detección de anomalías también puede señalar tipos de fraude nuevos, que ninguna etiqueta describe todavía

<a id="reinforcement-learning"></a>

## Aprendizaje por refuerzo

En el **aprendizaje por refuerzo**, un **agente** aprende interactuando con un **entorno**. El agente realiza acciones, y el entorno le da retroalimentación en forma de **recompensas** o **penalizaciones**. El objetivo del agente es aprender una **política** (una estrategia para elegir acciones) que maximice su recompensa acumulada a lo largo del tiempo.

Este paradigma se encuentra en la robótica (por ejemplo, enseñar a un robot a andar) y en los juegos (por ejemplo, entrenar una IA para jugar al ajedrez o al go). También es uno de los pasos para convertir un modelo de lenguaje en un asistente conversacional: el **aprendizaje por refuerzo a partir de retroalimentación humana (RLHF)** recompensa las respuestas que prefieren las personas.

> [!NOTE]
> **Aprender a jugar a un juego de mesa**
>
> - **Datos:** ninguno por adelantado: el agente juega, a menudo millones de partidas contra sí mismo
> - **Respuestas dadas:** ninguna jugada correcta para ninguna posición, solo una recompensa al final de cada partida: ganar o perder
> - **Qué aprende:** una política, qué jugada hacer en cada posición, y lo probable que es que cada posición termine en victoria
> - **Para qué se usa:** juegos como el ajedrez y el go, donde estos programas vencen a los mejores jugadores humanos, y robots y otros sistemas que actúan paso a paso; [tres en raya con Q-learning](https://github.com/avidaldo/tictactoe-qlearning) lo hace a pequeña escala

> [!NOTE]
> **Convertir un modelo de lenguaje en un asistente**
>
> - **Datos:** preguntas, y varias respuestas a cada una, escritas por el modelo de lenguaje que se está ajustando
> - **Respuestas dadas:** las personas ordenan las respuestas de mejor a peor
> - **Qué aprende:** primero un modelo de recompensa que predice qué respuesta prefieren las personas; después el modelo de lenguaje se ajusta, con aprendizaje por refuerzo, para obtener recompensas altas
> - **Para qué se usa:** asistentes conversacionales: un modelo ya ajustado con conversaciones de ejemplo aprende a dar las respuestas que prefieren las personas, más útiles y más honestas ([cómo se construye un modelo de lenguaje](language_models.md#how-a-language-model-is-made))

<a id="between-supervised-and-unsupervised"></a>

## Entre el supervisado y el no supervisado

- El **aprendizaje semisupervisado** usa unos pocos ejemplos etiquetados junto con muchos sin etiquetar, cuando las etiquetas son caras: un médico puede etiquetar cien imágenes, no un millón.
- El **aprendizaje autosupervisado** crea las etiquetas a partir de los propios datos. Un modelo de lenguaje se preentrena ocultando la siguiente palabra de un texto real y aprendiendo a predecirla: cualquier frase se convierte en un ejemplo etiquetado, sin que ninguna persona etiquete nada. Se entrena con la maquinaria del aprendizaje supervisado, cada entrada con un objetivo y el modelo corregido por su error en él, pero también se considera un tipo de aprendizaje no supervisado, porque sus datos vienen sin etiquetas. Así es como los grandes modelos de lenguaje actuales aprenden la mayor parte de lo que saben: ver [los modelos de lenguaje desde fuera](language_models.md).

> [!NOTE]
> **Etiquetar fotos con un modelo** (semisupervisado)
>
> - **Datos:** unos pocos miles de fotos etiquetadas, y millones sin etiquetar
> - **Respuestas dadas:** solo la clase de las fotos etiquetadas
> - **Qué aprende:** un primer modelo, entrenado con las fotos etiquetadas, etiqueta el resto con sus propias predicciones, llamadas *pseudoetiquetas*; después un segundo modelo aprende de todas ellas
> - **Para qué se usa:** reconocimiento de imágenes y de voz, donde los ejemplos son baratos de recoger y caros de etiquetar

# Inteligencia Artificial 2026/27

Materiales de dos módulos del curso de especialización en Inteligencia Artificial y Big Data, impartidos juntos como un solo itinerario:

- **SAA · Sistemas de Aprendizaje Automático**: cómo aprenden los modelos a partir de los datos, cómo se entrenan y cómo saber si funcionan de verdad.
- **PIA · Programación de Inteligencia Artificial**: construir software con IA: Python y sus herramientas, modelos de lenguaje, recuperación de información, agentes, despliegue y automatización.

[NainIglesias](https://github.com/NainIglesias) mantiene una [traducción al español](https://github.com/NainIglesias/ai/tree/traduccion-es).

<a id="roadmap"></a>

## Hoja de ruta

El curso en quince etapas. El gráfico y la última columna de la tabla estiman cuándo trabaja el grupo en cada una: sigue esas fechas en lugar de los números de etapa, ya que las etapas de los dos módulos se solapan. **Las fechas son estimaciones, no plazos.** Solo los exámenes son fijos: las demás fechas se mueven según avanza el grupo, el trabajo de cada semana se presenta en la sesión semanal y en la publicación del foro posterior, y cada cambio se hace en esta página. Los materiales se suelen publicar mucho antes de que se necesiten, y siempre puedes adelantarte. Si un ejercicio te lleva más tiempo, como puede pasar con numpy-mnist si eres nuevo en la programación, termínalo con tu asistente de programación con IA, asegúrate de entender cada línea que escribe y sigue con el grupo: la siguiente etapa no espera.

Cada etapa pertenece a un módulo: si solo cursas uno, sigue sus filas, más dos del otro. La etapa 6 de PIA necesita la nota de SAA [Los modelos de lenguaje desde fuera](saa/concepts/background/language_models.md) (estándar), de la etapa 2, y la etapa 11 de PIA necesita la etapa 10 de SAA.

**Cada etapa enlaza su tema: un README con el itinerario de la etapa, para recorrerlo en orden.** El itinerario marca el nivel de cada elemento. Los elementos **esenciales** (★) son las ideas clave, las que destacan los materiales; los elementos **estándar**, sin marca, son el resto del itinerario. Los elementos esenciales y estándar son ambos el curso: cualquiera de ellos puede entrar en los exámenes, en el cuestionario o en la parte práctica. Los elementos **complementarios** son opcionales y nunca se evalúan: el **apoyo** refuerza lo básico, y una **profundización** va más allá. Los elementos marcados *(próximamente)* se están escribiendo, y se enlazan cuando están listos.
  
<table>
<thead>
<tr><th colspan="4" align="left">🟦 SAA · Sistemas de Aprendizaje Automático &emsp; 🟧 PIA · Programación de Inteligencia Artificial</th></tr>
<tr>
    <th align="right">#</th><th align="left">Etapa</th><th align="left">Tema</th><th align="left">Fechas estimadas</th>
</tr>
</thead>
<tbody>

<tr><th colspan="4"></th></tr>
<tr><th colspan="4" align="left">Primer trimestre</th></tr>
<tr><th colspan="4"></th></tr>
<tr><td align="right">1</td><td>🟧 Primeros pasos</td><td><a href="pia/setup/README.md">Preparación del entorno</a>: tus herramientas, tu fork de numpy-mnist y tu nombre de usuario de GitHub en el aula virtual</td><td nowrap>14–25 oct</td></tr>
<tr><td align="right">2</td><td>🟦 Qué son la IA y el aprendizaje automático</td><td><a href="saa/concepts/README.md">El mapa del curso</a>: cada familia de modelos, vista desde fuera</td><td nowrap>19–25 oct</td></tr>
<tr><td align="right">3</td><td>🟧 Python para IA</td><td><a href="pia/setup/README.md#python-for-ai">Por qué Python domina la IA</a>, aunque sea lento</td><td nowrap>19 oct – 1 nov</td></tr>
<tr><td align="right">4</td><td>🟧 Trabajar con datos</td><td><a href="pia/python-data-essentials/README.md">Python para datos: lo esencial</a>: NumPy para arrays y pandas para tablas</td><td nowrap>26 oct – 6 dic</td></tr>
<tr><td align="right">5</td><td>🟦 Aprendizaje supervisado</td><td><a href="saa/supervised-learning/README.md">Aprendizaje supervisado</a>: regresión, clasificación y cómo saber si un modelo funciona de verdad; <a href="saa/data-preparation/README.md">Preparación de datos</a> después de su parte 3; el proyecto de valoración de inmuebles en paralelo, hasta Navidad; parte 4, clasificación, 25–31 ene</td><td nowrap>9 nov – 31 ene</td></tr>
<tr><td align="right">6</td><td>🟧 Construir con modelos de lenguaje</td><td><a href="pia/llm-apps/README.md">Construir con modelos de lenguaje</a>: modelos locales y remotos, prompts, salida estructurada, probar y medir un componente que usa un modelo</td><td nowrap>7 dic – 17 ene</td></tr>
<tr><td></td><td colspan="2"><em>Navidad</em></td><td nowrap><em>22 dic – 7 ene</em></td></tr>
<tr><td align="right">7</td><td>🟧 Servir modelos</td><td>Un modelo detrás de una API web y una demo, en un contenedor, desplegado <em>(próximamente)</em></td><td nowrap>18–31 ene</td></tr>
<tr><th colspan="4"></th></tr>
<tr><td></td><td><b>Exámenes de febrero</b></td><td>Primer trimestre (etapas 1–7)</td><td nowrap>🟦 SAA <b>mar 2 feb</b><br>🟧 PIA <b>jue 4 feb</b></td></tr>

<tr><th colspan="4"></th></tr>
<tr><th colspan="4" align="left">Segundo trimestre</th></tr>
<tr><th colspan="4"></th></tr>
<tr><td align="right">8</td><td>🟦 Redes neuronales</td><td>Cómo aprende una red, redes para tablas, redes convolucionales, reutilizar una red preentrenada <em>(próximamente)</em></td><td nowrap>1–28 feb</td></tr>
<tr><td align="right">9</td><td>🟧 Agentes y MCP</td><td>Llamadas a herramientas, agentes que usan herramientas de forma segura y MCP, una forma estándar de conectar modelos con herramientas <em>(próximamente)</em></td><td nowrap>1 feb – 21 mar</td></tr>
<tr><td align="right">10</td><td>🟦 Cómo funcionan los modelos de lenguaje</td><td>De las palabras como recuentos a los embeddings, la atención y los transformers <em>(próximamente)</em></td><td nowrap>15 mar – 4 abr</td></tr>
<tr><td></td><td colspan="2"><em>Semana Santa</em></td><td nowrap><em>22–29 mar</em></td></tr>
<tr><td align="right">11</td><td>🟧 Generación aumentada por recuperación (RAG)</td><td>Respuestas de un modelo basadas en tus propios documentos, citando sus fuentes <em>(próximamente)</em></td><td nowrap>30 mar – 18 abr</td></tr>
<tr><td align="right">12</td><td>🟧 Automatización y empresa</td><td>Sistemas de IA que funcionan por su cuenta, y si merecen la pena <em>(próximamente)</em></td><td nowrap>19 abr – 2 may</td></tr>
<tr><td align="right">13</td><td>🟦 Aprendizaje no supervisado</td><td>Agrupamiento, reducción de dimensionalidad y detección de anomalías <em>(próximamente)</em></td><td nowrap>26 abr – 16 may</td></tr>
<tr><td align="right">14</td><td>🟧 Visión y voz con modelos preentrenados</td><td><a href="https://github.com/avidaldo/computer-vision">Visión por computador</a>: OpenCV, YOLO, embeddings de CLIP y una aplicación de autenticación facial. Voz: de voz a texto y de texto a voz <em>(próximamente)</em></td><td nowrap>10–23 may</td></tr>
<tr><td align="right">15</td><td>🟦 Aprendizaje por refuerzo</td><td><a href="saa/reinforcement-learning/README.md">Aprender de recompensas</a>: agentes, entornos y Q-learning</td><td nowrap>10–23 may</td></tr>
<tr><th colspan="4"></th></tr>
<tr><td></td><td><b>Exámenes de mayo</b></td><td>Todo el curso (etapas 1–15)</td><td nowrap>🟦 SAA <b>lun 24 may</b><br>🟧 PIA <b>mié 26 may</b></td></tr>
<tr><th colspan="4"></th></tr>
<tr><td></td><td><b>Exámenes de junio</b></td><td>Todo el curso (etapas 1–15)</td><td nowrap>🟦 SAA <b>jue 10 jun</b><br>🟧 PIA <b>lun 14 jun</b></td></tr>
</tbody>
</table>
  

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="course/roadmap-dark.svg">
  <img alt="El curso de un vistazo: las etapas de SAA y PIA de octubre a junio, con las vacaciones y los exámenes" src="course/roadmap.svg">
</picture>

## Cómo trabajar

1. **Sigue la [hoja de ruta](#roadmap)** según sus fechas estimadas, desde la etapa 1, que prepara tus herramientas. Cada etapa tiene un tema: abre su README y recorre su itinerario en orden. Ejecuta `git pull` para obtener cada tema a medida que se publica.
2. **Calcula unas 10 horas a la semana** para los dos módulos, incluida la sesión semanal; se alternan por bloques.
3. **Practica.** Leer y ejecutar no basta: construye los proyectos de abajo, y prueba las tareas prácticas que proponen algunos temas y ejemplos completos. La práctica nunca se califica, y es la mejor preparación para los exámenes.

<a id="the-projects"></a>

## Los proyectos

Repositorios públicos de los que haces un fork y sobre los que construyes durante el curso, paso a paso. Puede que se añadan más a lo largo del curso.

| Proyecto | Módulo | Qué construyes | Empieza |
| --- | --- | --- | --- |
| [numpy-mnist](https://github.com/avidaldo/numpy-mnist) | PIA | Imágenes como arrays de NumPy, con Git, pruebas e integración continua. Guarda tus soluciones: vuelven más adelante en el curso | Haz el fork en la etapa 1, y resuelve sus ejercicios en la etapa 4 |
| [Asistente de normativa](https://github.com/avidaldo/fp-regulations-assistant) | PIA | Un asistente que ayuda a un profesor a responder las preguntas de los estudiantes sobre la normativa de formación profesional, citando los artículos vigentes | 14 dic, en la etapa 6, después del notebook 9 de [Construir con modelos de lenguaje](pia/llm-apps/README.md#path). Sus pasos y sus semanas: su [plan de trabajo](https://github.com/avidaldo/fp-regulations-assistant/blob/main/WORK_PLAN.md) |
| [Valoración de inmuebles](https://github.com/avidaldo/idealista18-avm) | SAA | Una estimación del precio de una vivienda a partir de anuncios reales, y de hasta qué punto es fiable cada estimación | 23 nov, en la etapa 5, después del notebook 4 de [Aprendizaje supervisado](saa/supervised-learning/README.md#part-1--regression-end-to-end). Sus pasos y sus semanas: su [plan de trabajo](https://github.com/avidaldo/idealista18-avm/blob/main/WORK_PLAN.md) |

Los dos proyectos más grandes los construye todo el grupo, un paso cada vez:

- **Cada paso tiene una semana.** Cada proyecto lista sus pasos y sus semanas en su plan de trabajo ([valoración de inmuebles](https://github.com/avidaldo/idealista18-avm/blob/main/WORK_PLAN.md), [asistente de normativa](https://github.com/avidaldo/fp-regulations-assistant/blob/main/WORK_PLAN.md)), donde aparecen las instrucciones de cada paso cuando se abre, con la comprobación que muestra que está hecho; la publicación semanal del foro lo anuncia. Haz tus preguntas en el foro o en la sesión semanal.
- **Trabaja en tu fork, en una rama para cada paso.** Si quieres comentarios, abre una pull request desde esa rama solo con el trabajo de ese paso, diciendo en su descripción a qué paso responde y de qué no estás seguro ([cómo](pia/setup/git_github.md#contributing-with-a-pull-request)). Las traducciones, notas y otros archivos propios se quedan en tu fork. Una pull request es tu entrega: es voluntaria, recibe comentarios y nunca se califica, aunque una vez aceptada cuenta como contribución.
- **La solución del profesor llega con el siguiente paso**, con las buenas pull requests fusionadas en ella o en su lugar. Tráela a tu fork antes de empezar el siguiente paso ([cómo](pia/setup/git_github.md#keeping-your-fork-up-to-date)).

La parte práctica de cada examen trabaja sobre estos repositorios.

## Los exámenes y tu nota

Cada módulo se califica por separado, con exámenes presenciales. Febrero cubre el primer trimestre: es un ensayo obligatorio, y puede subir tu nota, nunca bajarla. Mayo cubre todo el curso y da tu nota, y junio es una segunda oportunidad. Cada examen tiene un cuestionario y una parte práctica sobre los proyectos. Las contribuciones aceptadas pueden sumar hasta 2 puntos a un módulo aprobado. Fechas y normas: [Cómo se te evalúa](course/assessment.md).

## Mejorar los materiales

Si encuentras un error o algo poco claro, abre una issue; si puedes arreglarlo, envía una pull request. Cómo, y cómo cuentan las contribuciones: [Mejorar los materiales del curso](CONTRIBUTING.md).

# Construir con modelos de lenguaje

Cómo usar un modelo de lenguaje desde tus propios programas: llamarlo en tu ordenador o a través de una API, lo que cuesta una llamada, lo que la limita y qué ajustes cambian su respuesta, lo que necesita un modelo para funcionar en tu propio hardware, escribir sus instrucciones, obtener respuestas que tu código pueda comprobar, probar sin un modelo, medir si funciona y encontrar el texto que necesita. El ejemplo que se sigue es la bandeja de soporte de una pequeña tienda en línea de material de montaña, cuyas incidencias y centro de ayuda inventados están en `helpdesk/`.

<a id="path"></a>

## Itinerario

### Usar un modelo

| # | Nivel | Elemento | Contenido |
| --- | --- | --- | --- |
| 1 | ★ esencial | [Llamar a un modelo de lenguaje](calling_a_model.ipynb) | Un modelo detrás de una API: servidor y cliente; el modelo de un proveedor, su clave de API y la biblioteca propia de Google; un servidor en tu ordenador, Ollama, y por qué, con su propia biblioteca; el cliente propio de OpenAI y su Responses API; chat completions, la petición que aceptan muchos servidores, a mano y con el paquete `openai`; qué forma usar; los errores que puede lanzar una llamada |
| 2 | ★ esencial | [Tokens, tiempo y coste](tokens_and_cost.ipynb) | Tokens y tokenizadores; los tokens de una llamada; la caché de *prompts*; el tiempo de una respuesta; el coste de una llamada; elegir un modelo; contar tokens antes de una llamada |
| 3 | ★ esencial | [Conversaciones y la ventana de contexto](conversations_and_context.ipynb) | Roles; sin memoria entre llamadas; cómo crece una conversación; la ventana de contexto, y qué hace el servidor cuando un chat la desborda; por qué un contexto largo no es gratis |
| | profundización | [Cuando el servidor guarda la conversación](complementary/conversations_on_the_server.ipynb) | La Interactions API de Google y la Responses API de OpenAI, que pueden guardar una conversación en los servidores del proveedor; por qué el modelo sigue leyéndola entera, y el proveedor sigue cobrándola entera; qué guarda el servidor, cómo borrarlo y `store=False`; la Responses API parcial de Ollama, que ignora una conversación guardada sin dar error; quién debería guardar la conversación |
| 4 | ★ esencial | [Ajustes de la respuesta](answer_settings.ipynb) | Temperatura; la longitud de la respuesta; el razonamiento (*thinking*) |
| 5 | estándar | [Ejecutar modelos de pesos abiertos](running_open_weight_models.ipynb) | Qué es un modelo descargado: parámetros, cuantización, licencia; la memoria de los pesos y del contexto; tarjeta gráfica o procesador; otros servidores locales; dónde ejecutar un modelo, y cuándo compensa ejecutarlo uno mismo |

### Un componente que usa un modelo: el lector de incidencias

| # | Nivel | Elemento | Contenido |
| --- | --- | --- | --- |
| 6 | ★ esencial | [Escribir prompts](writing_prompts.ipynb) | Decir lo que quieres; definiciones y reglas para los casos límite en el mensaje de sistema; delimitadores contra la inyección de *prompts*; ejemplos en el *prompt*; los *prompts* como código; probar los *prompts* con otros ejemplos distintos de los que usas para medir |
| 7 | ★ esencial | [Salida estructurada](structured_output.ipynb) | Un modelo de Pydantic como contrato; JSON y JSON Schema; JSON pedido en el *prompt* frente a un esquema que impone el servidor; lo que garantiza un esquema y lo que no |
| 8 | ★ esencial | [Comprobar la respuesta del modelo](checking_the_answer.ipynb) | El método `parse`; validar cada respuesta y volver a preguntar con el error; qué pasa cuando una respuesta sigue siendo errónea o el modelo no responde |
| 9 | ★ esencial | [Probar sin un modelo](testing_without_a_model.ipynb) | El modelo detrás de una interfaz; inyección de dependencias; un sustituto del modelo; pruebas con pytest; elegir el modelo en un solo sitio |
| 10 | ★ esencial | [Medir un componente con LLM](measuring_an_llm_component.ipynb) | Ejecuciones guardadas con incidencias etiquetadas; salida no válida, exactitud y la matriz de confusión; leer los desacuerdos y encontrar etiquetas erróneas; hasta qué punto son fiables 60 ejemplos |
| 11 | ★ esencial | [Comparar ejecuciones](comparing_runs.ipynb) | Tiempo y tokens por incidencia; una referencia con reglas de palabras clave; el razonamiento, medido; todas las ejecuciones en una tabla |
| | ★ esencial | [Configuración y secretos](../setup/settings_and_secrets.md), una nota de preparación | Variables de entorno, archivos `.env`, claves fuera de Git, configuración tipada: cómo elige un programa su modelo sin editar su código |
| | ★ esencial | [Un chatbot con salvaguardas, con un modelo local o remoto](https://github.com/avidaldo/ai-chat-guardrails), un ejemplo completo: niveles 0–2 | Límites de uso, guardas de entrada y salida y un modelo como juez alrededor de un modelo conversacional, cada uno una capa que puedes activar y desactivar, con pruebas que no necesitan modelo |
| | profundización | [El mismo ejemplo completo](https://github.com/avidaldo/ai-chat-guardrails): nivel 3 | Una guarda semántica, que encuentra peticiones bloqueadas por su significado, con embeddings y una base de datos vectorial |

### Encontrar el texto adecuado

| # | Nivel | Elemento | Contenido |
| --- | --- | --- | --- |
| 12 | ★ esencial | [Encontrar el texto adecuado: búsqueda por palabras clave](keyword_search.ipynb) | Por qué un modelo necesita tus documentos; BM25 de forma intuitiva, con la biblioteca `bm25s`; la tasa de aciertos en k; dónde falla la búsqueda por palabras clave; palabras vacías; por qué una puntuación alta no es una respuesta; el lector y la búsqueda juntos |
| | proyecto | [Asistente de normativa](https://github.com/avidaldo/fp-regulations-assistant), el proyecto de PIA: pasos 1–4 | Su lector aplicado a los mensajes de los estudiantes, después de preguntar solo al modelo; la inyección de *prompts*, con los intentos que contiene su bandeja de entrada; búsqueda por palabras clave sobre las normas; y el lector medido con mensajes etiquetados. Sus pasos y sus semanas están en su [plan de trabajo](https://github.com/avidaldo/fp-regulations-assistant/blob/main/WORK_PLAN.md) |

## Referencias

- Ollama: [la API compatible con OpenAI](https://docs.ollama.com/api/openai-compatibility), [salidas estructuradas](https://docs.ollama.com/capabilities/structured-outputs) y [su biblioteca de Python](https://github.com/ollama/ollama-python)
- [La biblioteca de Python `openai`](https://github.com/openai/openai-python)
- Gemini: [su endpoint compatible con OpenAI](https://aistudio.google.com/docs/openai), [la Interactions API](https://aistudio.google.com/docs/interactions-overview) y [el Google Gen AI SDK para Python](https://github.com/googleapis/python-genai)
- Pydantic: [modelos](https://docs.pydantic.dev/latest/concepts/models/) y [JSON Schema](https://docs.pydantic.dev/latest/concepts/json_schema/)
- [Understanding JSON Schema](https://json-schema.org/understanding-json-schema)
- [bm25s](https://github.com/xhluca/bm25s)

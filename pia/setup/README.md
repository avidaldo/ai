# Preparación del entorno, y por qué Python

Las herramientas de todo el curso, y por qué la IA se programa en Python.

## Itinerario

### Primeros pasos

| # | Nivel | Elemento | Contenido |
| --- | --- | --- | --- |
| 1 | ★ esencial | [Herramientas esenciales para programar IA](setup.md) | Tu primera semana, paso a paso; Python, editores, asistentes de programación con IA, Jupyter, entornos virtuales |
| 2 | ★ esencial | [Git y GitHub: de los commits a las pull requests](git_github.md) | Commits, `.gitignore`, ramas, forks, issues, pull requests, mantener un fork al día, etiquetas |
| 3 | ★ esencial | [uv: proyectos, entornos y paquetes de Python](uv_tutorial.md), o su alternativa, [conda](conda_tutorial.md) | Instalar las dependencias de un repositorio, ejecutar código en su entorno, proyectos propios |
| 4 | estándar | [Gestión de dependencias y entornos virtuales en Python](py_dependencies.md) | Cómo se relacionan pip, venv, conda, Poetry y uv, y cuál elegir |
| 5 | ★ esencial | [Trabajar con un asistente de programación con IA](ai_assisted_development.md) | El ciclo de preguntar, leer y ejecutar; agentes; instrucciones del proyecto en `AGENTS.md`; lo que nunca hay que pegar |
| | profundización | [Un flujo de trabajo con Copilot guiado por especificaciones en VS Code](https://github.com/avidaldo/tutorial-SSD-customizations-VSCode/blob/main/tutorial.md) | Instrucciones, skills y agentes, hooks y MCP, en cuatro partes |
| | profundización | [Personalizaciones de Copilot: un repositorio de referencia](https://github.com/avidaldo/vccode-customizations-AI-intro) | Ejemplos funcionales de cada tipo de personalización |

<a id="python-for-ai"></a>

### Python para IA

| # | Nivel | Elemento | Contenido |
| --- | --- | --- | --- |
| 6 | ★ esencial | [Por qué Python domina la IA](why_python.md) | Python describe, el código compilado calcula: una multiplicación de matrices desde un bucle de Python hasta una GPU |
| | apoyo | [Tres en raya](https://github.com/avidaldo/python-tic-tac-toe) | Python desde lo básico hasta las clases, una partida cada vez, para quien necesite más práctica con el propio lenguaje; su segunda parte, minimax, es un algoritmo clásico para juegos |
| | profundización | [compare-python-c-efficiency](https://github.com/avidaldo/compare-python-c-efficiency) | Mídelo tú mismo: la misma multiplicación en Python, C, NumPy y CUDA |

### Configuración de tus programas

| # | Nivel | Elemento | Contenido |
| --- | --- | --- | --- |
| 7 | ★ esencial | [Configuración y secretos](settings_and_secrets.md) | Variables de entorno, archivos `.env`, claves fuera de Git, configuración tipada con `pydantic-settings`. Para leer con [Construir con modelos de lenguaje](../llm-apps/README.md), donde un programa necesita por primera vez una clave |

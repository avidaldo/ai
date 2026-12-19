# Probabilidad

*Complementario: apoyo.*

La **probabilidad** mide lo seguro que es un suceso, con un número entre 0 (imposible) y 1 (seguro), a menudo escrito como porcentaje. Si la probabilidad de un suceso A es P(A), la probabilidad de que no ocurra es P(¬A) = 1 − P(A).

## La interpretación frecuentista

Para un frecuentista, la probabilidad de un suceso es la proporción de veces que ocurre cuando un experimento se repite muchas veces. Un dado no trucado saca un 6 con probabilidad 1/6 porque, en muchas tiradas, aproximadamente una de cada seis es un 6. La probabilidad es una propiedad del experimento repetible, no del conocimiento de nadie.

El aprendizaje automático usa esta visión siempre que estima una probabilidad contando: la proporción de spam entre los correos de un conjunto de entrenamiento, o la tasa de error de un modelo en un conjunto de prueba. La estadística clásica, con sus contrastes de hipótesis e intervalos de confianza, se basa en ella.

## La interpretación bayesiana

Para un bayesiano, una probabilidad es un **grado de creencia** sobre algo incierto, que no tiene por qué ser repetible: la probabilidad de que llueva mañana, o de que un paciente concreto tenga una enfermedad. Una creencia empieza siendo una **probabilidad a priori** y se actualiza en una **probabilidad a posteriori** a medida que llega evidencia, con el [teorema de Bayes](bayes_theorem.md). Una previsión de la lluvia de mañana, por ejemplo, combina la frecuencia con la que llueve en esta época del año con las mediciones de hoy de presión y humedad.

Esta visión es la base de las redes bayesianas usadas en diagnóstico ([razonamiento con incertidumbre](../classical-ai/uncertainty.ipynb)), de los filtros de spam que actualizan sus creencias con cada correo nuevo y de los métodos que indican lo incierta que es una predicción, no solo la predicción.

Ambas visiones usan las mismas matemáticas. Se diferencian en lo que significa una probabilidad.

<a id="conditional-probability"></a>

## Probabilidad condicionada

La probabilidad de un suceso A **dado** que ha ocurrido un suceso B se escribe P(A|B): por ejemplo, la probabilidad de que un paciente tenga una enfermedad dado que una prueba es positiva.

Saber que B ha ocurrido reduce el mundo de posibilidades, el **espacio muestral** Ω, a los resultados de B. Dentro de él, A solo ocurre donde ocurren ambos, en A ∩ B:

![Dos sucesos A y B que se solapan en el espacio muestral Ω](img/conditional_probability.png)

$$ P(A|B) = \frac{P(A \cap B)}{P(B)}, \quad \text{con } P(B) > 0 $$

Reordenada, da la probabilidad de que ocurran ambos sucesos:

$$ P(A \cap B) = P(A|B) \times P(B) $$

<a id="the-law-of-total-probability"></a>

## La ley de la probabilidad total

Un suceso B ocurre o bien junto con A o bien junto con ¬A, nunca con ambos. Su probabilidad es, por tanto, la suma de los dos casos:

$$ P(B) = P(B \cap A) + P(B \cap \neg A) = P(B|A) \times P(A) + P(B|\neg A) \times P(\neg A) $$

La [prueba diagnóstica](diagnostic_test.md) la usa para averiguar con qué frecuencia da positivo una prueba en general.

## Fuentes

- [What is probability? (Machine Learning Mastery)](https://machinelearningmastery.com/what-is-probability/)
- [Probabilidad condicionada, Universidad de Washington CSE 312](https://courses.cs.washington.edu/courses/cse312/18wi/312A/lecture7.pdf)
- [La probabilidad condicionada explicada visualmente](https://setosa.io/ev/conditional-probability/)

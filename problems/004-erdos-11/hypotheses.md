# Qué intentamos romper

- **¿Minimiza R todos los momentos?** No. Tiene una terna que elimina nueve etiquetas. La [lista A](proofs/optimo.md) no tiene ninguna. También falla la estrategia de exigir mínimos globales simultáneos para A. En grado 2 las primeras 25 dan 93529 frente a 93575 de A.
- **¿Compensan esos momentos bajos una novena eliminación?** No. La [cota uniforme de cocientes](proofs/optimo.md#2-cuánto-cuesta-una-novena-eliminación) elimina esa posibilidad sin truncar la densidad.
- **¿Hay un rival sin novena eliminación que gane?** La [comparación de momentos](proofs/optimo.md#5-comparación-de-todos-los-momentos) lo excluye tras reducir a una sola celda de cinco. La condición de igualdad y la clasificación de todos los óptimos quedan fuera.

## A2 · Cuánto se puede comprimir

- **¿Pueden dos ramas de distinta profundidad crear una coincidencia?** El [invariante por pareja](proofs/digitos.md#2-refinamiento-simultáneo) lo impide. Repartir los dígitos libres da además la altura ajustada si se exigen todos los módulos.
- **¿Basta copiar los residuos de un corte?** Para aproximar sí. Con $(420,85681)$ se copian incluso los códigos módulo 420, pero se crea una colisión en 23.
- **¿Se puede pedir una sola lista para todos los módulos?** El [contraejemplo mínimo en cuatro etiquetas](proofs/digitos.md#7-dos-límites-de-la-realización) lo impide. Sigue pendiente realizar las particiones de algún patrón ganador en los periodos efectivos de la criba para todo $k$.

## A3 · Comparar densidades

**Pregunta.** Dados dos modelos de $k$ etiquetas con un conjunto común de primos explícitos, ¿se puede certificar el signo de la diferencia de fallos sin evaluar las densidades en coma flotante? Una ventaja en una relajación solo se puede trasladar a una lista si el lado ganador es exacto.

**Ensayo.** Contrastar primero la dominación por momentos. Si los momentos se cruzan, encerrar la suma de las diferencias de histogramas mediante los cocientes $F_m/F_{m-1}$, redondeados hacia arriba. Ampliar el corte permite incorporar excepciones y ensayar cotas más ajustadas. Toda conclusión debe incluir el tratamiento de los primos restantes.

**Criterio.** Reproducir la [prueba de 25](proofs/optimo.md), detectar una alteración aun si conserva masa y primer momento y responder «indeterminado» ante un cruce sin resolver. Comprobar también la capacidad, una colisión fuera de 7 y un empate genuino. Pruebas locales pequeñas, con parada en los controles fijados y sin buscar familias de 26.

**Resultado.** [A3 comprobado](review/2026-12-21-a3.md). Hay pares que se deciden por momentos, otros por cocientes y otros que requieren acotar directamente los fallos. En el control de nueve etiquetas, con el mismo histograma inicial, 17 no basta y 19 sí. Una igualdad en el modelo relajado no permite declarar un empate entre listas si no se han acreditado sus colas.

## A4 · El primer óptimo después de 25

**Pregunta.** ¿Qué lista de 26 exponentes positivos distintos maximiza la densidad relativa entre impares sin cota de tamaño? Para cerrar el caso exigimos una cota sobre todos los rivales y una lista que la alcance también en la cola de primos desde 11.

**Intento de refutación.** En las seis clases módulo 6 hay como mínimo dos cincos si ninguna supera cinco. Intentar que ninguna terna de residuos elimine nueve etiquetas. Si resulta imposible, contar las ternas de nueve, controlar las de ocho y buscar un rival con mejor distribución en el resto. Contrastar la cota relajada con una lista explícita y comprobar todas sus diferencias.

**Resultado.** [A4 comprobado](review/2026-12-21-a4.md). Si se aspira a igualar el testigo, las seis ternas de nueve son inevitables. Tres histogramas sobreviven incluso al empate en las 216 ternas de ocho. El [desempate por momentos](proofs/optimo26.md#6-el-desempate-por-momentos) resuelve la familia restante. El cambio de 44 por 464 conserva todo el histograma y empeora el fallo por una colisión en 11. Con una cola de individuales, igualar esa tabla sí es necesario y suficiente para ser óptimo en 26.

## A5 · Qué hace falta para todo tamaño

**Objetivo.** Para cada $k$ entregar con terminación probada una lista óptima y una prueba de su optimalidad, o refutar la afirmación general. Es suficiente realizar una de las configuraciones ganadoras. Una hipótesis aritmética pendiente o un algoritmo que solo estabiliza su respuesta dejan A5 abierto.

1. **Realización.** Fijar para cada pareja el factor $g$ de A2. Si la diferencia es $g n$, cada periodo $d$ que no divide a $g$ prohíbe un múltiplo de $d/\gcd(d,g)$ en $n$. Buscar una condición de densidad que permita evitar todas las prohibiciones simultáneamente. Intentar romper la propuesta con el patrón de cuatro etiquetas, la lista B y el cambio de 44 por 464.
2. **Comparación.** Convertir la comparación de histogramas en una prueba de signo que termine también en los empates. Separar coincidencias de tablas y posibles cancelaciones entre productos de Euler. Comprobar si basta certificar el máximo sin ordenar a todos los perdedores.
3. **Controles.** Empezar por ejemplos pequeños deterministas y los testigos de 25 y 26. Mantener fuera las búsquedas intensivas. Acreditar por separado los lemas generales y los cálculos de tamaños concretos.

**Resultados y objeciones.** [Revisión de A5](review/2026-12-21-a5.md).

- **¿Basta construir un óptimo añadiendo un exponente al anterior?** No. [25 y 26 son incompatibles](proofs/amplitud.md). También falla la monotonía de la amplitud mínima.
- **¿Basta la estructura de los órdenes ordinarios para pasar de los cortes al máximo?** No. Al cambiar solo los levantamientos locales se puede perder el máximo en 25. Falta un argumento específico para los periodos reales.
- **¿Basta realizar todas las tablas?** Sí para la existencia, pero esa exigencia implica [condiciones aritméticas fuertes](proofs/subgrupos.md). La [compatibilidad de una sola ganadora](proofs/compatibilidad.md) y [la distribución de sus cocientes primos](proofs/fases.md) requieren menos información en algunos casos.
- **¿Basta que se estabilicen las comparaciones de cortes?** No se deduce una parada detectable. Se ha [acotado el número de cambios](proofs/decision.md) y se han [separado todos los histogramas del corte 7](proofs/separacion.md) hasta la capacidad individual. Falta controlar los empates al cambiar de corte.
- **¿Qué queda si no se decide la igualdad?** La [aproximación relativa](proofs/aproximacion.md) termina para todo tamaño y tolerancia. Los óptimos [hasta 43](proofs/convexidad7.md) y en [60 y 84](proofs/equilibrio.md) sí tienen certificados exactos.

- **¿Bastan los movimientos individuales?** La [condición de cobertura](proofs/intercambios.md#2-qué-exige-una-ganadora-en-una-base-auxiliar) es necesaria. No basta. R no permite mejorar mediante cambios individuales ni pasando por empates. Con dos sustituciones mejora y con tres se alcanza el máximo.
- **¿Ayuda dejar fija parte de la lista?** La altura se conserva, pero [continuar desde cualquier conjunto fijo](proofs/extensiones.md) exige una condición de valores simultáneos de cocientes de Mersenne. Ya para dos fijas importa el conjunto de sumas y diferencias de índices con $2^n-1$ libre de cuadrados.

**Hipótesis de trabajo.** Una ganadora podría permitir romper los [ciclos de signos obligados](proofs/modulos.md#5-para-los-residuos-basta-estudiar-un-solo-cociente-de-mersenne) mediante una nueva elección de códigos que preserve todas las particiones efectivas. Para intentar refutarlo, empezar por el carácter módulo 3 y marcar las parejas cuyo $g_e$ sea múltiplo de un divisor dado de $M_k$. El modelo de marcas es una prueba combinatoria. Afirmar que una arista está marcada en la criba real exigiría además controlar infinitos primos.

**Primer contraste.** El [criterio de paridad](proofs/ternario.md) decide el problema con los $g_{ij}$ fijos para un solo divisor. Una tabla óptima saturada de 10 da un contraejemplo a la suficiencia de cambiar solo los dígitos ternarios. Una segunda tabla con las mismas particiones efectivas sí admite un orden. Sigue abierta la pregunta al permitir también cambios de los $g_{ij}$.

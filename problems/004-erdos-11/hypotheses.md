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

# Qué intentamos romper

- **¿Minimiza R todos los momentos?** No. Tiene una terna que elimina nueve etiquetas. La [lista A](proofs/optimo.md) no tiene ninguna. También falla la estrategia de exigir mínimos globales simultáneos para A. En grado 2 las primeras 25 dan 93529 frente a 93575 de A.
- **¿Compensan esos momentos bajos una novena eliminación?** No. La [cota uniforme de cocientes](proofs/optimo.md#2-cuánto-cuesta-una-novena-eliminación) elimina esa posibilidad sin truncar la densidad.
- **¿Hay un rival sin novena eliminación que gane?** La [comparación de momentos](proofs/optimo.md#5-comparación-de-todos-los-momentos) lo excluye tras reducir a una sola celda de cinco. La condición de igualdad y la clasificación de todos los óptimos quedan fuera.

## A2 · Cuánto se puede comprimir

- **¿Pueden dos ramas de distinta profundidad crear una coincidencia?** El [invariante por pareja](proofs/digitos.md#2-refinamiento-simultáneo) lo impide. Repartir los dígitos libres da además la altura ajustada si se exigen todos los módulos.
- **¿Basta copiar los residuos de un corte?** Para aproximar sí. Con $(420,85681)$ se copian incluso los códigos módulo 420, pero se crea una colisión en 23.
- **¿Se puede pedir una sola lista para todos los módulos?** El [contraejemplo mínimo en cuatro etiquetas](proofs/digitos.md#7-dos-límites-de-la-realización) lo impide. Sigue pendiente realizar las particiones de algún patrón ganador en los periodos efectivos de la criba para todo $k$.

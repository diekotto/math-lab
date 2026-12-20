# Cuántas veces puede aparecer un color en 79 posiciones

**Resultado asistido por ordenador.** Si un color aparece 17 veces en una coloración válida de 79, se necesitan al menos ocho colores. Ocho bastan con cualquiera de las 118 distribuciones posibles de ese color. En una solución de siete colores, si existe, la clase más numerosa tendría entre 12 y 16 posiciones. El caso de [78 posiciones](../literature.md#clases-de-un-color) deja fuera, entre otros, el caso en que el mismo color ocupe ambos extremos de 79.

## La restricción sobre un único color

Llamamos soporte de un color al conjunto $A$ de las posiciones que lo reciben. Si $A$ contiene tres de los cuatro puntos de una progresión, el conjunto de los cuatro solo puede tener uno o dos colores. Por tanto

$$|A\cap F|\le 2 \qquad \text{para cada progresión } F.$$

Sin limitar los demás colores, la condición también basta. Damos un color propio a cada posición ajena a $A$. Cada fila contiene al menos dos de esas posiciones y, cuando hay exactamente dos, contiene también el color de $A$.

## Clasificación de los conjuntos de tamaño 17

Dos búsquedas enumeraron los conjuntos que cumplen la condición sobre las progresiones ordinarias. Se conservaron todos los resultados antes de tomar simetrías.

| Longitud | Conjuntos | Ningún extremo | Un extremo | Ambos extremos | Salvo inversión |
|---:|---:|---:|---:|---:|---:|
| 78 | 44 | 6 | 24 | 14 | 22 |
| 79 | 118 | 18 | 40 | 60 | 59 |

**Por orden creciente.** [El primer programa](../experiments/soportes.cpp) precomputa para cada par la unión de las filas que lo contienen. Cada vez que se escoge una posición se retiran los puntos anteriores, esa posición y la unión de las filas que comparte con una posición ya elegida. Así se descarta un futuro punto exactamente cuando completaría una terna prohibida. Si ya no quedan suficientes opciones, la rama termina. Todo conjunto admisible aparece en su único orden creciente.

**Por paridad.** [El segundo programa](../experiments/contrastar-soportes.cpp) construye las filas por sus extremos. Prueba primero los conjuntos en que hay al menos nueve posiciones impares y luego aquellos en que hay al menos nueve pares. Usa índices desde cero, de modo que la paridad del índice y la de la posición se intercambian. En cada caso recorre en orden descendente una paridad, deteniéndose de todas las formas posibles una vez alcanzado el mínimo, y termina por la otra paridad. Cada fila que contiene el punto nuevo y uno previo bloquea todas sus demás posiciones. Se corta una rama si no se puede alcanzar la cuota de la primera paridad o el total de 17. El orden de cada parte y la elección de la parte mayor son únicos. En los controles de tamaño par se asignan los empates a una sola de las dos partes.

**Por qué no caben 18.** Para cada uno de los 118 conjuntos, las filas que ya contienen una pareja del conjunto cubren todas las posiciones externas. No se puede añadir un solo punto. Si hubiera un conjunto admisible mayor, cualquiera de sus subconjuntos de 17 violaría esa comprobación. El mismo control se hizo en 78.

El [controlador](../experiments/soportes.py) contrasta los conjuntos completos, las simetrías, los bloqueos y todos los testigos positivos. Reproduce el recuento conocido en 78. Los cálculos de 79 se hacen desde cero.

## Con ocho colores

Para cada uno de los 59 representantes en 79 hay [una lista de ocho colores](../experiments/soportes8.txt) con las posiciones del color 6 exactamente en el conjunto prescrito. El primer ejemplo es

```text
2703364654617063462647155215330203667066251176220475410744375660336120174626506
```

Cada lista se comprueba directamente contra las 1001 progresiones. Invertirla comprueba el conjunto reflejado. Así se alcanza 17 con ocho colores en cada caso. [Reproducción](../experiments/README.md#conjuntos-de-un-color).

## Con siete colores

En cada representante fijamos el nombre 6 en las 17 posiciones. En las otras 62 se permite cualquiera de los siete colores, incluido el 6. El nombre del color prescrito se puede elegir sin pérdida por renombrado. Permitir que vuelva a aparecer nunca descarta una solución. Basta probar 59 representantes porque invertir el intervalo preserva las 1001 progresiones como conjunto.

[Los dos recorridos de plantillas](plantillas.md#segunda-enumeración-para-dos-colores-fijos) rechazan los 59 representantes. El primer programa, que propaga igualdades de colores dentro de cada fila, visitó 1 175 189 652 nodos. El segundo acota los colores distintos por los ya visibles más las casillas libres y recorre las opciones en el sentido opuesto. Ambos utilizan la intercambiabilidad de los seis nombres no asignados al inicio. En una rama solo se identifican nombres que aún no se han usado. Cada permutación de ellos preserva los colores fijados y las restricciones.

Esto excluye toda clase de al menos 17 posiciones en una solución de siete colores, porque cualquier elección de 17 de ellas estaría en la clasificación anterior. Algún color ocupa por lo menos 12 puntos, ya que $7\cdot11=77<79$. No se afirma que exista una solución de siete colores, ni que pueda alcanzarse 16. Las dos clasificaciones y las comprobaciones de extensión quedan fuera de Lean.

# Del máximo con seis colores a una condición sobre siete

Llamamos válida a una lista si cada progresión aritmética de cuatro posiciones, con paso entero positivo, contiene al menos tres colores. Las posiciones se leen desde 1. Una partición identifica listas que solo se distinguen en los nombres de los colores. Una clase identifica también las dos lecturas de una lista.

**Resultado asistido por ordenador.** Hay 198 particiones válidas de 53 posiciones con seis colores. Son 99 clases al permitir también la inversión. Ninguna sirve de prefijo de una lista de 54 con seis colores. Esto reproduce el [máximo ya conocido](../literature.md#extremales-con-seis-colores).

**Con un séptimo color.** El intervalo más largo que admite una lista válida con un tramo consecutivo de 53 posiciones que usa a lo sumo seis colores tiene longitud **58**. Hay una sola clase en ese máximo.

```text
0120034542132526645363115414223635664135311262462356241451
```

El cero aparece en las posiciones 1, 4 y 5. Las últimas 53 posiciones usan los otros seis colores. De las 532 filas de la lista completa, 382 contienen tres colores y 150 contienen cuatro.

En consecuencia, en cualquier intervalo de al menos 59 posiciones pintado válidamente con siete colores, **cada tramo de 53 contiene todos los colores**. En particular, una solución de la partida cumpliría esta condición en sus 27 tramos de longitud 53. El resultado no decide si existe tal solución.

## Clasificar las listas de 53

En cada rama se conserva una opción por cada color usado que siga disponible en la posición elegida, y una sola opción para los colores no usados. Todos estos últimos siguen disponibles en todos los puntos libres. Solo se eliminan colores que ya aparecen en una posición fijada. Una permutación de los nombres no usados transforma cualquier elección omitida en la que se conservó. Al elegir el siguiente punto se usan solo posiciones y cantidades invariantes por renombrado.

Una vez terminada una lista, su forma normal asigna 0 al primer color, 1 al siguiente color nuevo y así sucesivamente. Dos listas tienen la misma forma normal exactamente cuando inducen la misma partición. Para identificar inversiones se toma la menor de las dos formas normales. Se cotejan las listas completas en orden antes de pasar a clases.

### Por el centro

Una lista válida de 53 se restringe a una lista válida en las posiciones 22 a 32. Se enumeran todas las listas de 11 asignando los colores por orden de aparición y comprobando las progresiones que terminan en la nueva posición. La inversión conserva el tramo central, así que basta usar la menor de las dos lecturas normalizadas. Hay 41 218 centros posibles. Se vuelven a generar por el procedimiento de desigualdades para comparar los conjuntos completos en ambas orientaciones.

Para cada centro se dejan 21 cifras libres a cada lado. Si dos posiciones de una fila tienen color $x$, las otras dos han de evitar $x$ y ser distintas entre sí. El [primer programa](../experiments/desigualdades.cpp) registra esas desigualdades y las propaga cada vez que una posición queda fijada. Una fila inválida siempre contiene una pareja igual que incumple esta condición. Si el resto de la fila también tiene dos posiciones del mismo color, falla la desigualdad. Si hay una terna igual, falla la exclusión de $x$.

### Por extremos de las progresiones

El [segundo programa](../experiments/auditar.cpp) empieza sin fijar posiciones. Genera las filas por sus extremos $a,b$ tales que $b-a$ es múltiplo de tres. Los otros dos índices son $(2a+b)/3$ y $(a+2b)/3$. Cada vez que asigna un color, cuenta los colores ya presentes y los huecos en cada fila que pasa por la posición. Si la suma es menor que tres, la fila es imposible. Si es tres, cada hueco necesita un color distinto de todos los que ya aparecen. Si es mayor, no se elimina ninguna opción. Estas reglas preservan todas las terminaciones. En una hoja han pasado todas las filas por el control sin huecos.

### Recuento

Las 198 particiones usan los seis colores. Ninguna coincide con su inversa tras renombrar. Por tanto hay $198/2=99$ clases y $198\cdot6!=142\,560$ listas con nombres fijos. Solo ocho de los 41 218 centros sobreviven. La siguiente tabla muestra cuántas clases se obtienen a cada longitud según la forma normal del centro del tramo de 53. No se repiten clases entre filas. Se comprueba que en cada lista ampliada hay un solo tramo de 53 con seis colores.

| Centro | 53 | 54 | 55 | 56 | 57 | 58 |
|---|---:|---:|---:|---:|---:|---:|
| 00120231145 | 10 | 0 | 0 | 0 | 0 | 0 |
| 00123302445 | 3 | 6 | 5 | 2 | 0 | 0 |
| 01021134152 | 5 | 5 | 5 | 0 | 0 | 0 |
| 01022343052 | 2 | 4 | 4 | 2 | 0 | 0 |
| 01023314352 | 5 | 5 | 5 | 0 | 0 | 0 |
| 01023341352 | 5 | 5 | 5 | 0 | 0 | 0 |
| 01123114553 | 7 | 7 | 0 | 0 | 0 | 0 |
| 01123134405 | 62 | 29 | 25 | 2 | 2 | 1 |
| **Total** | **99** | **61** | **49** | **6** | **2** | **1** |

## Por qué basta ensayar los dos extremos

Dado un tramo de 53 en una lista mayor, se puede quitar siempre un extremo que quede fuera del tramo. No se cambian las distancias relativas al quitar un extremo. La operación conserva todas las filas restantes y termina en una de las listas de 53. Recorriendo estos pasos al revés basta intentar una cifra a cada lado. La inversión y la permutación de nombres preservan el conjunto de clases que se pueden obtener. Añadir una cifra a una lista válida solo obliga a inspeccionar las filas que tocan el nuevo extremo.

Con seis colores no hay primer paso. Con siete se obtienen las columnas de la tabla y ningún paso de 58 a 59. El [programa de control](../experiments/seis.py) repite las extensiones fijando primero todo lo que hay a la izquierda y después todo lo que hay a la derecha, sin eliminar duplicados intermedios. Para alcanzar cualquier superlista se pueden ordenar así las adiciones, porque en todo momento se conserva un intervalo. Se comparan los conjuntos de salidas de ambos métodos.

## Alcance de la comprobación

Las 198 listas están en [Seis.lean](../lean/Erdos160/Seis.lean). La [revisión](../review/2026-12-20-seis.md) separa las verificaciones internas del núcleo y la hipótesis de cobertura externa. El máximo con seis y la construcción de 78 tienen [antecedentes](../literature.md#resultados-finitos). Aquí se comprueba la cota inferior por otra vía. La clasificación y las ampliaciones requieren una evaluación de novedad independiente.

# Un patrón de cinco colores que sirve en cualquier ubicación

21 de diciembre de 2026 · [H134 y H135](../hypotheses.md#longitud-máxima-con-un-quinto-color-y-ocho-disponibles) · [H138 y H139](../hypotheses.md#todos-los-subtramos-de-la-misma-palabra) · [Auditoría y comandos](../review/2026-12-21-traslados.md).

Una coloración válida de $[79]$ da al menos tres colores a cada progresión aritmética de cuatro términos y paso positivo. Hay ocho colores disponibles y queremos emplear a lo sumo cinco en una progresión de $m$ lugares. Siempre $1\le m\le79$.

## Tres preguntas distintas

| Qué puede escogerse | Mayor $m$ | Evidencia |
|:---|---:|:---|
| Tanto la ubicación como su patrón | 32 | Un tramo consecutivo que empieza en el primer lugar |
| El patrón tras conocer la ubicación, para toda ubicación | 30 | Todos los inicios en pasos uno y dos |
| Un solo patrón que sirve en toda ubicación | 28 | Una misma palabra en las 77 ubicaciones |

**Resultado asistido por ordenador.** Los máximos se alcanzan con los [testigos de ubicación](../experiments/cinco79.txt) y los [traslados](../experiments/traslados28.txt.gz). Las exclusiones usan dos enumeradores externos. No se presupone que una propiedad para todas las ubicaciones se conserve al acortar un patrón.

### Variar el sitio o la palabra

Comienzos de las progresiones **consecutivas** donde se pueden usar cinco colores como máximo, contando desde 1.

| Términos | Comienzos posibles con ocho colores globales |
|---:|:---|
| 32 | 1 a 5 y 44 a 48 |
| 31 | 1 a 7, 12 a 14, 36 a 38 y 43 a 49 |
| 30 | Todos los de 1 a 50 |

En paso dos se llega a 31 en cualquiera de los 19 comienzos. Tomar los primeros 30 términos o los últimos 30 de uno de esos ejemplos cubre los 21 comienzos para 30. En paso tres se llega a los 27 que caben. Para pasos mayores el máximo es geométrico, $1+\lfloor 78/d\rfloor$, por el traslado de un prefijo de la palabra de 28.

Para la cota superior en paso uno se comprueba que ninguna de las 360 palabras interiores válidas de longitud 33, salvo nombres, evita los conflictos con el exterior, ni siquiera con más colores. Al exigir solo ocho en total, en el paso dos se excluye la longitud 32. Una progresión más larga contendría una de las excluidas. Para 31 y 32 basta un inicio imposible de paso uno para descartar que funcionen en toda ubicación. Se probaron todos los comienzos hasta inversión para obtener la tabla completa.

Con **nueve** colores globales caben 32 términos consecutivos en todo inicio y 35 términos de paso dos en todo inicio. El segundo límite se sigue de que ya no hay palabras válidas de 36 en cinco colores. El de 33 consecutivos sigue siendo imposible.

### Fijar primero la palabra

La palabra

~~~text
0112032344013412401123203440
~~~

sirve en los 52 comienzos de paso uno y los 25 de paso dos. Son todas las ubicaciones de 28 en 79. Se conserva la orientación y cada etiqueta. Se puede cambiar la coloración de los otros 51 lugares.

Para excluir 29 y 30, toda palabra que sirva en cualquier sitio tiene que pasar las progresiones internas. Tampoco puede contener tres letras iguales en progresión. Al colocarla en los primeros $m$ lugares, la cuarta posición que sigue a esa terna nunca pasaría de $m+\lfloor(m-1)/2\rfloor \le44$. Quedan 920 y 220 palabras respectivamente, salvo nombres e inversión. De cada una se conserva [una colocación incompatible con ocho](../experiments/vetos28.txt.gz). Los dos programas descartan las 1140. Los tamaños superiores ya habían quedado excluidos por el apartado anterior.

## También se puede leer con otro paso

Se puede elegir **cualquier progresión** de la palabra de 28 y trasladar sus letras, en orden, a **cualquier progresión de la misma longitud** en $[79]$. Los dos pasos pueden ser distintos. La lista completa se elige para cada traslado. Esta afirmación implica el ejemplo anterior al leer la palabra entera.

1. Toda progresión de cuatro de las letras elegidas ya tenía tres colores en la palabra. Ninguna terna de posiciones igualmente espaciadas es monocroma. Si se usan cuatro colores o menos, se renombra dentro de $0,1,2,3$ y se aplica el [criterio de extensión con cuatro colores](prescripciones.md). El renombrado se puede completar a una permutación de las ocho etiquetas y deshacerlo después.
2. Para cinco colores, sean $i,j$ los inicios desde cero en la palabra y en el intervalo, y $h,d$ sus pasos positivos. Se retrocede simultáneamente $b=\min(\lfloor i/h\rfloor,\lfloor j/d\rfloor)$ saltos, y se prolonga todo lo que permitan los dos extremos derechos. El traslado original queda incluido en el nuevo y usa sus mismas letras. Los 93 519 pares que necesitan cinco colores se reducen así a 5533 traslados. Cada uno tiene un testigo de ocho comprobado sobre las 1001 filas. El [verificador](../experiments/traslados28.py) recorre los 1 760 092 pares de progresiones, contando un único paso en cada conjunto de un punto.

El máximo para esta propiedad reforzada también es 28, pues basta elegir la progresión de origen entera para exigir la propiedad del patrón fijo. Esto no resuelve el [caso libre con siete colores](../README.md).

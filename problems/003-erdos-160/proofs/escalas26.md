# Veintiséis términos con cinco colores

21 de diciembre de 2026 · [Reproducción](../experiments/README.md#progresiones-de-26-términos) · [Auditoría](../review/2026-12-21-escalas26.md) · [Fuentes](../literature.md#una-sola-progresión-de-26).

Una lista válida en $[n]$ da al menos tres colores a cada progresión aritmética de cuatro términos y paso positivo. Primero hay siete colores disponibles. Pedimos que **alguna** progresión de 26 lugares de paso $d$ reciba a lo sumo cinco colores distintos.

## Límite con siete

**Resultado asistido por ordenador.** Para $1\le d\le3$, existe tal lista si y solo si $25d<n\le66$. En particular, para $67\le n\le100$, cada progresión de 26 términos de cualquier lista válida con siete colores usa al menos seis. Un paso cuatro necesita 101 posiciones.

| Paso | Tamaños posibles | Clases en 66 | Comienzo de un ejemplo en 66 |
|---:|:---|---:|---:|
| 1 | 26 a 66 | 22 | 38 |
| 2 | 51 a 66 | 4 | 13 |
| 3 | Ninguno | 0 | |

Las clases son las de la lista completa salvo inversión y renombrado. En cada uno de los [26 representantes](../experiments/escalas26.txt) hay una sola progresión de 26 con cinco colores. Las líneas 1 y 23 son los ejemplos de la tabla.

~~~text
010213234552064041132613606434522032315564146605061145400151655326
010232400534462362611353152425466026641040115350416625125263244603
~~~

**Prueba.** La progresión que comienza en $a$ dentro de $[n]$ queda entera al recortar a un intervalo de tamaño $r$ para todo $25d<r\le n$. Se elige el comienzo $1+\min(a-1,n-r)$. La validez se conserva. Así los ejemplos prueban la existencia para los tamaños indicados y una exclusión concreta basta para todos los tamaños mayores del mismo paso.

Para el paso uno se enumeran las 22 clases de longitud 66. Ninguna permite añadir una cifra en alguno de sus extremos. Para el paso dos se parte de las 548 clases de longitud 63. Después de añadir un lugar de las dos formas posibles, probando cada color y volviendo a reducir por simetrías, quedan sucesivamente 106, 17, 4 y 0. En ambos casos toda lista más larga se habría obtenido de este modo, por recorte. Para el paso tres, la búsqueda ya es vacía en el mínimo geométrico de 76. [Dos recorridos](../review/2026-12-21-escalas26.md) verifican los tres puntos de partida.

## Fijar la progresión de antemano

En $[79]$ hay $54+29+4=87$ progresiones de longitud 26 y $63+47+31+15=156$ de longitud 17. Para cada una de las 243 ubicaciones, el mínimo de colores de la lista completa es **ocho** si se limita el número de colores de la progresión como indica la tabla. El mismo patrón funciona en todos los comienzos y pasos de su fila. La lista completa sí puede cambiar.

| Términos | Máximo de colores locales | Patrón | Datos |
|---:|---:|:---|:---|
| 17 | 4 | `00120132203013211` | [156 testigos](../experiments/patron17.txt) |
| 26 | 5 | `00120324233144311202441003` | [87 testigos](../experiments/patron26.txt) |

**Prueba.** Para siete colores se aplica el límite anterior y el de [17 términos](escalas17.md). La existencia con ocho se comprueba directamente mediante las listas y se ha demostrado en [Lean](../lean/Erdos160/Patrones.lean). En cada archivo, después del patrón, se recorre el paso de menor a mayor y para cada paso se aumenta el inicio desde uno hasta la última posición admisible, sin reflejar el patrón. Las mismas listas, recortadas por la derecha, prueban el mínimo ocho para **cada** ubicación de 26 en $[n]$ con $67\le n\le79$.

El caso de una sola clase módulo tres en 78 se obtiene poniendo $d=3$. Restringir la unión de dos clases a cinco colores es otra condición y se conoce un mínimo de nueve. Esta prueba deja abierto el mínimo en 79 sin exigir una progresión con pocos colores.

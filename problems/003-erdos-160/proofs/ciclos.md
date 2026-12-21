# Dos copias de un bloque y la coloración de un círculo

**Teorema asistido por ordenador.** Sea $1\le p\le79$. Es posible colorear los residuos módulo $p$ con a lo sumo siete colores, de forma que

$$c(a),\quad c(a+d),\quad c(a+2d),\quad c(a+3d)$$

usen al menos tres colores para todo $a$ y todo $d\not\equiv0\bmod p$, si y solo si **$p$ es impar y $p\le23$**. Se exige también la condición cuando el paso tiene orden dos o tres. En $p=1$ no hay pasos que comprobar.

Para las listas ordinarias de longitud a lo sumo 79 se deducen dos resultados.

- El mayor bloque que puede aparecer dos veces seguidas tiene longitud 23. Hay 506 particiones posibles en ese caso, todas equivalentes bajo transformaciones afines del círculo.
- **72 es la longitud máxima de una lista que contiene dos copias contiguas idénticas de un bloque de longitud al menos 6.** El umbral es [exacto](#el-umbral-exacto). Hay 58 clases en el máximo, salvo inversión y cambio de nombres. En particular una solución de 79 tendría que evitar todas esas repeticiones.

En esta nota las dos copias tienen exactamente los mismos colores. Permitir renombrar la segunda de manera independiente sería otra pregunta.

## Dos copias bastan para comprobar el círculo

Sea $w$ un bloque de $p$ colores, numerado desde 0. Si es válido en el círculo, $ww$ y $www$ son válidos en el intervalo. En tres copias, el mayor paso de una progresión de cuatro términos es $p-1$.

Recíprocamente, supongamos válida la lista $ww$. Elijamos $0\le a<p$ y $1\le d<p$. Si $a+3d<2p$, la progresión cabe directamente. En otro caso, tomamos en las dos copias el comienzo $b=a+3d-2p\ge0$ y el paso $p-d>0$. El último término es

$$b+3(p-d)=a+p\le2p-1.$$

Módulo $p$ obtenemos los mismos cuatro términos en orden inverso. Esto cubre todos los pasos, incluidos los no invertibles. Si $p$ es par, basta el paso $p/2$ para obtener una fila con dos colores como máximo.

## Los bloques que sí funcionan

Para evitar contar varias veces los nombres de los colores, se numeran en el orden en que aparecen. La última columna identifica además las particiones relacionadas por $x\mapsto ux+t$ con $\gcd(u,p)=1$. Esas transformaciones preservan todas las progresiones modulares de paso no nulo.

| $p$ | Particiones | Número de colores y cantidad | Órbitas afines |
|---:|---:|---|---:|
| 1 | 1 | 1 (1) | 1 |
| 3 | 1 | 3 (1) | 1 |
| 5 | 11 | 4 (10), 5 (1) | 2 |
| 7 | 78 | 4 (14), 5 (42), 6 (21), 7 (1) | 4 |
| 9 | 450 | 5 (54), 6 (234), 7 (162) | 11 |
| 11 | 8954 | 6 (2354), 7 (6600) | 87 |
| 13 | 48 698 | 6 (1768), 7 (46 930) | 324 |
| 15 | 13 080 | 7 (13 080) | 111 |
| 17 | 147 492 | 7 (147 492) | 543 |
| 19 | 259 540 | 7 (259 540) | 762 |
| 21 | 222 | 7 (222) | 4 |
| 23 | 506 | 7 (506) | 1 |

Para $p=23$ basta el siguiente representante.

~~~text
00120123451561425266343
~~~

El paso y el origen dan $22\cdot23=506$ posibilidades que, tras renombrar, son todas distintas. Las siete clases tienen tamaños $3,3,3,3,3,4,4$. Tres copias dan una lista válida de 69. Una cuarta copia ya empezaría con una fila monocroma de paso 23 en las posiciones 1, 24, 47 y 70.

El [recorrido directo](../experiments/dobles.cpp) usa todas las progresiones ordinarias de dos copias, reduce sus índices módulo $p$ y las comprueba cuando se conoce el último residuo necesario. En cada posición permite todos los nombres ya usados y, si procede, el siguiente nombre libre. Toda partición tiene una sola numeración de este tipo. Las 479 033 listas se han comparado una por una con la enumeración por clases que sigue.

## Cómo excluir los órdenes impares de 25 a 79

Una clase de color $A$ no puede ocupar tres puestos de una fila. Si una fila tiene tres residuos distintos, el primero y el cuarto coinciden y los tres residuos deben recibir colores distintos. Si tiene cuatro, hay que excluir cada terna monocroma. Una vez respetadas esas condiciones, el único fallo posible son dos parejas de colores iguales que se reparten la fila.

El [primer verificador](../experiments/ciclos.py) enumera todos los conjuntos admisibles de un color que contienen 0 y alcanzan un tamaño mínimo $m$. Al añadir un punto prohíbe sus parejas en las filas de tres residuos y los puntos que formarían una terna en las otras. Se recorre cada conjunto en orden creciente. Solo se corta una rama si con todos los puntos aún disponibles no se alcanzaría $m$. Toda clase no vacía se puede trasladar para que contenga 0.

Se exige que alguna clase alcance $k=\lceil p/7\rceil$ y se toma un representante afín por cada clase posible de ese tamaño o mayor. Para las demás se restituyen todas las imágenes por transformaciones afines. Los órdenes con al menos un representante son los siguientes. Para los otros 21 órdenes impares del intervalo ya es imposible elegir la primera clase.

| $p$ | $k$ | Conjuntos de tamaño al menos $k$ | Representantes |
|---:|---:|---:|---:|
| 25 | 4 | 1875 | 6 |
| 27 | 4 | 1215 | 4 |
| 35 | 5 | 14 070 | 21 |
| 37 | 6 | 222 | 1 |
| 39 | 6 | 468 | 2 |
| 41 | 6 | 6068 | 5 |
| 55 | 8 | 1100 | 1 |

A partir de cada una de las 40 primeras clases se prueban clases disjuntas y compatibles. Una pareja elegida elimina cualquier clase que contenga los otros dos puntos de una fila de cuatro residuos. Se memoizan las incompatibilidades por clase. Las clases posteriores a la primera se toman en un orden fijo de tamaño no creciente. Saltarse una clase impide volver a ella en la misma rama. Esta reducción solo elige el orden de los nombres restantes.

Se usa $m=k$ salvo en 25 y 37, donde se usa $m=k-1$. Si llevamos $b$ posiciones cubiertas y faltan $r$ clases, bastaría que $b+r(m-1)\ge p$ para dejar el caso **sin excluir**, permitiendo que todas las restantes sean pequeñas. Si no se alcanza esa desigualdad, hace falta otra clase de tamaño al menos $m$. Si la mayor disponible tiene tamaño $t$ con $b+rt<p$, esa rama es imposible. Ninguna de las 40 búsquedas llega a dejar un caso sin excluir.

En la tabla de 1 a 23 se usa $m=1$. Entonces la prueba enumera coberturas completas. Cada una se transforma por todas las aplicaciones afines y se renombra para recuperar todas las particiones.

## Contraste con SAT

El [segundo verificador](../experiments/contrastar-ciclos.py) recibe los representantes y comprueba su suficiencia sobre dos copias sin generar filas circulares.

1. Un indicador por residuo representa una clase que contiene 0 y tiene tamaño al menos $k$. Se prohíben todas las ternas incluidas en una progresión ordinaria de las dos copias. Se excluyen exactamente las imágenes de los representantes que contienen 0, mediante una cláusula que exige cambiar algún indicador. El modelo restante es insatisfacible en cada orden.
2. Para cada representante se fija el color 6 exactamente en su conjunto. El [modelo de colores](../experiments/modelo.py) exige la coincidencia entre copias y las filas ordinarias. Se ordenan los nombres 0 a 5 por primera aparición. Las 40 instancias son insatisfacibles. Para 21 y 23 se retiran antes las listas de las órbitas comprobadas y se verifica que no queda ninguna más.

La verificación SAT y la enumeración por clases son cálculos externos. No se usa un resultado del solver como axioma en Lean.

## Prolongar el bloque sin mantener el periodo

Para la cota inferior de 72 sirve la siguiente lista. Las posiciones 4 a 26 y 27 a 49 coinciden. En las 828 filas hay 533 con tres colores y 295 con cuatro.

~~~text
003165200121365332434624501652001213653324346245016520012136530243462631
~~~

Si una lista de longitud entre 73 y 79 contuviera un bloque doble de longitud individual $p\ge8$, el teorema circular dejaría $p\in\{9,11,13,15,17,19,21,23\}$. Cada bloque doble cabe dentro de alguna ventana de 73 que lo contiene entero. Basta probar las $37-p$ posiciones iniciales hasta el centro, pues invertir la ventana cambia el bloque por otro de la misma clasificación. Se prueban **todas** las particiones de la tabla, sin identificar aquí imágenes afines que podrían comportarse de forma distinta al extender.

| $p$ | Colocaciones probadas | Completaciones a 73 |
|---:|---:|---:|
| 9 | 12 600 | 0 |
| 11 | 232 804 | 0 |
| 13 | 1 168 752 | 0 |
| 15 | 287 760 | 0 |
| 17 | 2 949 840 | 0 |
| 19 | 4 671 720 | 0 |
| 21 | 3552 | 0 |
| 23 | 7084 | 0 |

El [control para 11 a 23](../experiments/dobles.py) prueba las 9 321 512 colocaciones con los dos [métodos de completación](plantillas.md). Uno recorre 73 puntos y el otro omite las seis posiciones finales de 79. Para [nueve cifras](../experiments/nueve.py) hay 450 particiones y 28 posiciones iniciales. En las **9 334 112** plantillas se permite elegir libremente todos los colores exteriores.

### Desigualdades que impone una pareja

En cada progresión, si dos cifras valen $x$, las otras dos deben ser distintas entre sí y distintas de $x$. Basta exigir esta regla a todas las parejas iguales. Si las cuatro cifras son distintas se cumple el objetivo directamente. Si hay una pareja igual, su regla proporciona al menos tres colores.

El [programa para nueve cifras](../experiments/desigualdades.cpp) guarda las posiciones ya fijadas de cada color. Al fijar una nueva posición de color $x$ visita las filas que comparte con una posición anterior de ese color. En cada pareja complementaria elimina $x$. Si una de las dos cifras queda fijada, elimina su valor del dominio de la otra. Si ambas siguen libres, recuerda la desigualdad hasta que se fije una. La cola procesa cada posición una sola vez por rama. Un dominio vacío prueba una contradicción en esa rama.

Cada fila puede guardar a lo sumo una desigualdad en una rama. Para guardarla tiene que haber exactamente dos posiciones fijas en la fila. Al fijar otra ya no se cumple ese requisito. De ahí que baste una pila por posición de longitud igual a su número de filas incidentes. Las pilas son compartidas por los descendientes, que solo escriben después del prefijo recibido. Al retroceder basta recuperar las longitudes y los dominios del padre.

Se ramifica en el primer dominio de tamaño mínimo mayor que uno. Los nombres todavía sin usar son intercambiables, porque todas las posiciones libres partían de la misma paleta y las únicas prohibiciones individuales proceden de colores ya fijados. Se prueban todos los nombres usados disponibles y uno nuevo si cabe. El [contraste por extremos](../experiments/independiente.cpp) recorre las filas incidentes sin guardar las desigualdades.

## El umbral exacto

**Teorema asistido por ordenador.** En una lista válida con siete colores, si dos bloques contiguos e idénticos tienen longitud individual $6\le p\le79$, la longitud total es a lo sumo 72. El umbral 6 es el menor que da esa conclusión. La cota es exacta.

El argumento anterior resuelve $p\ge8$. El paso $p/2$ elimina el caso par. Para siete, y para clasificar la igualdad en todos los tamaños, recortamos una ventana de **72** que contenga ambas copias. Siempre existe en listas de al menos 72, porque el resultado circular anterior deja solo periodos impares de 7 a 23. Cada ventana válida de 72 con esta propiedad se obtiene como sigue.

### Cómo cubrir las posiciones de las dos copias de siete

Sea $j$ el número de posiciones anteriores a las copias. El reflejo da $58-j$. Se puede suponer $0\le j\le29$. Escribimos $j=3q+r$ con $0\le r\le2$. Quitamos $r$ posiciones de la izquierda y $2-r$ de la derecha. Quedan 70 posiciones y el bloque doble empieza después de $3q$ cifras. El recorte no toca las dos copias porque $j\ge r$ y $58-j\ge 2-r$.

Por tanto basta ensayar diez desplazamientos $0,3,\ldots,27$ en 70. Para cada uno se prueban las 78 particiones del círculo de orden 7 y se dejan libres todos los puntos exteriores. El [recorrido completo](../experiments/dobles72.py) se reparte fijando también todas las posibilidades de las cuatro o cinco cifras siguientes. Esas cifras siempre caben. Al reconstruir desde cada lista se admiten las dos orientaciones y todos los colores en cada extremo. El paso a clases por renombrado y reflexión conserva las extensiones porque cada extensión de una lista se transporta por la misma transformación.

Quedan once clases en 72. Por ejemplo, la siguiente repite las posiciones 53 a 59 en 60 a 66. Sus 828 progresiones tienen tres colores en 568 casos y cuatro en los 260 restantes.

~~~text
001220341355644131565226302264406035431615562213622464030536403053122054
~~~

### Las 58 clases de longitud máxima

Para cada $p$ impar de 9 a 23, al reflejar una lista de 72 se cambia el comienzo $a$ numerado desde uno por $74-2p-a$. Se prueban las $37-p$ posiciones hasta el centro, con todas las particiones posibles y todos los colores en las posiciones restantes. La cuenta de plantillas coincide con la de 73 porque la última posición que hace falta probar sigue siendo $37-p$. Ahora se guardan las listas completas.

| Longitud individual | Clases con inversión y renombrado | Clases solo con renombrado |
|---:|---:|---:|
| 7 | 11 | 22 |
| 9 | 9 | 18 |
| 11, 13, 15, 17, 19, 21 | 0 | 0 |
| 23 | 38 | 76 |
| **Total** | **58** | **116** |

Son clases disjuntas. Se distinguen las 116 lecturas por las respuestas a las [40 comparaciones de igualdad](../lean/Erdos160/Dobles.lean) entre pares de posiciones. Se comprueba que las 58 listas cumplen todas las progresiones, contienen las copias indicadas y no admiten ninguno de los siete colores en ninguno de los extremos. Si una lista más larga contuviera un bloque doble de los considerados, alguna ventana de 72 que lo contiene se podría prolongar a un lado. Eso contradice la última comprobación. [Revisión y cobertura](../review/2026-12-21-dobles.md).

### Máximo por tamaño de bloque

Si el periodo individual $p$ está fijado de antemano, el máximo $M(p)$ se puede precisar. En esta tabla pedimos que haya dos copias contiguas de longitud $p$. No exigimos que todo el intervalo sea periódico, ni que $p$ sea un periodo mínimo.

| $p$ | 7 | 9 | 11 | 13 | 15 | 17 | 19 | 21 | 23 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $M(p)$ | 72 | 72 | 69 | 66 | 66 | 64 | 66 | 68 | 72 |
| Clases salvo renombrado | 22 | 18 | 4 | 8 | 10 | 38 | 150 | 32 | 76 |
| Además salvo inversión | 11 | 9 | 2 | 4 | 5 | 19 | 75 | 16 | 38 |

Para $p$ de 11 a 21 se procede como antes, esta vez en $m=M(p)$. Los comienzos posibles hasta el centro, numerados desde cero, van de 0 a $\lfloor m/2\rfloor-p$. Al reflejar se cambia $j$ por $m-2p-j$. Se enumeran todas las soluciones en las posiciones de la primera mitad, tras identificar nombres. Cada lista de la [tabla de testigos](../lean/Erdos160/Dobles.lean) se prolonga por uno y otro extremo con cada color. Ninguna prolongación sirve. Una lista más larga daría una ventana de $m$ que contiene ambas copias y admite una prolongación. Es imposible, así que las nueve cotas son exactas bajo la [comprobación de cobertura](../review/2026-12-21-dobles.md#los-seis-tamaños-intermedios).

Para distinguir las 358 lecturas se toman las 32 primeras y las 32 últimas cifras. Se codifica la longitud seguida de 40 bits de igualdad entre pares de estas cifras. Cada comparación se conserva por renombrado. Las 358 respuestas completas son distintas. Esto no es una afirmación de minimalidad del número de comparaciones.

### Por qué no se puede bajar a cinco

Las posiciones 32 a 36 y 37 a 41 de la siguiente lista son ambas `01233`. Tiene 73 posiciones y satisface las 852 progresiones. Por tanto, bajar el umbral a cinco o menos destruiría la cota de 72, aunque ningún periodo par sea posible.

~~~text
2263260141633245300514504052616012330123345425560446026061223116034235154
~~~

**Límite.** El teorema circular se ha comprobado solo hasta orden 79. No sabemos si hay una lista de siete colores para todo el intervalo de 79. [Reproducción](../experiments/README.md#círculos-y-bloques-dobles) · [Antecedentes](../literature.md#ventanas-y-periodos).

## Parte formal

En [Ciclos.lean](../lean/Erdos160/Ciclos.lean), `dosCopias` prueba la equivalencia para todo periodo positivo y todo tamaño de paleta. `tresCopias` da la construcción de tres copias. `desdeDoble` extrae el círculo de cualquier aparición en una lista ordinaria. `imposiblePar` excluye los periodos pares. `pequenos` verifica un ejemplo por cada uno de los doce órdenes posibles, incluido el caso de `existe23`. La prueba de `ejemplo72` también es incondicional.

`maximoCircular` y `clasificacionCircular` utilizan la hipótesis `ExclusionCircular` para los órdenes impares de 25 a 79. `maximoDoble` usa además `Exclusion73`, con los ocho tamaños impares de 9 a 23 y los comienzos hasta el centro. Lean justifica el recorte de la lista y la inversión que permite comprobar solo esos comienzos. La última conclusión vale de hecho para cualquier longitud si se especifica $8\le p\le79$. Ambas premisas dependen de la [comprobación externa](../review/2026-12-20-ciclos.md).

[Dobles.lean](../lean/Erdos160/Dobles.lean) contiene los nueve catálogos. `cinco`, `ejemplos`, `invariantes`, `distintas`, `alcanza` y `controles` comprueban sin hipótesis de búsqueda el contraejemplo en 73 y los testigos del máximo con sus distinciones y bloqueos. `maximo` y `umbral` usan `ExclusionCircular` y `Dobles.Catalogo`. Esta segunda premisa precisa que toda lista válida en $M(p)$ con el periodo impar correspondiente entre 7 y 23 es una de las de la tabla, con posible inversión y un cambio de nombres. Para la cota individual `porPeriodo` basta esta segunda premisa. La prueba formal reduce así el umbral exacto al [cálculo de cobertura](../review/2026-12-21-dobles.md). Esta vía es independiente de la premisa anterior `Exclusion73`.

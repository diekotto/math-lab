# Veinte ventanas distintas en 79

**Resultado asistido por ordenador.** En toda lista válida con siete colores y longitud de 75 a 79, las ventanas consecutivas de 60 posiciones son dos a dos distintas incluso si permitimos invertirlas y renombrar los colores. En particular una solución de 79 tendría 20 particiones distintas en esas ventanas. Lo mismo vale para ventanas más largas, recortando 60 términos correspondientes de cada una. La longitud inicial 75 es óptima. Una [lista simétrica de 74](reflexion.md#longitud-par) tiene sus ventanas inicial y final de 60 relacionadas por inversión y cambio de nombres.

Trabajamos en un intervalo ordinario. Las dos ventanas se solapan y sus comienzos distan $t$ con $1\le t\le19$. Numeramos su unión de 1 a $60+t$. El mismo cambio de nombres debe servir en las 60 posiciones. Se puede prolongar cualquier biyección entre los colores usados a una permutación $s$ de los siete colores.

## Mismo sentido

Si las ventanas se corresponden en el mismo sentido, $c(i+t)=s(c(i))$ para $1\le i\le60$. Bastan $s$ y los primeros $t$ colores para determinar toda la unión. Al renombrar la lista se conjuga $s$, por lo que basta una permutación por tipo de ciclos. En [el enumerador](../experiments/desplazamientos.cpp) se generan las $7!$ permutaciones y se conserva la primera de cada uno de los quince tipos.

Se prueban los siete colores para el primer término de cada clase módulo $t$. El resto de la clase queda fijado por la igualdad. Toda fila se comprueba al fijar su última clase, incluso si hay dos o más términos en la misma. Una fila falla si y solo si hay dos o más parejas de términos con colores iguales entre las seis posibles. En efecto, dos de esas parejas o son disjuntas o forman una terna de un color. No hay más podas.

Solo en $t=3$ aparece una unión válida. Por ejemplo, se puede repetir tres veces la lista de 21 cifras siguiente.

~~~text
002113224335446550661
~~~

La falta de extensión se prueba para **todas** las listas de ese caso. Si el primer color tuviera un ciclo de longitud $r\le6$, la fila de comienzo 1 y paso $3r$ cabría en los 63 términos y sería monocroma. Por tanto $s$ es un ciclo de siete y toda la unión tiene periodo 21. A su derecha se encontrarían los tres términos iguales 1, 22 y 43 antes del nuevo punto 64. A su izquierda serían 21, 42 y 63 después del nuevo punto 0. Ninguno de los dos vecinos puede existir. El intervalo que contiene ambas ventanas tiene al menos 75 posiciones, lo que descarta el caso.

## En sentido inverso

La reflexión $\rho(i)=61+t-i$ intercambia las ventanas. Suponemos $c(\rho(i))=s(c(i))$ en la primera. En la intersección se puede aplicar dos veces, de modo que $s^2$ fija cada color usado allí.

La intersección tiene $60-t\ge41$ términos consecutivos. Con cuatro colores el máximo es 22. El [control](../experiments/ventanas60.mjs) lo verifica recorriendo prefijos, probando para cada posición los colores usados y un color nuevo si queda alguno. Solo se descartan filas terminadas. Por tanto hay al menos cinco colores en la intersección. Un ciclo de longitud mayor que dos en $s$ necesitaría al menos tres colores no fijados por $s^2$. No los hay. Al ser $s$ involutiva, la reflexión se cumple también en la segunda ventana y toda la unión es simétrica.

Si la unión tiene longitud impar, contiene un bloque central simétrico de 61 términos. Si tiene longitud par contiene uno de 62. Los términos exteriores al bloque pueden tomar cualquier color sujeto a las progresiones ordinarias. Se obtienen las siguientes cantidades.

| Longitud central | Un intercambio | Dos | Tres | Mayor longitud al prolongar |
|---:|---:|---:|---:|---:|
| 61 | 0 | 7008 | 6461 | 71 |
| 62 | 0 | 482 608 | 587 191 | 74 |

Con cero intercambios se contradice la regla en los cuatro puntos centrales para longitud par y en los desplazamientos $-3,-1,1,3$ para longitud impar. Para el resto se comparan las particiones completas de [dos](../experiments/reflexion.cpp) [enumeradores](../experiments/contrastar-afines.cpp) tras renombrar por orden de aparición. Uno usa dominios por posición y el otro por órbita. La involución en índices desde cero es $x\mapsto(n-1)x+n-1\bmod n$. La reducción de nombres y el color central siguen el [argumento de reflexión](reflexion.md#qué-simetría-se-exige).

Para prolongar una partición se añaden primero de cero a tantos términos como sea posible a la derecha y después a la izquierda. Se prueban los siete colores y todas las progresiones nuevas. El orden basta porque quitar un extremo de una lista válida conserva la validez. Se llega a cada lista con su bloque marcado por un solo recorrido. Al superar la longitud 74 se habría encontrado un contraejemplo a este paso.

| Bloque | +0 | +1 | +2 | +3 | +4 | +5 | +6 | +7 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 61 | 13 469 | 4994 | 5035 | 2334 | 2165 | 1048 | 580 | 28 |
| 62 | 1 069 799 | 661 376 | 569 145 | 261 700 | 226 840 | 78 712 | 54 208 | 19 384 |

| Bloque | +8 | +9 | +10 | +11 | +12 | +13 |
|---:|---:|---:|---:|---:|---:|---:|
| 61 | 18 | 6 | 3 | 0 | 0 | 0 |
| 62 | 9396 | 2980 | 1680 | 182 | 88 | 0 |

Los recuentos se refieren a extensiones con bloque marcado. No tienen por qué contar particiones distintas de la lista extendida. Los dos ceros finales necesarios descartan el caso inverso.

## Alcance

La prueba funciona con ventanas idénticas como particiones, reflejadas o no. No limita la distancia a otra lista ni resuelve la existencia en 79. Tampoco determina la menor longitud de ventana que distingue todos los comienzos. [Reproducción](../experiments/README.md#ventanas-de-60) · [Antecedentes](../literature.md#ventanas-y-periodos).

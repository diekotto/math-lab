# Diecinueve términos con cuatro colores

Consideramos progresiones de cuatro términos de paso entero positivo y exigimos al menos tres colores en cada una. En un intervalo de longitud $n$ marcamos otras 19 posiciones

$$P(a,d)=\{a,a+d,\ldots,a+18d\},\qquad 1\le a,\quad 1\le d,\quad a+18d\le n.$$

Una lista puede depender de la progresión marcada. El requisito adicional de este apartado es que $P(a,d)$ solo use **cuatro colores como máximo**.

## Qué se puede prolongar en 79

Sea $p_0,\dots,p_{18}$ una precoloración de $P(a,d)$ en $[79]$ con etiquetas de 0 a 3. Admite una prolongación a todo el intervalo con ocho colores si y solo si cumple estas dos condiciones.

1. Toda progresión de cuatro términos entre los índices de 0 a 18 utiliza al menos tres etiquetas.
2. Si $p_i=p_{i+h}=p_{i+2h}$, con $h>0$ e $i+2h\le 18$, entonces
   $$a+id\le hd,\qquad 79<a+(i+3h)d.$$

Equivale a poder prolongarla con cualquier número de colores suficientemente grande. Cuando las dos condiciones se cumplen, **el mínimo es ocho**, sujeto a las exclusiones externas de siete que se detallan más abajo. El caso libre de la partida no prescribe $P(a,d)$.

La primera condición es necesaria por restricción. Para la segunda, una cifra antes o después de la terna del mismo color en su progresión formaría una fila con a lo sumo dos colores. Por ello ambas posibles prolongaciones deben caer fuera de $[79]$. Recíprocamente, con colores sin límite basta asignar uno distinto y nuevo a cada posición libre. Si una fila contiene tres puntos marcados, dos de ellos serán consecutivos en la fila. El paso será múltiplo de $d$. La cuarta posición, si es interior, también será marcada. Si está fuera de $P(a,d)$, el único peligro es la terna del mismo color que excluye la segunda condición.

**Ocho bastan.** Tenemos un [certificado explícito](../experiments/escalas79.txt.gz) que asigna una lista completa de 79 a cada patrón admisible hasta simetrías. Hay 431 palabras de 19 términos que cumplen la primera condición, si se renombran por orden de aparición. Se generan de izquierda a derecha usando cualquiera de los colores ya presentes o el primero de los nuevos, hasta cuatro. Tras añadir una cifra se comprueban exactamente las filas que acaban en ella. Por inducción se obtiene cada partición válida una sola vez. Después se comprueban las ternas de la segunda condición para cada ubicación.

| Paso | Ubicaciones | Patrones con ubicación antes de reflejar | Representantes |
|---:|---:|---:|---:|
| 1 | 61 | 366 | 183 |
| 2 | 43 | 258 | 129 |
| 3 | 25 | 512 | 256 |
| 4 | 7 | 2399 | 1200 |
| Total | 136 | 3535 | 1768 |

La reflexión se aplica a la plantilla entera con sus posiciones libres. Permutar las etiquetas usadas en la progresión siempre permite completar la permutación sobre los ocho nombres. Las dos transformaciones conservan la validez. En el [control de las extensiones](../experiments/escalas.py) se lee una lista por representante y se comprueban las 19 cifras prescritas, la longitud, los colores y las 1001 filas. Hay un único patrón con ubicación invariante al reflejar y renombrar.

En particular, se puede imponer la **misma** palabra

~~~text
0012321103312003231
~~~

en cualquiera de las 136 ubicaciones. Cumple las filas internas y no tiene ternas igualmente espaciadas del mismo color. La lista completa sí puede cambiar de una ubicación a otra.

## Límites con siete colores

| Paso | Longitud máxima del intervalo | Clases que la alcanzan | Una posición inicial posible |
|---:|---:|---:|---:|
| 1 | 67 | 18 | 44 |
| 2 | 58 | 17 | 20 |
| 3 | 70 | 4 | 8 |
| 4 | Imposible desde el primer tamaño, 73 | 0 | — |

El límite de 67 es un [resultado previo](../literature.md#progresiones-marcadas-de-19-términos). Los pasos mayores de cuatro no caben en 79. Para los tres primeros pasos sirven, en el orden de la tabla, los ejemplos

~~~text
0102234452165301303545611060241633244524525003161361310036610642524
0012133455136005450136224131640626025452311432016264564650
0012134526511436300624340551655401432362600343551656421405323613262060
~~~

**Por qué basta comprobar un tamaño por paso.** Si una progresión marcada cabe en un intervalo de longitud $n$ y $18d+1\le m\le n$, se puede elegir un subintervalo de longitud $m$ que la contenga. Basta quitar por la izquierda $\min(a-1,n-m)$ posiciones y por la derecha las restantes. Restringir conserva las condiciones. Por tanto, para los cuatro pasos basta descartar listas de longitud 68, 59, 71 y 73, respectivamente.

**Cómputo.** Los [dos programas de extensión](../review/2026-12-21-escalas.md) toman las plantillas que pasan las dos pruebas en el intervalo correspondiente. Fijan solo las 19 posiciones y dejan a las demás cualquier color de 0 a 6. Cuando dos posiciones de una fila tienen el mismo color, las otras dos deben evitarlo y ser distintas entre sí. Esta condición para todas las parejas es equivalente a exigir tres colores. La [justificación del recorrido por dominios](plantillas.md#comprobación-por-dominios) también vale al cambiar la longitud. En particular, los nombres sin usar se pueden intercambiar. El contraste compara las clases con sus multiplicidades. Los dos recorridos agotan las 216 plantillas de longitud 73 sin encontrar una prolongación. Las salidas de 67, 58 y 70 tienen una sola progresión marcada del paso correspondiente y ninguna está repetida tras identificar reflejos y renombrados.

Estas restricciones se aplican si en el intervalo aparecen *cualesquiera* cuatro colores o menos sobre la progresión, incluso si se permitía decidir los colores en el resto del intervalo de manera conjunta. Se sigue que en una hipotética solución de 79 con siete colores **todas las progresiones de 19 términos tendrían cinco colores o más**.

## Prueba formal

[EscalasDatos](../lean/Erdos160/EscalasDatos.lean) comprueba un catálogo más explícito que la tabla comprimida. Genera en Lean los 144 prefijos normalizados de siete cifras y todas sus prolongaciones válidas en 19. Comprueba los dos sentidos de cada colocación, incluidas las que se relacionan por reflexión, y verifica las 3535 listas de ocho colores con las máscaras de diferencias de [Mascaras](../lean/Erdos160/Mascaras.lean).

En [Escalas](../lean/Erdos160/Escalas.lean), las posiciones del intervalo van desde uno y los índices de $p$ desde cero. El teorema `locales` prueba la equivalencia para ocho colores, sin usar premisas externas de enumeración. `mismaPalabra` impone la palabra concreta en cualquier posición y paso. `alcanzadas` verifica los tres ejemplos de siete. `cotas` y `exacta` toman como premisa explícita `Cortes`, las cuatro exclusiones de la tabla. El resto de la clasificación de las listas maximales se comprueba por los programas externos.

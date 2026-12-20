# Tres apariciones de cada color en todo tramo de 71

**Resultado asistido por ordenador.** En toda lista de siete colores de longitud al menos 71 que da tres o más colores en cada progresión aritmética de cuatro términos y paso positivo, cada tramo de 71 contiene al menos tres veces cada color. Hay listas válidas de 78. El caso libre de 79 sigue sin decidir. Desconocemos la longitud mínima que fuerza tres apariciones.

Exponemos primero el cálculo para 79 y luego cómo se reutiliza para llegar a 73 y a 71.

## Cuatro recortes

Basta restringirse a 79 posiciones. Por [la clasificación del hueco y del color solitario](ausencias.md), cada tramo de 59 contiene cada color dos o más veces. Si un color aparece exactamente dos veces, ambas posiciones $p<q$ pertenecen a los tramos inicial y final de 59. Por tanto

$$21\le p<q\le59,\qquad 1\le d=q-p\le38.$$

Podemos invertir la lista para que $p-1\ge79-q$. Esto implica $2p+d\ge80$. Para un intervalo de distancias $l\le d\le u$, definimos

$$t=1+\lfloor(79-u)/2\rfloor,\qquad n=t+l+20.$$

Se cumple $p\ge t$. Tomamos las $n$ cifras desde $p-t+1$. La primera marca queda en $t$ y la segunda en $t+d$. En los cuatro casos $u-l\le20$, luego ambas están en el recorte. Su extremo derecho original es $p+l+20\le q+20\le79$. Toda pareja admisible produce uno de los recortes de la tabla. Este argumento también cubre los empates entre márgenes.

| Distancia | Longitud $n$ | Primera marca $t$ | Segunda marca | Bloque inicial de once | Listas del recorte | Primera longitud vacía |
|---|---:|---:|---|---|---:|---:|
| 1 a 8 | 57 | 36 | 37 a 44 | 12 a 22 | 48 501 | 62 |
| 9 a 18 | 60 | 31 | 40 a 49 | 13 a 23 | 127 | 62 |
| 19 a 26 | 66 | 27 | 46 a 53 | 16 a 26 | 0 | 66 |
| 27 a 38 | 68 | 21 | 48 a 59 | 29 a 39 | 0 | 68 |

## Enumeración

Damos el nombre 6 al color que se usa dos veces. El bloque de once posiciones de la tabla no contiene ninguna de sus dos marcas. Debe ser por sí mismo una lista válida con la paleta de 0 a 5. Hay 82 101 posibilidades al distinguir las dos orientaciones y numerar las cifras en orden de primera aparición. La segunda marca se determina durante la exploración. Al asignarla, el nombre 6 deja de estar disponible.

Una fila que contiene dos cifras iguales exige que las otras dos sean distintas entre sí y eviten esa cifra. Esta es toda la condición, pues sin dos iguales la fila ya cumple la regla. El primer programa mantiene estas desigualdades entre las posiciones que faltan. Cada vez que una posición tiene una sola opción la propaga.

La exploración permite cualquier elección de las cifras ordinarias ya asignadas. Entre las que no han aparecido basta explorar un solo nombre nuevo, porque los dominios y las condiciones no los distinguen. La marca 6 está fijada desde el principio. En las hojas se exige exactamente una segunda aparición.

## Por qué bastan cinco ampliaciones

A partir de cada lista se prueban los dos sentidos y los seis colores ordinarios para la cifra que se añade al final. Las únicas filas por comprobar son las que terminan en la cifra nueva. Se identifica una lista con su inversa y se normalizan los seis nombres, conservando el 6. Ambas operaciones preservan todas las extensiones admisibles.

| Recorte | 57 | 58 | 59 | 60 | 61 | 62 |
|---|---:|---:|---:|---:|---:|---:|
| Distancia 1 a 8 | 48 501 | 15 548 | 2975 | 278 | 24 | 0 |
| Distancia 9 a 18 | | | | 127 | 2 | 0 |

Si una lista mayor contuviera un recorte, podríamos quitar una cifra exterior al recorte cada vez hasta recuperarlo. Ninguna de las cifras eliminadas sería 6. La sucesión inversa figura entre las ampliaciones probadas. Como los recortes desaparecen a más tardar en longitud 68, la lista supuesta no existe.

Las afirmaciones de las tablas se limitan a las plantillas y sus prolongaciones. No se afirma que cualquier lista válida de 68 posiciones use tres veces cada color. El paso a 79 utiliza los márgenes de partida.

## Si permitimos repetir el color fuera del recorte

También se puede añadir cualquiera de los siete colores y olvidar cuál era el especial. Es una pregunta distinta. Basta que la lista contenga **alguno** de los recortes de la primera tabla en uno u otro sentido, aunque fuera de él el mismo color vuelva a aparecer.

| Distancia | 57 | 58 | 59 | 60 | 61 | 62 | 63 | 64 | 65 | 66 | 67 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 a 8 | 48 501 | 57 306 | 50 009 | 29 676 | 10 509 | 3109 | 652 | 164 | 55 | 5 | 0 |
| 9 a 18 | | | | 127 | 112 | 64 | 1 | 0 | 0 | 0 | 0 |

La tabla cuenta las clases salvo inversión y renombrado. Las siguientes listas prueban que se alcanzan 66 y 63, respectivamente.

```text
032316256264511361452544322535635661024134045622166342651343002100
011234503446203552356462024043630155635326210640344025352456063
```

En la primera, desde la posición 2 hasta la 58, el color 0 aparece solo en los lugares relativos 36 y 42. En la segunda, desde la 4 hasta la 63, el color 1 aparece solo en los lugares relativos 31 y 41. Ambas vuelven a usar el color fuera del recorte. Estas dos cotas exactas descansan en los cálculos externos.

## De 79 a 73

Si el color solo aparece dos veces en 73, las dos posiciones $p<q$ están a la vez en los tramos inicial y final de 59. Por tanto $15\le p<q\le59$. De las $\binom{45}{2}=990$ parejas posibles basta considerar las orientadas con $p+q\ge74$, invirtiendo la lista si es necesario.

Para que una plantilla de distancia de $l$ a $u$, primera marca en $t$ y longitud $n$ sirva para la pareja $p,q$, basta que

$$l\le q-p\le u,\qquad t\le p,\qquad p+n\le73+t.$$

En efecto, el intervalo de $p-t+1$ a $p-t+n$ contiene las dos marcas, pues $t+u\le n$. Se combinan los cuatro recortes anteriores con los cinco siguientes. Cada entrada de la penúltima columna corresponde a una longitud consecutiva desde $n$, sin permitir una tercera marca.

| Distancia | Primera marca $t$ | Longitud $n$ | Segunda marca | Clases al ampliar | Primera longitud vacía |
|---|---:|---:|---|---|---:|
| 1 a 14 | 45 | 60 | 46 a 59 | 0 | 60 |
| 4 a 8 | 33 | 60 | 37 a 41 | 164, 55, 0 | 62 |
| 14 a 24 | 28 | 61 | 42 a 52 | 2, 1, 0 | 63 |
| 22 a 32 | 24 | 65 | 46 a 56 | 0 | 65 |
| 34 a 44 | 15 | 67 | 49 a 59 | 0 | 67 |

Las nueve opciones cubren las 990 parejas tras orientarlas. Esto se puede comprobar sustituyendo cada pareja en las tres desigualdades. Lean también comprueba la disyunción por aritmética entera. Un mismo par puede servir para varios recortes y basta uno. Por ejemplo, con $p=28,q=46$ tomamos la plantilla de distancia de 14 a 24, que empieza en el primer lugar de la lista. Su ampliación de longitud 63 ya es imposible. Como todas las longitudes vacías son a lo sumo 73, no puede haber exactamente dos usos del color. La posibilidad de menos usos ya estaba excluida por los tramos de 59. La restricción a un tramo conserva todas las progresiones interiores, luego el resultado vale en cualquier intervalo mayor.

## De 73 a 71

En una lista válida de 71 cada tramo de 53 tiene **dos apariciones de cada color** como mínimo, por el [resultado de las listas solitarias](solitarias.md). Si un color aparece solo dos veces en 71, sus posiciones $p<q$ se encuentran en la intersección de los tramos inicial y final de 53. Así

$$19\le p<q\le53.$$

Hay $\binom{35}{2}=595$ parejas. La inversión $(p,q)\mapsto(72-q,72-p)$ fija 17. Orientando la lista para que $p+q\ge72$ quedan 306 parejas incluidas las fijas.

Un recorte de longitud $n$ y primera marca $t$ se inicia en $p-t+1$. Cabe cuando $t\le p$ y $p+n\le71+t$. La distancia $q-p$ debe pertenecer al intervalo ensayado. Si la primera longitud vacía es mayor que $n$ y a lo sumo 71, podemos ampliar el recorte por ambos lados hasta esa longitud sin volver a usar la marca. Las nueve exclusiones anteriores cubren 292 de las 306 parejas. Las otras 14 se agrupan así.

| Distancia | $n$ | $t$ | Parejas originales $(p,q)$ |
|---|---:|---:|---|
| 32 a 33 | 71 | 20 | (20, 52), (20, 53) |
| 26 | 71 | 23 | (23, 49) |
| 20 a 21 | 71 | 26 | (26, 46), (26, 47) |
| 18 | 71 | 27 | (27, 45) |
| 12 a 13 | 71 | 30 | (30, 42), (30, 43) |
| 8 | 71 | 32 | (32, 40) |
| 2 a 3 | 71 | 35 | (35, 37), (35, 38) |
| 9 a 10 | 70 | 43 | (43, 52), (43, 53), (44, 53) |

En la última fila se toman las primeras 70 posiciones si $p=43$ y las últimas 70 si $p=44$. Las ocho plantillas tienen [cero listas desde el recorte inicial](../review/2026-12-20-dos-marcas.md#las-ocho-plantillas-para-71). Se descarta el caso de dos apariciones. Al restringir cualquier lista más larga a un tramo de 71 se obtiene el resultado anunciado.

## Al permitir otra aparición

Si podemos volver a usar la marca por fuera, las dos plantillas nuevas no vacías se pueden extender hasta **64 y 63** respectivamente. Las cantidades por longitud son 164, 175, 67, 17, 4, 0 y 2, 3, 2, 0. Dos ejemplos máximos son

```text
0025344122652633545112665446316233011245406554262463531541332100
001233454262364421552166536310142342251536526630344611425125153
```

En ambos tomamos el tramo que empieza en 3. En las siguientes 60 posiciones de la primera lista, contando desde ese 3, los ceros están en 33 y 40. En las 61 de la segunda están en 28 y 46. Las ampliaciones libres se usaron como contraste y no son necesarias para el argumento de 73.

## Prueba formal

[DosMarcas.tresEn79](../lean/Erdos160/DosMarcas.lean) deduce el resultado desde el enunciado de las progresiones. Usa las dos premisas externas de [Ausencias](../lean/Erdos160/Ausencias.lean) y la conjunción de las cuatro exclusiones de esta página. Cada exclusión se refiere a cualquier lista de la primera longitud vacía, con el recorte en cualquier posición y con cualquier nombre para el color especial. La formalización no supone que las marcas sean las dos primeras cifras de la lista ni que sus distancias estén orientadas antes de invertir.

[DosMarcas.tresEn73](../lean/Erdos160/DosMarcas.lean) añade las cinco premisas de los recortes de 73 y deduce el resultado para cada tramo en cualquier lista de longitud suficiente. Ni las cuatro exclusiones iniciales ni las cinco adicionales están demostradas en Lean.

[DosMarcas.tresEn71](../lean/Erdos160/DosMarcas.lean) utiliza las nueve exclusiones anteriores y las ocho de `Recortes71`. Para la reducción inicial utiliza [la hipótesis `Solitarias.Catalogo`](solitarias.md#por-qué-basta-estudiar-una-aparición). Lean comprueba que las 17 plantillas cubren las parejas orientadas y deduce el resultado de las hipótesis. Quedan fuera del núcleo las enumeraciones que establecen esas hipótesis.

[Controles y alcance](../review/2026-12-20-dos-marcas.md) · [Reproducción](../experiments/README.md#un-color-con-dos-apariciones)

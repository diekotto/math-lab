# Tres apariciones de cada color en 79

**Resultado asistido por ordenador.** En toda lista de siete colores de longitud al menos 79 que da tres o más colores en cada progresión aritmética de cuatro términos y paso positivo, cada tramo de 79 contiene al menos tres veces cada color. La afirmación es condicional a que exista tal lista. En particular sigue siendo posible que el máximo con siete colores sea 78.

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

## Prueba formal

[DosMarcas.tresEn79](../lean/Erdos160/DosMarcas.lean) deduce el resultado desde el enunciado de las progresiones. Usa las dos premisas externas de [Ausencias](../lean/Erdos160/Ausencias.lean) y la conjunción de las cuatro exclusiones de esta página. Cada exclusión se refiere a cualquier lista de la primera longitud vacía, con el recorte en cualquier posición y con cualquier nombre para el color especial. La formalización no supone que las marcas sean las dos primeras cifras de la lista ni que sus distancias estén orientadas antes de invertir.

[Controles y alcance](../review/2026-12-20-dos-marcas.md) · [Reproducción](../experiments/README.md#un-color-con-dos-apariciones)

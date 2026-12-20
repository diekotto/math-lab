# Un color solitario en cualquier posición de un tramo de 53

**Resultado asistido por ordenador.** En una lista de siete colores que tenga al menos tres colores en cada progresión aritmética de cuatro términos, supongamos que en algún tramo de 53 posiciones consecutivas un color aparece a lo sumo una vez. La mayor longitud posible de la lista completa es **65**. Hay exactamente cuatro listas máximas salvo inversión y cambio de nombres.

En particular, **si la lista tiene 66 posiciones o más, cada tramo de 53 contiene al menos dos veces cada uno de los siete colores**. En una solución de 79, esto daría 27 tramos de 53 sujetos a esta condición. La lista puede emplear la misma cifra tantas veces como se desee fuera del tramo estudiado, siempre respetando las progresiones.

## Los cuatro ejemplos máximos

```text
00123245346163134245662531214014565431635322612416441250024350601
01023425216603013465634010425510503631164364346501044156350306632
01023452516603013462634010452210203631164364346201044126320306635
01223134124566353426162162551213435440635361242615313225040614350
```

| Lista | Tramo de 53 | Posición en el tramo | Color | Posición en la lista |
|---|---|---:|---:|---:|
| 1 | 3 a 55 | 28 | 0 | 30 |
| 2 | 11 a 63 | 18 | 2 | 28 |
| 3 | 11 a 63 | 18 | 5 | 28 |
| 4 | 3 a 55 | 36 | 0 | 38 |

Las últimas tres son [las que ya se obtenían fijando la posición 36](marca.md) o su reflejada, la 18. La primera no tiene un tramo con el color solitario en 18 o 36. Los inicios de **todos** los tramos con un color solitario son, respectivamente, 3, de 10 a 12, de 10 a 12 y de 2 a 4.

Se distinguen sin usar los nombres de los colores. Escribir un uno si las posiciones tienen el mismo color y cero si difieren, para los pares $(1,38),(4,30),(11,62),(1,65)$. Leyendo cada lista y luego su inversa se obtienen

```text
0000  1000     0010  1100     0110  1110     1111  0111
```

Los ocho resultados son diferentes. Un renombrado conserva las cuatro comparaciones.

## Tres preguntas adaptativas o cuatro fijas

Nos dan la partición de 65 posiciones en uno de los ocho sentidos anteriores. Solo podemos consultar si dos posiciones llevan el mismo color. Se trata de reconocer la partición orientada, sin recuperar los nombres. Cada respuesta da un bit. Dos consultas dan a lo sumo cuatro respuestas completas, así que necesitamos al menos tres. Bastan las siguientes.

1. Comparar 1 con 38.
2. Si son distintos, comparar 1 con 3 y luego 4 con 8.
3. Si son iguales, comparar 5 con 65 y luego 11 con 62.

En el orden de antes las respuestas son

```text
000  100     010  110     011  111     101  001
```

Para tres consultas fijas necesitaríamos usar exactamente una vez cada cadena de tres bits. Por tanto, en cada consulta tendría que haber cuatro respuestas afirmativas entre las ocho lecturas. El recuento de las $\binom{65}{2}=2080$ comparaciones da solo cuatro patrones de ese tipo, leyendo las respuestas en el orden anterior.

| Respuestas | Parejas |
|---|---:|
| 01010110 | 41 |
| 10010110 | 25 |
| 01101001 | 25 |
| 10101001 | 41 |

En todas ellas las posiciones tercera y quinta del patrón coinciden. No hay forma de separar las listas 2 y 3 en sentido directo con tres consultas fijadas de antemano. Las cuatro mostradas en la sección anterior alcanzan el mínimo.

El argumento de las preguntas vale para los ocho ejemplos por sí solos. Para extenderlo a todas las listas máximas con la condición del tramo se utiliza la clasificación. Todas contienen los siete colores. En consecuencia hay $8\cdot7!=40\,320$ listas máximas si importan los nombres y el orden.

## Cómo se cubren todos los casos

Estudiamos primero el caso en que el color aparece exactamente una vez. Elegimos un tramo que lo atestigüe, orientamos la lista para que la posición de esa aparición en el tramo sea al menos 27 y le damos el nombre 6. En el empate central son admisibles ambos sentidos.

En las posiciones 1 a 26 del tramo se usan como mucho seis colores. En particular, el bloque de posiciones de 13 a 23 es una lista válida de once posiciones con seis colores disponibles. Renombramos por orden de primera aparición en ese bloque. Hay 82 101 posibilidades orientadas, incluidas las que dejan colores sin usar. El nombre 6 se mantiene separado incluso antes de haber aparecido. Solo se puede asignar una vez, en una de las posiciones 27 a 53. El [segundo programa](../experiments/auditar.cpp) parte del bloque 14 a 24 y hace la comprobación de cada fila a partir de sus extremos.

El catálogo con el color especial designado tiene 1 195 625 listas, agrupadas por posición relativa de la marca como sigue.

| Posición | Listas | Posición | Listas | Posición | Listas |
|---:|---:|---:|---:|---:|---:|
| 27 | 108 636 | 36 | 57 682 | 45 | 1851 |
| 28 | 106 014 | 37 | 47 363 | 46 | 3676 |
| 29 | 133 283 | 38 | 28 673 | 47 | 1980 |
| 30 | 110 086 | 39 | 15 754 | 48 | 904 |
| 31 | 149 730 | 40 | 13 190 | 49 | 620 |
| 32 | 104 717 | 41 | 8999 | 50 | 574 |
| 33 | 85 547 | 42 | 4240 | 51 | 562 |
| 34 | 80 988 | 43 | 6914 | 52 | 997 |
| 35 | 119 152 | 44 | 3202 | 53 | 291 |

Ahora olvidamos qué color era el especial. Basta que la lista admita **algún** tramo como el descrito y seguiremos conservándolo al añadir una cifra por un extremo. Si elegimos un representante distinto por inversión o cambio de nombres, cualquier prolongación sigue estando representada porque se prueban ambos extremos y los siete colores. Se pueden identificar así duplicados sin conservar la historia de la ampliación. El recuento en 53 disminuye únicamente por la inversión de las marcas centrales. De las 108 636 listas con marca en 27, hay 50 que coinciden con su inversa salvo nombres. Las restantes se emparejan. Por eso se descuentan $(108\,636-50)/2=54\,293$.

**Otra propiedad en longitud 53.** Con una marca solitaria los otros seis colores aparecen al menos cuatro veces cada uno. Al contar el mínimo de sus seis frecuencias antes de identificar las inversiones centrales, para los valores de 4 a 8 resultan respectivamente 2, 510, 38 508, 527 334 y 629 271 listas. Este recuento también explica por qué nunca contamos dos veces designando marcas distintas.

Solo estas dos formas alcanzan cuatro, salvo simetrías. La marca está en 32 y el color 5 aparece en 17, 18, 25 y 31.

```text
01201312334034245512011253034456441220123130012423340
01201312334034245512011253034456441220123130012423440
```

## Ampliaciones por ambos extremos

| Longitud | Clases | Longitud | Clases |
|---:|---:|---:|---:|
| 53 | 1 141 332 | 60 | 23 999 |
| 54 | 1 502 405 | 61 | 7551 |
| 55 | 1 380 214 | 62 | 2460 |
| 56 | 827 387 | 63 | 635 |
| 57 | 461 721 | 64 | 103 |
| 58 | 172 327 | 65 | 4 |
| 59 | 64 562 | 66 | 0 |

Al prolongar por la derecha solo comprobamos progresiones cuyo último término sea el nuevo. La inversión cubre las ampliaciones por la izquierda. Recíprocamente, toda lista válida con un tramo así se obtiene borrando primero los puntos externos hasta recuperar ese tramo y deshaciendo las eliminaciones en orden inverso. De haber una lista de longitud mayor que 66, también la habría de 66 conservando el tramo. El último nivel vacío da la cota superior.

## Por qué basta estudiar una aparición

Para el máximo y la clasificación en 65 podemos eliminar la dependencia del cálculo con seis colores. Supongamos que en longitud $N\ge65$ hay un tramo de 53 sin el color $z$.

- Si $z$ aparece fuera, deslicemos el tramo de uno en uno hacia una posición de ese color. El primer tramo que lo contiene tiene exactamente una copia, porque en un paso solo entra una posición. La clasificación con una copia y la imposibilidad de ampliar los cuatro ejemplos fuerzan $N=65$. En los cuatro ejemplos se comprueba que **todos** los tramos de 53 contienen los siete colores. Contradicción con el tramo inicial.
- Si $z$ no aparece en ninguna parte, damos ese color a la primera posición. Una fila por el primer punto pierde a lo sumo un color y gana uno nuevo. Las demás no cambian. Las primeras 53 posiciones tienen ahora una copia de $z$ y las posiciones 13 a 65 ninguna. Es el caso anterior.

Esto solo requiere el catálogo de las listas con **una** copia y los controles directos de esas cuatro listas. En particular, el argumento sigue siendo válido si la búsqueda con seis colores no está disponible. El [máximo de 58](seis.md) para el caso sin copias da información más precisa por separado.

## Qué parte está formalizada

[Lean](../lean/Erdos160/Solitarias.lean) comprueba las cuatro construcciones, las comparaciones de igualdad, el color solitario especificado en cada una y la imposibilidad de añadir un símbolo por cualquiera de los extremos. Estas comprobaciones son incondicionales.

El teorema `maximo` recibe la premisa externa `Catalogo` de que en longitud 65 están cubiertas todas las listas con **un** uso en el tramo. La deducción formal recorta 65 posiciones alrededor del tramo de 53, identifica una lista del catálogo y usa la imposibilidad de ampliarla. Con la misma premisa, `aparece` trata la ausencia de un color desde 65, `clasificacion` cubre el caso de a lo sumo un uso en 65 y `dosEn53` da las dos apariciones desde 66. La enumeración que justifica `Catalogo` se comprobó fuera de Lean.

[Comparaciones](../lean/Erdos160/Comparaciones.lean) comprueba la estrategia adaptativa, la insuficiencia de dos bits, la coincidencia obligada de las listas 2 y 3 en consultas equilibradas y la imposibilidad de usar solo tres preguntas fijas. Estas pruebas sobre las ocho lecturas no requieren la premisa de exhaustividad.

[Revisión de los cálculos](../review/2026-12-20-solitarias.md) · [Comandos](../experiments/README.md#un-color-solitario-en-cualquier-lugar-del-tramo-de-53)

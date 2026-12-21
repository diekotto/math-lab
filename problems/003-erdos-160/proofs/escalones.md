# Cuántos colores bastan para toda prescripción compatible

21 de diciembre de 2026 · [Criterio local](prescripciones.md) · [Auditoría](../review/2026-12-21-escalones.md) · [Antecedentes](../literature.md#primeras-longitudes-que-obligan-a-ampliar-la-paleta).

En un intervalo de tamaño $n$ queremos que cada progresión aritmética de cuatro términos utilice al menos tres colores. Antes de empezar nos dan todos los colores de una progresión de tamaño y paso arbitrarios. Son etiquetas de 0 a 3. La prescripción es **compatible** si se puede completar con alguna paleta finita. Esto equivale a pasar las [dos comprobaciones locales](prescripciones.md#enunciado).

Sea $F(n)$ la menor capacidad $k$ de una paleta $0,\ldots,k-1$ que permita completar **todas** las prescripciones compatibles en ese intervalo. La lista completa puede depender de la prescripción. Se conservan las etiquetas literalmente.

## Resultado

| $n$ | $F(n)$ | Primer bloque que exige ese tamaño de paleta |
|---:|---:|---|
| 1 a 9 | 4 | Un único sitio con la etiqueta 3 |
| 10 a 12 | 5 | `001201223` en los puntos 1 a 9 |
| 13 a 15 | 6 | `00120332101` en los puntos 2 a 12 |
| 16 a 36 | 7 | `001230130123` en los puntos 1 a 12 |
| 37 a 79 | 8 | `012030121322010331` en los puntos 9 a 26 |

Si solo interesa la cantidad de colores distintos, en los tres primeros tamaños la respuesta es $n$. Desde 4 coincide con la tabla. Para la primera fila basta prescribir `0123` en los cuatro primeros puntos y desde la segunda todos los ejemplos ya usan los cuatro nombres.

**Dos diferencias importantes.** Aquí se fija una progresión completa. Para conjuntos arbitrarios de marcas puede hacer falta [un noveno color](dieciocho.md). Y exigir una solución para todas las prescripciones de 79 sigue siendo una condición más fuerte que hallar una sola lista de 79. El caso libre con siete colores queda abierto.

## Por qué hacen falta esos colores

Los bloques de la tabla contienen tres colores o más en cada progresión interna de cuatro y ninguna terna monocroma en progresión. Se puede comprobar directamente sobre las cifras o con [Lean](../lean/Erdos160/Escalones.lean). La ausencia de ternas permite conservar cada ejemplo al aumentar $n$. Las filas que impiden completar con menos colores siguen presentes. Este argumento evita suponer que cualquier patrón compatible seguirá siéndolo en un intervalo mayor.

La regla para leer las siguientes tablas es sencilla. Si tres posiciones de una fila tienen dos colores distintos, en la cuarta se prohíben ambos. Si solo conocemos dos posiciones y llevan el mismo color, las otras dos tienen que evitarlo y ser distintas entre sí. Las posiciones se numeran desde 1.

### El salto a ocho en 37

Fijamos el último bloque. Los puntos 1, 2, 3, 4, 6 y 8 deben evitar los colores $0,1,2,3$. En la columna derecha se dan para cada punto las filas que los prohíben.

| Punto | Filas |
|---:|---|
| 1 | $(1,6,11,16)$, $(1,8,15,22)$, $(1,12,23,34)$, $(1,13,25,37)$ |
| 2 | $(2,9,16,23)$, $(2,10,18,26)$ |
| 3 | $(3,6,9,12)$, $(3,8,13,18)$, $(3,9,15,21)$, $(3,11,19,27)$ |
| 4 | $(4,9,14,19)$, $(4,10,16,22)$, $(4,11,18,25)$ |
| 6 | $(1,6,11,16)$, $(6,9,12,15)$, $(6,12,18,24)$ |
| 8 | $(1,8,15,22)$, $(3,8,13,18)$, $(8,12,16,20)$ |

Por ejemplo, los puntos 13 y 25 tienen el color 3, por lo que la fila $(1,13,25,37)$ lo prohíbe en el primero. Las cuatro filas

$$ (1,6,11,16),\quad (1,8,15,22),\quad (3,6,9,12),\quad (3,8,13,18) $$

tienen las dos últimas cifras iguales, respectivamente $2,1,0,3$. Por tanto, los colores usados en $\{1,3\}$ y en $\{6,8\}$ son disjuntos.

Si hubiera solo siete colores disponibles, los seis puntos de la tabla tendrían que usar los tres colores restantes. Cada una de las dos filas $(1,2,3,4)$ y $(2,4,6,8)$ tendría que contener los tres. Alguno falta en los dos puntos comunes $2,4$. Ese color debería aparecer tanto en $\{1,3\}$ como en $\{6,8\}$, una contradicción. La prueba usa 18 filas distintas.

### Los otros tres saltos

En cada renglón los lugares indicados quedan sin ninguno de los cuatro colores iniciales.

| Tamaño | Punto | Filas |
|---:|---:|---|
| 10 | 10 | $(1,4,7,10)$, $(4,6,8,10)$, $(7,8,9,10)$ |
| 13 | 1 | $(1,2,3,4)$, $(1,4,7,10)$, $(1,5,9,13)$ |
| 13 | 13 | $(1,5,9,13)$, $(4,7,10,13)$, $(10,11,12,13)$ |
| 16 | 13 | $(1,5,9,13)$, $(4,7,10,13)$ |
| 16 | 14 | $(2,6,10,14)$, $(5,8,11,14)$ |
| 16 | 15 | $(3,7,11,15)$, $(6,9,12,15)$ |
| 16 | 16 | $(1,6,11,16)$, $(4,8,12,16)$, $(7,10,13,16)$ |

En 10 hace falta una etiqueta más. En 13 los dos puntos del medio de $(1,5,9,13)$ llevan el 2, así que los extremos deben tener colores diferentes. Hacen falta dos nuevos. En 16 la fila $(13,14,15,16)$ exige tres adicionales.

## Por qué bastan

Para cada pareja $(N,k)$ de la tabla siguiente se hace el [mismo argumento de prolongación](prescripciones.md#por-qué-basta-verificar-una-colección-finita-de-listas), con $N$ en lugar de 79. Primero se aumenta el intervalo sin invalidar las ternas hasta agotar los márgenes o alcanzar $N$. Si se alcanza $N$ se prolonga la progresión con otra de las cuatro etiquetas mientras sea posible. Se aporta una lista de $k$ colores para cada caso restante, reduciendo por inversión y renombrado. Al quitar posiciones exteriores o liberar marcas, la lista obtenida sigue siendo un testigo. Los cinco cálculos cubren todos los tamaños solicitados.

| $N$ | $k$ | Casos compatibles entre 1 y $N$ | Testigos en $N$ | Testigos anteriores | Total |
|---:|---:|---:|---:|---:|---:|
| 9 | 4 | 4 368 | 483 | 7 | 490 |
| 12 | 5 | 40 418 | 2466 | 240 | 2706 |
| 15 | 6 | 200 929 | 7048 | 409 | 7457 |
| 36 | 7 | 6 089 172 | 49 445 | 18 871 | 68 316 |
| 79 | 8 | 80 591 619 | 276 619 | 46 313 | 322 932 |

El total de testigos es 401 901, contando las paletas por separado. La columna de casos compatibles cuenta posiciones y palabras salvo permutación de etiquetas, antes de reflejar. Los totales de esa columna se solapan. [Generación y verificadores](../experiments/README.md#los-cinco-escalones).

La [prueba formal](../review/2026-12-21-escalones.md#cobertura-en-lean) verifica la suficiencia, la necesidad y la cobertura completa. La tabla de $F(n)$ es independiente de los recuentos de la sección siguiente.

## Clasificación en la primera longitud de fallo

Hay otro resultado asistido por ordenador. En cada frontera se enumeran **todas** las prescripciones compatibles a esa longitud, incluso cuando admiten marcas adicionales. Se cuentan hasta inversión y permutación de nombres.

| Longitud | Paleta que se intenta | Casos orientados | Clases compatibles | Clases imposibles con esa paleta |
|---:|---:|---:|---:|---:|
| 10 | 4 | 5391 | 2739 | 7 |
| 13 | 5 | 33 799 | 16 959 | 8 |
| 16 | 6 | 88 807 | 44 523 | 7 |
| 37 | 7 | 593 897 | 297 234 | 1 |

Las [23 excepciones](../experiments/umbrales.txt) son bloques consecutivos. En 37 la única es exactamente la de la demostración. Al borrar un extremo del bloque, la prescripción restante vuelve a ser una progresión compatible. Como las excepciones de cada fila tienen todas la misma longitud, cualquiera de esos recortes se puede completar con la paleta de la segunda columna. El resultado no clasifica los patrones que fallan en intervalos más largos ni los subconjuntos de marcas que dejan de ser una progresión.

# Siete colores para cualquier selección de 564 progresiones

**Teorema.** Cualquier familia de hasta 564 progresiones aritméticas ordinarias de cuatro términos en $\{1,\ldots,79\}$ admite una coloración de las 79 posiciones con siete colores en la que cada progresión elegida usa al menos tres. Se puede escoger la coloración entre las del [certificado](../experiments/ternas.txt) y sus inversas.

## Descartar cinco listas

Escribimos $F(w)$ para el conjunto de filas en que falla una lista $w$. Una obstrucción es una familia de progresiones para la que ninguna coloración sirve. Por tanto debe cortar cada $F(w)$.

La línea 98 del certificado contiene cinco listas. Escribiendo las filas como pares de comienzo y paso, sean

$$A=(13,13),\quad B=(39,8),\quad C=(9,11),\quad D=(25,18),\quad E=(2,4).$$

En orden, los conjuntos de fallos de esas listas son

$$\{A,B\},\quad\{B,C\},\quad\{C,D\},\quad\{D,E\},\quad\{E,A\}.$$

Una fila de las cinco descarta dos listas. Dos filas descartan como mucho cuatro. Por tanto cualquier obstrucción debe incluir **al menos tres** de estas cinco filas.

## Cuenta con enteros

Tomamos un grupo $g$ de $m_g$ listas en que cada fila falla en dos listas como máximo. Sea $U_g$ la unión de sus fallos. Si $R$ fuera una obstrucción, cada lista fallaría en al menos una fila de $R\cap U_g$. Al contar incidencias entre esas filas y las listas,

$$m_g\le \sum_{r\in R\cap U_g}|\{w\in g:r\in F(w)\}|\le 2|R\cap U_g|.$$

El redondeo hacia arriba da la demanda $b_g=\lceil m_g/2\rceil$. El argumento admite repeticiones de listas, contadas con su multiplicidad. Entre grupos se pueden reutilizar libremente.

| Listas por grupo | 1 | 3 | 5 | 7 | 9 | 11 | 13 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Grupos guardados | 82 | 113 | 146 | 89 | 44 | 7 | 2 |
| Demanda | 1 | 2 | 3 | 4 | 5 | 6 | 7 |

Cada grupo tiene un peso entero positivo $p_g$. A los 483 grupos les añadimos sus inversos con el mismo peso. La fila $(a,d)$ se refleja en $(80-a-3d,d)$. Si es fija, ambas copias contribuyen. Dentro de un grupo cada fila de la unión recibe el peso una sola vez. Así la carga total de una fila es $L(r)=\sum_{g:r\in U_g}p_g$.

Si $R$ descarta todas las listas del certificado en ambos sentidos, al intercambiar las sumas obtenemos

$$564\,714\,616=\sum_g p_g b_g
\le \sum_g p_g|R\cap U_g|
=\sum_{r\in R}L(r)
\le |R|\cdot 1\,000\,000.$$

Los dos valores numéricos se comprueban directamente. Para $|R|\le564$ hay contradicción. La prueba mejora la [cuenta individual de 451](subfamilias.md), la [cuenta con ternas de 470](../review/2026-12-20-ternas.md), los [grupos anteriores de 502](../review/2026-12-20-grupos.md), el [certificado de 514](../review/2026-12-20-514.md), el [de 518](../review/2026-12-20-518.md), el [de 551](../review/2026-12-21-551.md) y el [de 554](../review/2026-12-21-554.md). Queda abierta la existencia de una obstrucción de cualquier tamaño entre 565 y 1001. La coloración puede depender de $R$.

## Auditoría

Desde la carpeta del problema ejecutar `node experiments/ternas.mjs` y `python3 experiments/revisar-ternas.py`. El [primer verificador](../experiments/ternas.mjs) invierte las listas y forma las filas por extremos. El [segundo](../experiments/revisar-ternas.py) usa comienzo y paso y refleja los índices de los fallos. Ambos recalculan los fallos y comprueban la desigualdad estricta. [Selección y controles](../experiments/README.md#grupos-de-tamaño-impar).

## Prueba en Lean

[Grupos.garantia](../lean/Erdos160/Grupos.lean) sirve para grupos no vacíos. Los lemas de cota inferior y superior cuentan las incidencias, incluso si la entrada tiene filas repetidas. La prueba abarca la lectura directa y la inversa. Para acelerar la comprobación de cada fila se verifica primero, sobre las $7^4$ cuádruplas de colores, que el test de tres colores implica el criterio por eliminación de duplicados.

[Grupos.subfamilias](../lean/Erdos160/Ternas.lean) aplica esa cuenta a las 483 entradas. Se comprueba por reducción en el núcleo que las excepciones cubren todos los fallos, que las uniones bastan, que cada fila aparece como excepción a lo sumo dos veces por grupo y que se cumple la desigualdad estricta. [Obstruccion.lean](../lean/Erdos160/Obstruccion.lean) elimina repeticiones antes de aplicar la cota y reúne las tres condiciones necesarias. El enunciado solo emplea números naturales y operaciones de listas. [Reproducción](../paper/subsets.md) · [Revisión interna](../review/2026-12-21-564.md).

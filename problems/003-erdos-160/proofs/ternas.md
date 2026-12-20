# Siete colores para cualquier selección de 470 progresiones

**Teorema.** Cualquier familia de hasta 470 progresiones aritméticas ordinarias de cuatro términos en $\{1,\ldots,79\}$ se puede colorear con siete colores de modo que cada progresión elegida use tres o más colores. La coloración puede depender de la familia.

## Una sola fila ya no basta

Escribimos $F(w)$ para el conjunto de filas en que falla una lista $w$. Una familia imposible $R$ debe cortar todos esos conjuntos. Si tres listas tienen

$$F(w_1)\cap F(w_2)\cap F(w_3)=\varnothing,$$

entonces $R$ necesita **dos filas distintas** en la unión de los tres conjuntos. De tener solo una, esa misma fila tendría que descartar las tres listas.

Por ejemplo, escribiendo $(a,d)$ para la fila de comienzo $a$ y paso $d$, la primera terna del [certificado](../experiments/ternas.txt) da

$$A=(2,5),\quad B=(17,3),\quad C=(2,9).$$

Los tres conjuntos de fallos son $\{A,B\},\{B,C\},\{A,C\}$. Descartar las tres listas obliga a conservar dos de esas tres filas. En otras ternas la unión tiene más de tres filas. Solo se requiere que la intersección sea vacía.

## Cuenta con enteros

Un grupo $g$ contiene una lista o una terna como las anteriores. Su demanda $b_g$ es respectivamente 1 o 2, su peso entero es $p_g>0$ y su conjunto $U_g$ es la unión de sus fallos. El archivo guarda 270 grupos individuales y 186 ternas. Se añade una copia de cada grupo con todas sus listas invertidas. La fila $(a,d)$ se refleja en $(80-a-3d,d)$, y si es fija se tienen en cuenta ambas copias. Dentro de un grupo cada fila se cuenta una sola vez aunque falle en dos listas.

Si $R$ fuera imposible, al sumar la contribución de los grupos e intercambiar las dos sumas se obtendría

$$470\,246\,302=\sum_g p_g b_g
\le \sum_g p_g|R\cap U_g|
=\sum_{r\in R}\sum_{g:r\in U_g}p_g
\le |R|\cdot 1\,000\,000.$$

Los dos valores numéricos se comprueban directamente. Para $|R|\le470$ se llega a una contradicción. La prueba mejora la [cuenta individual de 451](subfamilias.md). No implica que haya una familia imposible de 471 filas ni resuelve las 1001 juntas.

## Auditoría

Desde la carpeta del problema ejecutar `node experiments/ternas.mjs` y `python3 experiments/revisar-ternas.py`. El [primer verificador](../experiments/ternas.mjs) invierte las listas y forma las filas por extremos. El [segundo](../experiments/revisar-ternas.py) usa comienzo y paso y refleja los índices de los fallos. Los dos recalculan los fallos con independencia de cómo se eligieron las listas y comprueban el umbral estricto. [Selección y controles](../experiments/README.md#grupos-de-una-o-tres-listas).

## Prueba en Lean

[Grupos.garantia](../lean/Erdos160/Grupos.lean) sirve para cualquier colección ponderada de grupos no vacíos. Dentro de un grupo múltiple cada fila de la unión declarada debe faltar en alguna lista de excepciones. En la prueba se elige una primera fila que descarta la primera palabra y después una palabra que esa fila no descarta. La segunda necesita otra fila. El lema vale también para las imágenes por reflexión.

[Grupos.subfamilias](../lean/Erdos160/Ternas.lean) aplica esa cuenta a las 456 entradas. Se comprueba por reducción en el núcleo que las excepciones cubren todos los fallos, que las uniones bastan, que no hay excepción común en los grupos múltiples y que se cumple la desigualdad estricta. [Obstruccion.lean](../lean/Erdos160/Obstruccion.lean) elimina repeticiones antes de aplicar la cota y reúne las tres condiciones necesarias. El enunciado solo emplea números naturales y operaciones de listas. [Reproducción](../paper/subsets.md) · [Revisión interna](../review/2026-12-20-ternas.md).

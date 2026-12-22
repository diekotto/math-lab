# Tres diámetros más para los intervalos sin fallos

**Proposición.** Toda regla de Golomb entera de 31 marcas tiene diámetro al menos 678. Toda regla de 35 tiene diámetro al menos 882 y toda regla de 44, al menos 1445.

Por tanto $F(N+3)\le F(N)+1$ también en $N=675,879,1442$. En efecto, caben 29 marcas en 675, 33 en 879 y 42 en 1442 por las [construcciones verificadas](intervalos.md), mientras que 31 marcas exigirían al menos 679 posiciones, 35 al menos 883 y 44 al menos 1446. Se amplían a $586,\ldots,675$, $860,\ldots,879$ y $1398,\ldots,1442$ tres de las ventanas anteriores. Son 572 valores en total contando [el refuerzo en 56](intervalos.md#las-catorce-distancias-de-los-extremos). Los tres añadidos de esta página dependen del cálculo. La [formalización](../lean/Erdos155.lean) cubre 569.

## Qué basta excluir

Tomamos las [filas de pares de índices](../experiments/pesos.txt) y las cargas de [la primera prueba](intervalos.md). Como control añadimos las de [29 marcas](../experiments/pesos29.txt). Los índices empiezan en cero. Una fila de tamaño $s$ tiene suma de distancias $S_s$ y exceso entero $e_s=S_s-s(s+1)/2\ge0$. La identidad de las cargas da $\sum w_s e_s=DL-T$ si el diámetro es $L$. El programa vuelve a comprobarla. En los cuatro casos bajar el diámetro una unidad daría un valor negativo.

| Marcas | $L$ | $D$ | $T$ | Margen $DL-T$ | Índices por lado $K$ |
|---|---|---|---|---|---|
| 29 | 585 | 1242 | 726167 | 403 | 10 |
| 31 | 677 | 642 | 434337 | 297 | 12 |
| 35 | 881 | 7190 | 6333027 | 1363 | 13 |
| 44 | 1444 | 103786 | 149851961 | 15023 | 15 |

Sean $a_i,b_i$ las distancias de la marca de índice $i$ desde cada extremo a ese extremo, de forma que sus posiciones ordinarias son $a_i,L-b_i$. Escribimos $p_i=a_i+b_i$. Por simetría de las filas y anulación de las columnas centrales,
$$S_s=d_s L+\sum_{i=1}^{K-1} C_{si}p_i.$$
Aquí $C_{si}$ es la carga del índice $i$ en la fila, entradas menos salidas, y $d_s$ la suma de las cargas de los últimos $K$ índices. El programa comprueba la simetría, las columnas centrales y las tres primeras identidades
$$S_2=p_1,\qquad S_6=2p_2,\qquad S_8=p_2+p_3.$$
Por reflexión basta $a_1<b_1$. Se recorren todos los valores enteros crecientes de cada lado para los índices 1, 2, 3 con excesos no negativos cuyo coste ponderado no excede el margen. Se comprueba que las ocho marcas sean distintas y de Sidon. Para 35 queda únicamente $(0,1,4,10)$ frente a $(0,2,7,15)$, con margen restante 974.

## Cómo usar una parte de la regla

En cada fila restante se puede cargar al exceso por una distancia $d$ ya vista
$$
(d-s)_+\quad\text{si su par está en la fila},\qquad
(s-d)_+\quad\text{si está fuera}.
$$
En efecto, al comparar las $s$ distancias de la fila con $1,\ldots,s$, los términos que sobran y los que faltan son igual de numerosos. Al restar $s$ de cada uno, todos los sumandos de la diferencia de totales son no negativos. Cada distancia vista fuera de la fila falta dentro por la propiedad de Sidon. Se pueden acumular cargos de pares disjuntos o que compartan marca siempre que cada par se use una sola vez por fila.

Cargamos solo pares del mismo lado al añadir un índice posterior a los tres iniciales, cada uno al fijar su segundo extremo. Así se omiten algunos términos no negativos. Si $I$ es el conjunto de índices fijados, $t_s$ lo ya cargado y $R$ lo que resta tras pagar las tres primeras filas y esos cargos, se necesita $R\ge0$ y
$$
\sum_{j\notin I} C_{sj}p_j\ge r_s,\qquad
r_s=\binom{s+1}{2}-d_sL-\sum_{j\in I}C_{sj}p_j+t_s .
$$
En 31 marcas, al elegir el índice 11 ya está fijado el 7. El par pertenece a la fila 91 de peso 6, luego su distancia en cada lado es a lo sumo $91+\lfloor R/6\rfloor$.

Para el siguiente índice $i$ combinamos las filas con multiplicadores $w\ge0$ que anulan las columnas aún posteriores. De ahí se deduce $(w\cdot C_i)p_i\ge w\cdot r$. Primero se acota $p_i$ usando $0<p_i<L$ y esta desigualdad. Después de elegir $a_i,b_i$ y pagar sus cargos se comprueba $w\cdot r_{\rm nuevo}\le0$. Los multiplicadores se obtienen eliminando columnas en orden inverso por Fourier–Motzkin, combinando coeficientes de signos opuestos y simplificando por el máximo común divisor. Se descartan combinaciones redundantes para reducir el trabajo. Solo se requiere que las conservadas sean válidas. El programa comprueba directamente no negatividad y anulación en todas ellas.

Para elegir cada nueva posición se parte de las dos vecinas ya fijadas de su lado, si existen. A distancia de $h$ índices de la vecina más próxima la separación es al menos la suma de las $h$ menores diferencias positivas aún sin usar. En efecto, cada uno de los $h$ huecos consecutivos tiene al menos un extremo nuevo. La condición solo se aplica a tramos sin índice ya fijado estrictamente dentro.

## Inserciones y resultado del recorrido

En cada estado se guardan las sumas con repetición, las diferencias con ambos signos entre marcas distintas y las posiciones admisibles. Al insertar $x$ se añade la marca y se retira de las posiciones posibles cada $z$ para el que $z+x$ ya es una suma, $z-x$ es una diferencia o $2z=x+t$ con $t$ en el nuevo conjunto. La primera condición quita también $x$. La segunda detecta $z+t=x+u$ con $t\ne u$. Así se comprueban todas las colisiones nuevas. Los desplazamientos de bloques de 64 bits utilizan una palabra de ceros adicional. Al insertar las dos marcas de un índice se comprueba la segunda sobre el estado que ya contiene la primera.

Se enumeran todas las opciones de ambos lados que superan los filtros. En una hoja de $2K$ marcas se exige $r_s\le0$ para toda fila y se buscan las $n-2K$ marcas restantes en orden estrictamente creciente entre $a_{K-1}$ y $L-b_{K-1}$. Para 31, 35 y 44 ni siquiera se llega a esa búsqueda. Para 29 se llega dos veces. Una sola extensión completa hace fallar una aserción. Está prohibido compilar con `NDEBUG`.

| $n$ | Índices después de 0, 1, 2, 3 | Estados iniciales | Estados después de cada pareja | Hojas con $r_s\le0$ |
|---|---|---|---|---|
| 29 | 7, 9, 8, 4, 5, 6 | 7 | 110, 1435, 10294, 18263, 2516, 2 | 2 |
| 31 | 10, 7, 9, 8, 6, 11, 4, 5 | 14 | 3817, 179236, 4513906, 12367223, 25886123, 10056946, 48303, 0 | 0 |
| 35 | 4, 11, 7, 10, 8, 9, 6, 5, 12 | 1 | 36, 1816, 77258, 15736, 20702, 47, 0, 0, 0 | 0 |
| 44 | 4, 10, 8, 9, 7, 5, 11, 6, 12, 13, 14 | 1 | 1, 57, 4209, 5984, 59043, 135030, 17, 0, 0, 0, 0 | 0 |

La comprobación emplea enteros de 32 bits con signo para los coeficientes. En las filas posteriores a las tres primeras, el término constante en valor absoluto más $L\sum_i |C_{si}|$ no pasa de 120000 y los cargos aceptados suman a lo sumo 15023 por fila. Los multiplicadores tienen cada entrada entre 0 y 1000, con a lo sumo doce filas y $|C_{si}|\le12$. Sus productos escalares con los lados derechos quedan por debajo de $1{,}63\cdot10^9$ en valor absoluto. Incluso antes de simplificar los nuevos multiplicadores, sus entradas son a lo sumo $2\cdot144000\cdot1000$. Los recuentos se guardan en enteros de 64 bits.

## Reproducción

Desde la carpeta 005, con Apple Clang 21 y un núcleo local. Límite del ensayo de un minuto por caso. El control de 29 coincide con [la enumeración por otros dos métodos](sumas.md). La búsqueda de los pesos no forma parte del cálculo.

```bash
set -euo pipefail
c++ -O3 -std=c++20 -Wall -Wextra -Werror -pedantic experiments/siguientes.cpp -o /tmp/ep155siguientes
{ echo 29; cat experiments/pesos29.txt; } | /tmp/ep155siguientes
for n in 35 44 31; do
    { echo "$n"; cat experiments/pesos.txt; } | /tmp/ep155siguientes
done
```

El programa y las tablas son locales. No se presupone la optimalidad de los testigos de 28 ni de ningún otro tamaño.

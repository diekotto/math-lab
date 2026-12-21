# A5 · Un caso general de desempate por enteros

[Decisión](decision.md) · [Comparador de A3](comparador.md) · [Código](../experiments/cruces.py) · [Lean](../lean/Erdos11/Cruces.lean)

**Teorema.** En el modelo que conserva los primos 3, 5 y 7 y separa todos los bloques posteriores, fijemos $1\le k\le121$. Guardemos, para cada clase módulo 20 y cada clase módulo 21, cuántas etiquetas contiene en cada una de las seis clases módulo 6. Entre todos los emparejamientos compatibles con estos datos, maximizar el éxito equivale a minimizar en orden lexicográfico

$$
(h_k,h_{k-1},\ldots,h_0),
$$

donde $h_j$ cuenta cuántos de los 11025 resultados eliminan $j$ etiquetas. En particular todos los ganadores **con los perfiles fijados** tienen la misma firma. Se pueden encontrar mediante ciclos de un problema de transporte con costes enteros.

Los perfiles incluyen los tamaños de las clases y cómo se reparten por celdas, pero no identifican las etiquetas de una clase módulo 20 con las de una clase módulo 21. Permitir que cambien los perfiles deja fuera de alcance la conclusión. Tampoco se presupone que los exponentes levantados estén libres de colisiones después de 7. El límite 121 viene de los resultados disponibles en 11. En 121 se usa el modelo individual en 11 directamente, sin la convención de [A3](comparador.md) que llevaría ese primo al corte explícito.

## 1. Separación de las ganancias marginales

Escribimos $F_m$ para la probabilidad de que los primos individuales desde 11 eliminen $m$ etiquetas prefijadas, $F_0=1$, y $\Delta_m=F_m-F_{m+1}$ para $0\le m<k$. Para $2\le r\le7$ se cumple

$$
\Delta_m >8r\,\Delta_j\qquad (r-2\le m<j<k).
\tag{1}
$$

En efecto, la [recurrencia de cocientes](optimo.md#2-cuánto-cuesta-una-novena-eliminación) da cotas $F_i/F_{i-1}\le u_i$ para $1\le i\le k$. Los $F_i$ son positivos porque se puede asignar un primo distinto a cada etiqueta. Repetimos la suma hasta 4000 redondeando cada sumando hacia arriba a milmillonésimas. Para el resto usamos solo los impares, pues

$$
\sum_{j=2000}^\infty\frac1{(2j+1)^2}
<\frac12\sum_{j=2000}^\infty\left(\frac1{2j}-\frac1{2j+2}\right)=\frac1{8000}.
$$

Las cotas $u_i$ decrecen en sentido amplio. Partiendo de $u_0=1$, el denominador $p^2+(i-1)(1/u_{i-1}-1)$ no disminuye al subir $i$ y el redondeo conserva el orden. Para el tamaño de ciclo $r$ basta mirar $u_{r-1}$.

| $r$ | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|
| $10^9u_{r-1}$ | 30826363 | 27390509 | 24360250 | 21708365 | 19400560 | 17399313 |
| $8r+1$ | 17 | 25 | 33 | 41 | 49 | 57 |

En cada columna $(8r+1)u_{r-1}<1$. Luego $\Delta_m>8r F_{m+1}\ge8r\Delta_j$, lo que prueba (1). [cocientesCruces](../lean/Erdos11/Cruces.lean) comprueba las seis desigualdades. La mejora del resto importa. Con $1/4000$ la cota anterior para $r=7$ da $57\cdot17576832>10^9$.

## 2. Un transporte independiente por celda

Sean $d_s$ los tamaños de las celdas módulo 6. En una celda $c$ consideremos los bloques $P_i$ módulo 20 y $Q_j$ módulo 21 que la tocan. Hay a lo sumo diez $P_i$ por paridad y siete $Q_j$ por residuo módulo 3. Escribamos $p_{is}$ y $q_{js}$ para los recuentos en cada celda $s$.

Cada $P_i$ y $Q_j$ solo pueden cortarse en una celda, pues el primero fija la paridad y el segundo el residuo módulo 3. Los números $t_{ij}=|P_i\cap Q_j|$ son enteros no negativos con sumas de fila $p_{ic}$ y de columna $q_{jc}$. Toda matriz con esos márgenes se realiza. Se asignan $t_{ij}$ etiquetas a ese par de residuos y se combinan módulo 420 por el teorema chino. Se pueden separar las repeticiones sumando múltiplos de 420.

Al elegir $P_i,Q_j$, la eliminación por 9 de la propia celda $c$ hace irrelevante el cruce $t_{ij}$. Para los otros ocho resultados, los supervivientes son

$$
m=k-|P_i|-|Q_j|+t_{ij}
$$

en los tres resultados sin eliminación módulo 9, y $m-d_s+p_{is}+q_{js}$ en cada celda $s\ne c$. El resto de términos del fallo que no implica dos bloques con posibilidad de cruce es fijo. Así, salvo sumandos fijos y el factor $1/11025$, se minimiza una suma de funciones de **una sola entrada** del transporte. Son convexas en los enteros factibles porque $F_m$ tiene saltos descendentes de magnitud decreciente por (1) con $r=2$.

## 3. Por qué el orden local es exacto

Un ciclo simple quita una unidad de $r$ entradas ocupadas de filas y columnas distintas y la añade en las $r$ entradas alternas, preservando los márgenes. Necesariamente $2\le r\le7$.

Restar una unidad en una entrada aumenta el fallo en ocho términos de la forma $\Delta_m$. Sumar una unidad lo reduce en otros ocho. Todos los índices de estos saltos son al menos $r-2$. Para verlo, marcamos una etiqueta en cada entrada que disminuye. Al elegir una entrada que disminuye quedan sin tocar las otras $r-1$ marcas, y el índice del salto es uno menos que el número de supervivientes. Al elegir una que aumenta se tocan a lo sumo dos marcas. El resultado módulo 9 no elimina ninguna marca porque estamos excluyendo $c$.

Tachamos los saltos comunes entre ambos signos. Si se agotan ambos lados, el histograma no ha cambiado. En caso contrario, el menor índice restante fija el signo del cambio en el fallo por (1), pues en el otro lado quedan a lo sumo $8r$ sumandos. También es el primer índice que cambia en el histograma de supervivientes, y con el mismo signo, porque $\Delta_m$ añade una unidad en $m$ y la quita en $m+1$. Así **cada ciclo simple tiene el mismo signo** en ambos órdenes, incluido el empate.

## 4. Del ciclo al óptimo global con los perfiles dados

Para una suma de costes convexos por entrada basta que no haya ningún ciclo simple que mejore. En efecto, la diferencia con cualquier otra matriz factible tiene sumas nulas en filas y columnas. Orientamos los aumentos de fila a columna y las disminuciones en sentido contrario, con tantas aristas como unidades. El multigrafo queda equilibrado y se descompone en ciclos simples. Cada disminución se puede hacer desde la matriz inicial. Por convexidad, el coste del cambio total es al menos la suma de los cambios de esos ciclos valorados desde la matriz inicial, pues repetir un cambio en el mismo sentido solo puede encarecerlo. Si el total mejora, algún ciclo ya mejoraba al principio.

Esto vale también para el coste entero $\sum_j h_j\,11026^j$, que ordena los histogramas lexicográficamente porque cada cifra está entre 0 y 11025. Por entrada es una suma de potencias de 11026 con exponente decreciente en $t_{ij}$ y por tanto convexa. Los óptimos de cada coste se caracterizan por la misma prueba local. Como las celdas son independientes, se obtiene el teorema.

[optimizar_cruces](../experiments/cruces.py) empieza con cualquier emparejamiento, cancela ciclos de coste entero negativo mediante Bellman–Ford y reconstruye exponentes positivos. Termina porque el coste disminuye estrictamente en un conjunto finito. No es lícito concluir que la nueva lista supera a la de entrada en la criba infinita sin verificar su cola.

## 5. Qué parte se extiende a otros cortes

El argumento de los ciclos usa solo un transporte con márgenes fijos, a lo sumo $b$ sumandos por entrada en los que la intersección cambia el número de supervivientes en una unidad, y una cota inferior $m_0(r)$ para los índices de un ciclo. Con esa estructura basta $(br+1)u_{m_0(r)+1}<1$ para cada tamaño de ciclo posible, con las multiplicidades incluidas en $b$. Esto permite certificar la optimización de los cruces con perfiles más generales cuando se prueba la desigualdad. No se garantiza para todos los cortes. En particular los demás primos explícitos pueden multiplicar el número de sumandos.

**Límite.** El orden lexicográfico puede fallar al cambiar de perfiles. En el [control de nueve etiquetas de A3](../experiments/test_comparador.py), para $(14,21,23,26,28,30,33,39,44)$ y $(2,6,7,10,15,16,28,41,42)$, ambas tablas tienen $h_6=4$ y ninguna eliminación mayor. La primera tiene $h_5=71$ frente a 72. Pese a esa ventaja léxica, el comparador certifica que gana la segunda. Así no se puede suprimir la hipótesis del teorema.

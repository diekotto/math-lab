# Las cuatro puntas de dos reglas

Sean dos reglas enteras de $n\ge6$ marcas cada una cuyas $n(n-1)$ diferencias positivas internas son todas distintas en conjunto. Es un *difference triangle set* de parámetros $(2,n-1)$. Llamaremos **caso separado** al que tiene un hueco exterior 1 en una regla y un hueco exterior 2 en la otra. Se dan dos cotas para el mayor diámetro $D$. La primera vale sin condiciones sobre los huecos.

## Un corte válido para todo tamaño

Las longitudes son $D,D-d$ con $d\ge1$. Medimos desde cada punta las distancias $g_i,z_i$ a la segunda y la tercera marca, con $0<g_i<z_i$. Usamos $i=0,1$ para la regla larga y $i=2,3$ para la corta. Reflejamos cada una, si hace falta, para que $g_0<g_1$ y $g_2<g_3$. Sean
$$
             S=\sum_{i=0}^3 g_i,\qquad T=\sum_{i=0}^3 z_i,\qquad R=4d+2S.
$$

**Proposición.** Se cumplen simultáneamente
$$
 R\ge32,\qquad R+T\ge77 .
$$
En el caso separado se tiene
$$
 d\ge2,\qquad R\ge36,\qquad R+T\ge84 .
$$
Hay igualdad simultánea en cada versión. En la segunda, la igualdad en 84 fija las cuatro ternas, salvo las simetrías indicadas.

**Prueba.** Las doce distancias $g_i,z_i-g_i,z_i$ son distintas. Su suma $2T$ es al menos 78. Además $S\ge10$. Los dieciocho cruces de primera, segunda o tercera marca con las tres del otro extremo de la misma regla son distintos. Al restar cada distancia de $D$, quedan las sumas
$$
 u+x+y,\qquad x\in\{0,g_i,z_i\},\quad y\in\{0,g_{i+1},z_{i+1}\},
 \qquad (i,u)\in\{(0,0),(2,d)\}.
$$

En el caso separado $g_0+g_2=3$. Es imposible $d=1$. Si $g_0=1$, la diferencia $D-1$ sería el segundo diámetro. Si $g_0=2$, se repetiría $D-2$ al restar 1 del segundo diámetro.

Para controlar $R$ y $R+T$ basta enumerar hasta $R+T\le b$ con $b=77$ u $84$. Si una cota sobre $R$ por sí sola fallase, el valor de $T$ podría ser grande. Por ello comprobamos esa cota **antes** de elegir las terceras posiciones, en todo el rango $R\le b-39$, que incluye cada $R$ en cuestión. Para $R>b-39$ ambas cotas son inmediatas.

1. De $4d+2S\le84-39$ se deduce $S\le20$, luego $\max g_i\le14$ al restar al menos $1+2+3$. Recorrer las cuaternas distintas y ordenadas por parejas de 1 a 14. Elegir $b$ según $g_0+g_2=3$ y recorrer $1\le d\le\lfloor(b-39-2S)/4\rfloor$.
2. Exigir ocho sumas distintas entre los cruces al omitir las $z_i$. Quedan 30 posibilidades en el caso no separado y 38 en el separado. Comprobar $R\ge32$ o $36$ en este punto.
3. Recorrer $h_i=z_i-g_i>0$ con $\sum h_i\le b-R-S$, exigiendo las doce distancias distintas y los dieciocho cruces distintos. Solo quedan las tres filas siguientes. Todas dan $R+T=b$. No se necesita comparar los dos grupos de distancias para excluir las demás filas.

| $d$ | $g$ | $z$ | $R$ | $T$ | $R+T$ |
|---|---|---|---|---|---|
| 1 | 5,6,1,2 | 8,10,16,11 | 32 | 45 | 77 |
| 2 | 1,3,4,5 | 9,16,6,12 | 34 | 43 | 77 |
| 2 | 1,8,2,3 | 6,12,17,13 | 36 | 48 | 84 |

Cada fila da una pareja de seis marcas por regla tomando $D=64$. Las 30 diferencias son distintas. También se puede elegir $D$ arbitrariamente grande y después insertar las marcas interiores necesarias para $n$ fijo. En efecto al aumentar $D$ todos los cruces aumentan en la misma cantidad y quedan por encima de todas las diferencias cortas. Para cada inserción entre las dos ternas de una regla se excluyen a lo sumo $O(n^3)$ posiciones por colisión de una diferencia nueva con una fijada o de dos nuevas entre sí. Las posiciones disponibles crecen con $D$.

## Cómo usar los cortes

Para un grupo de $k$ diferencias escribimos el exceso inferior como la suma de las diferencias menos $\binom{k+1}2$, y el superior como la suma de los complementos a $D$ menos $\binom k2$. Ambos son no negativos, por integridad y distinción. Tomamos
$$
 e_2=d-1,\qquad e_8=R-28,\qquad e_{12}=2T-78.
$$
Los dos primeros son los excesos superiores de los diámetros y de los ocho primeros cruces. El tercero es el exceso inferior de las doce distancias cortas. Para $p,q,r\ge0$ con $q\ge2r$ se tiene
$$
 pe_2+qe_8+re_{12}
 =pe_2+(q-2r)e_8+r(2e_8+e_{12})
 \ge\begin{cases}
 4q+12r & \text{en general},\\
 p+8q+18r & \text{en el caso separado}.
 \end{cases}                                                     \tag{1}
$$
La primera y la última filas realizan la igualdad para todos estos pesos.

Los [certificados](../experiments/triangulos.txt) empiezan por $p,q,r$. Cada término siguiente `w:c` da un peso y una cifra por marca. A partir de cada marca $i$ de **cada** regla se toman las diferencias con las $c_i$ marcas posteriores inmediatas. El exceso inferior $E_c$ usa $k=2\sum c_i$ diferencias. Al expandir se anula el coeficiente de cada marca por separado en
$$
 pe_2+qe_8+re_{12}+\sum_c w_c E_c = fD-B,\qquad f=2p+8q,
$$
donde $B=p+28q+78r+\sum_c w_c\binom{k_c+1}2$. Se usan todas las filas sobre las reglas reales. La simetría de las plantillas no presupone simetría de las reglas.

La columna «base» es $\lceil B/f\rceil$ y reproduce la segunda columna de datos de [Shearer, tabla 1](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v6i1r31/pdf/#page=5), donde $J=n-1$. Las dos últimas columnas suman el correspondiente lado derecho de (1) a $B$ antes de dividir y redondear hacia arriba.

| $n$ | $f$ | $B$ | Base | General | Separado |
|---|---|---|---|---|---|
| 11 | 120 | 15760 | 132 | 132 | 133 |
| 12 | 76 | 12206 | 161 | 162 | 162 |
| 13 | 36 | 6952 | 194 | 194 | 194 |
| 14 | 116 | 26550 | 229 | 230 | 231 |
| 15 | 108 | 28938 | 268 | 269 | 270 |
| 16 | 236 | 73202 | 311 | 311 | 312 |
| 17 | 1332 | 473644 | 356 | 357 | 357 |
| 18 | 180 | 72790 | 405 | 406 | 406 |
| 19 | 484 | 220898 | 457 | 458 | 458 |
| 20 | 184 | 94180 | 512 | 513 | 514 |
| 21 | 7612 | 4343548 | 571 | 572 | 573 |

Los pesos se buscaron con programación lineal al estilo de Shearer, añadiendo en cada iteración prefijos de la lista de diferencias ordenada en ambos sentidos. La prueba usa solo las identidades enteras. Para reproducir las tres filas, comprobar los testigos y calcular las cotas, desde 005 con Python 3.15.3 y biblioteca estándar, ejecutar [el verificador](../experiments/triangulos.py).

~~~bash
python3 -B experiments/triangulos.py
~~~

El verificador imprime las filas en el orden del archivo. Las sumas se comprueban sin redondeo en coma flotante. El cálculo tarda menos de un segundo. Las cotas son inferiores. No se afirma que estos diámetros basten para construir las reglas. Por ejemplo para once marcas [OEIS A010895](https://oeis.org/A010895) recoge ya el valor 153. La comparación se hace con la tabla de 1999.

## De seis a diez fallos

**Corolario.** Sean $1\le N_1<\cdots<N_t$ fallos de $F(N+3)\le F(N)+1$. Se cumple

| $t$ | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|
| $N_t-N_1\ge$ | 160 | 229 | 310 | 404 | 512 |

En efecto, sean $m_i=F(N_i)+2$, $m=m_t$ y $G(j)=J_j-1$. Si $m\ge4t-1$, tomar las dos listas de $n=2t$ marcas del óptimo final medidas desde cada extremo. Se solapan a lo sumo en una marca y están en el caso separado. Por [los umbrales](separacion.md) tenemos $m\ge m_1+2t-2$ y
$$
 D\le G(m)-G(m-2t+1)\le G(m)-G(m_1-1)=N_t-N_1+2.
$$
Basta restar dos de la columna «separado» para $n=12,14,16,18,20$.

**Índices pequeños.** Todo fallo distinto de 1 tiene $m_i\ge13$. En efecto [ya se tenía 11](cinco.md#índices-pequeños). La misma desigualdad de rangos uno y dos da $G(11)\ge65$, $G(12)\ge78$ mientras que $G(10)\le55$ y $G(11)\le72$ por los testigos de abajo. Por otra parte las $4j-10$ diferencias de rangos uno a cuatro en $j\ge5$ marcas suman a lo sumo diez veces el diámetro, de modo que
$$
 G(j)\ge H(j)=\left\lceil(4j-10)(4j-9)/20\right\rceil .
$$

Si $N_1=1$, entonces $m_2\ge13$ y $N_t-N_1\ge H(2t+9)-3$. Si $N_1>1$ y $m\le4t-2$, necesariamente $13\le m_1\le2t$. Para $a\le m_1\le b$ se tiene $N_t-N_1\ge H(a+2t-2)-G(b)$. Las casillas sin valor no pueden darse.

| Caso | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|
| $N_1=1$ | 275 | 338 | 407 | 483 | 565 |
| 13 a 14 | | 283 | 359 | 441 | 529 |
| 15 a 16 | | | 389 | 477 | 572 |
| 17 a 20 | | | | 468 | 569 |

Se han usado las siguientes [construcciones de Rokicki y Dogon](https://cube20.org/golomb/). Se verificaron sus diferencias internas en cada lista por separado. Basta la existencia.

~~~text
0 2 14 21 29 32 45 49 54 55
0 3 14 16 20 41 48 53 63 71 72
0 4 6 20 35 52 59 77 78 86 89 99 122 127
0 3 11 13 28 44 76 83 112 113 118 132 136 158 170 179
0 24 30 43 55 71 75 89 104 125 127 162 167 189 206 215 272 275 282 283
~~~

**Prueba corta para seis fallos en el caso separado.** Los pesos $p=14,q=6,r=1$ y las tres filas $321222213210,432333243210,544444543210$ de peso dos se comprueban sumando las columnas. Si $D\le161$, se tiene $14(d-1)+6(R-28)\le76\cdot161-12206=30$. Con $d\ge3$ sería al menos $28+24$, pues $S\ge10$. Luego $d=2$ y $S\le11$. La regla larga empieza por 1, pues un 2 repetiría el diámetro corto. Las otras dos puntas tienen huecos $x,y\ge3$ con $x+y\le8$. Las listas de complementos a $D$ son
$$
 (0,1,x,x+1),\qquad (2,4,2+y,4+y).
$$
El 4 de la segunda lista exige $x\ge5$. Solo quedan $x=5,y=3$, que repiten el 5. Esta prueba no usa la enumeración de las terceras posiciones.

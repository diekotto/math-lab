# Comparación en cada tamaño

Comparamos el [programa límite de Shearer](shearer.md#reducción-a-una-lista) con el teorema 3.1 de [Ma y Yi](https://arxiv.org/pdf/2608.13739#page=4), en el que la cota para la proporción descubierta es
$$
             c_n^F=\frac{(n-1)\gamma_0-2}{2(n-2)},
 \qquad\gamma_0=-\frac{2\sin x_0}{x_0},\quad
 \tan x_0=x_0,\quad\pi<x_0<3\pi/2.
$$
Para $n=6$ gana la cota de Fourier y desde $n=7$ gana el programa lineal. La comparación para seis y siete con las dos cotas publicadas ya está en la sección 5 de Ma y Yi. Aquí comprobamos que esos dos valores de Shearer son los del programa límite completo. Para esos dos tamaños se mantiene el orden incluso al [afinar todas las frecuencias](frecuencias.md).

## 1. Los primeros óptimos

Se usa (4) de la reducción con $\epsilon=0$ y se multiplica por $n$. Así $L=nS$, y las sumas de cualesquiera $k$ distancias y de cualesquiera $k$ complementos se acotan inferiormente por $k^2/2$. La tabla da los valores exactos. La columna de huecos contiene la primera mitad, incluyendo el central si lo hay. Se refleja sin duplicar el central. El tope $L$ incluye holgura.

| $n$ | $L_\infty(n)$ | Huecos | Filas de distancias | Filas de complementos |
|---|---|---|---|---|
| 3 | $3$ | $(9)/8$ | Todas | Todas |
| 4 | $6$ | $(6,9)/4$ | Todas | Todas |
| 5 | $10$ | $(7,12)/4$ | Todas | Todas |
| 6 | $91/6$ | $(18,41,58)/12$ | $2R_1+2R_2$ | $T_2+8T_1$ |
| 7 | $179/8$ | $(24,74,77)/16$ | $2R_2$ | $T_2+4T_1$ |
| 8 | $307/10$ | $(30,73,146,106)/20$ | $2R_2+2R'_2$ | $3T_2+8T_1$ |
| 9 | $649/16$ | $(48,111,278,204)/32$ | $R_1+R_3$ | $T_2+4T_1$ |
| 10 | $415/8$ | $(24,52,159,127,98)/16$ | $R_3+R'_3$ | $T_2+(T_3\setminus\{(2,7)\})+4T_1$ |

Numerar las marcas de 0 a $n-1$. El rango de $(i,j)$, con $i<j$, es $j-i$. El par es exterior si $\min(i,n-1-j)=0$ y segundo exterior si ese mínimo vale uno.

- $R_r$ incluye todos los pares hasta rango $r$ y los exteriores de rango $r+1$.
- $R'_r$ añade a $R_r$ los segundos exteriores de rango $r+1$ y los exteriores de rango $r+2$.
- $T_b$ toma los $b^2$ pares de las primeras $b$ marcas contra las últimas $b$. «Todas» usa una sola fila que contiene todos los pares.

Para comprobar la factibilidad, acumular los huecos desde cero, ordenar las diferencias y comprobar que la suma de las $k$ menores es al menos $k^2/2$ y la de las $k$ mayores es a lo sumo $kL-k^2/2$ para $1\le k\le\binom n2$. En el sentido opuesto, sumar las filas indicadas, con las multiplicidades de la tabla. Para cada hueco $i$ la suma de las multiplicidades de pares $(u,v)$ con $u\le i<v$ es la misma en ambas columnas. Si $A$ es la suma de cuadrados de los tamaños de las filas con multiplicidad y $B$ el doble de la suma de los tamaños de las filas de complementos con multiplicidad, resulta $BL\ge A$. Para $6\le n\le10$ los pares $(A,B)$ son
$$
             (364,24),\ (358,16),\ (1228,40),\ (649,16),\ (1660,32).
$$
Para los tres primeros tamaños la fila total en ambos sentidos da directamente $L\ge\binom n2$. Las operaciones se pueden verificar con el [comprobador de la tabla](../experiments/comparacion.py).

## 2. Comparación

La identidad $\gamma_0=2/\sqrt{1+x_0^2}$ da $\gamma_0<87/200$. En efecto $x_0>4.49$ porque $\delta=3\pi/2-4.49>0.22$ y $\tan\delta>\delta+\delta^3/3>1/4.49$. Se usa que $\tan x-x$ es creciente en el intervalo. Además $\gamma_0\ge4/(3\pi)>14/33$ evaluando el máximo de $-2\sin x/x$ en ese intervalo en $3\pi/2$ como cota inferior.

El programa da $1-\binom n2/L_\infty(n)$. Para seis marcas es $1/91<c_6^F$ por la cota inferior de $\gamma_0$. Para siete a diez, sustituir $\gamma_0$ por $87/200$ en la fórmula de $c_n^F$ y restar este resultado de la cota del programa da, respectivamente,
$$
        \frac{81}{179000},\quad\frac{637}{736800},\quad
        \frac{1537}{227150},\quad\frac{3411}{265600}.
$$
Para $n\ge11$ usar la [fila de rangos hasta 3](shearer.md#una-familia-de-certificados-exactos) que da $L_\infty(n)\ge [3(n-2)^2+12]/4$. Al poner $n=11+t$, la comparación se deduce de
$$
 (2-87/200)[3(n-2)^2+12]-4n(n-2)
                    =(139t^2+902t+615)/200>0.
$$
La comparación con el argumento de distancias cortas vale en todo tamaño como se explica en [la prueba general](shearer.md#una-familia-de-certificados-exactos).

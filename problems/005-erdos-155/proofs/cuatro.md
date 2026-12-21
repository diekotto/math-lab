# Cuatro fallos de k = 3

**Proposición.** Sean $1\le N_1<N_2<N_3<N_4$ con $F(N_i+3)\ge F(N_i)+2$. Entonces
$$
N_4-N_1\ge71.
$$
Si la amplitud es 71 y $p,q,r$ son las tres separaciones en orden cronológico, necesariamente
$$
12\le p\le22,\qquad
35+\mathbf1_{p\ge21}\le p+q\le 50-\mathbf1_{p\ge21},\qquad r=71-p-q.
$$
Son 172 repartos. Todos satisfacen el modelo de recortes que se precisa abajo. Esto no establece que existan cuatro fallos reales.

[Yu, teorema 1](../literature.md) daba 59 desde 64. El valor 70 de [A010895](https://oeis.org/A010895) para dos reglas de ocho marcas solo daría 68 por esta vía. Exigir los huecos 1 y 2 simultáneamente eleva ese 70 a 73.

## Reducción a dos reglas de ocho marcas

Usamos los [umbrales, índices y recortes](separacion.md). Escribimos $m_i=F(N_i)+2$ y $m=m_4$. Los índices aumentan al menos de dos en dos. Además de las exclusiones de 4 a 7 de la prueba anterior, $m_i\ne8$. En efecto $J_8-1\ge28$ contando diferencias y $J_7-1\le25$ por $(0,1,4,10,18,23,25)$. Si $N_1=1$, entonces $m_2\ge9$, $m\ge13$ y $N_4-N_1\ge\binom{13}2-3=75$. Suponemos en adelante $N_1>1$.

Ahora $m\ge9+6=15$. En un óptimo de $m$ marcas, las ocho primeras y las ocho últimas tienen a lo sumo una marca en común. Orientamos y medimos hacia dentro para obtener
$$
a=(0,1,a_2,\ldots,a_7),\qquad b=(0,2,b_2,\ldots,b_7).
$$
Las 56 diferencias interiores positivas son distintas en conjunto. Sean
$$
C_s=\max_{0\le i\le s}(a_i+b_{s-i}).
$$
En particular
$$
\max(a_7,b_7)\le C_7\le J_m-J_{m-7}\le J_m-J_{m_1-1}= N_4-N_1+2.
$$
Los recorridos siguientes dan $\max(a_7,b_7)\ge73$, de donde sale la cota 71. Si la amplitud es 71, todas las desigualdades son igualdades y $m_i=m-2(4-i)$ por monotonía estricta.

## Comprobación finita

Ejecutar en la carpeta 005. Un solo proceso por vez. Probado con Apple Clang 21.0.0 y Python 3.15.3 sin bibliotecas externas. El recorrido doble tarda unos cinco segundos de CPU en la máquina del laboratorio.

```bash
set -euo pipefail
c++ -std=c++20 -O3 -Wall -Wextra -Werror -pedantic experiments/cuatro.cpp -o /tmp/erdos155-cuatro
/tmp/erdos155-cuatro | python3 -B experiments/repartos.py
```

[El enumerador](../experiments/cuatro.cpp) contrasta dos árboles hasta el tope indicado, incluido. Sus únicas utilidades comunes de búsqueda son las operaciones elementales sobre bits. El bit de índice $d$ representa una diferencia o una posición $d$. Inicialmente están ocupadas las diferencias 1 y 2 y se añade el bit cero para excluir repeticiones de posición. Las posiciones 0 a 73 ocupan 74 bits. Para crear el intervalo se usa además el bit de índice 74 como límite exclusivo. Los desplazamientos de máscaras de 128 bits sin signo pueden descartar bits por encima de 127 al desplazar hacia la izquierda. Esos bits representan posiciones mayores que el tope y nunca se vuelven a desplazar hacia la derecha. Solo se desplaza a la derecha la máscara independiente de marcas reflejadas.

| Marcas por lado | Tope | Izquierdas sin distancia 2 | Pares por cada recorrido | Menor máximo |
|---|---|---|---|---|
| 4 | 14 | 28 | 2 | 14 |
| 6 | 37 | 5459 | 11 | 37 |
| 8 | 73 | 2547258 | 13 | 73 |

**Alternos.** Se prolongan las dos listas por turnos. Con $i,j$ marcas y tope $M$ quedan $t=2n-i-j$ huecos consecutivos por rellenar, todos distintos y aún libres. Si $g_1<g_2<\cdots$ son las diferencias libres, la suma de esos huecos es a lo sumo $2M-a_{i-1}-b_{j-1}$ y al menos $g_1+\cdots+g_t$. Al acotar el hueco siguiente, se reserva para los demás la suma de los $t-1$ menores libres. Por separado se reservan en el lado elegido los $n-k-1$ menores, donde $k$ es el número de marcas puestas en ese lado. En el intervalo que queda se eliminan todas las posiciones a distancia usada de una marca del lado. Las diferencias nuevas son distintas entre sí por tener un extremo común.

**Por lados.** Primero se completa la izquierda evitando la distancia 2 y sin la poda de sumas. Para la derecha se guardan las posiciones individuales compatibles con el prefijo actual y las distancias izquierdas. Al añadir $x$ como siguiente posición se calculan las diferencias nuevas desplazando la máscara de bits $M-b_j$ en $M-x$ a la derecha. Se descarta todo $y>x$ tal que $y-x$ sea una diferencia usada, incluidas las recién añadidas. Esto basta para mantener el invariante. En efecto, una igualdad $y-b_j=x-b_k$ con marcas anteriores implicaría $y-x=b_j-b_k>0$, que también se descarta. La posición que se prueba es siempre la menor que queda y las menores ya saltadas se omiten en la rama. Se corta si no hay tantas posiciones compatibles como marcas pendientes.

Ambos recorridos comparan las listas completas tras ordenar. [El contraste en Python](../experiments/repartos.py) comprueba de nuevo las 56 diferencias de cada par, sin máscaras, y evalúa los recortes.

## Los repartos de 71

Los tres saltos sucesivos entre fallos han de dejar en el último óptimo
$$
(C_1,\ldots,C_7)\le(2,r,r+2,q+r,q+r+2,71,73)
$$
coordenada a coordenada. De los trece pares solo tres tienen $C_7\le73$.

| $a$ | $b$ | $C_1,\ldots,C_7$ |
|---|---|---|
| 0 1 4 26 31 49 59 73 | 0 2 13 19 34 54 63 70 | 2 13 26 34 54 63 73 |
| 0 1 6 23 37 41 67 70 | 0 2 11 21 45 53 60 73 | 2 11 23 45 53 67 73 |
| 0 1 11 18 39 51 55 64 | 0 2 5 24 32 47 67 73 | 2 11 24 39 51 67 73 |

Por $C_5$ se tiene $p\le22$ y si $p\ge21$ solo sirve la última fila. Por $C_3$ se tiene $r\ge21$ y $r\ge22$ en esa última fila. Además $p\ge12$ y $p+q\ge35$ por [dos y tres fallos](separacion.md). En caso de igualdad en 35, $q\ge15$, luego $p\le20$. Esto da las desigualdades del enunciado.

Aquí el modelo exige que para cada fallo posterior al primero haya un par de listas con todas las diferencias internas distintas y huecos 1 y 2, que satisfaga simultáneamente los topes de recorte hasta el índice anterior al primer salto. No exige que los óptimos de distintos tamaños se contengan entre sí. Para cada reparto permitido se puede usar

- en el cuarto fallo, la segunda fila si $p\le20$ y la tercera en otro caso,
- en el tercero, $(0,1,5,11,23,37)$ y $(0,2,9,17,30,33)$ si $q\ge15$, con $C=(2,9,17,30,37)$,
- en el único caso restante del tercero, $(p,q)=(22,14)$, las listas $(0,1,10,16,34,38)$ y $(0,2,5,13,25,32)$ con $C=(2,10,16,34,38)$,
- en el segundo, $(0,1,6,14)$ y $(0,2,9,12)$ con $C=(2,9,14)$.

Los extremos cortos del tercero satisfacen los topes $(2,q,q+2,p+q,p+q+2)$ y los del segundo $(2,p,p+2)$. El recuento es $9\cdot16+2\cdot14=172$. Para elevar 71 hará falta otra restricción. Estas verificaciones usan aritmética exacta en C++ y Python. El certificado de Lean para los recortes llega a tres fallos.

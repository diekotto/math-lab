# Sobre los vértices de grado alto

**Resultados.** Sea $G\subseteq Q_9$ sin cuadrados completos.

- Un vértice de grado siete tiene otro de grado a lo sumo cinco a distancia como máximo tres, salvo que haya un cuadrado de dos lados opuestos elegidos por alguno de sus vecinos. Si todos los demás vértices a esa distancia tienen grado al menos seis, por **cada** vecino de grado seis a través de una arista ausente ha de pasar uno de esos cuadrados. Existe al menos uno de esos vecinos.
- Con 1534 aristas el grado máximo es a lo sumo ocho. Un grado ocho requiere más cuadrados vacíos que de lados opuestos.
- Con 1534 aristas, si no hay cuadrados vacíos ni de lados opuestos, solo quedan dos perfiles de grados. En ambos hay al menos 500 vértices de grado seis. Si hay un grado cuatro, sus cuatro direcciones elegidas son precisamente las cuatro de 171 aristas.

Aquí no se limita el número de cuadrados de dos lados contiguos. Llamamos $Z,O$ a los números de cuadrados vacíos y de lados opuestos, $Z_x,O_x$ a los que pasan por $x$, y usamos $y_x=6-d_x$ con $d_x$ el grado. Las distancias son del cubo completo.

## 1. Estrellas cerca de un vértice

Para $d=d_x$, sean $R$ las $r=9-d$ direcciones ausentes en $x$ y $S$ las elegidas. Entre los vecinos elegidos de $x$ se cumple

$$\sum_{j\in S} d_{x^j}\le d(1+r)+\binom d2,\qquad
\sum_{j\in S}y_{x^j}\ge d(d-7)/2.\tag{1}$$

Aquí $x^j$ es $x$ con el bit $j$ cambiado. En las direcciones de $R$ se permiten todos los enlaces y por cada pareja de $S$ solo uno de los dos lejanos. Para $d=7$, si todos los vecinos elegidos tienen grado al menos seis, han de tener grado seis, todos los enlaces hacia $R$ están elegidos y hay un solo enlace lejano por pareja de $S$. En particular $O_x=0$.

Sea $W_x$ el conjunto de parejas $ij$ tales que el vértice $x^{ij}$ está unido tanto a $x^i$ como a $x^j$. No hay parejas dentro de $S$. Contando las salidas desde los vecinos en $R$ se obtiene

$$|W_x|=\sum_{i\in R}d_{x^i}-\binom r2+Z_x-O_x.\tag{2}$$

Para dos direcciones de $R$ restamos uno al número de salidas, salvo en el cuadrado vacío. Para una sola dirección en $R$, una salida desde su vecino solo deja de dar una pareja de $W_x$ en el caso de lados opuestos.

Cada pareja $ij\in W_x$ ocupa $d_{x^{ij}}-2$ ternas. Una terna se ocupa si en la cara tridimensional correspondiente hay una estrella de tres brazos con centro $x^{ij}$. Dos centros de la paridad de $x$ compartirían dos vecinos en esa cara y completarían un cuadrado. Las ternas enteramente en $S$ están ya ocupadas por $x$. Por tanto

$$\binom d3+\sum_{ij\in W_x}(d_{x^{ij}}-2)\le84.\tag{3}$$

Esta es la cuenta de estrellas de [Zhou y colaboradores, lema 2.3](../literature.md#pregunta-y-cotas), aplicada alrededor de un vértice.

## 2. Una arista ausente desde un grado siete

Sea $v$ de grado siete sin vecinos elegidos de grado inferior a seis. Fijemos una dirección ausente $i$ de $v$ y pongamos $x=v^i$. Escribimos $d=d_x$, $r=9-d$ y conservamos $S,R$ en $x$. Por (1) en $v$, las siete direcciones elegidas $j$ de $v$ dan las siete parejas $ij$ de $W_x$ que contienen $i$. Los siete centros son vecinos elegidos de $v$, de grado seis. Ocupan $7\cdot4=28$ ternas distintas con $i$, **todas** las que contienen $i$.

Las demás parejas forman un grafo $B$ sobre las ocho direcciones restantes. Sea $b=|B|$ y sea $H$ el número de ternas de esas direcciones que no están enteramente en $S$ ni contienen una pareja de $B$. Por (2) y (3),

$$\begin{aligned}
b&=b_0-\sum_{j\in R\setminus\{i\}}y_{x^j}+Z_x-O_x,\qquad b_0=6r-6-\binom r2,\\
4b&\le56-\binom d3-H+\sum_{jk\in B}y_{x^{jk}}.
\end{aligned}\tag{4}$$

Con $y^+=\max(y,0)$ queda la siguiente restricción enteramente local.

$$4\left(O_x+\sum_{j\in R\setminus\{i\}}y^+_{x^j}\right)+
\sum_{jk\in B} y^+_{x^{jk}}\ \ge\ g(d).$$

| $d$ | 2 | 3 | 4 | 5 | 6 | 7 |
|---:|---:|---:|---:|---:|---:|---:|
| $b_0$ | 15 | 15 | 14 | 12 | 9 | 5 |
| $g(d)$ | 4 | 5 | 4 | 3 | 1 | 0 |

Para la cota básica basta usar $4b_0+\binom d3-56$. En los grados cinco, seis y siete ganamos una unidad. Si $b>b_0$ basta la segunda línea de (4). Si $b\le b_0$, veamos que $H\ge1$. Para que toda terna con una dirección exterior a $S$ y dos de $S$ contenga una pareja, cada dirección exterior necesita al menos $d-1$ vecinas en $S$. Con $d=6,7$ harían falta diez o seis parejas respectivamente. Con $d=5$ hacen falta doce y una más para la terna de las tres direcciones exteriores.

**Consecuencia.** Supongamos que en torno a $v$ hasta distancia tres los demás grados son al menos seis. Cada vecino a través de una arista ausente tiene grado seis o siete por (1). No pueden tener ambos grado siete. En tal caso en $v$ se tendría $|W_v|\ge14-1=13$ por (2) y $O_v=0$, mientras que en (3) se necesitaría $35+4\cdot13\le84$. Para cada vecino $x$ de grado seis por una ausencia la tabla impone $O_x\ge1$. Si hay dos, los cuadrados son distintos, pues un cuadrado por ambos pasaría por $v$. Esto prueba la primera afirmación sin hipótesis global sobre los grados o el número de aristas.

## 3. Con 1534 no puede haber grado nueve

Usaremos la [prueba del reparto](grados.md) incluyendo sus casos de igualdad. Sean $D=Z-O$ y

$$T=\sum_x y_x(y_x-1)/2=4+D,\qquad
U=\sum_x y_x(y_x+1)/2=8+D.$$

Cada clase de paridad suma dos en $y$. Por (1), si hay un grado ocho la otra clase tiene al menos cuatro unidades positivas de $y$, por lo que también tiene al menos dos unidades negativas. A $T$ aporta al menos dos, además de las tres del grado ocho. Luego $D\ge1$.

Supongamos que en el origen hay grado nueve. Por el mismo argumento en la clase opuesta hay al menos nueve unidades positivas y siete negativas. Entonces $T\ge6+7=13$, es decir $D\ge9$. En el reparto del apartado 1 de [grados](grados.md), las tres unidades de $U$ del origen no pueden usarse porque no hay allí aristas ausentes. Así

$$D\le \tfrac23(U-3),\qquad D\le10.$$

La igualdad final obligaría a que todos los cuadrados vacíos quedasen exactamente cubiertos tras las transferencias y no se perdiese ninguna aportación de los demás vértices ni de los cuadrados de lados opuestos. El [apartado 4 del reparto](grados.md#4-la-igualdad-global) descarta primero las fuertes, luego la multiplicidad dos y después la multiplicidad uno. Su argumento solo usa el reparto completo en las esquinas de los cuadrados vacíos y en las incidencias de lados opuestos. El origen no pertenece a ninguno. Por tanto no quedarían cuadrados vacíos, contradicción.

Solo queda $D=9$, $T=13$. Todos los costes anteriores son exactos. Los nueve vecinos del origen tienen grado cinco, en su misma clase de paridad hay siete grados siete y los demás son de grado seis. En la paridad del origen hay cinco grados cinco además del origen y el resto son grados seis. Hay un único enlace lejano elegido en cada pareja de direcciones desde el origen por igualdad en (1). Cada punto de peso dos se une mediante una arista ausente a exactamente un vecino del origen. Por tanto al menos cuatro de los nueve vecinos del origen **no** tienen vecino de grado cinco por una arista ausente. Fijemos uno de ellos, $v$.

### El excedente en cada uno de esos cuatro vecinos

Recordemos las cantidades de [grados](grados.md#1-qué-se-reparte). Cada arista ausente en $v$ recibe $1/6$ del vértice, que distribuye entre sus $t$ cuadrados vacíos. Un cuadrado de lados opuestos reparte $1/2$ por ausencia, salvo frente a una fuerte, donde deja $4/9$. Una fuerte tiene ambos extremos de grado cinco. En cada cuadrado vacío por $v$, las otras tres esquinas tienen grado al menos seis. La opuesta está a distancia tres del origen y las dos adyacentes cumplen la elección de $v$. En particular las cuatro multiplicidades $t$ del cuadrado están en $\{1,2\}$, y el cuadrado no contiene ninguna especial que necesite una reserva.

En las aristas que tocan $v$ no puede haber reparto reducido. Son aristas entre los pesos uno y dos y un traslado transversal nunca tiene pesos uno y dos. En cada arista lejana, entre pesos dos y tres, a lo sumo un traslado puede ser fuerte. Debe bajar los pesos en uno, porque todos los grados cinco de la paridad impar son vecinos del origen. De los dos bits comunes a ambos extremos, uno al quitarse daría una arista por $v$, con un extremo de grado distinto de cinco. Solo queda una posibilidad.

Si una de las cuatro aristas ausentes en $v$ no tiene cuadrado vacío se pierde $1/6$ directamente. En otro caso hacemos un grafo en esas cuatro direcciones, poniendo una pareja por cada cuadrado vacío. Sus grados son los cuatro valores de $t$ en $v$. Con todos los grados uno o dos, o hay una pareja de grados dos o es un emparejamiento perfecto.

- Si una pareja tiene ambos grados dos, el vértice aporta $1/6$ al cuadrado. Con las otras multiplicidades uno hay al menos cuatro incidencias de lados opuestos por [la cota (2)](grados.md#2-cuenta-local-en-un-cuadrado-vacío). Cada una deja al menos $1/4$. Si alguna multiplicidad lejana es dos, hay al menos cinco incidencias y cada una deja al menos $2/9$. En ambos casos sobran como mínimo $1/6$.
- En el emparejamiento hay dos cuadrados y $v$ aporta $1/3$ a cada uno. Con cero o dos multiplicidades lejanas iguales a dos hacen falta al menos dos o cuatro incidencias respectivamente. Aportan al menos $8/9$ en total. Con una única multiplicidad lejana igual a dos hacen falta tres incidencias y solo una puede aportar menos de $1/4$. Por tanto sobran al menos $1/3+2/9+2/4-1=1/18$ en cada cuadrado.

Hemos perdido o dejado sin usar al menos $1/9$ por cada uno de los cuatro vecinos. Ningún cuadrado vacío contiene dos de ellos, porque pasaría por el origen. En total sobran al menos $4/9$, pero $\frac23(U-3)-D=\frac23\cdot14-9=1/3$. Contradicción.

## 4. Dos perfiles si solo hay cuadrados impares y de dos lados contiguos

Con 1534 aristas y $Z=O=0$ tenemos $T=4$ y el grado no supera siete. En cada dirección hay al menos 170 aristas por la [cota de 682](../literature.md#pregunta-y-cotas), luego en al menos cinco direcciones hay exactamente 170 y las dos caras tienen 682. En cada cara $F$ la identidad de grados da

$$\sum_{x\in F}(d_F(x)-5)(d_F(x)-6)/2=2+3(682-|E(F)|).$$

En las de 682 no caben grados internos por debajo de cuatro. Por lo tanto tampoco hay grados globales inferiores a cuatro. Un grado cuatro solo puede elegir direcciones con más de 170 aristas. De existir, hay exactamente cuatro direcciones de 171, y en cada una el grado cuatro pertenece a la cara de 681. Dos grados cuatro tendrían que estar en la misma cara de 681, donde sus grados internos tres gastarían seis unidades de las cinco disponibles. Así hay a lo sumo uno.

Como $T=n_4+n_7=4$ y $2n_4+n_5-n_7=4$, para $n_j$ vértices de grado $j$ quedan

| $n_4$ | $n_5$ | $n_6$ | $n_7$ |
|---:|---:|---:|---:|
| 0 | 8 | 500 | 4 |
| 1 | 5 | 503 | 3 |

En particular cada grado siete de esos perfiles necesita un grado cuatro o cinco a distancia como máximo tres por el apartado 2. Son condiciones necesarias. No se ha demostrado que se pueda realizar ninguno de los dos perfiles.

[Revisión y controles](../review/2026-12-19-grados-altos.md).

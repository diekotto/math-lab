# A5 · Qué perdemos al limitar los exponentes a X

[Cocientes primos](cocientes-primos.md) · [Aproximación efectiva](aproximacion.md) · [Fuentes](../literature.md)

Para $X\ge k$ entero y $k$ fijo, denotemos

$$
f_k(X)=\min_{A\subseteq[1,X],\, |A|=k}(1-D(A)),\qquad f_k^*=1-S_k.
$$

**Teorema.** Sin hipótesis sobre primos de Wieferich, para $X\to\infty$ se cumple

$$
1\le\frac{f_k(X)}{f_k^*}\le 1+O_k\left(\frac1{X^2\log^2 X}\right).
\tag{1}
$$

Más precisamente, para cada patrón $P$ de A2 hay $\gg_k X^k/(\log X)^{\binom{k}{2}}$ listas etiquetadas en esa caja que reproducen sus particiones para **todos** los primos $p\le c_k X\log X$ y cuya pérdida relativa frente a $P$ satisface la misma cota, con $c_k>0$. En particular, para reproducir un patrón hasta $Y$ basta una caja de tamaño $O_k(Y/\log Y)$. Las constantes y el comienzo del régimen asintótico pueden depender mucho de $k$. Para una tolerancia concreta está la [construcción con constantes](aproximacion.md).

El caso $k=1$ es inmediato. Supongamos $k\ge2$.

## 1. Criba de pares de primos

Para $0<c<C$ fijos y **uniformemente en el entero $j\ge1$**, se tiene

$$
\#\{\ell\in[cN,CN]:\ell,\ j\ell+1\text{ primos}\}
\ll_C \left(\frac j{\varphi(j)}\right)^2\frac{N}{\log^2 N}
\tag{2}
$$

para $N$ suficientemente grande en función de $c,C$. Es la clase de cota de la criba de Brun o Selberg para dos formas. Damos el detalle de la uniformidad que nos hace falta.

Sea $A$ el conjunto contado, $M=|A|$, $z=N^{1/4}$, $S(x)=\sum_{n\in A} e^{2\pi i nx}$. Para todo primo $q\le z$ que no divide a $2j$, los dos residuos $0,-1/j$ están prohibidos en $A$. La función

$$
h_q(n)=1-\tfrac q2\,1_{n\bmod q\in\{0,-1/j\}}
$$

vale 1 en $A$, tiene media cero módulo $q$ y media de cuadrados $(q-2)/2$. Para $d\le z$ libre de cuadrados coprimo con $2j$, el producto $h_d=\prod_{q\mid d} h_q$ tiene desarrollo de Fourier solo en fracciones reducidas $a/d$. Esto se sigue del teorema chino y de que cada frecuencia local es no nula. Por Parseval la suma de cuadrados de los módulos de los coeficientes es $\prod_{q\mid d}(q-2)/2$. De $M=\sum_{n\in A}h_d(n)$ y Cauchy obtenemos

$$
\sum_{a\bmod d}^{*}|S(a/d)|^2\ \ge\ M^2\prod_{q\mid d}\frac2{q-2}.
$$

Incluimos $d=1$ con frecuencia cero. Al sumar, los puntos del círculo distan al menos $1/z^2$. En intervalos disjuntos $I$ de longitud $1/N$ centrados en ellos, el valor de $|S|^2$ en el centro se acota por $N\int_I|S|^2+\int_I|(|S|^2)'|$. La suma es a lo sumo $NM+2\|S\|_2\|S'\|_2\ll_C NM$ por Parseval.

Para acotar inferiormente la suma de los pesos de la derecha, usemos todos los productos de primos $q\le w=z^{1/16}$ que no dividen a $2j$. Bajo los pesos normalizados la esperanza de $\log d$ es $\sum 2\log q/q\le4\log w$ por la [cota del factorial](aproximacion.md#3-criba-elemental-del-siguiente-exponente). Al menos tres cuartas partes del peso tienen $d\le z$ por Markov. El peso total es

$$
\prod_{\substack{q\le w\\q\nmid 2j}}\left(1+\frac2{q-2}\right)
\ge\left(\frac{\varphi(2j)}{2j}\right)^2
   \prod_{q\le w}(1-1/q)^{-2}
\ge \left(\frac{\varphi(j)}{2j}\log w\right)^2.
$$

La última cota usa que el producto de Euler sin el cuadrado incluye todos los términos de la suma armónica hasta $w$. Juntando las estimaciones resulta (2).

## 2. Eliminar unos pocos cocientes

Pongamos $v_j=(j/\varphi(j))^2$. Se tiene $\sum_{j\le J}v_j\ll J$. En efecto, expandimos $\prod_{q\mid j}(1+u_q)$ con $u_q=(1-1/q)^{-2}-1=O(1/q)$. La media se acota por $\prod_q(1+u_q/q)<\infty$. Por intervalos diádicos $\sum_{j>J}v_j/j^2\ll 1/J$.

Fijemos constantes $\delta>0$ pequeña y $D>0$ grande. Entre los primos $\ell\in[cN,CN]$ descartamos los siguientes.

1. Si existe $j\le\delta\log N$ con $j\ell+1$ primo, descartamos $\ell$. Por (2) cuestan $O_C(\delta N/\log N)$.
2. Si $\sum_{j>\delta\log N,\ j\ell+1\ \mathrm{primo}}j^{-2}>D/\log^2 N$, descartamos $\ell$. Por (2), la cota diádica y Markov, cuestan $O_C(N/(\delta D\log N))$.

Las constantes implícitas son independientes de $\delta,D$. Para todo primo restante se tiene

$$
p\text{ primo},\quad p\equiv1\bmod\ell
\quad\Longrightarrow\quad p>c\delta N\log N,\qquad
\sum_{\substack{p\ \mathrm{primo}\\p\equiv1\bmod\ell}}p^{-2}
\le\frac{D}{c^2 N^2\log^2 N}.
\tag{3}
$$

## 3. Imponerlo a todas las parejas

Usamos la [caja de formas lineales de complejidad uno](cocientes-primos.md#2-un-sistema-de-formas-de-complejidad-a-lo-sumo-uno) con $\lambda=1$ y $N=\lfloor X/((2k+1)T)\rfloor$. Hay $\gg_P N^k/(\log N)^s$ listas dentro de $[1,X]$, con $s=\binom k2$, cuyas diferencias satisfacen $a_j-a_i=g_{ij}\ell_{ij}$ con todos los cocientes primos entre $cN$ y $CN$, para algunas constantes del patrón. Podemos pedir que todos los cocientes sean distintos. Cada igualdad de dos formas diferentes cuesta a lo sumo $O_P(N^{k-1})$ tuplas incluso antes de exigir primalidad.

Para una pareja dada, la proporción de las listas iniciales con cociente en cualquier conjunto $E$ de primos del intervalo es a lo sumo

$$
O_P\left(\frac{|E|\log N}{N}\right)+o(1).
$$

En efecto, por el [segundo momento al pegar dos grafos](cocientes-primos.md#3-cuánto-pesa-una-arista-en-las-soluciones), basta contar los pares de extremos y el error es uniforme en $E$. Son $O(N)$ pares por valor entre $\asymp_P N^2/\log N$ pares con cociente primo. Aplicamos esto a los descartes de la sección 2 y sumamos sobre las $s$ parejas. Escogiendo primero $\delta$ suficientemente pequeña y después $D$ suficientemente grande conservamos al menos la mitad de las listas para todo $N$ grande.

Para una colisión nueva en la pareja $ij$, necesariamente $d_p=b\ell_{ij}$ con $b\mid g_{ij}$. Para $N$ grande, [el primo es de Wieferich](cocientes-primos.md#1-qué-primos-pueden-estropear-la-construcción), así que $\ell_{ij}\mid p-1$. El periodo no puede dividir ninguna otra diferencia porque los cocientes son distintos y mayores que todos los $g$. En ese primo la modificación es una sola fusión de dos etiquetas. Por (3) y la [cota relativa por fusión](aproximacion.md#1-cuánto-cuesta-juntar-dos-etiquetas), el fallo se multiplica a lo sumo por

$$
\exp\left(\frac{\alpha^{-2}sD}{c^2N^2\log^2 N}\right)
=1+O_P\big((X\log X)^{-2}\big).
$$

Hay finitos patrones para $k$ fijo. Podemos uniformizar las constantes y aplicar el resultado a un ganador, que existe en el espacio de patrones por A2. Se obtiene (1).

**Qué queda.** Incluso una sucesión de cajas que logre (1) puede usar representantes distintos con una colisión extra en cada una. La demostración no da una caja en la que el cociente tenga que valer exactamente 1.

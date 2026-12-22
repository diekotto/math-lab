# Frecuencia de los tramos dispersos

Usamos logaritmos naturales. Para $0<\theta<\log 2$ escribimos
$$
 \delta(\theta)=1-\frac{\theta}{\log 2},\qquad
 \rho(\theta)=2e^{-\theta}-1.
$$
Para un conjunto de índices $E\subset[3,X]$ pediremos las dos desigualdades
$$
 \frac1{\log\log X}\sum_{n\in E}\frac1{n\log n}
       \ge\delta(\theta)-o(1),\qquad
 \frac1{\log X}\sum_{n\in E}\frac1n
       \ge\rho(\theta)-o(1).                                      \tag{1}
$$
El conjunto puede depender de $X$. En cada fila de la tabla son fijos los parámetros $C>0$ o $B>0$, y $\gamma$ si aparece. El error tiende a cero uniformemente en la lista o el punto final. Se toman solo las filas en que $0<\theta<\log 2$.

| Índices que integran $E$ | $X$ | $\theta$ |
|---|---|---|
| $h_j>Cj^2\log j$ para los últimos $j$ de $t$ fallos de paso tres | $t$ | $C/4$ |
| $t_M(h)<B\sqrt{h/\log h}$ | $H<M$ | $1/(2B^2)$ |
| $F(M)-F(M-h)<B\sqrt{h/\log h}$ | $H<M$ | $2/B^2$ |
| $A(n)<B\sqrt{n/\log n}$ para una lista con $P_A(r)\le\gamma r$ | $X$ | $4\gamma/B^2$ |

Como en [la prueba por escalas](escalas.md), $h_j=N_t-N_{t-j+1}+2$ para cualesquiera fallos $1\le N_1<\cdots<N_t$. Como en [la prueba del segundo momento](momentos.md), $t_M(h)$ cuenta los fallos en $[M-h,M-3]$. Por último, $A$ es una lista creciente de enteros no negativos, $A(n)$ cuenta sus marcas hasta $n$ y $P_A(r)$ sus pares a distancia positiva a lo sumo $r$.

Por ejemplo, con $C=2$ la proporción con peso $1/j$ es al menos $2/\sqrt e-1-o(1)$, aproximadamente un 21,3 %. Esto es condicional a tener listas largas de fallos. Para la última fila con una regla infinita de multiplicidad $g=\gamma$, [el corolario 2 de iis:2611.00077](../literature.md#frecuencia-y-modelos-de-las-dos-puntas) da (1) con $\theta=2\sqrt{g\log 2}/B$ y umbral no estricto. La nueva $\theta$ es estrictamente menor para $B>2\sqrt{g/\log2}$. La mejora procede del segundo momento.

## 1. Pasar de cada ventana a las dos densidades

Basta que el complemento $D=[3,X]\setminus E$ cumpla, para todo $V\le X$,
$$
 \sum_{\sqrt V<n\le V,\ n\in D}\frac1{n\log n}\le\theta+o(1)          \tag{2}
$$
cuando $V\to\infty$, con error uniforme. En esa ventana la suma sobre todos los índices es $\log2+o(1)$. Así se obtiene para $E$ al menos $\log 2-\theta-o(1)$. Repitiendo con $V=X,\sqrt X,X^{1/4},\ldots$ hasta un umbral fijo grande y haciendo luego crecer el umbral, se deduce la primera desigualdad de (1).

Para la segunda, si $\theta<\theta'<\log 2$, pongamos $Y=V^{\exp(-\theta')}$. La suma de $1/(n\log n)$ en $Y<n\le V$ es $\theta'+o(1)$ y supera la de $D$ en toda la ventana. Multiplicando por $\log n$ se conserva la comparación, pues los términos exclusivos de la cola se multiplican por al menos $\log Y$, y los exclusivos de $D$ por a lo sumo ese valor. Por tanto
$$
 \sum_{\sqrt V<n\le V,\ n\in E}\frac1n
 \ \ge\ (e^{-\theta'}-1/2)\log V-o(1).
$$
Sumando desde $X$ hacia abajo, $\sum\log V=2\log X-O(1)$ para cada umbral fijo. Basta hacer $\theta'\downarrow\theta$. Es la misma ordenación de pesos que en el corolario citado.

## 2. Tramos con el último fallo fijado

Para (2) en la primera fila tomamos $T=\lfloor V/2\rfloor$, $R=\sqrt{T/2}$. La [desigualdad (8)](escalas.md#4-suma-de-los-recíprocos) da
$$
 \sum_{\sqrt V\log V<j\le T}\frac{j}{h_j}
 \le \frac14+O(1/\log V)
$$
porque $h_j\ge j^2$. Si $j\in D$, entonces $1/(j\log j)\le Cj/h_j$. Los intervalos omitidos, desde $\sqrt V$ hasta $\sqrt V\log V$ y de $T$ a $V$, solo cuestan $O((\log\log V)/\log V)$ en el peso de (2). Se puede tomar $T$ así incluso en el modelo de dos listas de $2t$ marcas con un límite conjunto $P(r)\le r$ y al menos $2j$ marcas en cada lista hasta $h_j$. En efecto (8) usa solo la suma de las ventanas o [las filas por rango](rangos.md), y $h_j\ge j^2$ se deduce contando los pares de las primeras $2j$ marcas.

## 3. Longitudes con el mismo punto final

En la última fila, para $U=\sqrt V(\log V)^2$, la [cota (3) de Hardy](momentos.md#1-estimación-para-una-familia-con-presupuesto-de-diferencias) con ventana $W=\sqrt V\log V$, truncando en $V+1$, da
$$
 \sum_{U<n\le V}\frac{A(n)^2}{n^2}\le4\gamma+o(1).
$$
En efecto la integral desde $n$ hasta $n+1$ domina $A(n)^2/(n(n+1))$ y basta multiplicar por $1+1/U$. En $D$ se tiene $B^2/(n\log n)\le A(n)^2/n^2$. El trozo entre $\sqrt V$ y $U$ apenas cuesta $o(1)$ en (2).

En la tercera fila usamos la misma prueba con dos listas y $\gamma=1$, las dos puntas de longitud $\lfloor M/2\rfloor$ de un óptimo en $[1,M]$, midiendo ambas desde 1. Para $h\le M/2$ el incremento está acotado por ambas cuentas. Se obtiene un límite $2+o(1)$ para la suma de los cuadrados de los incrementos divididos por $h^2$ en $U<h\le\min(V,M/2)$. Los demás tamaños hasta $V$ tienen masa $O(1/\log V)$ en (2). Por último $2t_M(h)\le F(M)-F(M-h)$ porque cada fallo consume dos incrementos distintos y no comparten ninguno. Así se obtiene la segunda fila.

La [construcción en bandas](bandas.md) prueba que no puede aumentarse ninguna de las dos proporciones usando solo el límite acumulado de diferencias en las listas. Para las cuentas de $F$ y de los fallos el límite del método se entiende con sus cotas por recortes. La construcción no suministra fallos reales ni una sucesión infinita de Sidon.

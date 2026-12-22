# El término principal en el modelo de recortes

Tomemos el [modelo de dos listas](bandas.md#1-qué-se-mantiene) con $2t$ marcas cada una y límite conjunto de $D$ pares a distancia a lo sumo $D$. En este modelo se puede conseguir
$$
 \max_{\lceil\sqrt t\rceil\le j\le t}\frac{h_j}{j^2}
 \le 2\log t+4\log 2+4\gamma_E-2+o(1)
 = 2\log t+3{,}081451\ldots+o(1).
$$
La [cota inferior](raiz.md) da $2\log t+2{,}262033\ldots-o(1)$ en el mismo modelo sin necesidad del paso de los recortes solapados. Por tanto el coeficiente 2 es óptimo en esta relajación, con una diferencia inferior a $0{,}82$ entre los dos términos constantes. Se usan listas diferentes en cada tamaño. No se fabrican fallos de Erdős 155.

## Listas

Sea $n=2t$ y
$$
 u=\tfrac12\log(2n)+\gamma_E-\tfrac12+n^{-1/5}.
$$
Se empieza por $0,1$ y $0,2$ respectivamente y se ponen $a_i=b_i=\lfloor u i^2\rfloor$ para $2\le i<n$. Para $t$ grande los huecos desde el índice 1 son al menos 12. Definimos $C_s=\max_{i+l=s}(a_i+b_l)$ hasta $s=n-1$ y $h_j=C_{2j-1}$. Entonces $C_1=2$ y $C_{s+1}\ge C_s+12$ para $1\le s<n-1$. Se cumplen los recortes mixtos y se pueden colocar las parejas de saltos como en [el ejemplo en bandas](bandas.md). Como $a_i,b_i\le ui^2$ en todos los índices, se tiene $h_j\le u(2j-1)^2\le 4uj^2$.

## Diferencias de cuadrados en una caja

Para $Y\ge1$ sea
$$
 Q_n(Y)=\#\{(i,j):1\le i<j\le n,\ j^2-i^2\le Y\}.
$$
Probaremos uniformemente para $1\le Y\le n^2$ que
$$
 \frac{Q_n(Y)}{Y}\le
 \tfrac14\log(2n)+\tfrac12\gamma_E-\tfrac14+O(Y^{-1/2}).        \tag{1}
$$
Sin exigir $j\le n$, se cuenta por $d=j-i$:
$$
 Q_\infty(Y)=\sum_{d\le\sqrt Y}
       \left\lfloor\frac{Y}{2d}-\frac d2\right\rfloor
 =Y\left(\tfrac14\log Y+\tfrac12\gamma_E-\tfrac14\right)+O(\sqrt Y).
$$
En cada fila se admiten a lo sumo $n-d$ enteros $i$ ya que $d\le\sqrt Y\le n$. Se pierden por lo menos $(Y/(2d)-n)_+-1$ al truncar. El término positivo se anula para $d>\sqrt Y$. Con $z=Y/(2n)$ se obtiene como cota para $Q_n(Y)/Y$ el lado derecho de (1) más
$$
 R(z)=\tfrac14\log z-\tfrac12\sum_{d\ge1}(1/d-1/z)_+ .
$$
El máximo de $R$ es cero en $z=1$. Es creciente hasta allí, continua y tiene derivada $(z-2\lfloor z\rfloor)/(4z^2)\le0$ para $z>1$ no entero. Así queda (1).

## Comprobación para todo diámetro

Para $D<u$ solo pueden aparecer las diferencias iniciales 1 y 2, que cumplen la condición. Para $D\ge u$ ponemos $Y=(D+1)/u$. Las diferencias entre índices $\ge2$ de cada lista que midan a lo sumo $D$ se cuentan en $Q_n(Y)$ porque el redondeo pierde menos de una unidad. Los pares con alguna marca inicial cuestan en total $O(\sqrt Y)$ por la fórmula de las posiciones.

- Para $Y>n^2$ basta contar todos los pares, menos de $n^2\le D$ si $n$ es grande.
- Para $1\le Y<\sqrt n$ usamos $Q_\infty(Y)$. El recuento conjunto es a lo sumo $Y(\tfrac14\log n+O(1))\le uY-1=D$.
- Para $\sqrt n\le Y\le n^2$ usamos (1). El recuento conjunto es a lo sumo $Y(u-n^{-1/5}+O(n^{-1/4}))\le uY-1=D$ para $n$ grande.

La cuenta es válida incluso con distancias repetidas. De hecho las dos listas comparten toda la cola y por tanto casi todas sus diferencias internas.

Cada par de listas se puede prolongar hasta el infinito por la observación de la revisión. Para $k\ge n$ añadimos $a_k=b_k=a_{k-1}+k(k+1)$. Si se cuenta un par con índice de la cola y $k$ es el mayor índice de un par contado, $D\ge k(k+1)$, la cantidad total de pares internos hasta ese índice inclusive. Los primeros $t$ valores de $h_j$ no cambian.

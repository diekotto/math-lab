# Dos agrupaciones densas con el mismo último fallo

Conservamos la [notación de los tramos](escalas.md). Fijemos $8\le C<16$ y
$$
 \rho>\max\left(\frac{C}{16-C},\frac{C+4}{8}\right).
$$
Supongamos que en una sucesión de listas de fallos hay dos tamaños $a,b$ tales que
$$
 a\to\infty,\qquad \rho a\le b\le t,\qquad h_a\le Ca^2,\qquad h_b\le Cb^2.
$$
Entonces
$$
 \boxed{b\ge\left[2\left(1-\sqrt{C/8-1}\right)^2-o(1)\right]a^2.} \tag{1}
$$
Por ejemplo, si $C=9$ y $b\ge2a$, resulta $b\ge(9/4-\sqrt2-o(1))a^2$. No hay condición sobre el primer fallo. Se trata de tamaños de listas y el término cuadrático se refiere al número de fallos. Las longitudes de los tramos son $h_j-2$.

## 1. Si se pueden usar las dos puntas completas

Cuando $4b\le m+1$ tomamos $T=b$ y $R=\sqrt{b/2}$. Usaremos [la fórmula (6)](escalas.md#2-un-criterio-para-una-lista-cualquiera-de-tamaños) con su condición exacta de pendientes.

Si $a\le R$, entonces $b\ge2a^2$. Para $a>R$ la comparación de pendientes con $j_1=a$, $j_2=b$, $b_1=a^2$, $b_2=b^2$ exige exactamente
$$
 \frac{a-R}{a^2}\ge\frac1{a+b},\qquad\text{es decir}\qquad
 \frac R a \le\frac{b}{a+b}.
$$
Si falla, $a<R(1+a/b)$, por lo que $a=O(\sqrt b)$ y $a/b\to0$. Así $b\ge(2-o(1))a^2$. Cuando las pendientes sí cumplen la condición tenemos
$$
 C/8\ge (1-R/a)^2+\frac{b-a}{b+a}.
$$
Por $\rho>C/(16-C)$, $1+(\rho-1)/(\rho+1)>C/8$. De ahí $R/a$ queda separado de cero y $a/b\to0$. Se deduce $R/a\ge 1-\sqrt{C/8-1}-o(1)$, que da (1).

## 2. Si los recortes grandes se solapan

Bastan la equivalencia clásica $F(M)\sim\sqrt M$ y la [desigualdad finita de varianza (6)](tramos.md#2-las-dos-puntas-usan-la-misma-varianza). Para cualquier $j\to\infty$ con $h_j\le Cj^2$, pasando a una subsucesión tal que $j/m\to u\in[0,1/2]$, se cumple la alternativa
$$
 \begin{cases}
 j\le(1/(2\sqrt2)+o(1))\sqrt m & \text{si }u=0,\\
 u\ge4/(C+4)&\text{si }u>0 .
 \end{cases} \tag{2}
$$
En efecto, para $h=h_j+1$ tenemos $M-h=N_{t-j+1}\ge1$ y $F(M)-F(M-h)\ge2j$. Si $u=0$, fijemos un real $A>0$ y elijamos $w=\lceil Aj^2\rceil$ en (6) de la prueba de tramos. Entonces $H=h+w-1\le(C+A)j^2+1=o(M)$, $J=M+w-1\sim M$ y $2H\le J$ para $M$ grande. Tenemos $mH/J=o(j)$ y $w(1-m^2/J)=o(j^2)$ para cada $A$ fijo. Por tanto
$$
 (2-o(1))^2j^2\le\tfrac12(1+C/A+o(1))(m+o(j^2)).
$$
Tras pasar los $o(j^2)$ a la izquierda, $\limsup j^2/m\le(1+C/A)/8$. Haciendo $A$ arbitrariamente grande queda el primer caso. La [cota uniforme de incrementos](tramos.md) da la misma conclusión, con más información sobre el resto.

Si $u>0$, basta la aproximación global $F(M-h)=\sqrt{M-h}+o(m)$, válida incluso para $M-h$ acotado. Por tanto $\sqrt{M-h}\le(1-2u+o(1))m$ y
$$
 Cu^2\ge\liminf h/m^2\ge1-(1-2u)^2 .
$$
Esto prueba (2).

Si $4b>m+1$, entonces $m/4<b\le m/2$. Para $j=a$ solo es posible el primer caso de (2), pues $a/m\le1/(2\rho)<4/(C+4)$. Resulta $a^2\le(1/8+o(1))m$ y $b\ge(2-o(1))a^2$. Este caso cubre las listas que no podían tratarse con la sola prueba de las dos puntas.

## 3. Cuántos tamaños así caben

Para $C=9$, en todo tramo de $t$ fallos los tamaños $j\le t$ con $h_j\le9j^2$ se pueden cubrir por a lo sumo
$$
 \frac{\log\log t}{\log2}+O(1)
$$
intervalos de la forma $[u,2u)$. En efecto se toma como $u$ el menor índice sin cubrir. La siguiente elección es al menos $2u$, luego para $u$ suficientemente grande es al menos $u^2/2$ por (1). Ese umbral es uniforme por contradicción usando una sucesión de excepciones. El valor de $\log(u/2)$ al menos se duplica en cada paso desde dicho umbral, que se puede tomar mayor que 2. Los índices más pequeños solo exigen un número acotado de intervalos.

Tanto (1) como esta cuenta se refieren a tramos que comparten su último fallo. No prohíben tener dos agrupaciones alejadas en puntos diferentes de la recta.

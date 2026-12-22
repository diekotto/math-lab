# Qué diámetro se alcanza en la familia de Carlitz

**Teorema.** En la [familia de grado creciente](grado.md) se pueden mantener todas las [restricciones de los desplazamientos](rotaciones.md) y elegir, con logaritmos naturales,
$$
             \log k \asymp \frac{b^2}{(\log b)^2}.               \tag{1}
$$
Para las reglas de $m$ marcas y diámetro $L$ que resultan,
$$
 \frac{L}{m^2}-1\ \sim\ 2^{-2b}
   =\exp\!\left(-\Theta\big(\sqrt{\log\log m}\,\log\log\log m\big)\right).
                                                                    \tag{2}
$$
En particular, el exceso relativo es menor que cualquier potencia fija de $1/\log\log m$ a partir de cierto índice. Para borrar una marca interior y trasladar el prefijo en $L+u$, $u\ge1$, de forma que quede una regla de Sidon de diámetro $\le L-3$, hay a lo sumo
$$
 Q^2+Q\ \le\ m^{\exp(-c\sqrt{\log\log m}\,\log\log\log m)}
$$
pares candidatos de corte y desplazamiento, para cierto $c>0$. Por la [cuenta de diferencias](grado.md#3-pasar-a-las-reglas-enteras) los pares válidos son a lo sumo $\sqrt2 Q+\sqrt{2Q}+2$. No se prueba que sea cero su número ni que las reglas sean óptimas exactas.

Seguimos la notación de la [curva](carlitz.md) y de las [cubiertas](paso.md). Para un primo impar $b$ suficientemente grande sea $P$ como en aquella construcción. Escribamos
$$
 \ell=2^b-1,\qquad d=2\ell,\qquad Q=2^k,\qquad q=Q^\ell,\qquad v=Q^d-1.
$$
Basta evitar unas raíces de una transformada de valoraciones al elegir $k$, y hacer uniforme el recuento de puntos de las cubiertas. Son dos cuestiones distintas. La primera prueba imponía congruencias para **todos** los primos de una identidad de Bézout, sin acotar el módulo de la progresión.

## 1. Cuántas raíces hay que evitar

Sea $D(X)=\sum_{i=0}^{d-1}\nu(\beta_i)X^i$ en el lugar utilizado en [la fórmula (4) de la curva](carlitz.md#3-una-transformada-que-no-se-anula). Tenemos
$$
 \gcd_{\mathbb Q[X]}\left(D,\frac{X^d-1}{X^2-1}\right)=1,\qquad
                  |\nu(\beta_i)|\le b+1 .
$$
En efecto, $\theta_i+\lambda_i$ tiene orden entre $-1$ y $b$ por la fórmula de grados en el infinito, y $\theta_i$ tiene orden $0$ o $-1$. Para $r>2$ divisor de $d$ y $\zeta_r$ una raíz primitiva de orden $r$,
$$
 1\le \left|\mathcal N_r\right|
   :=\left|\prod_{a\in(\mathbb Z/r)^\times}D(\zeta_r^a)\right|
 \le (d(b+1))^{\varphi(r)} .
$$
El producto es un entero por ser una norma. Para cada primo impar $p$ sea $n_{p,r}$ el número de raíces de $D$ en $\mathbb F_p^\times$ de orden exactamente $r$. Entonces, para $b$ grande,
$$
                \sum_p n_{p,r}\log p\le2 b\varphi(r).              \tag{3}
$$
Si $n_{p,r}>0$ entonces $r\mid p-1$. La multiplicación por $D$ en $\mathbb Z[X]/\Phi_r$, con $\Phi_r$ ciclotómico, tiene determinante $\mathcal N_r$. Módulo $p$, $\Phi_r$ se descompone en factores lineales distintos, así que la dimensión del núcleo es $n_{p,r}$. El determinante es divisible por $p^{n_{p,r}}$, por ejemplo por la forma normal de Smith. Esto prueba (3).

Queremos que para **todo** primo $p\mid v$ con $r=\operatorname{ord}_p(Q)>2$ se cumpla
$$
                         D(Q^{-1})\ne0\pmod p.                    \tag{4}
$$
Para $r=1,2$ mantendremos la elección $k\equiv b+1\bmod 2b$ de la [prueba de los pasos primitivos](paso.md#1-un-producto-sin-potencias-propias).

## 2. Sucesos locales para los factores del orden

Escribimos $\ell=\prod_{u\in I}u^{e_u}$ con $u$ primo. Como $\operatorname{ord}_u(2)=b$ todos los $u$ son al menos $2b+1$, y
$$
                   \sum_{u\in I}e_u\le b/\log b .
$$
Fijamos
$$
 H_u=\left\lceil\frac{16b}{(\log b)^2}+b^{3/4}\sqrt{e_u}\right\rceil .
$$
Para cada $u$ elegimos de forma independiente dos variables uniformes $E_u$ entre $H_u,\ldots,2H_u-1$ y $V_u$ en $(\mathbb Z/u^{e_u})^\times$. Imponemos
$$
 k\equiv u^{E_u}V_u\pmod {u^{E_u+e_u}},\qquad
 k\equiv b+1\pmod {2b}.                                           \tag{5}
$$
Los módulos son coprimos. Todavía no elegimos el representante $k$.

Para un $r>2$ divisor de $d$ sea $S(r)$ el conjunto no vacío de sus primos impares. Si $p\mid v$, $Q$ tiene orden $r$ módulo $p$ y $Q^{-1}$ es una raíz $\xi$ de $D$ de orden $r$, pongamos $h=\operatorname{ord}_p(2)$. Como $r=h/\gcd(h,k)$, son necesarias, para cada $u\in S(r)$, las condiciones
$$
 E_u=\nu_u(h)-\nu_u(r),\qquad
 u^{E_u}V_u\equiv k_\xi\pmod{u^{\nu_u(h)}} ,                      \tag{6}
$$
donde $k_\xi$ es el único residuo módulo $h$ con $2^{-k_\xi}=\xi$ en $\mathbb F_p^\times$. Descartamos las raíces sin ese residuo. Aquí $\nu_u$ es la valoración entera en $u$.

Tomamos como suceso malo $A_S$ que (6) se cumpla para algún $r$ con $S(r)=S$ y algún par $p,\xi$ como en (3), sin pedir las demás congruencias ni siquiera que $p\mid v$. Así $A_S$ depende solo de las variables de $S$. Para una raíz fija la probabilidad es a lo sumo
$$
       \prod_{u\in S}\frac1{H_u\varphi(u^{\nu_u(r)})}
           =\frac1{\varphi(r)}\prod_{u\in S}\frac1{H_u}.
$$
El factor dos que puede aparecer en $r$ tiene totiente 1. Además cualquier raíz que pueda contribuir tiene $p-1\ge h\ge u^{H_u}$ para cada $u\in S$. Por (3) y porque hay $2\prod_{u\in S}e_u$ opciones de $r$, para cada $u\in S$ resulta
$$
        \Pr(A_S)\le \frac{4b}{H_u\log u}
                         \prod_{w\in S}\frac{e_w}{H_w}.            \tag{7}
$$

## 3. Una elección simultánea del exponente

Omitimos los sucesos de probabilidad cero y ponemos $x_S=2^{|S|}\Pr(A_S)$. Por (7),
$$
 \begin{aligned}
 \sum_{S\ni u}x_S
 &\le \frac{8b e_u}{H_u^2\log u}
             \prod_{w\in I\setminus\{u\}}(1+2e_w/H_w)\\
 &\le \frac{8}{\sqrt b\log b}\exp\left(2\sum_{w\in I}e_w/H_w\right)
 \le\frac{8b^{-3/8}}{\log b}=o(1).
 \end{aligned}
$$
En la última desigualdad se usa $\sum e_w/H_w\le(\log b)/16$. Cada suceso es independiente de la familia de sucesos sobre conjuntos disjuntos de $S$. El producto de $1-x_R$ sobre los vecinos $R$ de $S$ en el grafo de intersección es al menos
$$
     \prod_{u\in S}\left(1-\sum_{R\ni u}x_R\right)\ge(3/4)^{|S|}
$$
para $b$ grande. De ahí que $\Pr(A_S)$ sea estrictamente menor que $x_S$ por ese producto. Por el [lema local de Lovász asimétrico](../literature.md#elección-del-grado-de-extensión) existe una elección sin sucesos malos. Cualquier $k$ de (5) satisface (4).

Sea $B=2b\prod_{u\in I}u^{2H_u+e_u}$. El módulo conjunto divide $B$ y se tiene
$$
 \log B=\log(2b)+\log\ell+2\sum H_u\log u
       \ll b^2/(\log b)^2.
$$
En efecto $\sum\log u\le\log\ell$ y $\sum\sqrt{e_u}\log u\le\log\ell$ dan la cota superior. Para la cota inferior, que interesa incluso cuando $\ell$ tiene potencias primas altas, sustituimos $B$ por $B^*=\max(B,\lceil\exp(b^2/(\log b)^2)\rceil)$ y elegimos $B^*\le k<2B^*$. El intervalo sigue conteniendo todos los residuos. Esto da (1).

## 4. Puntos de orden completo con constantes uniformes

Recordemos el paso de (4) al recuento en [la prueba para grado fijo](paso.md). En
$$
          \mathcal B=\prod_{i=0}^{d-1}\beta_i^{Q^{d-1-i}}
$$
para cada primo $p\mid v$ alguna valoración es ajena a $p\mathbb Z$. En efecto, para orden $r>2$ es $Q^{d-1}D(Q^{-1})$ módulo $p$ en el lugar fijado. Para $r=1,2$ en un lugar con $y=0$ es $2^b-Q$ módulo $p$ por los dos productos de [la fórmula (5)](carlitz.md#4-producto-de-los-términos-pares). Si se anulase, $2^b Q\equiv1\bmod p$ y $p\mid 2^{2b}-1$, lo que contradice (5) de esta página. Por tanto para cada divisor $a\mid v$ la cubierta $Z^a=\mathcal B$ es geométricamente irreducible.

Precisamos explícitamente las dependencias de las constantes en el recuento. El cuerpo de $\theta$ es racional sobre $\mathbb F_2$, generado por $y$ con $T=1/(y^2+y)+1$. La extensión que añade $\lambda$ tiene grado impar $\ell$, es de Galois y solo puede ramificarse sobre $P$. Esto se deduce de la [construcción de la curva](carlitz.md#1-la-curva), pues $C_P$ tiene derivada $P$ y el infinito se descompone totalmente. Tras extender las constantes, el conjunto de puntos de la recta de $y$ sobre $P$ tiene a lo sumo $2b$ elementos. Por Riemann–Hurwitz, $2g_X-2\le-2\ell+2b(\ell-1)$, así que $g_X\le (b-1)(\ell-1)$.

Retiramos todos los lugares de $X$ sobre el infinito, $P$ y $T+1$, a lo sumo $(b+2)d$ puntos geométricos. Las funciones $y,y+1,\lambda,U,\beta_i$ son unidades en lo que queda. Los puntos de torsión son enteros fuera del infinito y ninguna raíz no nula de $C_{P(T)(T+1)^2}$ se anula donde su término lineal es unidad, como se ve dividiendo por la variable. Esto se aplica a cada numerador y denominador de $\beta_i$. Además el grado de los polos de cada $\beta_i$ y de su inversa es a lo sumo $2d$. En efecto, el numerador $\theta_i+\lambda_i$ y el denominador $\theta_i$ solo tienen polos simples sobre el infinito. El grado total de los ceros de uno de ellos es el de sus polos. Para $y$ y $y+1$ basta también esta cota.

Las cubiertas de grado $a$ solo tienen posible ramificación sobre los lugares retirados y es moderada, pues son cíclicas tras extender las constantes y $a$ es impar. Otra aplicación de Riemann–Hurwitz da $2g_a-2\le a(2g_X-2)+(a-1)(b+2)d$. Se retiran a lo sumo $a(b+2)d$ puntos. Por el [descenso y el recuento en cada fibra](paso.md#2-contar-potencias-en-los-puntos-de-frobenius-prescrito), el número de puntos base $x$ del abierto con $F_Qx=\tau x$ y $\beta(x)$ una potencia $a$-ésima en $\mathbb F_{Q^d}^\times$ es por tanto
$$
                        Q/a+O(bd\sqrt Q) .                       \tag{8}
$$
La constante es absoluta. El error, con los puntos retirados, es a lo sumo $(1+2g_a\sqrt Q)/a+(b+2)d\le5bd\sqrt Q$ para $b\ge3$.

## 5. Truncar la inclusión y exclusión

Es importante que (8) no se sume indiscriminadamente sobre los $2^{\omega(v)}$ divisores libres de cuadrados cuando $b$ crece. Sean $n=\omega(v)\le dk$ y $R$ el menor impar no inferior a $20\log(dk+1)$. Un elemento no nulo es primitivo si no es una potencia $p$-ésima para ningún $p\mid v$. Las intersecciones de esas condiciones de ser potencia se cuentan con $a$ igual al producto de los primos por ciclicidad. Por Bonferroni, truncar la inclusión y exclusión en $R$ da cota inferior para los puntos de paso primitivo.

Como $\sum_{p\mid v}1/p\le\log(n+1)$, la diferencia del factor principal truncado con $\varphi(v)/v$ es en valor absoluto a lo sumo
$$
 \sum_{j>R}\frac{\log^j(n+1)}{j!}
 \le 2\left(\frac{e\log(n+1)}{R+1}\right)^{R+1}
 \ll (dk+1)^{-20}.
$$
También $\varphi(v)/v\ge1/(n+1)$, ordenando los primos. Hay como máximo $(n+1)^R$ términos. Su error total en (8) es
$$
          O\left(\exp(O(\log^2(dk+1)))\,bd\sqrt Q\right)=o(Q/(dk)),
$$
porque $\log^2(dk+1)=o(k)$ por (1). Quedan al menos $Q/(2(dk+1))$ puntos con paso primitivo para $b$ grande.

En [la cota (7) de las rotaciones](rotaciones.md#3-coste-de-excluir-un-exponente) la constante que dependía del grado es $O(bd)$ por las cotas de los polos. Aquí $d=2\ell$. El denominador de cada representación racional en aquella prueba es un parámetro aparte, ya incluido en el coste. Las tres familias de exponentes eliminan a lo sumo
$$
        O\big(bd Q/k^3+bd Q\,2^{-\sqrt{k\log_2 k}/3}\big)
                  =o(Q/(dk))
$$
puntos, ya que por (1) $k$ supera cualquier potencia fija de $d$. Hay pues puntos que satisfacen todas las restricciones simultáneamente.

## 6. Traducción al diámetro

La fórmula exacta de [la parte de periodo perdida](grado.md#2-qué-marcas-se-obtienen) da $\eta=s/v\sim 2^{-2b}$, pues $2^b/Q=o(1)$. Aplicando la estimación de Fourier de aquella prueba a $[0,L]$ se obtiene
$$
       m/q=1-\eta+O(q^{-1/2}\log v)=1-\eta+o(\eta).
$$
La constante de Fourier es absoluta. En particular las longitudes de dos huecos seguidos son $o(s)$ uniformemente. La obstrucción a mover dos o más marcas por lado usa solo la equidistribución en el modelo de Bose–Chowla y que las bajas son $o(q)$, con constantes independientes de $b$.

Como $L/q^2=1-\eta+O(1/q^2)$, sigue $L/m^2-1\sim\eta$. Por último,
$$
 \log\log m=\log k+\log\ell+O(1)\asymp b^2/(\log b)^2,\qquad
 b\asymp\sqrt{\log\log m}\,\log\log\log m.
$$
Esto prueba (2). El exponente de $m$ correspondiente a $Q^2+Q$ es $(2+o(1))/\ell$, que da la última afirmación.

# El coste de los extremos y del centro

**Teorema.** Fijemos enteros $p,\gamma\ge1$. Sean $A_1,\ldots,A_p$ conjuntos de $n$ marcas reales cada uno. En toda la familia, cada intervalo $[a,a+1)$ contiene a lo sumo $\gamma$ diferencias positivas internas, contando pares con multiplicidad. Si $D$ es la media de los $p$ diámetros, entonces
$$
\liminf_{n\to\infty}
\frac{(\gamma/p)D-n^2+(4\sqrt2/3)n^{3/2}}{n}\ \ge\ \frac{16}{9}. \tag{1}
$$
La afirmación vale para cualquier sucesión de tales familias con $n\to\infty$. No se afirma que el límite inferior sea finito.

Para una regla entera ordinaria, $p=\gamma=1$. [Cintioli, teorema 1.6](../literature.md#energía-de-las-reglas) da $8/9$ en el lado derecho, con un control explícito del resto. Usamos sus perfiles de borde y su ventana triangular. Estimamos la parte de la norma cuadrática que se pierde al aplicar Cauchy. En la desigualdad (5) los pares de los extremos y los del centro son disjuntos. La norma se acota por abajo en **regiones disjuntas**.

## 1. La identidad de energía

Escribimos $N=\sqrt n$, $W=\sqrt{2n}$ y $c=2\sqrt2/3$. Tras trasladar cada primera marca a cero, multiplicamos las posiciones por $\gamma/(pn)$. Llamamos $X_j$ a la regla reescalada, $s_j$ a su diámetro y $\overline{u}=p^{-1}\sum_j u_j$ al promedio sobre reglas. El número de diferencias positivas en un intervalo de longitud $h$ es a lo sumo
$$
pn h+O(1). \tag{2}
$$
Esto sigue cubriendo el intervalo original por intervalos unitarios. Los errores pueden depender de $p,\gamma$. En particular, un intervalo de longitud $h$ en una regla contiene $O(1+\sqrt{nh})$ marcas, contando los pares que determina. Así $s_j\gg n$.

El cociente de (1) es $B_n=\overline s-n+2cN$. Basta considerar una sucesión donde $B_n$ está acotado por arriba y tiende al límite inferior, admitiendo por ahora $-\infty$. Entonces $s_j=O(n)$ para cada $j$ porque $p$ es fijo.

Sea $w(u)=2(1-u)\mathbf1_{[0,1]}(u)$. De los lemas 4.1 y 4.3 de Cintioli usamos una función acotada $L$, nula por debajo de $-1$, con las propiedades
$$
(w*L)(u)=1\quad (u\ge0),\qquad
\int_{-1}^z L^2=z+2/3+O(\rho^z)\quad (z\to\infty),
$$
$$
L(u)=1+O(\rho^u)\quad (u\to+\infty),\qquad
L(0-)=\mathrm e-1,\qquad L(0+)=\mathrm e-2,
\quad 0<\rho<1.
$$
Tomamos en cada semieje abierto el representante de (4.6), con cualquier valor acotado en cero. Para $u>0$ integrar la cota (3.2) contra $1-t$ en $0<t<1$ da $|L(u)-1|\le(\mathrm e-1)\rho^{\lfloor u\rfloor}/2$ para todo $u>0$, con $\rho=1-\mathrm e^{-1}$. Los límites laterales se dan a continuación de (4.9). La identidad de la integral se sigue del coste firmado (4.8) y la cola (4.7). Definimos
$$
w_W(x)=W^{-1}w(x/W),\qquad
f_j(x)=\sum_{y\in X_j}w_W(y-x),\qquad
T_j(x)=L(x/W)\mathbf1_{x\le s_j}.
$$
Se tiene $\langle f_j,T_j\rangle=n$ porque $w_W$ solo mira hacia atrás al convolucionar con $T_j$ en una marca. Además $\|T_j\|_2^2=s_j+cN+o(1)$.

La autocorrelación de $w_W$ es $K_W(x)=W^{-1}K(x/W)$, donde
$$
K(u)=(4/3-2|u|+2|u|^3/3)\mathbf1_{|u|\le1}.
$$
Es decreciente para $u>0$ en el soporte y su integral sobre la semirrecta positiva es $1/2$. Integrando (2) sobre los conjuntos de nivel de $K_W$,
$$
\overline{\|f_j\|_2^2}
= n K_W(0)+\frac2p\sum_{j}\sum_{y<z\in X_j} K_W(z-y)
\le n+cN+O(W^{-1}).
$$
En las sumas sobre pares se exige que ambas marcas pertenezcan al conjunto indicado. Tomamos $\lambda=1+c/N$ y $R_j=f_j-\lambda T_j$. Se obtiene
$$
\overline{\|R_j\|_2^2}
\le n+cN-2\lambda n+\lambda^2(\overline s+cN)+o(1)
=\lambda^2 B_n-c^2-c^3/N+o(1). \tag{3}
$$
En particular $B_n$ está acotado por abajo y cada norma es $O(1)$. De $|n-\lambda\|T_j\|_2^2|\le\|R_j\|_2\|T_j\|_2$ se deduce $s_j=n+O(N)$. Para (1) basta probar que el límite inferior de la energía media de los $R_j$ es al menos $8/9$.

## 2. Perfiles de los extremos

Denotamos por $e$ uno de los $2p$ extremos y por $\mathbb E_e$ el promedio uniforme sobre ellos. Para las distancias $u$ de las marcas de la regla a dicho extremo, incluida la distancia cero, tomamos
$$
\mu_{e,n}=\sqrt{2/n}\sum_u\delta_u .
$$
En cada intervalo de longitud $h$ su masa es $O(\sqrt h+1/N)$ por (2). Pasando a una subsucesión tenemos convergencia vaga en $[0,\infty)$ para todos los extremos a medidas $\mu_e$ sin átomos. En efecto, las masas sobre compactos están acotadas y la cota para intervalos abiertos pasa al límite. Los acumulados convergen en cada $x\ge0$ a $H_e(x)=\mu_e([0,x])$. Puede escogerse primero la subsucesión que realiza el límite inferior de las energías.

**Extremo derecho.** Para $x>0$ fijo, $f_j(s_j-x)\to H_e(x)$, pues $2/W=\sqrt{2/n}$ y el factor lineal de las marcas incluidas tiende uniformemente a uno. Como $T_j(s_j-x)\to1$, el resto tiende a $H_e(x)-1$.

**Extremo izquierdo.** Para $x$ en un intervalo fijo a la izquierda de cero, $f_j(x)=f_j(0-)+o(1)$ uniformemente. La pendiente entre marcas es $2/W^2$ por cada punto de la ventana y hay a lo sumo $O(1+\sqrt{nW})$ de ellos. El extremo lejano del triángulo no tiene salto. Para $x<0$ fijo, $T_j(x)\to\mathrm e-1$. Se sigue $f_j(0-)\to\mathrm e-1$. En efecto, la integral del cuadrado del resto en $[-K,0]$ es $O(1)$ con una cota independiente de $K$. Así el límite superior de $|f_j(0-)-(\mathrm e-1)|$ es $O(K^{-1/2})$ para cada $K$ fijo. Para $x>0$ fijo hay que descontar los saltos de altura $2/W$ en las marcas entre 0 y $x$. El valor en una marca exacta solo altera el cálculo en $O(1/W)$. Ahora $T_j(x)\to\mathrm e-2$, luego $R_j(x)\to1-H_e(x)$.

Por Fatou en intervalos fijos y después por monotonía, los dos extremos aportan a la energía media por lo menos
$$
2\mathbb E_e\int_0^\infty(1-H_e(x))^2\,dx. \tag{4}
$$
Como el presupuesto es acotado y cada $H_e$ es creciente, $H_e(\infty)=1$. Cada $\mu_e$ es una probabilidad.

## 3. Qué diferencias quedan en el centro

Ponemos $P=N(\log n)^2$ y $Y_j=X_j\cap[2P,s_j-2P]$. Por (2), $|Y_j|=n-o(n)$. Tras otro paso a subsucesión existe el límite vago en $[0,\infty)$
$$
\sigma_n=\frac1{pn}\sum_j\sum_{y<z\in Y_j}\delta_{z-y}\longrightarrow\sigma\le du .
$$
La dominación por Lebesgue se debe a (2). Sea $\nu$ la medida de diferencias positivas de las probabilidades de los extremos, es decir,
$$
\int \phi\,d\nu=\mathbb E_e\iint_{x<y}\phi(y-x)\,d\mu_e(x)d\mu_e(y).
$$
Tiene masa $1/2$ al no haber átomos. Afirmamos que
$$
\sigma+\nu\le du. \tag{5}
$$
Fijemos un radio $K$ en cada extremo. Para $n$ grande, los pares de una misma zona de radio $K$ y los pares del centro son disjuntos. Los pares de los extremos tienen peso $1/(pn)$ porque $(2/n)/(2p)=1/(pn)$. Para funciones continuas no negativas de soporte compacto pasamos al límite en las medidas producto de las zonas truncadas. La diagonal y los bordes tienen masa límite cero. Aplicamos (2) y luego dejamos crecer $K$. Así se obtiene (5).

Sea $\tau$ la medida de densidad $1-d\sigma/du$ respecto de Lebesgue en $[0,\infty)$. La dominación en (5) asegura que está bien definida. Para $Z$ un conjunto de marcas denotamos por $C_h^Z(x)$ el número de ellas en $(x,x+h]$. Para $h>0$ fijo, al integrar el cuadrado de este recuento, cada par a distancia $u$ aporta $2(h-u)_+$. Por tanto
$$
V(h):=\lim_n\frac{1}{pn}\sum_j\int_{-h}^{s_j}(C_h^{Y_j}(x)-h)^2\,dx
=h-2\int_0^h(h-u)\,d\tau(u)\ge0. \tag{6}
$$
El término diagonal antes de restar la media es $h|Y_j|$, la integral del recuento es $h|Y_j|$ y $(s_j+h)/n\to1$.

Dividiendo (6) por $h$ y haciendo $h\to\infty$ se obtiene $\tau([0,\infty))\le1/2$. Por (5) esa medida domina a $\nu$, que ya tiene masa $1/2$. En consecuencia $\tau=\nu$, y
$$
V(h)=\mathbb E_e\iint\min(h,|x-y|)\,d\mu_e(x)d\mu_e(y). \tag{7}
$$
En particular $V(h)$ es creciente. Esta igualdad se deduce de la varianza para todos los $h$ fijos. No postulamos distribución aleatoria de los huecos.

## 4. Coste del centro

Sea $I_j=[P,s_j-P]$. Para $0\le a\le b$ fijos, $h=b-a$, tenemos en $I_j$, salvo en un conjunto de medida cero,
$$
R_j(x+b)-R_j(x+a)
=\frac2W\left[-C_h^{X_j}(x+a)+\frac1W\int_a^b C_W^{X_j}(x+u)\,du\right]+o(n^{-1/2}). \tag{8}
$$
Es la suma de los saltos y la integral de la pendiente. El error uniforme procede de la cola exponencial de $L$, pues $P/W\gg(\log n)^2$.

En (8) se puede sustituir el término integral dentro del corchete por $h$ con error $o(1)$ en norma $L^2$ **después** de multiplicar por $2/W$. En efecto,
$$
\frac1p\sum_j\int_{-W}^{s_j}(C_W^{X_j}(x)-W)^2\,dx=O(n^{3/2}).
$$
Para verlo, la media de las integrales de $(C_W^{X_j})^2$ es a lo sumo $nW+nW^2+O(W)$ por (2) aplicado a $(W-u)_+$. Al restar la media quedan además $-2nW^2+(\overline s+W)W^2$. Multiplicar la cota de los cuadrados por $4h^2/W^4$ da $o(1)$ por Cauchy.

El intervalo $I_j+a$ contiene el soporte del recuento de $Y_j$ para $n$ grande. Al reducir $[-h,s_j]$ a este intervalo se pierde $O_h(P)=o(n)$ en la integral del cuadrado centrado de $Y_j$. Pasar de $Y_j$ a $X_j$ puede disminuirla a lo sumo en $2h^2|X_j\setminus Y_j|=o(n)$, ya que el sumando que se añade al recuento es no negativo. Dado que $4/W^2=2/n$, (6) y (8) implican
$$
\liminf_n\frac1p\sum_j\int_{I_j}|R_j(x+b)-R_j(x+a)|^2\,dx\ge 2V(|b-a|). \tag{9}
$$
El caso $b<a$ se obtiene intercambiando los parámetros. Usamos $V(0)=0$.

Promediamos $a,b$ independientes y uniformes en $[0,K]$ con $K$ fijo. La media del cuadrado de la diferencia de dos copias independientes es dos veces la varianza. Al integrar en $x\in I_j$, se acota por $2\int_{I_j+[0,K]}R_j^2$. Por Fatou y (9), la contribución media del centro es al menos $\mathbb E_{a,b} V(|a-b|)$. Esta región es disjunta de los dos intervalos fijos usados en (4) para $n$ grande. Por ello podemos sumar los dos límites inferiores y después llevar $K$ a infinito. Tomando $a,b$ como $K$ veces dos uniformes en $[0,1]$, (7) y convergencia monótona dan para el centro al menos
$$
V(\infty)=\mathbb E_e\iint |x-y|\,d\mu_e(x)d\mu_e(y)
=2\mathbb E_e\int_0^\infty H_e(u)(1-H_e(u))\,du. \tag{10}
$$
La última igualdad integra las separaciones por un punto intermedio.

## 5. Conclusión

Las medidas $\mu_e$ tienen densidades $g_e$ con
$$
\mathbb E_e\int g_e^2\le1.
$$
En efecto, al convolucionar cada $\mu_e$ con la densidad uniforme de $[0,h]$, la media de los cuadrados de las normas es
$$
\frac2{h^2}\int_0^h(h-u)\,d\nu(u)\le1
$$
por (5). Tomando un límite débil en $L^2$ al hacer $h\downarrow0$, la convergencia contra funciones continuas de soporte compacto identifica el límite con las medidas y la norma es semicontinua inferiormente.

Sumando (4) y (10) se obtiene
$$
\liminf_n\overline{\|R_j\|_2^2}
\ge 2\mathbb E_e\int_0^\infty(1-H_e(u))\,du.
$$
Por la regla de la cadena para funciones absolutamente continuas y Cauchy,
$$
\frac49=
\left(\mathbb E_e\int_0^\infty g_e(u)\sqrt{1-H_e(u)}\,du\right)^2
\le \mathbb E_e\int_0^\infty(1-H_e(u))\,du .
$$
Se llega a $8/9$ de energía adicional en (3). Como $c^2=8/9$, queda demostrado (1).

**Condición de igualdad.** Si a lo largo de una sucesión el cociente de (1) tiende a $16/9$, toda subsucesión límite de los perfiles tiene igualdad en Cauchy. Entonces $g_e=(3/2)\sqrt{1-H_e}$ en casi todo punto y en todos los extremos. Al integrar hasta alcanzar uno obtenemos
$$
1-H_e(x)=(1-3x/4)_+^2,\qquad
g_e(x)=\tfrac32(1-3x/4)_+.
$$
Los términos (4) y (10) valen respectivamente $8/15$ y $16/45$. Como todos los límites son el mismo, la convergencia de los perfiles vale en la sucesión entera. No sabemos si hay reglas que alcancen ese desarrollo.

## Para los fallos de Erdős 155

En [los recortes](separacion.md) de $t$ fallos, si $F(N_1)\ge2t-1$, el último índice es al menos $4t-1$. Las dos listas de $n=2t$ marcas tienen diferencias positivas disjuntas y diámetros de media a lo sumo $N_t-N_1+2$. Aplicar (1) con $p=2,\gamma=1$ da, uniformemente al tender $t$ a infinito,
$$
N_t-N_1\ge 8t^2-\frac{32}{3}t^{3/2}+\left(\frac{64}{9}-o(1)\right)t.
$$
La uniformidad se sigue aplicando (1) a cualquier sucesión de contraejemplos. Este desarrollo es condicional a que haya bloques tan largos. Por sí solo permite fallos aislados indefinidamente y no establece la optimalidad exacta de ninguna regla.

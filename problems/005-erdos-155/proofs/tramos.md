# Crecimiento de F en tramos intermedios

Sea $F(M)$ el máximo de marcas de Sidon en $[1,M]$ y $E(M)=F(M)-\sqrt M$. Para $\delta=21/80$ ponemos
$$
B=M^{1/4},\qquad D=M^\delta,\qquad R=M/D,\qquad
P=\sqrt M D,\qquad S=\sqrt{hD/\sqrt M}=B\sqrt{h/R}.
$$

**Teorema.** Uniformemente en enteros $1\le h<M$ cuando $M\to\infty$,
$$
 -\left(\tfrac12+o(1)\right)S
 \ \le E(M)-E(M-h)\ \le
 \frac B{\sqrt2}+\left(\frac1{\sqrt2}+o(1)\right)S. \tag{1}
$$
En particular
$$
 F(M)-F(M-h)\le (1/\sqrt2+o(1))M^{1/4}
 \qquad(h=o(M^{59/80})). \tag{2}
$$
Cuando $h=o(\sqrt M)$ es preferible [la cota por el largo de las dos puntas](incrementos.md). Cuando $\sqrt M=o(h)$ y $h=o(M^{59/80})$, (2) mejora su orden. Para $h\sim\sqrt M$ se puede mejorar el segundo término con [pesos suaves](suavizado.md).

**Consecuencia para Erdős 155.** Sean $t$ los fallos de $k=3$ en $[N,N+L]$ y tomemos $M=N+L+3$, $h=L+3$. Cada fallo consume dos incrementos en los tres pasos siguientes. Por la [no consecutividad de los índices finales](separacion.md#umbrales) ningún incremento se cuenta dos veces. Así
$$
 2t\le\sqrt M-\sqrt N+\frac B{\sqrt2}
                  +\left(\frac1{\sqrt2}+o(1)\right)S.
$$
Para todo $\varepsilon>0$ fijo,
$$
 t\ge\frac{(1+\varepsilon)M^{1/4}}{2\sqrt2}
 \quad\Longrightarrow\quad
 L\ge(\varepsilon^2-o(1))M^{59/80}. \tag{3}
$$
En efecto, basta tratar $h=O(R)$, pues de lo contrario se puede pasar a una subsucesión con $h/R\to\infty$ o a una con cociente acotado. Si $h=O(R)$, entonces $\sqrt M-\sqrt N=O(R/\sqrt M)=o(B)$. Dividiendo por $B/\sqrt2$ se obtiene $\varepsilon\le(1+o(1))\sqrt{h/R}+o(1)$. El exponente $59/80$ en (3) procede de la cota inferior de $F$ y no es una predicción de optimalidad. La conclusión es condicional al número de fallos. Puede haber fallos individuales arbitrariamente alejados sin contradecirla.

**Dependencia del resultado sobre primos.** Las fórmulas (1) a (3) valen para todo $\delta$ fijo con $1/4<\delta<1/2$ si para todo $x$ suficientemente grande hay un primo en $[x-x^{2\delta},x]$. Se sustituye $M^{59/80}$ por $R=M^{1-\delta}$ en (2) y (3). La hipótesis para $21/80$ es un teorema publicado. Si se usa el [preprint de Li, teorema 3](../literature.md#crecimiento-en-tramos-intermedios), se puede elegir $\delta<13/50$. En ese caso $h=O(M^{37/50})$ aún implica (2) y el antecedente de (3) obliga a $L/M^{37/50}\to\infty$.

## 1. Dos datos clásicos

Usaremos
$$
 -(\tfrac12+o(1))D \ \le E(M)\ \le O(B). \tag{4}
$$
Para el lado izquierdo, el [teorema 1 de Baker, Harman y Pintz](../literature.md#crecimiento-en-tramos-intermedios) da un primo $p$ entre $x-x^{2\delta}$ y $x$ para $\delta=21/80$. Tomamos $x=\sqrt M+D/2$ con $M$ suficientemente grande y usamos la misma hipótesis en la versión con $\delta$ general. Así $|p-\sqrt M|\le(1/2+o(1))D$. La elección centrada importa para las constantes.

Por la construcción de Ruzsa hay $p-1$ marcas de Sidon en el grupo cíclico de orden $v=p(p-1)$. En coordenadas módulo $p-1$ y módulo $p$ son $(i,g^i)$ para $g$ raíz primitiva. Una diferencia no nula fija $i-j\ne0$ módulo $p-1$ y luego $g^j$ mediante $g^j(g^{i-j}-1)$. Si $v\le M$ se toman los $p-1$ representantes ordinarios. Si $v>M$, algún intervalo circular de $M$ posiciones contiene al menos $M(p-1)/v=M/p$ marcas por promedio. Se corta ese intervalo por su inicio. La propiedad modular implica la ordinaria. En este caso $M/p\ge2\sqrt M-p$. Ambos casos dan (4) por abajo.

Para ver la otra desigualdad y fijar las constantes de varianza, sea $A\subset[1,M]$ de Sidon con $m$ marcas. Para un entero $w\ge1$ sea $C(x)=|A\cap[x-w+1,x]|$ en $1\le x\le J=M+w-1$. Su suma es $mw$. Por distancias positivas distintas,
$$
 \sum C(x)^2\le mw+2\sum_{d=1}^{w-1}(w-d)=w(m-1+w).
$$
Tomando $w=\lceil M^{3/4}\rceil$, Cauchy da $m^2\le J(1+(m-1)/w)$, de donde el lado superior de (4) usando $m=O(\sqrt M)$ por contar pares. Esta es la identidad clásica de [Cilleruelo, lema 2.1](../literature.md#crecimiento-en-tramos-intermedios) con la desigualdad de Sidon. Su forma centrada es
$$
 V=\sum_x (C(x)-mw/J)^2\le w\left(m-1+w(1-m^2/J)\right). \tag{5}
$$

## 2. Las dos puntas usan la misma varianza

Sea ahora $m=F(M)$ y $A$ un testigo. Los intervalos $[1,h]$ y $[M-h+1,M]$ contienen cada uno al menos $d=F(M)-F(M-h)$ marcas. Cada marca contribuye a $C(x)$ en $w$ posiciones consecutivas. Para cada uno de los dos intervalos, la unión de las posibles posiciones está contenida en uno de longitud $H=h+w-1$, respectivamente al principio y al final de $[1,J]$. Si $2H\le J$ son disjuntos. Sumando allí $C$ y aplicando Cauchy a la parte centrada sobre los $2H$ términos obtenemos la desigualdad finita
$$
 d\le \frac{mH}{J}+
 \sqrt{\frac{H}{2w}\left(m-1+w(1-m^2/J)\right)}. \tag{6}
$$
La cuenta sigue el argumento de [Cilleruelo, lema 2.3](../literature.md#crecimiento-en-tramos-intermedios). Al reunir ambos extremos se gana el factor $1/\sqrt2$. Elegiremos $w$ en función de $h$ y del margen de (4).

## 3. Tres rangos y uniformidad

Trabajamos en una sucesión arbitraria de $M,h$. Pasando a subsucesión podemos suponer que $x=\sqrt{h/P}=S/D$ converge en $[0,\infty]$. Cuando $x$ queda acotado tenemos $h=o(M)$ y
$$
 \frac{\sqrt M-\sqrt{M-h}}{S}=\frac{x}{1+\sqrt{1-h/M}}.
$$

**Lado inferior.** La monotonía de $F$ limita $(E(M-h)-E(M))/S$ por esa última expresión si $x$ queda acotado. Por (4) hay además el límite superior $(1/2+o(1))/x$ incluso si $x\to\infty$. El menor de $x/2$ y $1/(2x)$ no supera $1/2$. Esto cubre también los límites cero e infinito por separado.

**Si $x\to0$.** Para $h\le\sqrt M/4$ basta $d(d-1)\le h-1$ contando las diferencias de las dos puntas, lo que da $d\le B/2+1$. En el resto tomamos
$$
 w=\lceil\sqrt{hR}\rceil,\qquad y=\sqrt{h/R},\qquad S=By.
$$
Se cumple $w=o(M^{3/4})$, $2H\le J$ eventualmente y
$$
 1-\frac{m^2}{J}\le (1+o(1))\frac D{\sqrt M}
$$
por (4) y $w=o(P)$. Además $m/\sqrt M\le1+O(1/B)=1+o(y)$, pues $y\ge M^{\delta/2-1/4}/2$. Así $H/w\le 1+y$ y
$$
 (m-1+w(1-m^2/J))/\sqrt M\le1+(1+o(1))y
$$
porque $w/R=y(1+o(1))$. El producto bajo la raíz de (6) da a lo sumo $B(1+y+o(y))/\sqrt2$. El primer sumando es $O((h+w)/\sqrt M)=o(S)$, ya que $h/(\sqrt M S)=x\to0$ y $w/(\sqrt M S)\sim B/D\to0$. Esto prueba la cota superior, incluso sin restar el incremento de la raíz.

**Si $x\to x_0\in(0,\infty)$.** Pasamos a otra subsucesión para que $(\sqrt M-m)/D\to\alpha\in[0,1/2]$. Con el mismo $w$ tenemos $w\asymp M^{3/4}=o(P)$, $H\sim h$, $J\sim M$ y
$$
 1-m^2/J=(2\alpha+o(1))D/\sqrt M,\qquad
 \frac{m}{w}=o(D/\sqrt M).
$$
La raíz de (6) dividida por $S$ vale $\sqrt\alpha+o(1)$, también si $\alpha=0$. El otro término dividido por $S$ tiende a $x_0$. Tras restar la variación de $\sqrt M$ y usar por separado la cota inferior de (4) en $M-h$, queda
$$
 \limsup\frac{E(M)-E(M-h)}S\le
 \min\left(\sqrt\alpha+\frac{x_0}{2},\frac{1/2-\alpha}{x_0}\right)
 \le\frac1{\sqrt2}.
$$
Para $x_0\ge\sqrt2$ basta la segunda entrada. Para $x_0<\sqrt2$, si la primera superase $1/\sqrt2$ tendríamos $\alpha>(1/\sqrt2-x_0/2)^2$ y la segunda sería menor que $1/\sqrt2$.

**Si $x\to\infty$.** La cota global (4) da $E(M)-E(M-h)=O(D)=o(S)$, también si $M-h$ queda acotado. En el uso uniforme de (4) se absorben los enteros acotados en un error $o(D)$.

Toda sucesión que violase la uniformidad de (1) tendría una subsucesión de uno de los tipos anteriores. Finalmente, para $h=o(R)$ tenemos $S=o(B)$ y la variación de la raíz es $o(B)$. Esto da (2).

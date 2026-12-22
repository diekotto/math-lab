# Huecos y cortes de tamaños desiguales

Sea $\gamma>0$. Sean $A_1,\ldots,A_p$ conjuntos no vacíos finitos de números reales, con diámetros $D_j$ y con $n>p$ marcas en total. Supongamos
$$
 \sum_{j=1}^p\#\{(x,y)\in A_j^2:0<y-x\le u\}\le\gamma u
 \qquad(u>0). \tag{1}
$$
Se admiten repeticiones entre las diferencias y tamaños distintos. El caso habitual es $\gamma=1$ con diferencias positivas enteras distintas en el conjunto de las listas.

**Teorema 1.** Se cumple
$$
 \gamma\sum_j D_j>n\left(\sqrt n-\sqrt{p-1/9}\right)^2 . \tag{2}
$$
En particular, en un conjunto de $n$ marcas y diámetro $D$ que cumpla (1) como una sola lista, se pueden quitar $p-1$ huecos consecutivos o dispersos, incluidos los $p-1$ mayores. La suma de los huecos restantes satisface (2) porque los pares internos de los bloques son pares de la lista inicial. Para un solo hueco $g$ y $n\ge3$ resulta
$$
 g<D-\frac{n^2}{\gamma}+\frac{2\sqrt{17}}{3\gamma}n^{3/2}
                          -\frac{17}{9\gamma}n . \tag{3}
$$
En el caso entero con multiplicidad por diferencia a lo sumo $\gamma$, [Bado y Cintioli](../literature.md#colas-de-huecos-y-tamaños-desiguales) dan el coeficiente $2\sqrt2$ en lugar de $2\sqrt{17}/3$ y el sumando $2$ en lugar del término lineal negativo, con el dominio indicado en esa referencia. Si $p=n$, todas las listas pueden ser unitarias y (2) sería falsa.

**Teorema 2.** Si $p=1$ o $2$, sean $d=n/p$, $Y=\gamma\max_j D_j/p$ y $c=2\sqrt2/3$. Entonces
$$
 Y>\left(d-c\sqrt{d-2/9}\right)^2,\quad\text{equivalentemente}\quad
 d<\sqrt Y+cY^{1/4}+4/9 . \tag{4}
$$
En (4) se emplea el diámetro máximo. Para (2) importa la suma. En ambos teoremas el umbral es solo $n>p$.

## 1. Energía de las diferencias ordenadas

Trasladamos las listas para que empiecen en cero y multiplicamos todas las marcas por $\gamma/n$. Escribimos $X_j$ para las listas resultantes. Encerramos cada una en $[0,s_j]$, admitiendo holgura, y ponemos $S=\sum_j s_j$. Si $u_i$ es la diferencia positiva interna de rango $i$ en el conjunto de las listas ordenado con repeticiones, entonces $u_i\ge i/n$ por (1).

Para $W>0$ sean
$$
 w(t)=2(1-t)\mathbf1_{[0,1]}(t),\quad w_W(x)=W^{-1}w(x/W),
 \quad f_j(x)=\sum_{y\in X_j} w_W(y-x).
$$
La autocorrelación $K$ de $w_W$ en $0\le u\le W$ es $4/(3W)-2u/W^2+2u^3/(3W^4)$ y se anula después. Es decreciente en sentido amplio, convexa en la semirrecta positiva y de integral $1/2$ allí. De ahí
$$
 \sum_j\|f_j\|_2^2\le n K(0)+2\sum_{i\ge1}K(i/n)
 \le n\left(1+\frac4{3W}\right)-\frac1W\left(\frac43-\frac1{2nW}\right). \tag{5}
$$
Para la última desigualdad, el error de la suma de trapecios de paso $1/n$ frente a la integral es a lo sumo $(8n^2)^{-1}\int_0^\infty K''=1/(4n^2W^2)$. En cada tramo $[a,b]$ es la integral de $(t-a)(b-t)K''(t)/2$, por dos integraciones por partes. La primera derivada es continua en $W$. También usaremos la cota superior $n(1+4/(3W))$ por rectángulos derechos.

Una tabla $T_j$ da cobertura si $(w_W*T_j)(y)\ge1$ para $0\le y\le s_j$. En ese caso $\sum\langle f_j,T_j\rangle\ge n$ y
$$
 \sum_j\|T_j\|_2^2\ge n^2\Big/\sum_j\|f_j\|_2^2. \tag{6}
$$
El uso de una tabla por lista no obliga a repartir las diferencias entre listas de antemano.

## 2. Dos tablas para la misma ventana

Para cualquier $s=s_j$, incluso cero, sirve la tabla
$$
 T(x)=
 \begin{cases}
 3(1+x/W)/2& -W\le x<0,\\
 1 & 0\le x\le s,\\
 0&\text{en otro caso}.
 \end{cases}
$$
Su norma al cuadrado es $s+3W/4$. La cobertura en $y=rW\in[0,s]$ es $1+r(1-r)^2/2$ para $0\le r\le1$ y es 1 después. Usando esta tabla en todas las listas y (6) con la cuenta por rectángulos,
$$
 S\ge\frac{n}{1+4/(3W)}-\frac{3pW}{4}.
$$
Tomando aquí $W=4(\sqrt{n/p}-1)/3$ obtenemos
$$
 S\ge(\sqrt n-\sqrt p)^2. \tag{7}
$$

Para un intervalo más largo usaremos la tabla del [perfil de Cintioli](perfil.md), con cobertura exacta y norma al cuadrado
$$
 s+\frac{2W}3+W B(s/W),\qquad
 |B(z)|\le \frac{2^{1-\lfloor z\rfloor}}{100}\quad (z\ge1). \tag{8}
$$
La [prueba del error](perfil.md) incluye un certificado con polinomios racionales en dos intervalos de longitud uno.

## 3. Cuánto cuesta usar una o dos tablas del perfil

Sea $r\in\{1,2\}$ con $r\le p$. Para $r=1$ elegimos el intervalo más largo. Para $r=2$ solo usaremos $p=2$ y longitudes iguales, tomando $s_1=s_2=(\gamma/n)\max D_j$. En los dos casos las longitudes elegidas son al menos $S/p$. Escribamos
$$
 C=\sqrt{p-r/9},\quad v=\sqrt n/C>1,\quad
 W=\tfrac43(v-1),\quad A=1+4/(3W),\quad U=\tfrac43-\tfrac1{2nW}.
$$
Se tiene $nW=\frac43(n-p+r/9)v^2/(v+1)\ge20/27$, luego $U\ge79/120>0$. Si $v>2$, entonces $n\ge4$, $W>4/3$ y $U\ge119/96$.

Las listas no elegidas usan la tabla lineal. Si en las elegidas el coste cuadrático es a lo sumo $s_j+2W/3+W e$ con $e\ge0$, de (5) y (6) se deduce
$$
\begin{aligned}
 S&\ge\frac{n}{A}+\frac{U}{WA^2}-\frac34 C^2 W-r W e\\
  &=(\sqrt n-C)^2+\frac{1}{WA^2}\left(U-\frac{16}9 r v^2 e\right). \tag{9}
\end{aligned}
$$
En efecto $1/(a-b)\ge1/a+b/a^2$ para $a>b\ge0$ y $WA=4v/3$.

**Si $1<v<8/3$ y $r=1$.** Se puede usar la tabla lineal también en la lista elegida, con $e=1/12$. Para $v\le2$, $4v^2/27\le16/27<79/120$. Para $2<v<8/3$, $4v^2/27<256/243<119/96$. Así el paréntesis de (9) es positivo.

**Si $v\ge8/3$.** Para todo intervalo elegido, (7) da
$$
 z=\frac{s_j}{W}\ge\frac{(\sqrt{n/p}-1)^2}{W}
 \ge \frac35(v-1)\ge1 .
$$
En efecto $\sqrt{n/p}\ge(2\sqrt2/3)v\ge0{,}94v$ y $0{,}94v-1\ge0{,}9(v-1)$ en este rango. Además $n\ge7$ y $W\ge20/9$, de donde $U\ge13/10$. Usamos (8) con $k=\lfloor3(v-1)/5\rfloor$ y $e=2^{1-k}/100$. Entonces $v<(5k+8)/3$ y la sucesión $(5k+8)^2\,2^{1-k}$ decrece desde $k=1$ porque $(18/13)^2<2$. Se sigue
$$
 U-\frac{16}9 r v^2 e
 \ \ge\ \frac{13}{10}-\frac{32}{900}(13/3)^2
 \ >\ \frac58 . \tag{10}
$$
Con $r=1$ y $s_j=\gamma D_j/n$ esto termina la prueba del teorema 1 para todo $n>p$.

## 4. Inversión para diámetros máximos

Para $p=1,2$ usamos $r=p$ y $s_j=Y/d$ para todas las listas. Tenemos $v=\sqrt d/c$ y $S=pY/d$. En el rango $v\ge8/3$, (9) y (10) dan
$$
 \frac Yd>(\sqrt d-c)^2+\frac{15(v-1)}{32p v^2}. \tag{11}
$$
Para comparar con (4),
$$
 \frac{(d-c\sqrt{d-c^2/4})^2}{d}-(\sqrt d-c)^2
 =c^2\left(\frac{1}{2(v+\sqrt{v^2-1/4})}-\frac1{4v^2}\right)
 =\frac{c^2(v-1)}{4v^2}
 \left(1+\frac{v}{4(v-1)(v+\sqrt{v^2-1/4})^2}\right).
$$
El paréntesis es a lo sumo $1+1/(9v(v-1))\le41/40$ por $v+\sqrt{v^2-1/4}\ge3v/2$. Basta que $15/(32p)>41c^2/160$, que vale para $p\le2$. Se obtiene la primera desigualdad de (4). Para ver la equivalencia, $t=\sqrt Y$ y $c^2/2=4/9$ dan $d<t+c\sqrt t+c^2/2$ si y solo si $\sqrt t>\sqrt{d-c^2/4}-c/2$, que al elevar al cuadrado da $t>d-c\sqrt{d-c^2/4}$. Los miembros de la derecha son positivos ya que $d>1$.

Si $1<v<8/3$, tenemos $3/2\le d<512/81<7$. La cuenta de todos los pares y Cauchy dan $Y\ge d(d-1)/2$. La función
$$
 H(d)=\sqrt{d(d-1)/2}+c\sqrt[4]{d(d-1)/2}+4/9-d
$$
es cóncava en $d>1$. La raíz cuadrada del primer término cuadrático es cóncava por derivación, y aplicar de nuevo la raíz cuadrada mantiene la concavidad. Se tiene $H(3/2)>0$ usando $\sqrt{3/8}>3/5$, $\sqrt[4]{3/8}>3/4$, $c>0{,}94$, y $H(7)>0$ usando $\sqrt{21}>4{,}58$, $\sqrt[4]{21}>2{,}14$ y el mismo límite para $c$. Esto termina la prueba del teorema 2.

## 5. Aplicaciones

Se detallan en [los recortes de las puntas](puntas.md).

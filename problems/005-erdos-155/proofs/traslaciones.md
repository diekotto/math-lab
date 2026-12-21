# Una prueba cuantitativa del término lineal

**Teorema.** Sean $n,p$ enteros positivos, $\gamma>0$ y $A_1,\ldots,A_p$ reglas de $n$ marcas reales distintas cada una. Contando las diferencias positivas internas en toda la familia con sus multiplicidades, todo intervalo $[a,a+1)$ contiene a lo sumo $\gamma$ de ellas. Escribamos $D$ para la media de los diámetros y $b=\gamma/p$. Entonces
$$
 bD\ \ge\ n^2-\frac{4\sqrt2}{3}n^{3/2}+\frac{16}{9}n
 -O\big(n^{5/6}+b\sqrt n\big). \tag{1}
$$
La constante implícita es absoluta. El término lineal queda separado del resto si $b=o(\sqrt n)$. No se fija aquí su valor numérico. Esta prueba solo comparte la ventana y la tabla de Cintioli con la [prueba de los perfiles](energia.md). No necesita un paso al límite de las distribuciones ni exige que $p$ y $\gamma$ estén fijos.

## 1. Escalas y tabla

Trasladamos cada regla para empezar en cero y multiplicamos todas las marcas por $b/n$. Sean $X_j$ las reglas resultantes y $s_j$ sus diámetros. Denotaremos por una barra el promedio sobre las $p$ reglas. Definimos
$$
 W=\sqrt{2n},\qquad \lambda=1+\frac4{3W},\qquad
 B=\overline s-n+\frac43W .
$$
El objetivo es $B\ge16/9-O(W^{-1/3}+b/W)$. Bastan $n$ suficientemente grande y $B\le2$. En particular $\overline s\le n$. Una regla será larga si $s_j\ge n/2$. Llamaremos cortas a las demás.

Cada intervalo de longitud $l$ contiene a lo sumo $pnl+\gamma$ diferencias positivas por el cambio de escala. En particular, para cualquier función continua no negativa $K$ con soporte compacto y variación acotada,
$$
\frac1p\sum_j\sum_{y<z\in X_j}K(z-y)
\le n\int_0^\infty K(u)\,du + b\,\operatorname{Var}_{[0,\infty)}K. \tag{2}
$$
Ambas marcas de cada par pertenecen a la misma regla. Se divide la semirrecta en intervalos semiabiertos de longitud $b/n$, se usa el supremo en cada uno y se estima el exceso de la suma superior por la variación total.

Sea $w(u)=2(1-u)\mathbf1_{[0,1]}(u)$, $w_W(x)=W^{-1}w(x/W)$. Para cada regla larga sea $T_j(x)=L(x/W)\mathbf1_{x\le s_j}$ con el perfil $L$ de [Cintioli, lemas 4.1 y 4.3](../literature.md#energía-de-las-reglas). Recordamos las propiedades necesarias. Si $J=\mathbf1_{[0,\infty)}$ y $\widetilde w(u)=w(-u)$, entonces
$$
 w*L=\widetilde w*J=
 \begin{cases}
 0&u<-1,\\
 (1+u)^2&-1\le u<0,\\
 1&u\ge0 .
 \end{cases}
$$
Usamos el mismo representante de $L$ que en la [primera prueba](energia.md#1-la-identidad-de-energía). Es una función acotada, nula por debajo de $-1$ y $L(u)=1+O(\exp(-cu))$ para $u>0$ con $c>0$ absoluto. Además $\int_{-1}^z L^2=z+2/3+O(\exp(-cz))$ para $z\ge1$. En lo sucesivo $c$ puede disminuir.

Usaremos la siguiente consecuencia para $0\le h\le W/2$ y reglas largas,
$$
\|T_j\|_2^2=s_j+2W/3+O(\exp(-cW)),\qquad
\|T_j(\cdot+h)-T_j\|_2^2=2h+O(\exp(-cW)). \tag{3}
$$
Para la segunda igualdad, sea $\Delta_t$ la diferencia por traslación de paso $t$. Las funciones $\Delta_t L,\Delta_t J$ están en $L^2$. De $w*\Delta_t L=\widetilde w*\Delta_t J$ se deduce por Plancherel que $\|\Delta_t L\|_2^2=\|\Delta_t J\|_2^2=|t|$. Los multiplicadores tienen igual módulo y son no nulos casi en todas partes porque la transformada de $w$ es entera y no idénticamente nula. Al reescalar obtenemos $h$. El recorte de $L(\cdot/W)$ equivale, con error exponencial en $L^2$, a restar el escalón en $s_j$. La diferencia de ese escalón contribuye otro $h$ y el término cruzado es exponencialmente pequeño porque $s_j/W\ge W/4$.

## 2. Una combinación de traslaciones

Tomamos $H=W^{1/3}$, $a=4/3$ y $\theta>0$ dado por $\theta(1+\theta)=(1-4/H)/10$. Para $H$ grande se tiene $0<\theta<1/10$ y $3H<W/2$. Denotemos por $U_I$ la probabilidad uniforme en $I$. Definimos la medida con signo de masa uno
$$
 \psi=(1+\theta) U_{[0,H]}-\theta U_{[2H,3H]},\qquad
 P(x)=\iint (|u-v|-x)_+\,d\psi(u)d\psi(v),\quad x\ge0.
$$
Su variación total como medida es menor de $6/5$. Se cumple
$$
 P(0)=a,\qquad P(x)\le (a-x)_+ + O(H^{-1})\mathbf1_{[0,2]}(x). \tag{4}
$$
En efecto, para $0\le t\le1$ y $d=\theta(1+\theta)$,
$$
 \frac{P(Ht)}H=(1+2d)\frac{(1-t)^3}{3}-2d(2-t)
 =\frac aH-t+(1+2d)(t^2-t^3/3).
$$
El primer término de la primera expresión viene de dos uniformes del mismo bloque. En bloques distintos, la distancia normalizada tiene media 2 y es al menos 1. Para $x\le2$ se obtiene (4) directamente. La expresión es convexa entre $2/H$ y 1 y es no positiva en ambos extremos para $H\ge8$, pues $P(2)\le-2/3+24/(5H)$. A partir de 1 solo quedan términos no positivos. El signo de la combinación impide que las marcas lejanas aumenten el déficit de cobertura.

## 3. Una ventana no negativa

Definimos $\omega=w_W*\psi$. Su integral es uno y su norma suprema y variación total son $O(W^{-1})$. Puede tomar valores negativos. Para aplicar (2) a la autocorrelación usamos
$$
 g=\frac{\omega_+}{\int\omega_+},\qquad \|g-\omega\|_1=O(H^2/W^2). \tag{5}
$$
En $[0,2H]$ solo entra el bloque positivo. En $[2H,W]$, $W^2\omega(x)/2$ es $(W-x)\psi([0,x])+\int_{[0,x]}u\,d\psi(u)$. La masa parcial es al menos 1 y el momento parcial es al menos $(1+\theta)H/2-5\theta H/2>0$. La parte negativa se limita a $[W,W+3H]$, donde $|\omega|=O(H/W^2)$. Esto prueba (5). También $g$ tiene norma suprema y variación $O(W^{-1})$.

La autocorrelación de $w_W$ en $|u|\le W$ es $4/(3W)-2|u|/W^2+2|u|^3/(3W^4)$. Por (4) y (5),
$$
 n\|g\|_2^2=n\|\omega\|_2^2+O(H^2/W)=2W/3-a+O(H^2/W).
$$
Para $f_j(x)=\sum_{y\in X_j}g(y-x)$, la función $K=g*\widetilde g$ en (2) es no negativa, de integral uno y de variación $O(W^{-1})$ por la desigualdad de convolución. En consecuencia
$$
 \overline{\|f_j\|_2^2}\le n+2W/3-a+O(H^2/W+b/W). \tag{6}
$$

En cada regla larga tomamos $U_j(x)=\int T_j(x+v)d\psi(v)$. Por polarización, la masa uno de $\psi$ y (3),
$$
 \|U_j\|_2^2=s_j+2W/3-a+O(\exp(-cW)). \tag{7}
$$
Así queda restada la misma cantidad $a$ en las dos normas. Falta acotar cuánto se pierde en la cobertura.

## 4. Marcas cerca de los extremos

De momento suponemos $b\le W$. Necesitamos dos cuentas uniformes. Primero, en cualquier familia de intervalos de longitud $W$, uno por regla pero con orígenes arbitrarios, el promedio de los números de marcas es $O(W)$. En efecto, sea $C_j(x)=|X_j\cap(x,x+W]|$. La contribución de cada par a la integral de su cuadrado es $2(W-|y-z|)_+$. Por (2),
$$
 \overline{\int_{-W}^{s_j}(C_j-W)^2}
 \le nW+(\overline s-n+W)W^2+2bW=O(W^3).
$$
En un intervalo objetivo $[z_j,z_j+W]$, cada marca se cuenta durante $W$ unidades de tiempo en $[z_j-W,z_j+W]$. Integramos en la intersección con $[-W,s_j]$, que contiene todo el soporte del recuento en ese intervalo salvo bordes. Cauchy sobre las reglas y la variable de integración da $O(W^2)$ para la media de estas integrales. Dividir por $W$ prueba la cuenta.

Segundo, denotemos por $d$ las distancias interiores de cada marca a un extremo $e$ de una regla larga, incluida la distancia cero. En las sumas sobre $e$ se toman ambos extremos de todas las reglas largas. Se cumple
$$
 \frac1{pW}\sum_e\sum_d(a-d)_+\ \le\ \sqrt{a^3/3}+O(W^{-1/2})
 =8/9+O(W^{-1/2}). \tag{8}
$$
Para verlo, tomamos $\delta=W^{-1/2}$ y
$$
 m_e(x)=\delta^{-1}\sum_{0\le d\le a}\mathbf1_{[d-\delta,d]}(x).
$$
El número total de marcas consideradas es $O(pW)$ por la primera cuenta. Como los dos extremos son disjuntos, las distancias entre marcas del mismo extremo usan pares distintos dentro de cada regla. Por (2) con $(\delta-u)_+$,
$$
 \sum_e\int m_e^2\ \le\ pn+\frac{\sum_e |\{d:d\le a\}|+2\gamma}{\delta}\le pn+O\big((pW+\gamma)/\delta\big).
$$
El término de error incluye las diagonales. Como $(a-d)_+$ para $d\le a$ es a lo sumo la media de $a-x$ en $[d-\delta,d]$, Cauchy da como cota en (8)
$$
 \frac1{pW}\sqrt{2p(a+\delta)^3/3}\,
 \sqrt{pn+O\big((pW+\gamma)/\delta\big)}.
$$
Usamos $2n=W^2$ y $b\le W$.

## 5. Cobertura media

Escribimos $\overline{\mathbf1_{\rm larga}v_j}$ para la suma sobre reglas largas dividida por $p$. Afirmamos que
$$
 \overline{\mathbf1_{\rm larga}\big(n-\langle f_j,U_j\rangle\big)}
 \le 8/9+O(H^{-1}+H^2/W). \tag{9}
$$
Primero sustituimos $g$ por $\omega$. La contribución de una marca $y$ al producto escalar es entonces
$$
 \iint (w_W*T_j)(y+v-u)\,d\psi(u)d\psi(v).
$$
En $[0,s_j]$ la convolución vale uno. A distancia $z\le3H$ fuera de cualquiera de los extremos, vale $1-2z/W+O(H^2/W^2)$. A la izquierda esto es la fórmula para $w*L$. A la derecha se pierde la integral de $w_W(t)L((s_j+z-t)/W)$ para $0<t<z$, donde el factor $L$ es uno con error exponencial. Por simetría de $v-u$ al intercambiar los dos parámetros, el déficit de una marca a distancia $d\le3H$ del extremo es $P(d)/W+O(H^2/W^2)$. Las demás marcas no tienen déficit. La primera cuenta de la sección 4 permite sumar los errores en promedio con coste $O(H^2/W)$. Se aplican (4) y (8).

Para volver a $g$ usamos que $g-\omega$ tiene masa cero. Por (5) el error para cada $y$ está acotado por
$$
 O(H^2/W^2)\ \sup_{0\le t\le W+3H}|U_j(y-t)-1|.
$$
Si $y$ está a distancia a lo sumo $2W$ de cualquier extremo, el supremo está acotado. En el resto es $O(\exp(-cy/W))$ por la cola de $L$. Al sumar por franjas de ancho $W$ desde la izquierda y cubrir aparte la franja derecha, la primera cuenta da $O(W)$ de suma media de los supremos. Esto completa (9).

## 6. Comparación de las dos normas

Para cada regla larga se tiene $\|f_j\|_2^2\ge 2\lambda\langle f_j,U_j\rangle-\lambda^2\|U_j\|_2^2$. Para cada regla corta se tiene directamente
$$
 \|f_j\|_2^2\ge \frac{n^2}{s_j+W+3H}
 \ge 2\lambda n-\lambda^2(s_j+2W/3-a).
$$
La primera desigualdad usa la integral y el soporte. Para la segunda, al restar el lado derecho y dividir por $n$ se obtiene uniformemente en $u=s_j/n\in[0,1/2]$ una cota positiva para $n$ grande. En efecto $1/(u+\varepsilon)-2\lambda+\lambda^2 u$ es decreciente ahí para $\varepsilon=(W+3H)/n$ pequeño y en $u=1/2$ tiende a $1/2$.

Combinando las dos estimaciones con (6), (7) y (9),
$$
 \lambda^2 B-\frac89-\frac{32}{27W}
 \ge (1+\lambda^2)a-\frac{16}{9}\lambda
 -O(H^{-1}+H^2/W+b/W).
$$
El término $32/(27W)$ procede de expandir $\lambda^2(n-2W/3)$ con $n=W^2/2$. Como $H=W^{1/3}$ y $2a-16/9=8/9$, esto demuestra (1) cuando $b\le W$.

Si $b>W$, basta la ventana original $w_W$ y la tabla $T_j$. Ahora la cota superior es $n+2W/3+O(b/W)$ por (2), la cobertura de las reglas largas es exacta y la misma desigualdad de soporte vale en las cortas con $a=0$. Se deduce $B\ge 8/9-O(b/W)$, que implica (1) al ser $b/W>1$. Los $n$ acotados se absorben mediante $D\ge0$.

## Aplicación

En [la aplicación al 155](energia.md#para-los-fallos-de-erdős-155), con $p=2$, $\gamma=1$, $n=2t$, se obtiene
$$
 N_t-N_1\ \ge\ 8t^2-\frac{32}3 t^{3/2}+\frac{64}9t-O(t^{5/6})
 \qquad\text{si }F(N_1)\ge2t-1 .
$$
La prueba no estima el número total de fallos. El error asintótico no se utiliza para las cotas finitas de dos, tres o cuatro.

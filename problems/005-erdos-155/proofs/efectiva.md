# Una cota efectiva desde $2^{22}$

**Teorema.** Sean $p,n\ge1$ enteros, $D,\gamma>0$ reales y $A_j\subset\mathbb R$ con $|A_j|=n$ y $\operatorname{diam} A_j\le D$ para $1\le j\le p$. Supongamos
$$
 \sum_{j=1}^p\#\{(x,y)\in A_j^2:0<y-x\le r\}\le\gamma r\qquad(r>0).
$$
Si $Y=\gamma D/p\ge2^{22}$, entonces
$$
 n<\sqrt Y+\frac{2\sqrt2}{3}Y^{1/4}+\frac15. \tag{1}
$$
Se puede tomar $D$ mayor que el máximo de los diámetros. Sirve $\gamma=1$ si las marcas son enteras y todas las diferencias son distintas en el conjunto de las listas.

En particular, para enteros positivos $N,h$ se cumple
$$
\begin{aligned}
 F(N)&<\sqrt N+\frac{2\sqrt2}{3}N^{1/4}+\frac15 &&(N\ge2^{22}),\\
 F(N+h)-F(N)&<\sqrt{h/2}+\frac{2\sqrt2}{3}(h/2)^{1/4}+\frac15
 &&(2^{23}\le h\le N+1).
\end{aligned}
$$
En ambas expresiones podemos restar 1 al argumento $N$ o $h$ del lado derecho si se mantiene el umbral correspondiente. Se usa una regla de diámetro $\le N-1$ o las dos reglas disjuntas en diferencias de la [prueba de los incrementos](incrementos.md#inversión), de diámetros $\le h-1$. [Umaru](../literature.md#cardinalidad-y-tercer-término) tiene $4/9$ desde $10^7$ en el primer resultado. La estimación [asintótica](traslaciones.md) de error que tiende a cero es distinta y sigue siendo preferible cuando el argumento tiende a infinito. Aquí se fija el umbral sin invocar ese resto.

La hipótesis se refiere al total de las $p$ listas y a intervalos que empiezan en cero. Para marcas reales no es comparable en general con la condición de ventanas unitarias de la prueba asintótica. Con $\gamma=p=1$, la regla $\{0,2,4\}$ satisface el recuento acumulado y repite la distancia 2. La regla $\{0,1/2\}$ cumple la condición de ventanas unitarias y viola el recuento acumulado.

## 1. Escalas y prueba que se va a usar

Sea $u=\sqrt Y$, $W=\sqrt{2u}\ge64$. Trasladamos cada regla para empezar en cero y multiplicamos las marcas por $u/D$. Las nuevas reglas $X_j$ están en $[0,u]$. Usaremos una barra para la media sobre $j$. Para cualquier núcleo no negativo decreciente en sentido amplio en $[0,\infty)$ se cumple
$$
 \overline{\sum_{y<z\in X_j} K(z-y)}\le u\int_0^\infty K(t)\,dt. \tag{2}
$$
En efecto la cuenta para $K=\mathbf1_{[0,r]}$ es $\gamma Dr/(pu)=ur$, como cota superior. Para el resto basta integrar sobre los conjuntos de nivel.

Seguimos el método de ventana y tabla de [Carter, O'Bryant y Tao y de Cintioli](../literature.md#energía-de-las-reglas). La ventana se promedia sobre traslaciones de longitud total $a=7/4$. Acortamos el intervalo de cobertura perfecta de la tabla en $c=1/4$ por cada lado. El coste exacto que necesitamos controlar es el de las marcas a distancia menor que $a+c=2$ de los bordes.

Sea $J=\mathbf1_{[0,\infty)}$, $w(t)=2(1-t)\mathbf1_{[0,1]}(t)$, $w_W(x)=w(x/W)/W$ y $L$ el perfil de Cintioli. En la sección 3 del [manuscrito](../paper/sidon.tex) se demuestran las propiedades
$$
 w*L=\widetilde w*J,\qquad
 \int_{\mathbb R}(L^2-J)=2/3,\qquad
 \|\Delta_h L\|_2^2=|h|,
$$
con $\widetilde w(t)=w(-t)$ y $\Delta_h V(x)=V(x+h)-V(x)$. Usaremos también
$$
 |L(t)-1|\le 2\cdot 2^{-t}\qquad(t\ge0). \tag{3}
$$
En efecto, para $s,t\in[0,1)$ el núcleo de renovación $e^s(1-\mathbf1_{t\le s}e^{-t})$ es al menos $t$. Si $s<t$ es al menos 1, y en otro caso es al menos $e^t-1$. Cada fila tiene masa uno y esa parte común tiene masa $1/2$. La oscilación cae a la mitad en cada nuevo intervalo y el límite 1 queda entre los extremos de cada uno. Como en $[-1,0)$ la oscilación es menor que 2, en $[k,k+1)$ es a lo sumo $2^{-k}$ para $k\ge0$ entero, lo que prueba (3).

## 2. Normas

Tomemos $r,v$ independientes uniformes en $[0,a]$ y definamos
$$
 g(x)=\mathbb E_r w_W(x-r),\qquad f_j(x)=\sum_{y\in X_j} g(y-x),
$$
$$
 T(x)=L((x-c)/W)-J(x-u+c),\qquad V(x)=\mathbb E_v T(x+v).
$$
La autocorrelación de $g$ es la convolución de dos funciones no negativas, pares y decrecientes en la semirrecta positiva. Son la autocorrelación de $w_W$ y la de la uniforme. La convolución mantiene estas propiedades, como se ve escribiendo ambas por superposición de indicadores de intervalos centrados. La longitud de intersección decrece al separar los centros. La integral de la autocorrelación de $g$ es uno. Por (2),
$$
 \overline{\|f_j\|_2^2}\le u+nG,\qquad
 G=\|g\|_2^2=\frac4{3W}-\frac{2a}{3W^2}+\frac{a^3}{15W^4}. \tag{4}
$$
Para la última igualdad se promedia la autocorrelación de $w_W$ en $h=r-v$. En $|h|\le W$ vale $4/(3W)-2|h|/W^2+2|h|^3/(3W^4)$. Además $\mathbb E|h|=a/3$ y $\mathbb E|h|^3=a^3/10$.

Para la tabla se tiene
$$
 \|V\|_2^2\le u-2c+\frac{2W}3-\frac a3+\frac1{10000}. \tag{5}
$$
Escribamos $s=u-2c$. La norma cuadrada de $T$ es exactamente
$$
 s+2W/3-2W\int_{s/W}^\infty(L(t)-1)\,dt.
$$
Para $0\le h\le a$,
$$
 \|\Delta_h T\|_2^2=2h-2\int_{s-h}^s
  \left[L((x+h)/W)-L(x/W)\right]\,dx .
$$
En efecto la diferencia del escalón está soportada en un intervalo de longitud $h$ y cada diferencia aporta $h$ a la norma cuadrada antes de restar el producto cruzado. Por (3) y $(s-a)/W\ge W/2-1$ los errores absolutos respecto de $s+2W/3$ y $2h$ son a lo sumo $16W\,2^{-W/2}$ y $16h\,2^{-W/2}$, usando $\log 2\ge1/2$. Aplicar
$$
 \|V\|_2^2=\|T\|_2^2-\tfrac12\mathbb E\|\Delta_{r-v}T\|_2^2
$$
prueba (5), pues $(16W+8a)2^{-W/2}<1/10000$ desde $W=64$ y decrece.

## 3. Pérdida de cobertura

La contribución de la marca $y$ a $\langle f_j,V\rangle$ es $\mathbb E(w_W*T)(y+v-r)$. La identidad de $w*L$ da para cualquier argumento $x$
$$
 1-(w_W*T)(x)\le 2(c-x)_+/W+2(x-u+c)_+/W .
$$
En efecto, la pérdida por la izquierda es $1-(1-(c-x)_+/W)_+^2$ y por la derecha es $1-(1-(x-u+c)_+/W)_+^2$. La densidad de $v-r$ es $(a-|t|)_+/a^2\le(a-t)_+/a^2$. Por simetría, a distancia $d$ de cualquiera de los extremos de $[0,u]$ el término correspondiente después de promediar es a lo sumo
$$
 \frac2W\mathbb E(c-d+v-r)_+
 \ \le\ \frac{2}{Wa^2}\int_{d-c}^\infty(c-d+t)(a-t)_+\,dt
 =\frac{\phi(d)}W,\qquad
 \phi(x)=\frac{(2-x)_+^3}{3a^2}.
$$
Sea $e$ uno de los $2p$ extremos de los intervalos y $D_e$ la lista de distancias de las marcas de su regla a ese extremo, acotadas por 2. Por tanto
$$
 n-\overline{\langle f_j,V\rangle}\le A
 :=\frac1{pW}\sum_e\sum_{d\in D_e}\phi(d). \tag{6}
$$

## 4. Absorber las diagonales

Fijemos $\delta=1/8$ y $I=[-\delta/2,2+\delta/2]$. Sea
$$
 m_e(x)=\delta^{-1}\sum_{d\in D_e}\mathbf1_{[d-\delta/2,d+\delta/2]}(x).
$$
Los extremos de una misma regla usan pares distintos porque $u>4$. En la integral de $m_e^2$ cada marca aporta $1/\delta$, el mismo término que en la integral de $m_e/\delta$. Los demás términos son $2(\delta-t)_+/\delta^2$ por par a distancia $t$. Así (2) da
$$
 \sum_e\int_I(m_e-1/(2\delta))^2
 \le pu+\frac{2p(2+\delta)}{4\delta^2}.
$$
Como $\phi$ es convexa, su media en el intervalo centrado en $d$ no baja de $\phi(d)$. Aplicar Cauchy al producto de $\phi$ por $m_e-1/(2\delta)$ y reponer la constante da
$$
 A\le \frac{I_1}{W\delta}
 +\sqrt{I_2\left(1+\frac{2+\delta}{W^2\delta^2}\right)},\quad
 I_1=\int_I\phi=\frac{(2+\delta/2)^4}{12a^2},\quad
 I_2=\int_I\phi^2=\frac{(2+\delta/2)^7}{63a^4}.
$$
El lado derecho decrece con $W$. En $W=64$ es menor que $1177/2000$. En efecto, $I_1/8=395307/6422528<1177/2000$ y al elevar al cuadrado la comparación restante queda
$$
 (1177/2000-I_1/8)^2-I_2(1+(2+\delta)/64)
 =\frac{253954587732967}{4511594708992000000}>0.
$$

## 5. Conclusión

La no negatividad de la media de $\|f_j-V\|_2^2$ y (4)–(6) dan
$$
 (2-G)n\le2u+2W/3-2c-a/3+1/10000+2A.
$$
Para $n_*=u+2W/3+1/5$ se tiene
$$
 n_*G\le2W/3+8/9-a/3.
$$
En efecto, $n_*\le W^2$ y $a^3/15<1/2$. Al multiplicar (4) por $n_*$ el exceso sobre el lado derecho es a lo sumo $(4/15-4a/9)/W+1/(2W^2)<0$. Si $n\ge n_*$, como $2-G>0$, se seguiría
$$
 1/5\le4/9-c-a/3+1/20000+1177/2000=1/5-7/18000+1/20000<1/5.
$$
Esto prueba (1).

## Aplicación a bloques de fallos

Si $N_1<\cdots<N_t$ son fallos de paso tres y $F(N_1)\ge2t-1$, el índice final $m$ cumple $m\ge F(N_1)+2t\ge4t-1$ por la separación de dos índices consecutivos de fallo. Así $J_{m-2t+1}\ge N_1+1$. En un óptimo de $m$ marcas, las primeras y las últimas $2t$ comparten a lo sumo una marca. Sus diámetros son a lo sumo $J_m-J_{m-2t+1}\le N_t-N_1+2$. Estos son los [recortes](separacion.md#recortes) de la sección 9 del [manuscrito](../paper/sidon.tex). Aplicamos (1) con $p=2$, $n=2t$, $D=N_t-N_1+2$ y $\gamma=1$, ampliando $D$ si hace falta para alcanzar el umbral. Por tanto, con $Y=\max(2^{22},D/2)$,
$$
 2t<\sqrt Y+(2\sqrt2/3)Y^{1/4}+1/5 .
$$
Para $t\ge1046$ el término $2^{22}$ ya no puede ser el máximo, porque $2048+128/3+1/5<2092$. Se obtiene entonces sin hipótesis adicional sobre la separación
$$
 N_t-N_1>2\left(\sqrt{2t+1/45}-\frac{\sqrt2}{3}\right)^4-2.
$$
Se completa el cuadrado en $Y^{1/4}$. Esta es una condición necesaria para los bloques que se indican. Queda abierta la posibilidad de fallos aislados.

## Efecto del redondeo

Para $N=2^{8j+6}$ con $j\ge3$ entero, $\sqrt N$ es entero y $(2\sqrt2/3)N^{1/4}=2^{2j+3}/3$ tiene parte fraccionaria $2/3$. La nueva cota excluye una marca entera más que la de Umaru a lo largo de toda esta sucesión infinita. En $N=2^{30}$ se pasa de 32939 a 32938 como cota superior. La comparación no determina el verdadero máximo.

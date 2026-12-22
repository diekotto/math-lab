# Arcos largos de cualquier orden

Sea $k$ el número de huecos de un arco, distinto del paso del problema de Erdős. Ponemos
$$
 c_1=0{,}00006,\qquad c_k=0{,}00025\quad(k\ge2).
$$

Con [dos tablas de ocho filas](fases.md) se mejora a $c_1=0{,}00025$ y $c_2=0{,}001$. Aquí damos la versión analítica sin tablas.

**Teorema.** Sean $m$ marcas y $1\le k<m$.

1. En toda regla de Sidon circular de periodo $P$ el mayor arco de orden $k$ tiene longitud
   $$
   H_k>k(m-1)+(1/2+c_k)m-1/2. \tag{1}
   $$
   Si $m\ge2000$ también vale con $\min(P/m,m)$ en lugar de $m-1$.
2. En cualquier regla de Golomb entera $a_0<\cdots<a_{m-1}$ hay al menos
   $$
   \left\lfloor\frac{m}{10^{14}k^2}\right\rfloor
   $$
   índices $0\le i<m-k$ con $a_{i+k}-a_i>(k+1/2+c_k)m$.

Las cotas son simultáneas, incluso para $k$ variable. En particular para dos huecos seguidos se mejora el umbral de [la primera prueba](arcos.md) de $2{,}5001$ a $2{,}50025$. La primera prueba conserva una fracción más alta para el umbral menor. Para un solo hueco, (1) da un término lineal algo mayor que $3m/2$ incluso en conjuntos perfectos. No da el múltiplo arbitrariamente grande de [la pregunta de Banakh](../literature.md#dos-huecos-y-cortes-circulares).

La cuenta elemental en el círculo da $H_k\ge kP/m+(m-1)/2$ porque los $m$ arcos son enteros distintos y suman $kP$. Además $P\ge m(m-1)+1$ contando diferencias orientadas. Si $m<2000$, el redondeo de $H_k>k(m-1)+(m-1)/2$ gana al menos media unidad, más que $c_k m$. Esto prueba (1) en esos tamaños.

## 1. Un ciclo y la pérdida al quitar arcos

Dividimos las longitudes por $m$. Trabajamos con un ciclo de $m$ huecos no negativos $g_i$ de media $B$. Elegimos $i$ uniforme y escribimos
$$
 X_r=\sum_{l=0}^{r-1}g_{i+l},\quad
 \mu_r=\operatorname{ley}(X_r+Z),\quad
 Z\ \text{uniforme en }[-1/(2m),1/(2m)]
$$
con $Z$ independiente. Usamos el mismo $Z$ para comparar dos órdenes. En particular $\int x\,d\mu_r=rB$. Fijamos
$$
 \varepsilon=\begin{cases}0{,}00007&k=1,\\0{,}00026&k\ge2,\end{cases}
 \quad \delta=10^{-10},\qquad U=kC+1/2+\varepsilon .
$$
En los dos problemas, si la conclusión es falsa podemos trabajar con $m\ge2000$ y un número $C$ de modo que

- $1-1/2000\le C\le1$, $B\ge C$ y $X_k+Z\le U$ casi seguramente.
- Para cualquier colección de hasta 60 órdenes distintos entre 1 y $\max(k,29)$, la suma de sus leyes $\mu_r$ está dominada por $dx$ más una medida positiva de masa a lo sumo $\delta$.

En el círculo tomamos los huecos cíclicos, $B=P/m^2$ y $C=\min(B,1)$. Los intervalos de ancho $1/m$ alrededor de los arcos normalizados de todos los órdenes son disjuntos salvo bordes, por la unicidad de las diferencias. Aquí sobra todo el margen $\delta$.

Para la recta supongamos que el número $t$ de arcos que superan el umbral cumple $t+1\le m/(10^{14}k^2)$. En particular $m\ge10^{14}k^2$. Cerramos el ciclo por un hueco artificial cero. Marcamos ese hueco y todos los huecos pertenecientes a los $t$ arcos, y ponemos a cero los marcados. Además, para cubrir los arcos que pasan por el cierre, marcamos y anulamos los $k-1$ primeros y los $k-1$ últimos huecos originales. Así $X_k\le k+1/2+c_k$. Para $C=1-10^{-6}/k$ resulta $X_k+Z\le U$.

Los arcos intactos de orden $r$ son diferencias originales distintas. La proporción que toca algún hueco marcado es a lo sumo $(2k+r)(t+1)/m$ por unión de los intervalos de inicios afectados. Para 60 órdenes hasta $\max(k,29)$ la pérdida es inferior a $\delta$. Para verificar la media tomamos $K=10^7 k<m$. En los órdenes $1,\ldots,K$ hay al menos $R\ge mK(1-(2k+K)(t+1)/m)$ arcos intactos. Sus longitudes antes de normalizar suman por lo menos $R^2/2$. Al sumar todos los arcos obtenemos
$$
 mB K(K+1)/2\ge R^2/(2m),\qquad
 B\ge\frac K{K+1}\left(1-\frac{(2k+K)(t+1)}m\right)^2\ge C.
$$
Acabamos de justificar las dos propiedades.

## 2. Los órdenes anteriores al corte

Escribimos $e=B-C\ge0$. Para medidas de masa $s$ comparamos sus cuantiles en $0<t<s$. Usamos $W$ para la integral de la diferencia absoluta de cuantiles. Al integrar una función de constante de Lipschitz $L$, el error es a lo sumo $LW$. Denotamos por $[u,v]_{dx}$ la medida de Lebesgue restringida al intervalo.

Para $1\le j\le\min(k,60)$ sea $\nu_j=\mu_{k-j+1}+\cdots+\mu_k$, con soporte en $(-\infty,U]$. Su defecto respecto del extremo derecho es
$$
 D_j=jU-j^2/2-\int x\,d\nu_j
     =j(\varepsilon-ke)+(B-1)j(j-1)/2
     \le j\varepsilon-(kj-j(j-1)/2)e.
$$
Su cuantil satisface $Q(t)\le U-j+t+\delta$ al contar la masa de la derecha. Por tanto
$$
 W(\nu_j,[U-j,U]_{dx})\le D_j+2j\delta.
$$
Además
$$
 \int (U-j-x)_+\,d\nu_j+
 \int_{U-j}^{U}(x-U+j)\,d(dx-\nu_j)=D_j. \tag{2}
$$
La segunda integral es al menos $-j\delta$. Si se sustituye $dx-\nu_j$ en ella por una suma de otras leyes de las permitidas en la sección 1, con hasta 60 órdenes en total, el resultado es a lo sumo $D_j+j\delta$.

Por sustracción de dos sumas sucesivas, para $r=k-l$, $0\le l\le\min(k-1,59)$, al comparar $\mu_r$ con
$$
 I_r=[U+r-k-1,U+r-k]_{dx}
$$
el error para cualquier función 1-Lipschitz es a lo sumo
$$
 (2l+1)(\varepsilon+2\delta). \tag{3}
$$

## 3. Órdenes posteriores cuando $k<7$

Para $1\le j\le 7-k$, sea $\sigma_j=\mu_{k+1}+\cdots+\mu_{k+j}$ y
$$
 T_j=\int_{x<U}(U+j-x)\,d\sigma_j.
$$
Entonces
$$
 W(\sigma_j,[U,U+j]_{dx})
 \le 2T_j+j(ke-\varepsilon)+(B-1)j(j+1)/2+2j\delta. \tag{4}
$$
En efecto, la integral firmada del cuantil menos $U+t$ es la suma de los dos términos centrales. Para la parte negativa, si $\beta=\sigma_j((-\infty,U))$, los primeros $\beta$ cuantiles contribuyen a lo sumo $\int_{x<U}(U-x)\,d\sigma_j+\beta^2/2$. Los demás cumplen $Q(t)\ge U+t-\beta-\delta$ y cuestan a lo sumo $(j-\beta)(\beta+\delta)$. La suma se acota por $T_j+j\delta$. Esta cuenta incluye el desplazamiento de toda la lista que pueden causar unas pocas distancias cortas.

**Cuando $k\ge2$.** Para $x<U$,
$$
 U+j-x\le(j+1)(x-U+2)_++(j+2)(U-1-x)_+ .
$$
El primer término se integra por (2) con dos órdenes. Para el segundo, cada orden posterior domina al de $k$ huecos al usar el mismo inicio y el mismo $Z$. Aplicando (2) con un orden se obtiene
$$
 T_j\le(j+1)(D_2+2\delta)+j(j+2)(D_1+\delta).
$$
En (4) usamos $B-1\le e$. El coeficiente de $e$ en la cota resultante es negativo, pues es
$$
 -2(j+1)(2k-1)-2j(j+2)k+jk+j(j+1)/2.
$$
Así (4) es a lo sumo $w_j\varepsilon+10^{-7}$, con $w_j=2j^2+7j+4$.

**Cuando $k=1$.** Pongamos $a=U-1\ge0{,}499$, $b=2{,}01(1+j)$. Para $2\le r\le j+1$ y $x<U$,
$$
 U+j-x\le (b-1)(x-a)_++\frac b{r-1}(ra-x)_+.
$$
En $x=a$ basta $ba\ge1+j$ y las pendientes dan el resto. Además
$$
 \int(ra-x)_+\,d\mu_r\le r\int(a-x)_+\,d\mu_1.
$$
En efecto se reparte $Z$ a partes iguales entre los $r$ huecos y se usa subaditividad. Reemplazar $Z/r$ por $Z$ en cada esperanza solo la aumenta por convexidad y media cero. Con (2) queda
$$
 T_j\le\left(b-1+b\sum_{r=2}^{j+1}\frac r{r-1}\right)(D_1+\delta).
$$
También aquí el coeficiente final de $e$ es negativo, ya que el paréntesis es mayor que $2(j+1)^2-1$. Por (4) la cota es $w_j\varepsilon+10^{-7}$ con
$$
 w_j=4{,}02(1+j)\left(1+j+\sum_{s=1}^j1/s\right)-2-j .
$$

En ambos casos se usa $w_0=0$. Para $r=k+j$ la comparación entre $\mu_r$ e $I_r$ cuesta a lo sumo $(w_j+w_{j-1})\varepsilon+2\cdot10^{-7}$ para una función 1-Lipschitz.

## 4. La prueba para $1\le k\le29$

Tomemos $N=\max(8,k+1)$ y $\omega=3\pi-1/2$. Como en [la prueba para el orden dos](arcos.md#la-desigualdad-de-signo-opuesto), se tiene
$$
 \mathcal P=N+2\sum_{r=1}^{N-1}(N-r)\int\cos(\omega(x-rC))\,d\mu_r\ge0. \tag{5}
$$
Sin $Z$ se obtiene al promediar el cuadrado del módulo de la suma de las $N$ fases $\exp(\mathrm i\omega(X_r-rC))$, desde $X_0=0$. El promedio se toma sobre el índice inicial. Con $Z$ se multiplican los términos no constantes por $\sin(\omega/(2m))/(\omega/(2m))\in[0,1]$.

En $I_r$ la misma integral de coseno es
$$
 -\frac{2\cos(1/4)}{\omega}
   \cos(\omega((k-r)(C-1)+\varepsilon))<-0{,}213
$$
pues $\omega<9$, $\cos(1/4)\ge31/32$ y el otro coseno es al menos $0{,}99$ por $|k-r|\le28$. Sea
$$
 S_k=\sum_{r=1}^{N-1}(N-r)
 \begin{cases}
  2(k-r)+1&r\le k,\\
  w_{r-k}+w_{r-k-1}&r>k.
 \end{cases}
$$
De (3) y (4),
$$
 \mathcal P\le N(1-0{,}213(N-1))+18\varepsilon S_k+18N^2\,10^{-6}<0 .
$$
En efecto, para $k=1,\ldots,7$ los valores de $S_k$ son $2831{,}53$, 822, 472, 284, 210, 210, 252. Para $8\le k\le29$ vale $S_k=k(k+1)(4k-1)/6$. Tras dividir la cota por $k+1$ se obtiene una cuadrática convexa, negativa en los dos extremos. La contradicción con (5) prueba el resultado en estos órdenes.

## 5. Las desviaciones de dos bloques

Tomemos $k\ge30$. Escribimos $X_0=0$, $z_j=X_j-jC$. Usaremos los bloques de $n=30$ desviaciones
$$
 z_0,\ldots,z_{n-1},\qquad z_{k-n+1},\ldots,z_k.
$$
Pueden solaparse. Elegimos un punto uniforme de cada bloque independientemente dado el inicio y llamamos $D$ a la esperanza de su distancia absoluta, promediando también el inicio. La distancia media dentro de cada bloque se toma con reemplazo y es la misma tras promediar el inicio. Llamémosla $D_0$. Se cumple $D\ge D_0$. Para verlo, si $F,G$ son las dos funciones de distribución con el inicio fijado, la diferencia entre la media cruzada y la semisuma de las dos internas es $\int(F-G)^2$. Basta integrar la probabilidad de que un tercer punto de la recta separe a los dos elegidos.

**Cota superior.** Dados índices $u,w$ de los bloques, $r=|w-u|$ cumple $0\le k-r\le58$. Para $r>0$ la media de $|z_w-z_u|$ sobre inicios es la de $|X_r-rC|$. Añadir $Z$ solo la aumenta por convexidad. La distribución de referencia $I_r$ centrada en $rC$ tiene desplazamiento $\tau=(k-r)(C-1)+\varepsilon$, de valor absoluto menor que $0{,}03$. La integral de la distancia absoluta al cero es $1/4+\tau^2$. Por (3) resulta
$$
 \mathbb E|z_w-z_u|\le1/4+0{,}03^2+(2(k-r)+1)(\varepsilon+2\delta).
$$
También sirve para $r=0$. La media de $r$ es al menos la media de $w-u$, que vale $k-n+1$. Concluimos
$$
 D\le1/4+0{,}03^2+59(\varepsilon+2\delta)<0{,}2663. \tag{6}
$$

**Cota inferior.** Suavizamos los $n$ puntos del primer bloque añadiendo un desplazamiento uniforme en $[0,h]$ con $h=3/10$. Sean $f$ y $F$ la densidad y la distribución resultantes, con el inicio fijado. Para dos puntos independientes de densidad $f$ su distancia media es $2\int F(1-F)$. Por Cauchy,
$$
 \left(\frac{\pi}{8}\right)^2
 =\left(\int f\sqrt{F(1-F)}\right)^2
 \le\int f^2\int F(1-F).
$$
La igualdad usa la integral de $\sqrt{t(1-t)}$ entre cero y uno. Al promediar sobre inicios y usar convexidad de la inversa, la distancia media suavizada es al menos $\pi^2/(32\,\mathbb E\int f^2)$.

Para una diferencia inicial $d$ de dos desviaciones, su aportación al promedio que da $\int f^2$ y el aumento de la distancia media por la suavización son respectivamente
$$
 K(d)=\frac{(h-|d|)_+}{h^2},\qquad
 R(d)=\frac{(h-|d|)_+^3}{3h^2}.
$$
La primera fórmula es la longitud del solapamiento dividida por $h^2$. La segunda se obtiene integrando $|d+s|-|d|$ contra $K(s)$. Las integrales de $K,R$ son 1 y $h^2/6$. Sus constantes de Lipschitz son $1/h^2$ y 1.

Para dos índices distintos, $|d|$ tiene en promedio sobre inicios la distribución de $|X_r-rC|$ para algún $1\le r<n$. Volvemos a añadir $Z$, pagando a lo sumo la constante de Lipschitz entre $2m$. Por la sección 1 la integral de cada función no negativa se acota entonces por su integral en la recta más $\delta$ veces su máximo. Con probabilidad $1/n$ los índices coinciden y se usan $K(0),R(0)$. Así
$$
\begin{aligned}
 \mathbb E\int f^2&\le
 \frac1{nh}+\left(1-\frac1n\right)
 \left(1+\frac{\delta}{h}+\frac1{4000h^2}\right)=:V,\\
 D_0&\ge\frac{3{,}14^2}{32 V}
 -\frac h{3n}-\left(1-\frac1n\right)
 \left(\frac{h^2}6+\frac{\delta h}3+\frac1{4000}\right)
 >0{,}267.
\end{aligned}
$$
La última desigualdad contradice (6). Esto completa la prueba de los dos enunciados.

## Aplicación al paso tres

Sea $A$ un óptimo de $m$ marcas, diámetro $L$, en un salto de dos. Con $D$ el conjunto de sus diferencias positivas se tiene
$$
 [L+1,L+2{,}50025m-9/2]\cap\mathbb Z\subseteq D+D .
$$
Si un periodo de ese intervalo estuviese libre de colisiones, el arco de orden dos de (1) permitiría eliminar la marca intermedia y abrir el círculo con diámetro $<L-2$. Para al menos $\lfloor m/(4\cdot10^{14})\rfloor$ marcas interiores, todos los traslados por $L+j$ con $1\le j\le2{,}50025m-2$ deben quedar bloqueados por [las colisiones correspondientes al índice](arcos.md#consecuencia-para-erdős-155).

El resultado se extiende a varios borrados. En cualquier regla de $m$ marcas y diámetro $L$, en particular en un óptimo de diámetro $G(m)$, todo periodo circular válido debe cumplir
$$
 P>G(m-k+1)+k(m-1)+(1/2+c_k)m-1/2,
$$
pues al borrar las $k-1$ marcas del interior del arco se conserva la propiedad de Sidon y queda diámetro $P-H_k$. Se usa $1\le k<m$. En particular $k=1$ permite comparar con el propio óptimo, sin hipótesis de salto de dos.

## Control de las constantes

Desde el directorio 005, con Python 3.15.3 y biblioteca estándar, ejecutar `python3 -B experiments/ordenes.py`. El [programa](../experiments/ordenes.py) contrasta por fracciones las constantes de ambas pruebas. La mayor de las cotas superiores de (5) es $-4993/62500$ en orden dos. Se comprueba también el efecto de abrir después de borrar en 70440 arcos de 5656 círculos válidos construidos a partir de reglas de diámetros 3 a 18. El teorema es analítico.

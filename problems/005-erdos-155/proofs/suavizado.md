# El coste de dos grupos de marcas

Conservamos la [notación de los tramos](tramos.md), en particular $B=M^{1/4}$, $D=M^{21/80}$ y $R=M^{59/80}$. Sea $d=F(M)-F(M-h)$.

**Teorema.** Si $\sqrt M=O(h)$ y $h=o(R)$,
$$
 d\le\frac B{\sqrt2}\left[1+
 \left((\pi^2/8)^{1/3}+o(1)\right)(h/R)^{2/3}\right]. \tag{1}
$$
Si $h\sim\sqrt M$ vale la mejora
$$
 d\le \frac{M^{1/4}}{\sqrt2}
 +\left(\frac{(\pi^2/24)^{1/3}}{\sqrt2}+o(1)\right)M^{11/120}. \tag{2}
$$
Para $h=\lfloor\sqrt M\rfloor$ la [cota que usa solo los dos extremos](incrementos.md) daba el mismo primer término y un segundo de orden $M^{1/8}$. El paso de $1/8$ a $11/120$ usa el resto de la regla. Para los fallos en $[N,N+L]$ basta poner $M=N+L+3$, $h=L+3$ y dividir por dos. Ninguna de las cotas controla por sí sola el paso fijo de tres.

En la [versión con exponente general](tramos.md) se toma $D=M^\delta$ y $R=M^{1-\delta}$. En (2) el exponente del resto es $(8\delta-1)/12$. Si se acepta el preprint de Li, el resto es $o(M^{9/100})$.

## 1. Una desigualdad finita

Sea $A\subseteq[1,M]$ de Sidon, $|A|=m$. Elegimos en ella grupos disjuntos $A_i$ de tamaños $t_i$, con $s=\sum t_i$. Sean $\sigma_i^2$ sus varianzas poblacionales como posiciones en la recta. Para un grupo vacío se toma cero. Sean $u_j\ge0$ pesos con soporte entero en $[0,w-1]$, no todos nulos, y
$$
 a=\sum_j u_j^2,\qquad c=\sum_j u_j,\qquad b=\sum_j(u_j-u_{j-1})^2,\qquad J=M+w-1.
$$
Entonces
$$
 \sum_i t_i^2(a-b\sigma_i^2)
 \le (m-1)a + c^2\left(1-\frac{(m-s)^2}{J}\right). \tag{3}
$$

Para un conjunto de marcas $Z$ sumamos los pesos trasladados en $f_Z(x)=\sum_{y\in Z}u_{x-y}$. Si $K(d)=\sum_j u_j u_{j+d}$, entonces $K\ge0$, $K(0)=a$ y $\sum_d K(d)=c^2$. Toda diferencia con signo distinta de cero ocurre a lo sumo una vez, así que $\|f_A\|_2^2\le(m-1)a+c^2$. Por otro lado este cuadrado de norma es al menos la suma de los cuadrados de norma de los grupos y del conjunto restante, por no negatividad. La contribución del resto es al menos $(m-s)^2c^2/J$ por Cauchy, ya que el soporte cabe en $[1,J]$.

El desplazamiento por un entero $d$ cambia $u$ en norma a lo sumo $|d|\sqrt b$, por telescopado y la desigualdad triangular. Por polarización $K(d)\ge a-bd^2/2$. Al sumarlo sobre las parejas ordenadas de $A_i$, incluidas las diagonales, usamos $\sum_{x,y\in A_i}(x-y)^2=2t_i^2\sigma_i^2$. Se obtiene (3). No se supone que los soportes de los pesos trasladados sean disjuntos ni que los grupos sean consecutivos.

## 2. Pesos de coseno

Tomamos $m=F(M)$ y elegimos exactamente $d$ puntos en cada uno de los dos intervalos extremos de $h$ enteros, lo que es posible por definición y por $2h\le M$ para $M$ grande. Por [la primera cota](tramos.md) tenemos $d=O(B)=o(D)$. Para $w\ge3$ tomamos
$$
 u_j=1-\cos(2\pi j/w),\qquad 0\le j<w,
$$
y cero fuera. Las sumas geométricas de frecuencias 1 y 2 se anulan. Como $u_0=0$ la suma de diferencias cuadráticas coincide con la cíclica. Resultan
$$
 c=w,\qquad a=3w/2,\qquad b=2w\sin^2(\pi/w).
$$
Supongamos $\sigma_i^2\le(v+o(1))h^2$ en las dos puntas con $v>0$ fijo. Siempre sirve $v=1/4$ tomando el segundo momento respecto al centro de cada intervalo. Escribamos $z=(h/R)^{2/3}$. Con $q>0$ fijo y $w=\lceil q R z\rceil$ se cumple $w\to\infty$, $w=o(R)$ y $h^2/w^2\sim z/q^2$. De [la cota global](tramos.md#1-dos-datos-clásicos),
$$
 1-\frac{(m-2d)^2}{J}\le(1+o(1))\frac{D}{\sqrt M},
 \qquad \frac{m-1}{\sqrt M}\le 1+O(B^{-1})=1+o(z).
$$
En la última igualdad usamos $z\gg M^{(2\delta-1)/3}$. Dividimos (3) por $a\sqrt M$ y usamos $\sin t\le t$ para $t\ge0$,
$$
 \frac{2d^2}{\sqrt M}
 \left[1-\left(\frac{4\pi^2 v}{3q^2}+o(1)\right)z\right]
 \le 1+\left(\frac{2q}3+o(1)\right)z .
$$
El corchete es positivo para $M$ grande. Al tomar la raíz, el coeficiente de $z$ en la cota de $\sqrt2 d/B$ es $q/3+2\pi^2v/(3q^2)$. Para $q=(4\pi^2v)^{1/3}$ vale $(\pi^2v/2)^{1/3}$. Se obtiene (1) con $v=1/4$.

## 3. Uniformidad cuando se agota el primer término

Si $h\sim\sqrt M$ basta considerar una subsucesión con $d\ge B/\sqrt2$. Por (1) entonces $d\sim B/\sqrt2$. Probaremos que la posición en cada punta dividida por $h$, con origen en el principio de esa punta, tiene distribución límite uniforme en $[0,1]$.

Dividamos cada una en $r$ partes consecutivas de tamaño a lo sumo $l=\lceil h/r\rceil$, para un entero $r$ fijo. Sean $d_j$ los $2r$ recuentos en los grupos seleccionados de la sección 2. Para una ventana de $k=\lceil h^{3/4}\rceil$ enteros, la suma de cuadrados de los recuentos deslizantes del grupo $j$ es al menos $k^2d_j^2/(l+k-1)$ por Cauchy. Sumando sobre los grupos, las diferencias positivas internas no se repiten ni siquiera entre grupos distintos, por lo que
$$
 \frac{k^2\sum_j d_j^2}{l+k-1}\le 2dk+k(k-1).
$$
Así $\sum_j d_j^2\le h/r+o(h)$. Como $\sum_j d_j=2d$ y $2d^2\sim h$, resulta $\sum_j(d_j-d/r)^2=o(h)$. Cada parte tiene masa normalizada $1/r+o(1)$. Tomando particiones con cortes en las partes enteras de $jh/r$ y después $r$ arbitrariamente grande queda probada la convergencia. En particular los dos primeros momentos convergen, por lo que vale $v=1/12$ en la sección 2. Como $Bz\sim M^{(8\delta-1)/12}$, esa sección da (2).

## Comprobación reproducible

[El contraste por enteros](../experiments/tramos.py) comprueba las desigualdades finitas para grupos elegidos en ambos extremos, con y sin puntos intermedios, y para intervalos que tocan los límites del dominio. También contrasta la suma trigonométrica para pesos de periodo cuatro. Las pruebas asintóticas son analíticas. Con Python 3.15.3 se obtiene desde el directorio de la partida lo siguiente.

```text
$ python3 experiments/tramos.py
2984 reglas, 111986 cotas rectangulares, 296140 cotas con pesos
```

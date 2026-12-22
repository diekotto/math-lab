# Reponer las coincidencias después de redondear

Escribir $c=2\sqrt2/3$, $Y=N-1$. Sea $H(N)$ la mayor media de $|A|$ para un conjunto aleatorio $A\subseteq\{0,\ldots,N-1\}$ con a lo sumo un par en esperanza por diferencia positiva y a lo sumo uno por suma sin ordenar, incluidas las repeticiones. Entonces
$$
 \sqrt Y+cY^{1/4}-\frac1{18}-O(Y^{-1/4})
       \le H(N)\le\widehat h_2^+(N)\le\widehat h_2(N)
       \le\sqrt Y+cY^{1/4}+O(Y^{-1/12}).                          \tag{1}
$$
Las dos cantidades centrales son los programas de [Akwei y Williams](https://doi.org/10.5281/zenodo.24015162). Las desigualdades a la derecha proceden de [la inclusión de los momentos](akwei.md) y de [la cota para matrices](matrices.md). Demostramos la primera. El término $-1/18$ viene de la mitad de la diferencia entre $17/9$ y $16/9$ en el [argumento de los núcleos](nucleos.md).

## 1. Muestreo en celdas y reposición

Sean $q_k$, $1\le k\le n$, densidades de probabilidad en $[0,L]$. Escribir $f=\sum_k q_k$. Para $r>0$ con $rL\le Y$ y $\theta$ uniforme en $[0,1)$, elegir de cada densidad una marca independiente y redondear $x$ a $\lfloor r x+\theta\rfloor$. Condicionalmente a $\theta$, poner
$$
 t_{ki}=\int_{i\le rx+\theta<i+1}q_k(x)\,dx,\qquad
 u_i=\sum_k t_{ki},\qquad D_{ij}=\sum_k t_{ki}t_{kj}.
$$
Supondremos $\max u_i\le1/4$. Formar el conjunto de enteros ocupados. La probabilidad de ocupación de $i$ es $v_i=1-\prod_k(1-t_{ki})\le u_i$. Añadir a la unión un indicador de Bernoulli por entero, con probabilidad $(u_i-v_i)/(1-v_i)$, independiente del muestreo de marcas y de los otros indicadores una vez fijados las densidades, $r$ y $\theta$. El conjunto resultante tiene probabilidades de ocupación $u_i$ y cardinal medio $n$.

Para $i\ne j$ se cumple
$$
 \Pr(i,j\in A\mid\theta)
 \le u_i u_j-\big(1-2(u_i+u_j)\big)D_{ij}.                       \tag{2}
$$
En efecto la covarianza de los indicadores es la de sus complementarios. Su opuesto vale
$$
 (1-u_i)(1-u_j)\left[1-\prod_k
       \left(1-\frac{t_{ki}t_{kj}}{(1-t_{ki})(1-t_{kj})}\right)\right]
 \ \ge (1-u_i)(1-u_j)(1-e^{-D_{ij}}).
$$
Basta $1-e^{-z}\ge z-z^2/2$ y $D_{ij}\le u_i u_j$. En particular las correlaciones entre sitios distintos son no positivas condicionalmente a los parámetros del muestreo.

Para una función $V$ y un entero $d\ge1$ sea
$$
          \mathcal T_{r,d}V=\int_0^\infty(1-|rz-d|)_+ V(z)\,dz .
$$
El núcleo tiene masa $1/r$. Para cualquier densidad $h$ de masa finita, la esperanza en $\theta$ de la suma de productos de sus masas de celda a distancia $d$ es $\mathcal T_{r,d}R_h$, por el [redondeo con desplazamiento común](akwei.md#1-construcción-de-momentos). Aquí $R_h(z)=\int h(x)h(x+z)\,dx$. La misma identidad vale para $f$ y para cada $q_k$.

## 2. Modificar el peso de los extremos

Usamos las generaciones de [H49](nucleos.md), con
$$
 L=(\sqrt n-c)^2+1+B/\sqrt n,\qquad S=L-l,\qquad
 W=\sqrt{2(S-D)}
$$
en lugar de $W=\sqrt{2S}$. Aquí $D>0$ es una constante, luego se fija $B>0$. El estado es $(q,l)$, con $l\le6$ y $\|q\|_\infty\le4$. La medida de referencia $\sigma$ en $[0,S]$ tiene masa $n$, factor $\lambda=n/(S+2W/3+O(e^{-c_0 W}))$ y átomos de masa $m=\lambda W/2$. Escribimos $f=\sigma*q$ y $b$ para su parte sin los productos con átomos. Entonces
$$
 M=\lambda^2 S=n+l-1-B/\sqrt n+O_D(1/\sqrt n),\qquad
             2m^2=M-D\lambda^2.
$$
El primer desarrollo sigue de $W-\sqrt{2S}=O_D(1/\sqrt n)$ y el de H49. Los errores son uniformes para $0\le B/\sqrt n\le1$. En $0\le z\le L/4$ obtenemos
$$
              R_f(z)\le M+(M-D\lambda^2)R_q(z)+O(e^{-c_1 W}).    \tag{3}
$$
La partición en $n$ densidades, la transición, el reinicio y las estimaciones de H49 siguen vigentes. Solo usaban $W\sim\sqrt{2n}$, $\lambda=1+O(1/\sqrt n)$ y las cotas del perfil. Escribimos $\mathbb E_j$ para el promedio en los estados de la generación $j$, $Z_j=\mathbb E_j R_q$. En particular
$$
        \mathbb E_j\sum_k R_{q_k}=n Z_{j+1}+O(1/n),\qquad
        \mathbb E_j |l-1|=O(1/\sqrt n).
$$

## 3. Distancias

En esta sección $r$ es fijo, $n/2\le r\le2n$ y $rL\le Y$. Entonces $u_i\le\|f\|_\infty/r=O(1/\sqrt n)$. Vamos a acotar el último coste $2(u_i+u_j)D_{ij}$ de (2) separando los índices $k$ que aparecen en $D_{ij}$.

- Para las $2\lfloor m\rfloor$ copias de $q$ en las puntas, el factor $2(u_i+u_j)$ es $O(1/\sqrt n)$. Su coste sumado sobre $j=i+d$ y promediado en $\theta$ es a lo sumo $C_0\mathcal T_{r,d}R_q$.
- Si la celda de masa uno de $q_k$ se encuentra en $[l+2/r,S-2/r]$, todo entero que recibe masa suya tiene $u_i\le(3/2)/r$. El coste es a lo sumo $(C_1/n)\mathcal T_{r,d} R_{q_k}$.
- Las otras celdas de masa uno son $O(1)$ en número, por la masa acotada de las franjas y las dos celdas que pueden cruzar sus fronteras. Como $\|q_k\|_\infty\le11/2$, el coste conjunto es $O(1/(r\sqrt n))$.

Las constantes $C_0,C_1$ pueden ser absolutas e independientes de $D,B$ con un umbral de $n$ que depende de ellos. En efecto $m\le\sqrt n$, $\|f\|_\infty\le5\sqrt n$ y $r\ge n/2$ bastan. Así se pueden tomar $C_0=80$, $C_1=12$ y luego $D=185$. Aplicando las identidades de la primera sección y promediando sobre los estados se obtiene como cota para la cuenta esperada de la distancia $d$
$$
 \mathcal T_{r,d}
 \left(\mathbb E_j R_f+C_0 Z_j-(n-C_1)Z_{j+1}\right)
              +O(1/(r\sqrt n)).
$$
Promediar las generaciones $0,\ldots,n^2-1$. En $z\le L/4$ la media de la función entre paréntesis queda acotada por
$$
 n-B/\sqrt n+O_D(1/\sqrt n)
  +(C_0+C_1-D/2)\frac1{n^2}\sum_{j=0}^{n^2-1}Z_j(z).
$$
Se usó (3), $\lambda^2\ge1/2$, $\mathbb E_j|(l-1)(1+R_q)|=O(1/\sqrt n)$ y el telescopado, que cuesta $O(1/n)$. Para $z\ge L/4$ basta la cota $(3/4+o(1))n$ de H49 para la media de $R_f$, pues los núcleos de los estados se anulan ahí para $n$ grande. Tomar $D>2(C_0+C_1)$, después $B$ suficientemente grande para absorber todos los errores. Al integrar obtenemos, para todo $d\ge1$,
$$
            \mathbb E\#\{i:i,i+d\in A\}\le n/r.                  \tag{4}
$$
No importa si el intervalo del núcleo cruza $L/4$. La cota es uniforme a los dos lados.

## 4. Sumas

Fijar $K>0$ y tomar ahora $r=T/L$ con $T$ uniforme en $[Y-K\sqrt n,Y]$, independiente de las demás elecciones. En esta sección suponemos $|Y-nL|\le 4n$ y $K\le\sqrt n$. Así $r=n+O(1)$ con constante independiente de $K$. Procedemos a acotar para cada entero $s$ la suma $\sum_i u_i u_{s-i}$, con $u_i=0$ fuera del intervalo. Por (2) basta la mitad de la suma más $\max_i u_i$ para cubrir incluso el caso diagonal.

Para la uniforme $U=\mathbf1_{[0,1]}$ se cumple
$$
                  \mathbb E_j\|q-U\|_1=O(1/\sqrt n).             \tag{5}
$$
En la generación inicial es inmediato. Las copias de las puntas y las celdas que cortan el borde tienen probabilidad conjunta $O(1/\sqrt n)$. Para una celda interior trasladada al origen, la distancia es a lo sumo la integral de $|b-1|$ en la celda más $|l_k-1|$. La suma cuesta $O(\sqrt n)$ por (4) de H49. Reiniciar solo reduce la distancia.

En $f$ reemplazar $b$ por $\mathbf1_{[0,L]}$ y las puntas por
$m\mathbf1_{[0,1]}+m\mathbf1_{[L-1,L]}$. La primera sustitución cuesta $O(\sqrt n)$ en norma uno, con norma infinito de ambas funciones acotada. Las otras dos juntas cuestan en promedio $O(1)$ en norma uno por (5) y $\mathbb E_j|l-1|=O(1/\sqrt n)$, también para la punta derecha porque $|S-(L-1)|=|l-1|$. Pasar a masas de celda no aumenta la norma uno y divide las cotas de norma infinito por $r$. Por ello en el producto de las partes sin puntas el error es $O(1/\sqrt n)$, y en el producto de las puntas el error medio es $O(1/\sqrt n)$. Los productos mixtos completos ya cuestan $O(m/r)$ por las mismas normas.

El producto de la parte uniforme consigo misma es a lo sumo $L/r=1+O(1/\sqrt n)$. Cada uno de los dos intervalos de punta solo toca enteros en un intervalo de longitud a lo sumo $r+2$, con masa por entero a lo sumo $m/r$. Los productos de puntas del mismo lado están cerca de $s=0,2T$ y los cruzados cerca de $s=T$, en franjas de radio $2r+4$ que son disjuntas incluso al variar $T$. En los primeros la contribución es a lo sumo $(r+3)m^2/r^2=1/2+O(1/n)$. En los cruzados, el número de términos por orientación es a lo sumo $(r-|s-T|)_++4$ por intersección de intervalos. Así la contribución de ambas orientaciones es a lo sumo
$$
 \frac{2m^2}{r}\left(1-\min\left(\frac{|s-T|}r,1\right)\right)
                +O(1/n)
 \le 1-\min\left(\frac{|s-T|}{2n},1\right)+O(1/n).
$$
Para todo $s$, con probabilidad al menos $1/2$ se tiene $|s-T|\ge K\sqrt n/4$. Al promediar, en la franja central se obtiene entonces
$$
       \mathbb E\sum_i u_i u_{s-i}
                  \le 2-\frac{K}{16\sqrt n}+O(1/\sqrt n).
$$
Fuera de la franja basta $3/2+O(1/\sqrt n)$. Los errores son uniformes para $K\le\sqrt n$. Como $\max_i u_i\le10/\sqrt n$, elegir $K$ fijo suficientemente grande garantiza todo presupuesto de sumas, incluida la diagonal.

## 5. Mezclar dos tamaños

Para $x$ real grande escribir
$$
           V(x)=x^2-2cx^{3/2}+(17/9)x+(B+K)\sqrt x .
$$
Sea $x$ la solución grande de $V(x)=Y$. Entonces
$$
              x=\sqrt Y+cY^{1/4}-1/18+O(Y^{-1/4}).
$$
En efecto, para $x_0=\sqrt Y+cY^{1/4}-1/18$ los coeficientes de $Y^{3/4}$ y $\sqrt Y$ se anulan en $V(x_0)-Y$, y $V'$ es de orden $\sqrt Y$ cerca de $x_0$. Para $n=\lfloor x\rfloor,\lceil x\rceil$ se cumple $|Y-nL|\le4n$ para $Y$ grande, pues $V(n)=nL+K\sqrt n$ y $V'(x)\sim 2x$. Por (4) cada presupuesto de diferencia cuesta a lo sumo
$$
                    R(n)=\frac{nL}{Y-K\sqrt n}.
$$
Extender esta expresión a reales por la misma fórmula de $L$. Se cumple $R(x)=1$, $R'\asymp 1/x$ y $R''=O(1/x^2)$ en $[x-1,x+1]$ por derivación directa con $Y$ fijo. Mezclar los dos tamaños de modo que $\mathbb E R(n)=1$, o tomar el único tamaño si $x$ es entero. Taylor da $\mathbb E n=x+O(1/x)$. Las sumas ya se cumplen antes de mezclar tamaños. La ley resultante prueba (1).

La media de cardinalidad es exacta para cada $n$ antes de esa mezcla. Los conjuntos individuales pueden tener distinto tamaño y pueden repetir sumas y diferencias. La construcción no da una cota inferior análoga para $F(N)$.

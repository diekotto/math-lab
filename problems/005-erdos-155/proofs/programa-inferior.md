# Por qué la relajación cuesta al menos 59/36 en el término lineal

Usamos la notación y las ecuaciones de [la reducción de Shearer](shearer.md#reducción-a-una-lista). Suponemos solo que $X$ son $n$ marcas distintas en $[0,S]$ que satisfacen
$$
                       E_h(X)\le n(h^2+h)\qquad(h\ge0).           \tag{1}
$$
Demostraremos $S\ge n-(4/3)\sqrt{2n}+59/36-o(1)$. Esta parte aprovecha que el número de marcas en cada ventana es entero, aunque las marcas puedan ser reales.

## 1. Comparar con el perfil continuo

Es suficiente considerar sucesiones con $S=n-(4/3)\sqrt{2n}+B$ y $B$ acotado por arriba. Por Cauchy, $(nh)^2\le(S+h)E_h(X)$, que con $h=\sqrt n$ da $S\ge n-O(\sqrt n)$. Tomamos la [medida de referencia](shearer.md#la-medida-de-referencia) $\sigma$ con $m_\sigma=n$, $W=\sqrt{2S}$, $\lambda\sim1$ y $M=\lambda^2 S$.

Pongamos $\Delta=X-\sigma$, $G_h=K_h*\sigma$, $V_h=\int(C_h^\Delta)^2$. Para $0\le h\le W$ se deduce de (1) y de (10) de la reducción que
$$
          V_h+2\int G_h\,d\Delta
          \le(n-M)(h^2+h)+O(e^{-cW}).                            \tag{2}
$$

Promediamos primero con peso $4t\,dt$ en $0\le t=h/W\le1$ de masa total dos. Se tiene
$$
 \int_0^1 4tK_{Wt}(u)\,dt=W K(u/W),\qquad
 \int_0^1 4tG_{Wt}(x)\,dt=\lambda W^2+O(e^{-c'W})
$$
uniformemente en $[0,S]$ por (8) de la reducción. El término cruzado de (2) desaparece salvo un error exponencial porque $\Delta$ tiene masa cero. Por tanto
$$
         \int_0^1 4t V_{Wt}\,dt
         \le(n-M)(W^2+4W/3)+o(1).                                \tag{3}
$$
Esto implica $M\le n+o(1)$ y, por la fórmula de $M$, $S\ge(\sqrt n-2\sqrt2/3)^2-o(1)$. Ya es lícito suponer $B$ acotado por ambos lados. En particular
$$
                    n-M=B-8/9+o(1).                              \tag{4}
$$

## 2. Medir a media unidad

Tomamos $h_i=(i+1/2)/\lambda$ con $i=0,\ldots,m-1$, donde $m=\lfloor\lambda W+1/2\rfloor$. Las celdas son $[i/\lambda,(i+1)/\lambda]$, salvo que la última acaba en $W$. Damos a $h_i$ el peso $\omega_i$ obtenido integrando $4h\,dh/W^2$ en su celda. La suma es dos, los pesos son $O(1/W)$ y la última celda tiene longitud entre $1/(2\lambda)$ y $3/(2\lambda)$. Afirmamos que
$$
            \frac{1}{W^2}\sum_i\omega_i V_{h_i}
                       \le B-8/9+o(1).                          \tag{5}
$$
El lado derecho de (2) da esta cota por (4) y sumas de Riemann. Hay que controlar la sustitución en el término cruzado. Restamos $\lambda h^2$ de $G_h(x)$, lo que no cambia la integral contra $\Delta$. Fijamos $R=W^{3/2}$. Si $\min(x,S-x)\ge R$, en toda la ventana las dos distancias a los extremos, divididas por $W$, son al menos $\sqrt W-1$. Por el perfil de $\sigma$ la diferencia es $O(e^{-c\sqrt W})$, absorbiendo los factores polinómicos. En el resto hay $o(n)$ de masa de $|\Delta|$. Para $\sigma$ es $O(R)$ y si hay $k$ marcas de $X$ en un intervalo de longitud $R$, entonces $R k^2\le E_{2R}(X)=O(nR^2)$, de donde $k=O(\sqrt{nR})=o(n)$.

Para cada $x$ el error de la cuadratura de $G_h(x)$ es $O(1)$ uniformemente. En efecto es convexa como función de $h$, con derivada lateral entre cero y $\sigma([x-W,x+W])=O(W)$. En una celda completa se resta su aproximación lineal en el punto medio con cualquier pendiente entre las laterales. El término lineal integrado con el peso variable difiere de su valor por $O(W/W^2)$ y el resto cuesta a lo sumo $O(1/W)$ veces la oscilación de la derivada en la celda. La suma de esas oscilaciones es $O(W)$. En la última celda basta la cota de la pendiente por su peso. Lo mismo vale para $\lambda h^2$. Multiplicando por la masa de los extremos se obtiene un error $o(n)$, que prueba (5).

## 3. La energía de las dos puntas

Para cada extremo $e$ escribimos $\mu_{e,n}=(2/W)\sum_x\delta_{u_e(x)}$, donde $u_e(x)$ es la distancia de la marca $x$ a ese extremo. En cualquier intervalo de longitud $r>0$ con $k$ marcas de $X$ se tiene
$$
           \binom{k}{2}r\le\sum_{x<y}(2r-y+x)_+\le2nr^2.
$$
Luego la masa de $\mu_{e,n}$ en ese intervalo es $O(\sqrt r+1/W)$. Se puede tomar una subsucesión con límites vagos $\mu_e$ sin átomos en $[0,\infty)$. Escribimos $H_e(x)=\mu_e([0,x])$.

Fijemos $0<\delta<1/2$ y $K_0>0$. Usamos los $h_i$ entre $\delta W$ y $(1-\delta)W$. Para el extremo izquierdo sea $P(y)=\Delta([0,y])$ en $[0,S]$, y para el otro extremo sea la misma función en las coordenadas reflejadas. En $0\le y\le K_0$,
$$
        2P(y)/W\longrightarrow H_e(y)-1,
$$
pues la masa puntual de $\sigma$ en el extremo es $\lambda W/2$ y el resto tiene densidad acotada. Las funciones de la izquierda están uniformemente acotadas ahí. Para los intervalos que **terminan** en $y$ y miden $h_i$, el recuento firmado es $P(y)$. Para los que **empiezan** en $y$ es $P(y+h_i)-P(y)$, salvo conjuntos de medida cero. Afirmamos que en este segundo cálculo se puede omitir $P(y+h_i)$ al dividir la energía por $W^2$ y sumar con los pesos.

En efecto, para todo $h$ entre $(1-\delta/2)W$ y $W$, se tiene
$$
 V_h\ge\int_0^{(1-\delta/2)W}P(v)^2\,dv
$$
por los intervalos que empiezan antes del extremo. La integral de la derecha es $O_\delta(n)$ por (3). Como los intervalos $[h_i,h_i+K_0]$ se solapan un número acotado de veces y cada peso es $O(1/W)$,
$$
       \sum_{\delta W\le h_i\le(1-\delta)W}
         \omega_i\int_0^{K_0}P(y+h_i)^2\,dy=O_{\delta,K_0}(n/W).
$$
Cauchy controla el producto con $P(y)$. Cada extremo aporta así, para estas ventanas y tras dividir por $W^2$, al menos
$$
 \left(\sum_{\delta W\le h_i\le(1-\delta)W}\omega_i\right)
               \frac12\int_0^{K_0}(1-H_e(y))^2\,dy-o(1).         \tag{6}
$$

## 4. La energía del centro

Tomamos ahora las ventanas enteramente contenidas en $[R,S-R]$, con $R=W^{3/2}$. Sus inicios ocupan longitud $S-O(R)=S-o(S)$. En ellas $C_{h_i}^\sigma=\lambda h_i+O(e^{-c\sqrt W})=i+1/2+O(e^{-c\sqrt W})$, mientras que $C_{h_i}^X$ es entero. Así el integrando de $V_{h_i}$ es al menos $1/4-o(1)$. Al sumar sobre todos los índices y dividir por $W^2=2S$ la aportación es al menos $1/4-o(1)$. Los inicios de las ventanas usados aquí y en las cuatro regiones de (6) son disjuntos para $n$ grande, para cada longitud considerada.

Combinando (5) y (6), haciendo tender $\delta$ a cero y $K_0$ a infinito, obtenemos
$$
        \liminf B\ge 8/9+1/4+\sum_e\int_0^\infty(1-H_e)^2.      \tag{7}
$$
Se puede tomar la subsucesión inicial realizando el límite inferior. La finitud de las integrales y la monotonía de $H_e$ implican que ambas $\mu_e$ son probabilidades.

## 5. Cota de las densidades

Para $h>0$ fijo las dos zonas de las puntas hasta un radio fijo son disjuntas para $n$ grande. Eligiendo sus pares internos en (1), retirando la diagonal de $X$ primero y usando $W^2/(4n)\to1/2$, se deduce
$$
          \frac12\sum_e\iint K_h(x-y)\,d\mu_e(x)d\mu_e(y)\le h^2.
$$
Aquí la diagonal de las medidas reescaladas en cada zona fija tiende a cero porque hay $O(W)$ marcas con masa $2/W$ cada una. Se pasa al límite en el radio por monotonía. Al dividir por $h^2$ quedan las normas cuadráticas de las densidades suavizadas por la uniforme en $[0,h]$. Por compacidad débil en $L^2$ y convergencia de las aproximaciones de la identidad cuando $h\downarrow0$, tenemos $\mu_e=g_e\,dx$ y $\sum_e\int g_e^2\le2$. Finalmente
$$
 1=\sum_e\int_0^\infty g_e(1-H_e)
 \le\sqrt{2\sum_e\int_0^\infty (1-H_e)^2}.
$$
El último sumando de (7) vale al menos $1/2$. Como $8/9+1/4+1/2=59/36$, queda la cota inferior. La igualdad en el término lineal exige, en cada extremo, $g_e(x)=2e^{-2x}$. Esta forma motiva [la construcción de listas fraccionarias](programa-superior.md).

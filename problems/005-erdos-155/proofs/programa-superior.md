# Una lista fraccionaria que alcanza el coste del programa

Usamos la [reducción a una lista](shearer.md#reducción-a-una-lista). Para $u\in(1/2,3/5)$ fijo construiremos $n$ marcas reales que satisfacen (6) y (7) de esa reducción con tope de diámetro
$$
 \widehat S=(\sqrt n-2\sqrt2/3)^2-\tfrac14+2u+o(1).               \tag{1}
$$
Al hacer $u\downarrow1/2$ el término constante tiende a $8/9-1/4+1=59/36$. El mismo testigo vale para todos los $I$. La [cota inferior](programa-inferior.md) explica la elección de las masas exponenciales y el coste de redondear a un número entero de marcas.

## 1. Construcción

Sean
$$
 a=1/16,\quad S=(\sqrt n-2\sqrt2/3)^2-4a,\quad
 W=\sqrt{2S},\quad T=S/W,\quad H=S+2u .
$$
Se toma la [medida de referencia](shearer.md#la-medida-de-referencia) $\sigma$ con masa $n-2a$. Así
$$
 M=\lambda^2 S=\frac{(n-2a)^2}{(\sqrt S+2\sqrt2/3)^2}+O(e^{-cW})
   =n+O(1/W),\qquad \lambda=1+O(1/W).
$$
Fijamos $0<\delta<1/10$, suficientemente pequeño en función de $u$. Escribimos $\chi$ para la uniforme de masa uno en $[\delta,2\delta]$, $l=3\delta/2$ para su media y
$$
                   \nu=a\delta_0+\frac{a}{l}(\delta_0-\chi).
$$

1. Añadir a $\sigma$ la imagen de $\nu$ por $y\mapsto Wy$ y su reflejo en $S/2$. Llamar $\tau$ al resultado. Ahora la masa es $n$. El coste de la parte negativa en densidad es $O_\delta(1/W)$ en una región con densidad inicial acotada inferiormente. Es una medida positiva para $n$ grande, con dos masas puntuales iguales a $m=\lambda W/2+a+a/l$. Se cumple $2m^2=n+O_\delta(W)$.
2. Trasladar $\tau$ en $u$ y sustituir la masa de $u$ por la densidad $m g(x)$ en $[0,H/2]$, donde
   $$
     g(x)=\frac{e^{-x/u}}{u(1-e^{-H/(2u)})}.
   $$
   Hacer lo mismo por reflexión en $H/2$ con la masa de $H-u$. Llamar $\mu$ a la medida resultante en $[0,H]$. Las medias de las masas sustitutas difieren de las posiciones originales en una cantidad exponencialmente pequeña.
3. Sea $F(x)=\mu([0,x])$ en el intervalo, prolongada con 0 y $n$ a izquierda y derecha. Tomar las $n$ posiciones $x_j$ con $F(x_j)=j-1/2$, $1\le j\le n$. Son distintas, pues la densidad es positiva. Usar $X=\{x_1,\ldots,x_n\}$, $\widehat S=H+W^{-1/2}$.

En lo sucesivo las constantes pueden depender de $u,\delta$ y de los límites fijos de los intervalos cuando se indique. Tomaremos primero el límite en $n$.

## 2. El cambio de masa cerca de las puntas

Definimos $A(x)=Z([0,x])$ para $x\ge0$, con valor cero a la izquierda, y $B_t(y)=(K_t*Z)(y)$. Para cada constante $R>1$ y $0\le h=Wt\le RW$, la fórmula (10) de la reducción da
$$
 \frac{E_h(\tau)-n(h^2+h)}n
 =-\frac{2\lambda^2W^3}n\int_0^{(t-1)_+}(t-1-x)A(x)\,dx
    +8\int B_t(y)\,d\nu(y)+o(1) .                                \tag{2}
$$
En efecto, $M-n=O(1/W)$ y la energía cuadrática de las correcciones es $O_\delta(W)$ por su variación total acotada. En cada punta el producto con $\sigma$ usa $(K_h*\sigma)(Wy)=\lambda W^2 B_t(y)+O(e^{-cW})$ en el soporte de $\nu$. El factor por los dos términos cruzados y los dos extremos es $4\lambda W^2/n=8+o(1)$. Los errores son uniformes para $t\in[0,R]$.

Se tiene $B_t(0)=\int_0^t A(x)\,dx$. Para $0\le y\le2\delta$,
$$
 B_t(y)\ge B_t(0)+y(A(t)-1)-O(y^2).
$$
En efecto, para $t>0$ la masa puntual aporta pendiente $-1/2$ en $0+$ y después una pendiente mayor o igual. La parte de densidad aporta $A(t)-1/2$ en $0+$ y su pendiente varía en $O(y)$ porque la densidad está acotada y los tres cambios de pendiente del núcleo se trasladan en $y$. En $t=0$ la desigualdad es directa. Al integrar contra la uniforme de media $l$,
$$
 \int B_t\,d\nu\le a\left(1-A(t)+\int_0^t A(x)\,dx\right)+O(\delta)
        =a\left(\tfrac12+\int_0^{(t-1)_+} A(x)\,dx\right)+O(\delta).
$$
La igualdad usa $Z=\tfrac12\delta_0+U*Z$, donde $U$ es uniforme en $[0,1]$. Para $t>1$ el término integral positivo en esta cota es $O_R(t-1)$. Como $A(x)\ge1/2$ para $x\ge0$, el primer término de (2) es a lo sumo $-cW(t-1)^2$. El máximo de la suma de esas dos correcciones es $O_R(1/W)$. Se concluye
$$
 \frac{E_h(\tau)-n(h^2+h)}n\le4a+C\delta+o(1)\qquad(0\le h\le RW). \tag{3}
$$
Aquí $C$ es absoluto. Para $h$ acotado el lado derecho de (2) es $o(1)$ porque $B_t=O_R(t)$ en el soporte de $\nu$ y $\delta$ está fijo.

## 3. Repartir los átomos

El traslado conserva la energía. Para $h\le RW$ el cambio siguiente da
$$
        E_h(\mu)-E_h(\tau)=-n u(1-e^{-h/u})+o(n).                 \tag{4}
$$
En cada átomo la pérdida de la interacción consigo mismo es $m^2\mathbb E\min(h,|Y-Y'|)$ con $Y,Y'$ independientes de densidad $g$. Sin truncar, el módulo de la diferencia es de ley exponencial de media $u$, por integración directa. El truncamiento cuesta un error exponencial. Las interacciones entre los dos extremos también son exponencialmente pequeñas, pues para estar a distancia $\le RW$ uno de los desplazamientos debe ser al menos $(H-RW)/2$.

Para los términos cruzados con la parte continua de la medida trasladada antes de repartir los átomos, su densidad $b_0$ está acotada uniformemente. La derivada de $K_h*b_0$ es Lipschitz con constante a lo sumo $4\|b_0\|_\infty$, por los tres cambios de pendiente. Taylor, el desplazamiento de media exponencialmente pequeña y el segundo momento acotado dan un coste $O(m)$ por átomo. Esto demuestra (4).

## 4. Elegir marcas por cuantiles

Escribimos $r(x)=\lfloor F(x)+1/2\rfloor-F(x)$, de modo que, salvo extremos de medida cero,
$$
                   C_h^X=C_h^\mu+r(\cdot+h)-r .
$$
La función $r$ está acotada por $1/2$, tiene soporte en $[0,H]$ y la integral sobre cualquier intervalo es $O(1)$ uniformemente en $n$. Para esto último, la densidad $f_n$ de $\mu$ está acotada inferiormente por una constante positiva y $1/f_n$ tiene variación total acotada en $[0,H]$. En $[u,H-u]$ la parte continua anterior al reparto de átomos está acotada inferiormente y tiene variación total acotada por las propiedades de $Z$ y la forma de $\chi$. Al sumarle la exponencial en cada mitad, la variación del inverso debida a esta última está acotada por
$$
                  \int_0^\infty \frac{dz}{(c+z)^2}
$$
si la parte anterior es al menos $c>0$. En $[0,u]$ y en el otro extremo basta la monotonía de la exponencial, que allí es de orden $W$. Los saltos del inverso están acotados. El cambio de variable $y=F(x)$ reduce la afirmación sobre $r$ a integrar la función periódica $\lfloor y+1/2\rfloor-y$ de media cero contra $1/f_n(F^{-1}(y))$, y basta integrar por partes.

Para $0\le h\le RW$, el producto cruzado entre $C_h^\mu$ y $r(\cdot+h)-r$ es $O_R(W)$. En efecto la variación total de $C_h^\mu$ es $O(h+W)$, al separar la densidad constante $\lambda$ sobre $[0,H]$ y una medida de variación total $O(W)$. Las primitivas de $r$ que acabamos de acotar permiten integrar por partes.

El cuadrado de la norma $L^2$ de $r(\cdot+h)-r$ es a lo sumo $n/4+o(n)$ en este mismo rango de $h$. Fuera de una región de longitud $O_R(W\log n)$ en cada extremo, para $x,x+h$ dentro del intervalo, $F$ es una misma función afín de pendiente $\lambda$ salvo un error uniforme $O(n^{-3})$. Se obtiene esta aproximación de la cola exponencial de $b$ en la escala $W$ y de las otras correcciones explícitas. Sustituirla en el diente de sierra tiene un error $o(1)$ en la integral del cuadrado, ya que las vecindades de los saltos afectadas tienen longitud total $O(n^{-2})$. Para una función afín la media de ese cuadrado en un periodo es $\{\lambda h\}(1-\{\lambda h\})\le1/4$. Los fragmentos de periodo y los extremos aportan $o(n)$. En conjunto
$$
                  E_h(X)\le E_h(\mu)+n/4+o(n).                    \tag{5}
$$
La cota $1/4$ es para todas las longitudes, incluidas las medias unidades usadas en la [prueba inferior](programa-inferior.md#2-medir-a-media-unidad).

## 5. Las diferencias más cortas

Probamos (6) de la reducción para $0\le h\le RW$. Elíjase $\delta$ con $C\delta<(u-1/2)/4$ en (3). Para $h\ge h_0$ con $h_0$ suficientemente grande en función de $u$, por (3) a (5) el exceso dividido por $n$ sobre $h^2 n+hn$ es a lo sumo
$$
             4a+C\delta-u(1-e^{-h/u})+1/4+o(1)<-c_u<0 .
$$
Para $3/4\le h\le h_0$ basta la versión $o(1)$ de (2) para $h$ acotado, ya que $u(1-e^{-(3/4)/u})>1/4$. En ambos casos el margen absorbe $h$ en (6) de la reducción.

Para $0<h<3/4$ se requiere una cuenta local. Lejos de las dos puntas en más de $C_0W\log n$ la densidad es menor que $4/3$ para $n$ grande, por lo que no hay dos cuantiles a distancia menor que $3/4$ en esa zona. Cada par más corto se puede contar desde su marca más próxima al extremo, usando las dos zonas ampliadas en una unidad y trabajando por reflexión en la derecha. Si $x$ es la marca inicial en las coordenadas del extremo correspondiente, la densidad en $[x,x+h]$ es a lo sumo $b_x=m g(x)+O(1)$ por monotonía de la exponencial. La $j$-ésima marca siguiente dentro de ese tramo está a distancia al menos $j/b_x$. Así
$$
                 \sum_{j\ge1}(h-j/b_x)_+\le b_x h^2/2.
$$
Hay $O(W\log n)$ marcas en ambas zonas. En cada una, por monotonía de $g$ y error de recuento acotado,
$$
 \sum_x g(x)\le\int g\,d\mu+O(1)\le m\int g^2+O(1).
$$
Aquí $g$ se prolonga por cero fuera de la mitad correspondiente. Sumando ambas zonas se obtiene
$$
 2\sum_{x<y}(h-y+x)_+
        \le \big(2m^2\|g\|_2^2+o(n)\big) h^2
        =\big(1/(2u)+o(1)\big)nh^2 .
$$
Como $\sup f_n=O(W)$, si hay algún par que contribuya, $h\gg1/W$. El margen fijo absorbe $h$ y da (6) de la reducción. Si no lo hay, la desigualdad es inmediata.

## 6. El resto de los tamaños y los complementos

Para $W\le h\le H$ comparamos $X$ con la densidad constante $\lambda$ en $[0,H]$. La norma $L^1$ de la diferencia de los recuentos es $O(Wh+n)$ por la variación total $O(W)$ de la diferencia con $\mu$ y el error de cuantiles. Ambos recuentos son $O(h+W)$ uniformemente. Se sigue
$$
 E_h(X)=\lambda^2(Hh^2-h^3/3)+O(Wh^2)
       =nh^2-h^3\lambda^2/3+O(Wh^2).
$$
Fijando $R$ bastante grande esto basta para (6) de la reducción cuando $RW\le h\le H$. Para $h\ge H$, $E_h(X)$ tiene pendiente $n^2$, menor que la del lado derecho de (6) para $n$ grande.

Falta (7) de la reducción. Por simetría el envío $(x,y)\mapsto(x,H-y)$ para $x<y$ toma valores en $X^2$ y es inyectivo. Los complementos respecto de $H$ son las sumas de las dos coordenadas. Se pueden incluir todos los pares ordenados, incluso los diagonales, al mayorar una suma no negativa. Para $0\le h\le RW$ ponemos $v=(h-W^{-1/2})_+$. El lado izquierdo de (7) es a lo sumo
$$
                 2\iint(v-x-y)_+\,dX(x)dX(y).
$$
Reemplazar las dos medidas de conteo por $\mu$ cuesta $O_R(v(W+1))$ porque el error del acumulado es a lo sumo $1/2$ y ambas masas hasta $v$ son $O_R(W)$. La densidad de $\mu*\mu$ hasta $v$ es a lo sumo $m^2\|g\|_2^2+O_R(W)$ al separar el término exponencial y la parte acotada. Por tanto el doble de la integral es a lo sumo
$$
               (1/(4u)+o(1)) n v^2+O_R(v(W+1)).
$$
Si $v>0$ tenemos $h\ge W^{-1/2}$ y el error es $o(nh^2)$. Si $v=0$ la integral es cero.

Para $RW\le h\le\widehat S$ usamos que la cuenta de $X$ hasta $x\ge0$ es a lo sumo $\lambda x+O(W)$. Por integración de funciones decrecientes podemos mayorar el doble de la integral anterior, con $h$ en lugar de $v$, usando Lebesgue de densidad $\lambda$ en la semirrecta y una masa $O(W)$ en cero. Resulta
$$
                    \lambda^2 h^3/3+O(Wh^2+W^2 h)<nh^2.
$$
Desde $\widehat S$ basta la comparación de pendientes, pues el lado izquierdo de (7) tiene pendiente a lo sumo $n(n-1)$. Se verifican así las dos familias de desigualdades con el mismo conjunto $X$, lo que prueba (1) y completa el desarrollo del [programa de Shearer](shearer.md).

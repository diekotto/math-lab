# Compensar autocorrelaciones entre listas sucesivas

Para $C_n=\lim_{I\to\infty}M(I,n-1)/I$, sea $c=2\sqrt2/3$. La [cota de traslaciones](traslaciones.md) y la construcción que sigue dan
$$
 \frac{16}{9}n-O(n^{5/6})\le C_n-n^2+2c n^{3/2}
                      \le\frac{17}{9}n+O(\sqrt n).                \tag{1}
$$
La igualdad de los dos primeros términos ya se obtiene con la [ley estratificada](ley.md). Para el tercero se escoge una densidad por marca. Su autocorrelación se descuenta al contar parejas distintas. Se compensa con la misma función en las puntas de la siguiente generación.

## 1. Objetivo y familia de medidas

Basta la cota superior. Por la [forma continua del límite](limite.md#5-forma-continua) basta dar una ley de listas de $n$ marcas reales en $[0,L]$ con densidad esperada de distancias positivas a lo sumo $n$ para
$$
                    L=(\sqrt n-c)^2+1+B/\sqrt n .
$$
En efecto, al ordenar las marcas, restar la menor y dividir por $L$ serviría la ley con peso $1/(nL)$ y se tendría $C_n\le nL$. Se elegirá $B>0$ absoluto. Los errores serán uniformes para $0\le B/\sqrt n\le1$.

Un estado consta de una densidad de probabilidad $q$ y una longitud $l$, con soporte de $q$ contenido en $[0,l]$, $0<l\le6$ y $\|q\|_\infty\le4$. Lo llamamos regular si $l\le3$ y $\|q\|_\infty\le3/2$. Escribimos
$$
 R_q(d)=\int q(x)q(x+d)\,dx,\qquad
 S=L-l,\qquad W=\sqrt{2S}.
$$
Para cada estado tomamos la [medida de referencia](shearer.md#la-medida-de-referencia) $\sigma$ de masa $n$ en $[0,S]$, y $f=\sigma*q$ en $[0,L]$. Sus dos átomos antes de convolucionar tienen masa $m=\lambda W/2$ cada uno. Se tiene $W\asymp\sqrt n$, $\lambda=1+O(1/\sqrt n)$ y
$$
 M=\lambda^2 S=\frac{n^2}{(\sqrt S+c)^2}+O(e^{-c_0 W})
         =n+l-1-B/\sqrt n+O(1/\sqrt n),                          \tag{2}
$$
por Taylor en $S-(\sqrt n-c)^2$, de módulo acotado por seis. Para $0\le d\le L/4$ y $n$ suficientemente grande,
$$
                     R_f(d)\le M(1+R_q(d))+O(e^{-c_1 W}).        \tag{3}
$$
En efecto se convoluciona la autocorrelación de $\sigma$ con $R_q$ de masa uno y soporte en $[-6,6]$. En $|z|\le S/3$ la primera tiene un átomo $2m^2=M$ en cero y densidad a lo sumo $M+O(e^{-c_1W})$ por la fórmula (9) de la referencia.

## 2. Dividir la intensidad en $n$ probabilidades

Separar $f$ como
$$
                  f(x)=m q(x)+m q(x-S)+b(x).
$$
La parte $b$ procede de la densidad de $\sigma$. En todo el intervalo es a lo sumo $3/2$ y en $[l,S]$ es al menos $2/5$ para $n$ suficientemente grande. Es consecuencia de las cotas $1/2\le 1+b_0\le e/2$ para el perfil de una punta, donde $b_0$ denota su corrección, y de la cola exponencial de la otra. Se tiene además
$$
                   \int_l^S |b(x)-1|\,dx=O(\sqrt n),              \tag{4}
$$
por la norma uno de las dos correcciones a escala $W$ y $|\lambda-1|L=O(\sqrt n)$.

Retirar $\lfloor m\rfloor$ copias de $q$ en cada extremo. El resto, de masa entera, es
$$
               b(x)+\{m\}\big(q(x)+q(x-S)\big).
$$
Dividirlo de izquierda a derecha por intervalos de masa uno. Tomar como fronteras 0 y $L$ y los primeros puntos en los que se alcanza cada masa entera interior. Al contar las copias retiradas y las restricciones del resto tenemos $n$ densidades de probabilidad $q_i$ con suma $f$. Para $q_i$ procedente de un intervalo, su longitud $l_i$ es la del intervalo que lo define. Las copias retiradas conservan longitud $l$.

- Las celdas que caben en $[l,S]$ tienen longitud a lo sumo $5/2$ y densidad a lo sumo $3/2$. Además $\sum |l_i-1|\le\int_l^S|b-1|$ sobre esas celdas.
- Las celdas que se extienden fuera de $[l,S]$ son $O(1)$ en número, pues la masa del resto en las dos franjas es $O(1)$ y a lo sumo dos celdas cruzan las fronteras. Su longitud es a lo sumo $l+5/2$ y su densidad a lo sumo $3/2+\|q\|_\infty$. Ninguna cruza las dos franjas para $n$ grande, por la cota inferior de $b$.
- Solo hay $O(\sqrt n)$ copias retiradas. Todas son traslaciones de $q$.

Generar una lista escogiendo independientemente una marca por densidad $q_i$. Casi seguramente las marcas son distintas. Su densidad esperada de distancias positivas en $d>0$ es **exactamente**
$$
                        R_f(d)-\sum_i R_{q_i}(d).                 \tag{5}
$$
Se suma sobre pares ordenados con segunda coordenada mayor que la primera. Quedan fuera solo los términos de la misma densidad con el mismo índice. Dos índices con densidades iguales sí contribuyen.

## 3. Generaciones y excepciones

Empezar con $q=\mathbf1_{[0,1]}$, $l=1$. En cada paso elegir uno de los $n$ índices uniformemente, trasladar su densidad y su intervalo al origen y usar este par como siguiente estado. Si su longitud supera 6 o su densidad supera 4 en norma infinito, reiniciar con la uniforme inicial. El reinicio solo afecta al paso siguiente. Para formar la lista de (5) se conservan todas las densidades originales. Para cualquier número finito de pasos solo se necesitan árboles finitos de elecciones.

Sea $q^{(j)},l^{(j)}$ el estado inicial de la generación $j$, con $j=0$ para la uniforme. Las siguientes cotas son uniformes en $j$.

1. Si $\pi_j$ es la probabilidad de estado irregular, por las tres clases de la sección 2 se tiene $\pi_{j+1}\le O(1/n)+O(1/\sqrt n)\pi_j$. Así $\pi_j=O(1/n)$.
2. Una celda procedente de un estado regular tiene longitud a lo sumo $3+5/2$ y densidad a lo sumo 3. El reinicio requiere un estado irregular y que se elija una de las $O(1)$ celdas de borde. Su probabilidad incondicional en cada paso es $O(n^{-2})$.
3. Por (4) y el número de copias retiradas se tiene $\mathbb E|l^{(j)}-1|=O(1/\sqrt n)$. El reinicio solo ayuda a esta cota.

Toda densidad antes de un posible reinicio tiene norma infinito a lo sumo $11/2$, y por tanto autocorrelación a lo sumo $11/2$. Para $Z_j(d)=\mathbb E R_{q^{(j)}}(d)$, la segunda propiedad y la invariancia por traslación dan
$$
           \mathbb E\sum_i R_{q_i}(d)=n Z_{j+1}(d)+O(1/n)          \tag{6}
$$
en la generación $j$. El error es uniforme en $d$.

## 4. Promedio de las listas

Para $0<d\le L/4$, usar (2), (3), (5) y (6). Al promediar en la generación $j$, el producto $(l-1)(1+R_q)$ tiene esperanza $O(1/\sqrt n)$ por la tercera propiedad y $0\le R_q\le4$. El sumando $-B/\sqrt n$ se multiplica por al menos uno. La densidad de distancias queda así acotada por
$$
          n-B/\sqrt n+O(1/\sqrt n)+n\big(Z_j(d)-Z_{j+1}(d)\big).
$$
Tomar como ley final la mezcla uniforme de las leyes de las generaciones $0,\ldots,n^2-1$. El último término telescopa y aporta a lo sumo $4/n$. Fijando $B$ suficientemente grande, el resultado es a lo sumo $n$ en todo el rango. El umbral para $n$ se escoge después, para asegurar $B/\sqrt n\le1$.

Para $d\ge L/4$ no se necesita la compensación. La autocorrelación de $\sigma$ aparte de los tres átomos tiene densidad $\lambda^2(S-|z|)_++O(\sqrt n)$ por el mismo argumento de norma uno y norma infinito que en [la prueba anterior](ley.md#2-autocorrelación-en-los-tres-rangos). En $L/4\le d\le L-12$ no llega la contribución del átomo en $S$ salvo posiblemente el borde $d=L-12$, donde $R_q$ se anula en el extremo de su soporte permitido. Se cumple
$$
                    R_f(d)\le(3/4+o(1))n .
$$
En $L-12\le d\le L$ la parte continua contribuye $O(\sqrt n)$. El átomo en $S$ tiene masa $m^2=M/2$ y su contribución es a lo sumo $m^2\|q\|_\infty$. Por la primera propiedad, $\mathbb E\|q\|_\infty\le 3/2+O(1/n)$. La media queda de nuevo por debajo de $n$. Así se cumplen todos los presupuestos. Al expandir $nL$ aparece $c^2+1=17/9$ y queda (1).

La prueba usa leyes de listas y el límite de muchas reglas con tamaño fijo. Se permite que cada ley dependa de $n$. Ni la construcción de listas reales ni el paso al límite implican la existencia de una regla entera individual de ese diámetro.

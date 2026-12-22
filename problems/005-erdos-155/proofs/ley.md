# Una ley con presupuesto de distancias

Escribimos $c=2\sqrt2/3$. Para $Y$ real suficientemente grande existe una distribución de probabilidad sobre listas de
$$
                      n=\sqrt Y+cY^{1/4}+O(1)                   \tag{1}
$$
marcas reales distintas en $[0,Y]$, con $n$ entero fijo dentro de cada distribución, tal que para toda función boreliana no negativa $w$,
$$
            \mathbb E\sum_{x<y}w(y-x)\ \le\ \int_0^Y w(d)\,dd.    \tag{2}
$$
Además la intensidad tiene una densidad $f$ con $\|f\|_\infty=O(Y^{-1/4})$ y la medida de pares **ordenados de índices distintos** tiene densidad a lo sumo $f(x)f(y)$. Se puede exigir, para cualquier constante $a>0$ fijada de antemano,
$$
                 \int f^2\le2-aY^{-1/4}.                         \tag{3}
$$
La constante en $\|f\|_\infty$ se puede tomar independiente de $a$ para $Y$ suficientemente grande en función de $a$. El coste en (1) puede depender de $a$.

La [revisión de noviembre de Akwei, apéndice E](https://github.com/johnakwei/Science/blob/6142ad44cd053022990be0df695b1ce1f784d0b2/limit_vector_smoothing.pdf) ya usa la convolución del perfil entero con una uniforme y reduce la anchura del perfil. La idea de compensar dos masas uniformes en las puntas con un déficit triangular de pares en el interior es de [Akwei, §7.3, (7.7) a (7.9)](https://github.com/johnakwei/Science/blob/15609b5ab23a9b5abb4e37684ce5071c7fadb6e5/The_limit_of_vector-valued_smoothing_for_Sidon_sets.pdf). Construimos los pares a partir de una ley de listas. Al convolucionar el perfil completo, las contribuciones de las puntas y del centro se pueden medir con la misma identidad. Una partición con origen aleatorio en la variable de masa proporciona el déficit necesario.

## 1. Perfil e intensidad

Sean
$$
 \ell=\sqrt Y,\qquad S=Y-\ell,\qquad
 H=(1-A Y^{-1/4})\sqrt{2S\ell},\qquad T=S/H ,
$$
con $A>0$ constante que se elegirá grande. Tomamos la [medida de referencia](shearer.md#la-medida-de-referencia)
$\sigma=H(\times H)_* Z_T$ en $[0,S]$, sin normalizar. Tiene masa
$$
          M=S+2H/3+O(e^{-c_0T})
$$
para algún $c_0>0$. En adelante los exponentes positivos de los errores exponenciales pueden disminuir para absorber potencias fijas de $Y$. Para $Y$ suficientemente grande en función de $A$ se tiene $\sqrt{2S\ell}/2\le H\le\sqrt{2S\ell}$. En esta banda se pueden tomar constantes absolutas en las estimaciones del perfil.

Sea $u_\ell=\mathbf1_{[0,\ell]}/\ell$. Definimos
$$
           n=\lfloor M/\ell\rfloor,\quad \delta=n/M,\quad
           f=\delta(\sigma*u_\ell).
$$
Así (1) es inmediata, pues $M/\ell=\sqrt Y-1+2H/(3\ell)+O(e^{-c_0T})$. Además $\int f=n$, $\delta\le1/\ell$ y $\delta=1/\ell+O(1/Y)$. La parte no atómica de $\sigma$ tiene densidad acotada y los dos átomos tienen masa $H/2$ cada uno, luego $\|f\|_\infty\le 2Y^{-1/4}$ para $Y$ grande. Como la variación total de $\sigma-\mathbf1_{[0,S]}\,dx$ es $O(H)$, se tiene
$$
             \|f-\delta\mathbf1_{[0,Y]}\|_1=O(\delta H).         \tag{4}
$$
Aquí el error de convolucionar la parte uniforme y ampliar el intervalo es $O(\delta\ell)$, absorbido por el anterior.

## 2. Autocorrelación en los tres rangos

Escribir $R_v(d)=\int v(x)v(x+d)\,dx$ para una densidad $v$, y $p_\ell(d)=(1-|d|/\ell)_+$. La autocorrelación de $u_\ell$ es $p_\ell/\ell$. En $|z|\le S/3$ la [fórmula (9)](shearer.md#la-medida-de-referencia), con escala $H$, da para la autocorrelación de $\sigma$ una masa $H^2/2$ en cero y una densidad a lo sumo $S+O(e^{-c_0 T})$. Por tanto para $0\le d\le S/3-\ell$,
$$
           R_f(d)\le\delta^2\left(S+\frac{H^2}{2\ell}p_\ell(d)
                                          +O(e^{-c_0T})\right).   \tag{5}
$$
En particular (3) se sigue en cero si $2A>a$, dado que $\delta^2S\le1-Y^{-1/2}$ y $H^2/(2\ell)=S(1-A Y^{-1/4})^2$.

Para los demás $d$ se necesita el control de las distancias próximas al diámetro. En toda la recta la autocorrelación de $\sigma$ tiene átomos $H^2/4$ en $\pm S$ además del de cero. La parte de densidad vale
$$
                         (S-|z|)_++O(H)
$$
uniformemente. Para verlo, separar Lebesgue en $[0,S]$, las dos masas puntuales y una densidad de norma uno $O(H)$ y norma infinito $O(1)$ por el decaimiento del perfil. Excepto Lebesgue por sí misma y los productos entre átomos, cada convolución tiene norma infinito $O(H)$. Así para $S/3-\ell\le d\le S-\ell$,
$$
                       R_f(d)\le\delta^2(2S/3+O(H))<1 ,
$$
pues el átomo en $S$ aún no contribuye. Para $S-\ell\le d\le Y$,
$$
                       R_f(d)\le\delta^2(H^2/(4\ell)+O(H))<1 .
$$
En este último tramo la parte de Lebesgue por sí misma cuesta a lo sumo $2\ell$ antes de normalizar. Estas cotas y (5) ya dan $R_f(d)\le1$ para $d\ge\ell$.

## 3. Producir el déficit con listas de tamaño fijo

Poner $g_0=\min(f,\delta)$ y $k=\lfloor\int g_0\rfloor$. Por (4) se tiene $k\sim\sqrt Y$. Elegir $g=k g_0/\int g_0$ y $r=f-g$. Sus masas son los enteros $k$ y $n-k$. Se cumple $0\le g\le\delta\le1/\ell$ y
$$
             \|g-\delta\mathbf1_{[0,Y]}\|_1=O(\delta H)
$$
porque al truncar la distancia a la constante solo disminuye y al reescalar se pierde menos de una unidad. Para $0\le d\le\ell$, comparando los dos factores con la densidad constante y usando la cota uniforme,
$$
                  R_g(d)\ge\delta^2(S-C H)                      \tag{6}
$$
con una constante absoluta $C$. Fijamos $A$ con $2A>a$ y tan grande que
$$
                 H^2/(2\ell)\le S-C H
$$
para todo $Y$ suficientemente grande. Es posible porque $H/S\le (2+o(1))Y^{-1/4}$ y las constantes anteriores son uniformes para la banda indicada.

Construimos dos listas independientes.

1. En la variable $v(x)=\int_0^x g$ considerar la circunferencia de longitud $k$. Partirla en intervalos de longitud uno con origen común uniforme en $[0,1)$. Para cada intervalo elegir un punto uniforme en él, de manera independiente condicionada a la partición. Volver a $x$ por la inversa generalizada de $v$.
2. Si $n-k>0$, elegir $n-k$ puntos independientes con densidad $r/(n-k)$. Si es cero, dejar la segunda lista vacía.

La primera lista tiene intensidad $g$ incluso condicionando a la partición. La densidad de pares ordenados dentro de ella es $g(x)g(y)$ si las dos coordenadas están en intervalos distintos y cero si coinciden de intervalo. Para $x<y$, la probabilidad de estar en el mismo intervalo es al menos
$$
               (1-v(y)+v(x))_+\ge p_\ell(y-x).
$$
Basta que el arco directo no corte una frontera. La segunda lista tiene intensidad $r$ y densidad de pares a lo sumo $r(x)r(y)$, y para los pares cruzados vale el producto correspondiente por independencia. Todos los puntos son distintos con probabilidad uno. Al juntar las listas obtenemos intensidad $f$ y densidad de pares ordenados a lo sumo
$$
                  f(x)f(y)-p_\ell(y-x)g(x)g(y).
$$
Por Fubini, para casi todo $d>0$ la densidad de las distancias positivas está acotada por la integral de esta expresión en $x$ con $y=x+d$. Si $d\ge\ell$ basta la sección 2. Si $0<d<\ell$, (5) y (6) dan
$$
          R_f(d)-p_\ell(d)R_g(d)
                       \le \delta^2(S+O(e^{-c_0T}))<1.
$$
La uniformidad en $d$ llega hasta $\ell$ porque el mismo factor triangular acompaña al exceso y al déficit. Esto prueba (2).

## 4. El segundo término del límite de Kløve

Sea $C_n=1/\alpha_n=\lim_{I\to\infty}M(I,n-1)/I$ como en [el teorema del límite](limite.md). Entonces
$$
                 C_n=n^2-\frac{4\sqrt2}3 n^{3/2}+O(n).           \tag{7}
$$
La cota inferior viene incluso con término lineal $16/9$ y error $O(n^{5/6})$ por la [cota de traslaciones](traslaciones.md), usando $p=I$, $\gamma=1$, diámetro medio a lo sumo el máximo y pasando al límite para cada $n$ fijo.

Para la otra dirección elegir $Y=n^2-2cn^{3/2}+C'n$ con $C'$ constante suficientemente grande. Como $\sqrt Y+cY^{1/4}=n+C'/2-c^2+O_{C'}(n^{-1/2})$, la construcción da al menos $n$ marcas por lista. Eliminar las sobrantes, trasladar a mínimo cero, dividir las coordenadas por $Y$ y tomar la ley resultante con peso $1/Y$. Por (2) es admisible para la [forma continua](limite.md#5-forma-continua). De ahí $\alpha_n\ge1/Y$ y se sigue (7).

En particular la fracción no cubierta óptima de [Ma y Yi](https://arxiv.org/pdf/2608.13739#page=2) tiene límite, para cada $n$, y al crecer $n$ ese límite es
$$
           1-\binom n2\alpha_n=\frac12-\frac{2\sqrt2}{3\sqrt n}
                                  +O(1/n).
$$
El orden de límites importa. Esta construcción no da una regla entera individual con el diámetro de (7).

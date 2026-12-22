# Una cota cuadrática en toda una franja de índices

Usamos la notación de [las escalas](escalas.md). Sean $1\le N_1<\cdots<N_t$ fallos de paso tres y $h_j=N_t-N_{t-j+1}+2$. Escribimos
$$
 r=\lceil\sqrt t\rceil,\qquad
 C=\max_{r\le j\le t}\frac{h_j}{j^2}.
$$
Con $\gamma_E$ la constante de Euler y $v=\operatorname{arsinh}(1/\sqrt2)$, se tiene
$$
 \boxed{C\ge 2\log t+c_*-o(1)},\qquad
 c_*=\frac72+2\log2-4v-e^{-4v}
             +4\left(\gamma_E-\frac54+\log2\right)
      =2{,}262033\ldots .                                         \tag{1}
$$
También se puede usar $h_j-2$ en el numerador. El error tiende a cero uniformemente cuando $t\to\infty$. El sumando anterior [por pesos decrecientes](escalas.md#3-el-factor-logarítmico) era $2-4\log 2$. Para el término $2\log t$ se da un [ejemplo en la relajación](cuadratica.md).

## 1. La raíz como límite inferior para el número de marcas

Basta tratar $C\le 2\log t+3$. Ponemos $M=N_t+3$, $m=F(M)$. Podemos suponer $4t\le m+1$. En efecto, de lo contrario $2t+1\le m<4t$ y $m\sim\sqrt M$. El tramo de los últimos $r$ fallos tiene longitud $O(t\log t)=o(M^{59/80})$. Por [la cota (2) de incrementos](tramos.md) aplicada a $h_r+1$ se tendría
$$
 2\sqrt t\le 2r\le (1/\sqrt2+o(1))M^{1/4}
              \le(\sqrt2+o(1))\sqrt t,
$$
imposible. Solo se usa esta estimación de incrementos para evitar el solapamiento.

Sea $a=C/4$. Tomamos las dos listas de $2t$ marcas del óptimo final de los dos extremos, medidas desde cero. Como en la prueba de las escalas, en cada lista hay al menos $2j$ posiciones hasta $h_j$ y las diferencias positivas internas no se repiten en conjunto. En lo sucesivo basta que la cuenta conjunta de pares hasta distancia $D$ no supere $D$ para todo $D>0$.

Sea $A_i(x)$ la cantidad de marcas de la lista $i$ hasta $ar^2x$, inclusive. Para $U=4t^2/r^2$ se cumple
$$
 A_i(x)\ge r\sqrt x-2\qquad(4\le x\le U),\qquad
 A_i(x)=2t\quad (x\ge U).
$$
En efecto, tomamos $j=\lfloor r\sqrt x/2\rfloor$ en la primera zona. Se tiene $h_j\le4aj^2\le ar^2x$. El segundo enunciado usa $j=t$.

Denotamos $\Delta f(x)=f(x)-f(x-8)$. Las ventanas de ancho físico $8ar^2$ satisfacen
$$
 \sum_{i=1}^2\int_{\mathbb R}(\Delta A_i)^2\le32t+16Cr^2.         \tag{2}
$$
La diagonal cuesta $4t$ veces 8. Para los demás pares se suma $2(8-d/(ar^2))_+$ por cada distancia positiva $d$. La suma se acota por $2\int_0^8 ar^2 y\,dy=64ar^2$.

## 2. Un perfil para todas las ventanas de ese ancho

Ponemos $g(x)=0$ para $x<0$ y, para $t$ suficientemente grande,
$$
 g(x)=\begin{cases}
  \tfrac12\sqrt{x+8}&0\le x<4,\\
  \sqrt x&4\le x<U,\\
  \sqrt U&x\ge U .
 \end{cases}
$$
La cantidad $D(x)=\Delta g(x)$ es no negativa. Además
$$
 D(x)\ge D(x+8)\quad(x\ge0),\qquad
 D(x)=D(x+8)\quad(0\le x<4).                                   \tag{3}
$$
La igualdad se comprueba por la primera fórmula. Para $4\le x<8$ se usa $2\sqrt x\ge\sqrt{x+8}$. Para $8\le x<12$ se usa $3\sqrt x/2\ge\sqrt{x+8}$. Desde 12 basta la concavidad de la raíz truncada a una constante.

Sea $\Phi(y)=y^2+\{y\}(1-\{y\})$ para $y\ge0$, con $\{y\}$ la parte fraccionaria. Es la función convexa lineal entre los cuadrados de enteros consecutivos. Tomamos
$$
 S(x)=\begin{cases}2\lfloor rD(x)\rfloor+1&D(x)>0,\\0&D(x)=0.\end{cases}
$$
Esta pendiente de apoyo para $\Phi$ en $rD(x)$ da, por ser $\Delta A_i$ entero,
$$
 \int(\Delta A_i)^2\ge
 \int \Phi(rD)+\int_0^\infty \big(S(x)-S(x+8)\big)(A_i(x)-rg(x))\,dx .
$$
Se obtuvo la última integral trasladando una de las dos copias de $A_i-rg$, nula en el semieje negativo. Por (3) el peso es no negativo y nulo para $0\le x<4$, donde no había cota para $A_i$. Para los demás $x$ el segundo factor es al menos $-2$. Como el peso tiene integral $\int_0^8 S=O(r)$, se sigue
$$
 \frac1{r^2}\int(\Delta A_i)^2\ge
 \int D^2+\frac1{r^2}\int\{rD\}(1-\{rD\})-O(1/r).                \tag{4}
$$
El término de las partes fraccionarias cuenta la pérdida que se evita al usar recuentos enteros.

## 3. Las dos integrales

En los intervalos $[0,4)$, $[4,8)$ y $[8,12)$ las integrales de $D^2$ son respectivamente $10,24,10$. En $[U,U+8]$ el coste es $O(1/U)$. En $[12,U]$ hacemos $x=8\cosh^2 y$ y usamos $D^2=8e^{-2y}$. Por tanto, para $V=\operatorname{arcosh}(\sqrt{U/8})=\tfrac12\log(2t)+o(1)$,
$$
 \int D^2=44+32\left(V-v+\frac{e^{-4V}-e^{-4v}}4\right)+o(1).
$$

Para la otra integral sustituimos $x=r^2 z$. Para $0<z<4$ fijo,
$$
 rD(r^2z)=\frac{8r}{\sqrt{r^2z}+\sqrt{r^2z-8}}\longrightarrow\frac4{\sqrt z}
$$
y para $z>4$ fijo acaba valiendo cero porque $U/r^2\to4$. El integrando fraccionario es continuo incluso en los enteros, acotado por $1/4$ y de soporte en $[0,5]$ para $t$ grande. Así, por convergencia dominada y luego $y=4/\sqrt z$,
$$
 \frac1{r^2}\int\{rD\}(1-\{rD\})\ \longrightarrow\
 32\int_2^\infty\frac{\{y\}(1-\{y\})}{y^3}\,dy
 =32\left(\gamma_E-\frac54+\log2\right).
$$
En efecto, en $[n,n+1]$ la integral sin el factor 32 es $1/(2n)+1/(2(n+1))-\log(1+1/n)$. Se suman estos valores desde $n=2$. Por último se suman las dos copias de (4) y se aplica (2). Se restan $16t/r^2=16+o(1)$ a la suma de las dos integrales en (4) y se divide por 8. Se obtiene (1). Sustituir $h_j$ por $h_j-2$ cuesta a lo sumo $2/r^2$.

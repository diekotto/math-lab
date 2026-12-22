# Velocidad de aproximación al límite de muchas reglas

Seguimos la [prueba del límite](limite.md). Para $n\ge3$ fijo y todo $\epsilon>0$,
$$
 B_n(U)=\alpha_n U+O_{n,\epsilon}\!\left(U^{1-2/(n+3)+\epsilon}\right),\qquad
 M(I,n-1)= I/\alpha_n+O_{n,\epsilon}\!\left(I^{1-2/(n+3)+\epsilon}\right).
$$
Este refinamiento usa el [teorema 1.6 de Gould y Kelly, v1, p. 8](https://arxiv.org/pdf/2511.11375v1#page=8). La existencia del límite solo requiere el teorema cualitativo de Kahn.

## 1. Varios pares

Se usan las realizaciones de la sección 3 de la prueba del límite con $K=\lfloor U^{2/(n+3)}\rfloor$ y $m=\lfloor(U+1)/(K+1)\rfloor$. Para $2\le j\le s=\binom n2$ escribir $r_j$ para el mínimo entero $r$ con $j\le\binom{r+1}2$. Para cualesquiera $j$ distancias distintas, el peso que tienen en común es a lo sumo
$$
                        C_n m^{1-r_j}.                           \tag{1}
$$
En efecto, fijar los $j$ pares y sus signos tiene $O_n(1)$ posibilidades. En el grafo simple de esos pares, un bosque generador tiene $r\ge r_j$ aristas. Si los árboles tienen $r_i$ aristas cada uno, entonces $j\le\sum_i\binom{r_i+1}2\le\binom{r+1}2$. Al fijar una raíz por árbol, quedan determinados los $r$ desplazamientos restantes. La probabilidad es a lo sumo $m^{-r}$. La primera distancia restringe la masa de listas iniciales a lo sumo a dos, como antes. Multiplicar por $m$ y sumar las posibilidades da (1).

## 2. Colorear copias mediante un hipergrafo bipartito simple

Sea $D=U^{s+2}$. Para cada arista $e$ de peso $w_e$ tomar $\lfloor D w_e\rfloor$ copias etiquetadas. Este redondeo cuesta a lo sumo $U^s/D=U^{-2}$ en peso. Cada distancia pertenece a lo sumo a $D$ copias por la cota fraccionaria. Para evitar cualquier convención sobre aristas repetidas usaremos directamente la construcción del [teorema 1.7 de Gould y Kelly](https://arxiv.org/pdf/2511.11375v1#page=8). Para un número de colores $Q$ que fijaremos a continuación, el conjunto $X$ consiste en las copias etiquetadas y el otro lado $Y$ en los pares (distancia, color). Cada copia $x$ de $e$ y color $c$ da una arista
$$
                         \{x\}\cup(e\times\{c\}).
$$
Es un hipergrafo bipartito simple de rango $s+1$, con grado $Q$ sobre $X$ y a lo sumo $D$ sobre $Y$. Para $2\le j\le s$ la cantidad de aristas que contienen $j$ vértices determinados es a lo sumo
$$
                  D_j=C_n D m^{1-r_j}
$$
por (1) si son del lado $Y$ y del mismo color. En los demás casos vale como máximo uno. Podemos tomar $C_n\ge1$, pues $D_s\ge1$ por la elección de $D$, y poner $D_{s+1}=1$. Esta sucesión es no creciente.

Sea $B=c_n m^{2/(n+1)}$ con una constante positiva suficientemente pequeña. Para $U$ grande,
$$
 1\le B\le\min\left(\sqrt{D/D_2},
                \min_{4\le j\le s+1}(D/D_j)^{1/(j-1)}\right).
$$
Para $j=2$ usamos $2/(n+1)\le1/2$. Para $4\le j\le s$ basta
$$
       \frac{r_j-1}{j-1}\ge\frac2{r_j+2}\ge\frac2{n+1}.
$$
Para $j=s+1$ la cota viene de $D^{1/s}\ge U$. Fijamos $\gamma>0$ suficientemente pequeño en función de $n,\epsilon$, luego $A$ suficientemente grande en función de $\gamma,n$ y finalmente tomamos $U$ grande. Con
$$
                  Q=\left\lceil(1+B^{-1+\gamma}\log^A D)D\right\rceil
$$
se cumplen las hipótesis del teorema 1.6 citado, con su $k=s$. Existe un emparejamiento que satura $X$, o sea, una elección de un color por copia sin repetir distancia dentro del mismo color.

## 3. Pérdidas

La mayor clase de color da al menos
$$
 \frac DQ\left(m V_K(1-O_n(1/m))-U^{-2}\right)
$$
reglas enteras. Tenemos $m\asymp U^{(n+1)/(n+3)}$, $mK=U-O(U/K+K)$ y $V_K\ge K\alpha_n$. Como $D/Q=1-O_{n,\epsilon}(U^{-2/(n+3)+\epsilon})$, se obtiene la cota inferior anunciada. El otro sentido se sigue de $B_n(U)\le U\alpha_n$ por (2) de la prueba del límite. Para pasar a $M$, usar $B_n(U-1)<I\le B_n(U)$ y $U\asymp_n I$ en $U=M(I,n-1)$.

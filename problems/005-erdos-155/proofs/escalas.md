# Todos los tramos que terminan en el mismo fallo

Sean $1\le N_1<\cdots<N_t$ fallos de paso tres de Erdős 155. No exigimos que sean consecutivos en la lista de todos los fallos. Ponemos
$$
 M=N_t+3,\qquad m=F(M),\qquad h_0=0,\qquad
 h_j=N_t-N_{t-j+1}+2\quad (1\le j\le t).
$$
Así $h_j-2$ es la distancia entre el primero y el último de los últimos $j$ fallos elegidos. Los logaritmos sin base indicada son naturales.

**Teorema.** Sean $1\le T\le\min(t,\lfloor(m+1)/4\rfloor)$, $R=\sqrt{T/2}$ y $q_1\ge\cdots\ge q_T\ge0$. Entonces
$$
 \boxed{8\left(\sum_{j=1}^T q_j-Rq_1\right)_+^2
       \le\sum_{j=1}^T (h_j-h_{j-1}) q_j^2.} \tag{1}
$$
Siempre podemos tomar $T=\lceil t/2\rceil$. Si $F(N_1)\ge2t-1$ se puede tomar $T=t$.

Estas son tres consecuencias uniformes al tender $t$ a infinito, sin condición sobre $N_1$.
$$
\begin{aligned}
 \max_{\lceil\sqrt t\rceil\le j\le t}\frac{h_j}{j^2}
   &\ge 2\log t+2-4\log 2-o(1), \tag{2}\\
 \max_{\lceil\sqrt t\rceil\le j\le t}\frac{h_j}{j^2\log j}
   &\ge 4\log 2-o(1), \tag{3}\\
 \sum_{j=1}^t\frac{j}{h_j}
   &\le\frac{\log\log t}{4\log 2}+O(1). \tag{4}
\end{aligned}
$$
La segunda no se deduce directamente de la primera, pues el índice que hace grande el cociente podría estar cerca de $t$. Las dos primeras también valen con $h_j-2$ en el numerador. Para (4) se mantiene el $+2$. Una [consecuencia para dos tramos densos](dos-escalas.md) distingue entre tamaños comparables y tamaños separados al menos cuadráticamente.

La [segunda demostración](rangos.md) parte de una desigualdad para cualquier selección de saltos de índice, formalizada en Lean.

La escala logarítmica y la constante de (3) se relacionan con [el resultado de O'Bryant para sucesiones infinitas](../literature.md#varias-escalas). Aquí las reglas son finitas, pueden ser distintas para cada $t$ y se cuentan fallos reales de $F$. No se deduce que deban existir muchos fallos.

## 1. Dos listas de marcas y una sucesión de pesos

Cada fallo consume dos incrementos distintos y ningún par de fallos comparte un incremento, por [los umbrales](separacion.md#umbrales). Por tanto
$$
 F(M)-F(N_{t-j+1})\ge2j,\qquad m\ge F(N_1)+2t.
$$
En un óptimo de $m$ marcas en $[1,M]$ los dos intervalos extremos de $h_j+1$ posiciones contienen cada uno al menos $2j$ marcas, ya que el complemento de cada uno tiene $N_{t-j+1}$ posiciones. En particular $h_j\ge\binom{2j}{2}\ge j^2$ para todo $j$. Para $j\le T$ consideramos las primeras y las últimas $2T$ marcas, medidas desde los extremos respectivos. Llamemos $X_1,X_2$ a estas dos listas crecientes de distancias. Las listas de marcas antes del cambio de origen tienen a lo sumo una marca común. Las diferencias positivas internas no se repiten en el conjunto de las dos listas.

Para un real $W>0$ sean
$$
 f_i(x)=W^{-1}\sum_{a\in X_i}\mathbf1_{[a,a+W]}(x),\qquad f=f_1+f_2 .
$$
La diagonal cuesta $4T/W$. La contribución total de los pares distintos a $\sum_i\|f_i\|_2^2$ es a lo sumo $2W^{-2}\sum_{d=1}^\infty(W-d)_+\le1$, por rectángulos derechos. Luego
$$
 \|f\|_2^2\le2(1+4T/W),\qquad
 \int_0^{h_j+W} f(x)\,dx\ge4j\quad(1\le j\le T). \tag{5}
$$
La primera desigualdad usa Cauchy en las dos listas. No se postuló que sus diferencias cruzadas fueran distintas.

Sea $q_{T+1}=0$ y consideremos
$$
 G(x)=\sum_{j=1}^T(q_j-q_{j+1})\mathbf1_{[0,h_j+W]}(x).
$$
En el primer tramo de longitud $h_1+W$ el valor es $q_1$ y después es $q_j$ en los tramos de longitud $h_j-h_{j-1}$, salvo puntos aislados. Por (5),
$$
 4\sum q_j\le\langle f,G\rangle,\qquad
 \|G\|_2^2=Wq_1^2+B,\quad B=\sum_j(h_j-h_{j-1})q_j^2 .
$$
Por Cauchy $8(\sum q_j)^2\le(1+4T/W)(B+Wq_1^2)$. Para $q_1>0$, $B>0$ y podemos escoger $W=2\sqrt{TB}/q_1$. La derecha queda $(\sqrt B+2\sqrt T q_1)^2$, de donde (1). Si $q_1=0$ todo se anula.

## 2. Un criterio para una lista cualquiera de tamaños

Sean $R<j_1<\cdots<j_s\le T$ enteros salvo $R$. Escribimos $j_0=R$ y $b_0=0$. Sean $b_1<\cdots<b_s$ positivos tales que las pendientes $u_i=(j_i-j_{i-1})/(b_i-b_{i-1})$ no crecen. Entonces
$$
 \max_{1\le i\le s}\frac{h_{j_i}}{b_i}
 \ \ge\ 8\sum_{i=1}^s\frac{(j_i-j_{i-1})^2}{b_i-b_{i-1}} . \tag{6}
$$
En (1) usamos $q_j=u_1$ desde 1 hasta $j_1$, $u_i$ en $(j_{i-1},j_i]$ para $i>1$ y cero después de $j_s$. Si $E$ es la suma a la derecha de (6) sin el factor 8, entonces $\sum q_j-Rq_1=E$. Con $u_{s+1}=0$, la otra parte de (1) es
$$
 \sum_{i=1}^s h_{j_i}(u_i^2-u_{i+1}^2)
 \le\max_i(h_{j_i}/b_i)\sum_{i=1}^s b_i(u_i^2-u_{i+1}^2)
 =\max_i(h_{j_i}/b_i) E.
$$
Esto prueba (6).

Para $b_i=j_i^2$ basta $j_1\ge2R$, pues $(j_1-R)/j_1^2\ge1/(2j_1)>1/(j_1+j_2)$ si hay segundo índice. En particular
$$
 \max_i\frac{h_{j_i}}{j_i^2}\ge
 8\left[\left(1-\frac R{j_1}\right)^2+
 \sum_{i=2}^s\frac{j_i-j_{i-1}}{j_i+j_{i-1}}\right]. \tag{7}
$$
Para $b_i=j_i^2\log j_i$ basta además $j_1\ge2$. La función $\phi(x)=x^2\log x$ es estrictamente convexa desde 2 y $1/\phi'(j_1)\le1/(2j_1\log j_1)$, lo que comprueba el primer empalme.

## 3. El factor logarítmico

Tomemos $T\ge2$, $k=\lceil\sqrt{2T}\rceil$, y todos los enteros desde $k$ hasta $T$. Por (7),
$$
 \max_{k\le j\le T}\frac{h_j}{j^2}\ge
 2+8\sum_{j=k+1}^T\frac1{2j-1}
 \ge 2+4\log\frac{2T+1}{2k+1}
 =2\log T+2-2\log 2+o(1).
$$
Para la segunda elección usamos (6), $\phi(j)-\phi(j-1)\le\phi'(j)$ y la integral de $1/\phi'$,
$$
 \max_{k\le j\le T}\frac{h_j}{j^2\log j}
 \ge\frac{2}{\log k}+8\sum_{j=k+1}^T\frac1{\phi(j)-\phi(j-1)}
 \ge\frac{2}{\log k}+4\log\frac{2\log(T+1)+1}{2\log(k+1)+1}.
$$
El lado derecho tiende a $4\log 2$. Para $T=\lceil t/2\rceil$ se tiene $k\ge\lceil\sqrt t\rceil$ y se obtienen (2) y (3).

## 4. Suma de los recíprocos

Para un $T$ admisible, pongamos $z_j=(j-R)_+$, $\eta_j=(z_j-z_{j-1})/h_j$ para $1\le j\le T$ y $q_i=\sum_{j=i}^T\eta_j$. Entonces
$$
 \sum_i q_i-Rq_1=\sum_j z_j\eta_j,\qquad
 \sum_i(h_i-h_{i-1})q_i^2
 =\sum_{j,k}\eta_j\eta_k \min(h_j,h_k)
 =\sum_j \frac{z_j^2-z_{j-1}^2}{h_j}=:P .
$$
Para la última igualdad, fijando el mayor índice $j$, los términos cruzados suman $2\eta_j z_{j-1}$ y la diagonal aporta $\eta_j(z_j-z_{j-1})$. Así $P\le2\sum z_j\eta_j$ y (1) da $2P^2\le P$. En particular
$$
 \sum_{j=1}^T\frac{(j-R)_+^2-(j-1-R)_+^2}{h_j}\le\tfrac12. \tag{8}
$$

Si $L=\log T\ge16$ y $U=\lfloor\sqrt T\log T\rfloor$, se sigue
$$
 \sum_{U<j\le T}\frac{j}{h_j}\le\tfrac14+
 (R+\tfrac12)\sum_{j>U}\frac1{j^2}=\tfrac14+O(1/L).
$$
En efecto en ese rango el numerador de (8) es $2j-2R-1$. Empezamos por $T=\lceil t/2\rceil$ y sustituimos $T$ por $U$ hasta que $\log T<16$. Cada paso sustituye $L$ por $L'=L/2+\log L+O(1/\sqrt T)$, con $L/2\le L'\le3L/4$. Así $\log L-\log L'=\log2+O(\log L/L)$. Las sumas de $\log L/L$ y de $1/L$ son acotadas uniformemente, recorriendo los valores de $L$ desde el último que supera el umbral hacia atrás, con crecimiento al menos geométrico de razón $4/3$. El número de pasos es $\log\log t/\log2+O(1)$. El bloque final y los índices superiores a $\lceil t/2\rceil$ cuestan $O(1)$ porque $h_j\ge j^2$. Esto demuestra (4).

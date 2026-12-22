# Diferencias elegidas por el salto de índice

Sean $T$ y $h_j$ como en [la prueba de las escalas](escalas.md). Elegimos una colección finita de parejas $(d,j)$ con $1\le j\le T$, $1\le d<2j$ y con todos los $d$ distintos. Escribamos $P=2\sum_{(d,j)}(2j-d)$. Entonces
$$
 \boxed{P(P+1)\le4\sum_{(d,j)}d h_j.} \tag{1}
$$
La compatibilidad entre tramos se puede comprobar solo con enteros. [Lean](../lean/Erdos155.lean) prueba (1) para todas las elecciones admisibles y prueba también que se puede usar $T=\lceil t/2\rceil$ sin hipótesis sobre el primer fallo.

## 1. Prueba

En cada una de las listas de las dos puntas del último óptimo escribimos $x_i$ para la distancia a ese extremo, desde $i=0$. Para cada $(d,j)$ elegimos las $2j-d$ diferencias $x_{i+d}-x_i$ con $0\le i<2j-d$. Su suma es
$$
 \sum_{i=2j-d}^{2j-1}x_i-\sum_{i=0}^{d-1}x_i\le d h_j
$$
por cancelación, aun si los tramos se solapan. Todas las parejas de una misma lista son distintas por sus dos índices, pues los saltos $d$ son diferentes entre filas. Los dos extremos comparten como mucho una marca. Las $P$ diferencias son enteros positivos distintos en conjunto, así que suman al menos $P(P+1)/2$. Al añadir las dos cotas superiores se obtiene (1).

**Un ejemplo concreto.** Si $t\ge199$, se puede tomar $T=100$. Elegimos $j=100$ para $d=1,2,3$ y $j=25$ para $d=4,\ldots,13$. Entonces $P=2018$ y
$$
 85h_{25}+6h_{100}\ge\left\lceil\frac{2018\cdot2019}{4}\right\rceil=1018586.
$$
Si se cumpliese a la vez $h_{25}\le5625=9\cdot25^2$ y $h_{100}\le90000=9\cdot100^2$, el lado izquierdo sería como mucho 1018125. Por tanto las distancias entre las posiciones de los fallos no pueden ser simultáneamente $\le5623$ y $\le89998$ en esos dos tramos. Se puede aplicar a cualquier selección con ese número de fallos. No se presupone que exista ninguna.

## 2. De la desigualdad entera a pesos reales

Damos una segunda prueba de [la desigualdad con pesos](escalas.md). Para $u_1\ge\cdots\ge u_T\ge u_{T+1}=0$ y $d\ge1$ entero definimos
$$
 \alpha_{j,d}=\min(1,(u_j+1/2-d)_+).
$$
Para cada $j$ tenemos
$$
 \sum_d\alpha_{j,d}\ge u_j-1/2,\qquad
 \sum_d d\alpha_{j,d}\le u_j^2/2. \tag{2}
$$
En efecto si $x=u_j-1/2\ge0$ y $\theta=x-\lfloor x\rfloor$, las sumas son $x$ y $(x^2+x+\theta(1-\theta))/2$. Si $x<0$ ambas son cero.

Elegimos un único $z$ uniforme en $(0,1]$. Para cada $d$ tomamos el mayor $j\le T$ con $\alpha_{j,d}\ge z$ si existe. La probabilidad de elegir $j$ en esa fila es $\alpha_{j,d}-\alpha_{j+1,d}$. Solo un número finito de $d$ interviene. Es un promedio finito, pues basta separar los intervalos entre valores consecutivos de los coeficientes.

Sea $I$ la lista de parejas escogidas, incluso las que tienen $d\ge2j$, y sean
$$
 Y=\sum_I (2j-d),\qquad Z=\sum_I d h_j .
$$
Al quitar las parejas con $d\ge2j$ se obtiene una colección admisible con $P\ge2Y_+$. Entonces $Y_+^2\le Z$ por (1). Por sumas telescópicas y (2),
$$
\begin{aligned}
 \mathbb EY &= 2\sum_{j,d}\alpha_{j,d}-\sum_d d\alpha_{1,d}
             \ \ge\ 2\sum u_j-T-u_1^2/2,\\
 \mathbb EZ &=\sum_{j,d}(h_j-h_{j-1})d\alpha_{j,d}
             \ \le\ \tfrac12\sum_j(h_j-h_{j-1})u_j^2 .
\end{aligned}
$$
Aplicamos Jensen a $y\mapsto(y_+)^2$. Para $q$ decreciente no negativo con $q_1>0$, sustituimos $u_j=s q_j$ con $s=\sqrt{2T}/q_1$. Al dividir por $s^2/2$ queda
$$
 8\left(\sum q_j-\sqrt{T/2}\,q_1\right)_+^2
 \le \sum_j(h_j-h_{j-1})q_j^2 .
$$
Si $q_1=0$ la desigualdad es trivial. Esta prueba, simplificada en la [revisión independiente](../review/2026-12-22-escalas.md), no usa la estimación por ventanas.

## 3. Alcance de la formalización

Desde `lean/` se ejecuta `LEAN_NUM_THREADS=1 lake build` con Lean 4.37.1. En [Rangos.lean](../lean/Erdos155/Rangos.lean), `Validas` exige la condición de índices y `cotas` usa solo el perfil de las puntas, las posiciones y la suma triangular de distancias. En [Erdos155.lean](../lean/Erdos155.lean) la lista está invertida respecto del texto. `N 1` es el fallo más tardío, `N j` el que empieza el tramo de $j$ fallos. `escalas` aplica la desigualdad bajo `4*T ≤ F (N 1+3)+1`, es decir $4T\le m+1$ con $m=F(N_t+3)$ en la notación del texto. `escalasMitad` la aplica con el techo de la mitad del total y `tramos25y100` comprueba el ejemplo hasta la cota 1018586 inclusive. Se utiliza `dos_fallos` para separar los incrementos en Lean. Las cuentas probabilísticas de la sección 2 y los corolarios asintóticos son pruebas a mano.

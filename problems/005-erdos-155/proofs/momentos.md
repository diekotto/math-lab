# Media cuadrática de los incrementos

Sea $d_M(h)=F(M)-F(M-h)$ para enteros $1\le h<M$. **Uniformemente en $M>H\ge3$**,
$$
 \boxed{\displaystyle \sum_{h=1}^H\frac{d_M(h)^2}{h^2}
 \ \le\ \frac{2}{\log 2}\log\log H+O(1).} \tag{1}
$$
La [cota puntual](puntas.md) por sí sola daría orden $\log H$. Se puede usar (1) incluso si cada valor de $H$ se estudia con una regla óptima diferente. Todos los logaritmos son naturales.

## 1. Estimación para una familia con presupuesto de diferencias

Fijemos $p$ y $\gamma>0$. Sean $A_1,\ldots,A_p$ conjuntos localmente finitos en $[0,\infty)$ que satisfacen
$$
 \sum_i\#\{(a,b)\in A_i^2: 0<b-a\le u\}\le\gamma u\quad (u>0).
$$
Sea $A_i(x)$ la cantidad de marcas del conjunto $i$ en $[0,x]$. Probaremos
$$
 \sum_i\int_1^H \frac{A_i(x)^2}{x^2}\,dx
 \le \frac{4\gamma}{\log 2}\log\log H+O_{p,\gamma}(1) . \tag{2}
$$

Truncamos en $V\ge1$. Hay $n=\sum_i A_i(V)\le p(1+\sqrt{2\gamma V})$ marcas contando repeticiones entre listas, por la cota de pares en cada una. Para $W>0$ sean
$$
 f_i(y)=W^{-1}\sum_{a\in A_i\cap[0,V]}\mathbf1_{[a,a+W]}(y),
 \qquad G_i(y)=\int_0^y f_i(z)\,dz .
$$
Como $(W-d)_+=\int_0^W\mathbf1_{d\le s}\,ds$ para $d\ge0$, la expansión de cuadrados da
$$
 \sum_i\int_0^\infty f_i^2
 \le \frac nW+\frac{2\gamma}{W^2}\int_0^W s\,ds
 =\frac nW+\gamma.
$$
Para $0<U<V$ se tiene la cota finita
$$
 \sum_i\int_U^V\frac{A_i(x)^2}{x^2}\,dx
 \le 4(1+W/U)^2(\gamma+n/W). \tag{3}
$$
En efecto $A_i(x)\le G_i(x+W)$ en ese tramo y $(x+W)/x\le1+W/U$. Se aplica la desigualdad de Hardy $\int_0^\infty G_i(y)^2/y^2\,dy\le4\int_0^\infty f_i(y)^2\,dy$. Para verla, una integración por partes da para la integral de la izquierda $2\int_0^\infty G_i f_i/y$, pues $G_i(y)=O(y)$ en cero y queda acotada al infinito. Basta Cauchy.

Si $L=\log V\ge24$, tomamos $W=\sqrt V L$, $U=\sqrt V L^2$. El lado derecho de (3) es $4\gamma+O_{p,\gamma}(1/L)$. Empezando en $V=H$ y pasando a $V=U$ mientras $L\ge24$, el nuevo logaritmo es $L'=L/2+2\log L$, entre $L/2$ y $4L/5$. En consecuencia $\log L-\log L'=\log2+O(\log L/L)$ y la suma de $\log L/L$ es acotada, como se ve recorriendo los valores en sentido contrario con crecimiento de razón al menos $5/4$. Se dan $(\log\log H)/\log2+O(1)$ pasos. La parte restante se acota uniformemente por el recuento elemental en $V\le e^{24}$. Esto demuestra (2).

## 2. Dos extremos, un mismo óptimo

Sea $A$ un óptimo en $[1,M]$. Tomamos sus marcas en las primeras y en las últimas $K=\min(H,\lfloor M/2\rfloor)$ posiciones. Las primeras se conservan y a las últimas se les aplica $a\mapsto M+1-a$. Los dos conjuntos cumplen (2) con $p=2$, $\gamma=1$, ya que antes de reflejar no compartían ninguna marca y los pares internos son distintos.

Para cada $h\le K$ se cumple $d_M(h)\le A_i(h)$ en cada lista al quitar las primeras o las últimas $h$ posiciones del intervalo original. Por monotonía,
$$
 2\sum_{h=1}^K\frac{d_M(h)^2}{h(h+1)}
 \le \sum_{i=1}^2\int_1^{K+1}\frac{A_i(x)^2}{x^2}\,dx .
$$
La sustitución de $h(h+1)$ por $h^2$ solo cuesta $O(1)$ en la suma, pues $d_M(h)\le1+\sqrt{2h}$ por contar pares en un extremo. La misma cota para $h>K$ da $O(1)$ en total al ser $H\le2K$ cuando hay que añadir esos términos. Por (2) queda (1).

En particular si $t_M(h)$ cuenta los fallos $N$ con $M-h\le N\le M-3$, se tiene $2t_M(h)\le d_M(h)$ por [los umbrales](separacion.md#umbrales). De aquí
$$
 \sum_{h=1}^H \frac{t_M(h)^2}{h^2}
 \le \frac{\log\log H}{2\log 2}+O(1).
$$
El [resultado por índices](escalas.md) controla la suma de recíprocos en función del número de fallos aunque estén muy separados.

## 3. Una sola regla

Si $A$ es una sucesión infinita de Sidon en los enteros positivos, la primera parte da
$$
 \frac1{\log\log H}\int_3^H
 \left(\frac{A(x)}{\sqrt{x/\log x}}\right)^2\frac{dx}{x\log x}
 \le\frac4{\log 2}+O(1/\log\log H).
$$
Por Cauchy se recupera el límite superior $2/\sqrt{\log 2}$ para la media de primer orden de ese cociente, y en particular la cota del límite inferior de [O'Bryant](../literature.md#varias-escalas). Aquí solo se obtiene información sobre la media cuadrática. No se resuelve si ese límite inferior debe ser cero. Los conjuntos $A$ infinitos y la función extremal de reglas finitas $F$ son objetos distintos.

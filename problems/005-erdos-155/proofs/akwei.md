# Una ley de subconjuntos para el programa de pares de Akwei

**Antecedente.** En la [revisión de noviembre, teorema 7.7 y apéndice E](https://github.com/johnakwei/Science/blob/6142ad44cd053022990be0df695b1ce1f784d0b2/limit_vector_smoothing.pdf) Akwei ya demuestra el término de segundo orden con resto acotado, incluso con las restricciones de sumas y de Sherali–Adams. Allí se detallan los antecedentes de octubre y el [trabajo efectivo con Williams](https://doi.org/10.5281/zenodo.24015162). Aquí imponemos que la matriz proceda de una ley genuina de subconjuntos. Su prueba construye una matriz semidefinida admisible mediante el núcleo de Fejér.

**Alcance tras la [auditoría](../review/2026-12-22-auditoria/11-leyes.md).** Por ese antecedente, la mitad superior de lo que sigue es un corolario inmediato de ese resultado. Lo propio es la realización de los momentos con una ley genuina de conjuntos.

[John Akwei, §7.2, definición 7.2 y conjetura 7.7](https://github.com/johnakwei/Science/blob/15609b5ab23a9b5abb4e37684ce5071c7fadb6e5/The_limit_of_vector-valued_smoothing_for_Sidon_sets.pdf), en la versión examinada, pregunta por el valor $\widehat h_2(N)$ del siguiente máximo con posiciones $0,\ldots,N-1$. Se maximiza $P=\sum_i p_i$ con
$$
       \begin{pmatrix}1&p^\top\\p&\Gamma\end{pmatrix}\succeq0,
       \quad\Gamma_{ii}=p_i,\quad 0\le p_i\le1,\quad
       \Gamma_{ij}\ge0,\quad
       \sum_{i=0}^{N-1-d}\Gamma_{i,i+d}\le1\quad(1\le d<N).
$$
La matriz $\Gamma$ es simétrica. Cualquier conjunto de Sidon da un punto factible tomando sus indicadores y los productos de estos.

**Teorema.** Con $c=2\sqrt2/3$,
$$
                       \widehat h_2(N)=\sqrt N+cN^{1/4}+O(1).
$$
El mismo resultado vale al exigir además que $p$ y $\Gamma$ sean los momentos de los indicadores de un conjunto aleatorio de enteros y que se cumplan las restricciones adicionales de sumas de [§7.4 de Akwei](https://github.com/johnakwei/Science/blob/15609b5ab23a9b5abb4e37684ce5071c7fadb6e5/The_limit_of_vector-valued_smoothing_for_Sidon_sets.pdf). Las cotas del número de pares que dan cada distancia y cada suma se imponen **en esperanza**. Este detalle impide deducir una construcción de conjuntos de Sidon del mismo tamaño.

**La restricción adicional es efectiva en el conjunto factible.** Ya para $N=3$ tomar $p_i=1/2$, $\Gamma_{ii}=1/2$, $\Gamma_{ij}=1/8$ si $i\ne j$. Entonces $\Gamma-pp^\top=(3I-J)/8\succeq0$ donde $J$ tiene todas las entradas uno. Las diferencias consumen a lo sumo $1/4$ y las sumas a lo sumo $5/8$. Se cumplen las desigualdades de Sherali–Adams. Ningún conjunto aleatorio puede tener esos momentos, pues su cardinal tendría media $3/2$ y varianza cero. Se puede extender por ceros. El ejemplo, propuesto en la revisión, no prueba separación entre los valores óptimos.

## 1. Construcción de momentos

Para $Y=N-1$ usar la [ley de listas reales](ley.md) con $a=6$. Redondear todas las marcas de una lista con el mismo $\theta$ uniforme en $[0,1)$, independiente de la lista, por $x\mapsto\lfloor x+\theta\rfloor$. Conservar solo una copia de cada entero resultante. Sea $A$ el conjunto. Tomar $p_i=\Pr(i\in A)$, $\Gamma_{ij}=\Pr(i,j\in A)$. La matriz con la primera fila y columna añadidas es esperanza de productos exteriores. Se cumplen automáticamente las condiciones sobre los momentos y las desigualdades $\Gamma_{ij}\le\min(p_i,p_j)$ y $\Gamma_{ij}\ge p_i+p_j-1$.

Para cualquier par original de separación $t>0$, la probabilidad de redondear a separación $d$ antes de retirar duplicados es $(1-|t-d|)_+$. Por (2) de la ley, el número esperado de pares a distancia $d\ge1$ es a lo sumo la integral del triángulo, a lo sumo uno. Retirar duplicados solo reduce el recuento. En distancia cero la integral sobre $t>0$ vale $1/2$. Perder $k-1$ copias al identificar $k$ enteros iguales cuesta a lo sumo $\binom k2$. Así
$$
             \mathbb E|A|\ge n-1/2=\sqrt N+cN^{1/4}+O(1).
$$

Fijado $\theta$, poner $u_i=\int_{i-\theta}^{i+1-\theta} f(x)\,dx$, extendiendo $f$ por cero fuera de $[0,Y]$ y $u_i$ por cero fuera de la malla. Por la cota de la densidad de pares de la ley, para $i\ne j$ se tiene $\Pr(i,j\in A\mid\theta)\le u_i u_j$. También $\Pr(i\in A\mid\theta)\le u_i$. Para cada suma $s$,
$$
 \sum_{i<j,\ i+j=s}\Pr(i,j\in A\mid\theta)
       +\Pr(s/2\in A\mid\theta)
 \le \frac12\sum_i u_i u_{s-i}+\|f\|_\infty
 \le \frac12\int f^2+\|f\|_\infty\le1.
$$
Para $s$ impar el término diagonal es cero. Se usaron Cauchy en la suma, la longitud uno de las celdas, (3) de la ley y $\|f\|_\infty\le2Y^{-1/4}$. Promediar en $\theta$ da las restricciones de sumas.

## 2. Cota superior

Incluimos una prueba por la medida de renovación, independiente de la construcción de momentos. Identificar $p$ con una medida en los puntos $i/P$. Basta tratar $P\ge\sqrt N$. Por la matriz positiva y el vector constante, $P^2\le P+2(N-1)$. Así $S=(N-1)/P\asymp P$ y $S\le P$. Para cada $h\ge0$, aplicar $\Gamma\succeq pp^\top$ al vector indicador de una ventana de longitud $h$ e integrar la posición de esa ventana. Con la [notación de energía](shearer.md#reducción-a-una-lista) se obtiene
$$
        E_h(p)\le P h+2\sum_{d\ge1}(h-d/P)_+\le P(h+h^2).
$$
La última desigualdad compara una suma de extremos derechos con la integral de una función decreciente. Ahora usar la [medida de referencia](shearer.md#la-medida-de-referencia) $\sigma$ de masa $P$ con $W=\sqrt{2S}$. Su factor $\lambda$ y su inverso están acotados, lo que basta para las fórmulas (8) a (10) por homogeneidad. Para $0\le h\le W$,
$$
      0\le E_h(p-\sigma)
      \le \left(P-\frac{P^2}{(\sqrt S+c)^2}\right)(h+h^2)
               -2\int (K_h*\sigma)\,d(p-\sigma)+O(e^{-c_0 W}).
$$
Integrar con $h=Wt$ y peso $4t\,dt$ en $[0,1]$. Como en [la prueba inferior](programa-inferior.md#1-comparar-con-el-perfil-continuo), el término cruzado es exponencialmente pequeño por igualdad de masas y potencial constante salvo colas exponenciales. Se sigue $P\le(\sqrt S+c)^2+O(e^{-c_1 W})$. Por tanto
$$
       P-c\sqrt P\le\sqrt{N-1}+O(e^{-c_2 W}),\qquad
       P\le\sqrt N+cN^{1/4}+\frac49+O(N^{-1/4}).
$$
La última línea se obtiene resolviendo la cuadrática en $\sqrt P$. Con esto se reproduce el teorema 7.7 en orden de magnitud del resto y se obtiene también para el máximo restringido a leyes de subconjuntos. Nada aquí impone los presupuestos condicionados por una tercera marca de la sección 7.5 del mismo artículo.

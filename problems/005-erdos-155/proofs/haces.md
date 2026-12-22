# Cuando una familia de involuciones no mezcla dos funciones

Esta es la parte de teoría de grupos de la [cota de cinco octavos](cinco-octavos.md). Solo se usa una afirmación asintótica cualitativa. Las [fuentes](../literature.md#involuciones-y-haces) son la clasificación de subgrupos, el lema de aplanamiento en norma cuadrática y el teorema del producto en rango uno.

## 1. Enunciado

Sea $K=\mathbb F_q$, $\Omega=\mathbb P^1(K)$ y $G=\mathrm{PGL}_2(K)$ actuando por transformaciones fraccionarias. Un elemento no escalar es una involución si y solo si una matriz que lo representa tiene traza cero. Esto se sigue de Cayley–Hamilton y vale también en característica dos. Identificamos estas matrices salvo escala con puntos del plano proyectivo de las matrices de traza cero, omitiendo las singulares y la identidad.

Usamos la media uniforme sobre $\Omega$ tanto para la norma como para el producto escalar. Escribimos $\pi(s)f(z)=f(s^{-1}z)$ y $\bar f$ para la media. Fijemos $\eta=1/100$.

**Lema.** Sean $f,g$ funciones reales de valor absoluto a lo sumo uno. Si para al menos $\epsilon q$ involuciones distintas $s$ se cumple
$$
 |\langle f,\pi(s)g\rangle-\bar f\bar g|>\epsilon
$$
con $\epsilon>0$ fijo, para $q$ suficientemente grande al menos $q^{1-\eta}$ de esas involuciones están en una recta del plano indicado.

Podemos restar las medias y trabajar con funciones centradas acotadas por dos. Podemos además seleccionar al menos $\epsilon q/4$ de los elementos con el mismo signo de la correlación y en la misma clase lateral de $G_0=\mathrm{PSL}_2(K)$, de índice a lo sumo dos. Denotaremos por $S$ esa selección. Suponemos en adelante que ninguna recta contiene $q^{1-\eta}$ puntos de $S$. Llegaremos a una contradicción.

## 2. La única dificultad de los subcuerpos grandes

Si $q=r^2$, consideremos $H=\mathrm{PGL}_2(\mathbb F_r)$, o un conjugado en $G$. Entre sus involuciones, a lo sumo $O_\epsilon(q^{3/4})$ pueden estar en $S$.

**Representaciones de $H$.** Salvo las que provienen del cociente por $\mathrm{PSL}_2(\mathbb F_r)$, toda irreducible compleja tiene dimensión al menos $(r-1)/2$. En efecto, el grupo de traslaciones actúa con algún carácter no trivial, o actuaría trivialmente junto con todos sus conjugados, que generan el grupo especial proyectivo por eliminación elemental. Los conjugados por las dilataciones cuadradas dan al menos $(r-1)/2$ caracteres distintos en la restricción a las traslaciones. El cociente solo da la trivial y, si $r$ es impar, el carácter de signo del determinante.

En $\Omega$ hay dos órbitas de $H$, la subrecta de $r+1$ puntos y su complemento. En la segunda, si $z\notin\mathbb F_r$, los puntos $az+b$ para $a\ne0$, $a,b\in\mathbb F_r$ ya son todos los del complemento. En característica impar, el signo no aparece en ninguna de las dos acciones. El estabilizador de $\infty$ tiene ambos signos. Para $z\notin\mathbb F_r$ lo mismo ocurre en su estabilizador, pues las matrices en la base de autovectores $(z,1),(z^r,1)$ con autovalores $u,u^r$ para $u\in K^\times$ tienen entradas en $\mathbb F_r$ y su determinante es la norma sobreyectiva. Una función que transformara por el signo se anularía en cada punto. La proyección de cualquier $f$ centrada y acotada como arriba sobre las invariantes tiene norma $O(r^{-1/2})$, por el tamaño de la primera órbita y la media total cero.

Sea $F=f\otimes\overline{f}$ en la representación $\Pi=\pi\otimes\overline\pi$, con la barra aquí de conjugación compleja. La suma de los cuadrados de las proyecciones de $F$ sobre las copias de la trivial o del signo es $O(1/r)$. En efecto, para cada uno de estos caracteres $\sigma$, el cuadrado de la norma de la proyección es
$$
 \mathbb E_{h\in H}\overline{\sigma(h)}|\langle f,\pi(h)f\rangle|^2
 \le \mathbb E_{h\in H}|\langle f,\pi(h)f\rangle|^2=O(1/r).
$$
La última cota usa ortogonalidad de Schur y las dimensiones anteriores. Explícitamente, en las copias de una irreducible de dimensión $d$ con componentes $f_i$, la contribución a la media es $d^{-1}\sum_{i,j}|\langle f_i,f_j\rangle|^2\le d^{-1}(\sum_i\|f_i\|^2)^2$. En la trivial usamos la cota ya obtenida para la proyección.

**Promedio sobre involuciones.** Una involución $s$ en $H$ tiene centralizador de orden $O(r)$. Con dos puntos fijos geométricos hay que preservar la pareja, lo que deja a lo sumo $2(r+1)$ posibilidades usando las dilataciones o la recta de matrices con esos autovectores. Con un solo punto fijo es conjugada a una traslación no trivial, cuyo centralizador son las traslaciones. Por ortogonalidad de columnas, el carácter de cualquier irreducible en $s$ tiene valor absoluto $O(\sqrt r)$. La media de $\Pi$ sobre una clase de involuciones actúa en cada irreducible por el carácter dividido por la dimensión. Fuera de la trivial y el signo su norma es $O(r^{-1/2})$.

Aplicando esa media a $F$ y a $g\otimes\overline g$ se obtiene
$$
 \mathbb E_{s\in H,\ s\text{ involución}}|\langle f,\pi(s)g\rangle|^2
 =O(r^{-1/2}).
$$
Como hay a lo sumo $r^2+r+1$ puntos en el plano de traza cero de $H$, resulta la cota anunciada. El argumento se conserva al conjugar $H$ cambiando las funciones por permutaciones de ellas.

## 3. Clases laterales de subgrupos propios

Por el [teorema D de Faber](../literature.md#involuciones-y-haces), todo subgrupo propio de $G_0$, considerado en $G$, entra en una de las situaciones siguientes. Vamos a acotar su intersección con $S$ **tras una traslación lateral arbitraria**.

- Si su orden está acotado por 60, basta contar.
- Si preserva un punto o una pareja geométrica, la clase lateral manda un punto fijo a uno de a lo sumo dos destinos. Aquí entran los cíclicos y diédricos de la clasificación, y los semielementales con un subgrupo normal no trivial de traslaciones, cuyo único punto fijo debe preservarse. La condición de mandar un punto a otro es una ecuación lineal sobre la matriz, independiente de la traza porque la forma matricial que la define tiene rango uno y la traza tiene rango dos. Cada ecuación da una recta sobre la clausura algebraica. Si contiene dos puntos racionales distintos, la recta ya está definida sobre $K$. Así hay menos de $2q^{1-\eta}+2$ elementos de $S$.
- Solo queda el caso (9) de Faber, en que el subgrupo es conjugado a $\mathrm{PSL}_2(\mathbb F_r)$ o $\mathrm{PGL}_2(\mathbb F_r)$. El subcuerpo no puede ser el total porque el subgrupo de $G_0$ es propio. Ampliamos si hace falta al conjugado de $\mathrm{PGL}_2(\mathbb F_r)$. Tras conjugar, la clase está contenida en $u\mathrm{PGL}_2(\mathbb F_r)$. La ecuación $\operatorname{tr}(u h)=0$ en las cuatro entradas de $h$ sobre $\mathbb F_r$ tiene rango al menos dos sobre ese cuerpo salvo si $u$ es proporcional a una matriz sobre $\mathbb F_r$. En efecto el rango es la dimensión del espacio generado por sus cuatro entradas. En el primer caso hay a lo sumo $r+1$ puntos proyectivos. En el segundo la clase ampliada es el propio grupo de subcuerpo. Hay a lo sumo $r^2+r+1$ involuciones, suficiente si $r\le q^{1/3}$. El único tamaño restante es $r=\sqrt q$, ya tratado.

Por tanto la proporción de $S$ en cualquier clase lateral de un subgrupo propio de $G_0$ es $O_\epsilon(q^{-\eta})$.

## 4. Aplanamiento

Trasladamos $S$ por la izquierda a $G_0$ y levantamos la medida uniforme a $\widetilde G=\mathrm{SL}_2(K)$, uniformemente en las fibras. Sea $\mu$ la medida obtenida, con norma $\|\mu\|_2^2=\sum_{g\in\widetilde G}\mu(g)^2=O_\epsilon(q^{-1})$. Todo subgrupo propio del recubrimiento tiene imagen propia. En efecto, de lo contrario tendría índice a lo sumo dos. El grupo es perfecto para $q>3$, porque cada traslación superior es un conmutador con una diagonal de razón distinta de uno, y las traslaciones superiores e inferiores generan el grupo.

Así la cota de masa sobre clases laterales vale para $\mu$, su reflejo $\check\mu(g)=\mu(g^{-1})$ y todos los productos por convolución de ellas. Para estos últimos basta condicionar por todos los factores salvo uno, pues la condición sobre el restante vuelve a ser una clase lateral de un subgrupo propio.

Pongamos $\nu=\check\mu*\mu$ y consideremos sus sucesivos cuadrados por convolución. Existe $j$ acotado independientemente de $q$ tal que
$$
 \|\nu^{*2^j}\|_2^2\le q^{-5/2}.
$$
En efecto, sea $\lambda$ una de esas medidas para la que aún no se cumple la cota. Se tiene $q^{-5/2}<\|\lambda\|_2^2\le O_\epsilon(q^{-1})$. Tomamos $B=q^\theta$ con $\theta>0$ fijo suficientemente pequeño. Si $\|\lambda*\lambda\|_2>B^{-1}\|\lambda\|_2$, el [lema 3.8 de Breuillard](../literature.md#involuciones-y-haces) da un $B^R$-subgrupo aproximado $P$ con $R$ absoluto,
$$
 B^{-R}\|\lambda\|_2^{-2}\le |P|\le B^R\|\lambda\|_2^{-2},
 \qquad (\lambda*\check\lambda)(P)\ge B^{-R}.
$$
El [teorema del producto, proposición 3.3 de Breuillard, Green, Guralnick y Tao](../literature.md#involuciones-y-haces), con $\delta=1/10$, da que $P$ genera un subgrupo propio. En efecto $|\widetilde G|=q(q^2-1)$ y se puede elegir $\theta R$ menor que $\eta/2$ y que el exponente $\delta_0$ del teorema. Para $q$ grande, $|\widetilde G|^{1/10}\le |P|\le|\widetilde G|^{9/10}$ y $B^R\le|\widetilde G|^{\delta_0}$. Esa masa en $P$ contradice la cota sobre subgrupos. Por tanto cada cuadrado reduce la norma por el factor $B^{-1}$ hasta alcanzar el umbral. Esto requiere un número acotado de cuadrados.

Finalmente $G_0$ actúa doblemente transitivamente en $\Omega$, pues las traslaciones fijan $\infty$ y son transitivas en los demás puntos, y $z\mapsto-1/z$ intercambia $0$ e $\infty$. El complemento de las constantes es irreducible de dimensión $q$ por la cuenta de órbitas sobre parejas. En él la ortogonalidad de Schur y Cauchy dan
$$
 \|\pi(\nu^{*2^j})\|_{\rm op}\le
 \sqrt{|\widetilde G|/q}\,\|\nu^{*2^j}\|_2=O(q^{-1/4}).
$$
Como $\pi(\nu)=\pi(\mu)^*\pi(\mu)$ y $j$ está acotado, resulta $\|\pi(\mu)\|_{\rm op}=o(1)$ en ese complemento. Deshacer la primera traslación no cambia la norma. Esto contradice que la correlación media sobre $S$ tenga módulo superior a $\epsilon$, por la elección de signo común. Queda demostrado el lema.

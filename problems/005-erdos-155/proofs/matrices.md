# Cota superior para la masa de una matriz de pares

Sean $P=\sum_i p_i$ para una solución del [programa de pares de Akwei](akwei.md), $Y=N-1$ y $c=2\sqrt2/3$. Entonces
$$
 \begin{split}
 P&\le\sqrt Y+cY^{1/4}+O(Y^{-1/12}),\\
 P&<\sqrt Y+cY^{1/4}+1/5\qquad (Y\ge2^{22}).
 \end{split}                                                     \tag{1}
$$
La segunda desigualdad vale también con $Y=N$ para $N\ge2^{22}$. Se usan solo las restricciones del programa base. Para comparar, [Akwei y Williams, v3, p. 1](https://doi.org/10.5281/zenodo.24015162) dan $+1$ para $N\ge26^4$, con $\sqrt N$ y $N^{1/4}$.

## 1. Sustituir las cuentas

Para vectores $v_i$ de un espacio de Hilbert real y $w$ fijo se tiene
$$
 \left\|\sum_i p_i v_i-w\right\|^2
 \le \sum_{i,j}\Gamma_{ij}\langle v_i,v_j\rangle
                -2\sum_i p_i\langle v_i,w\rangle+\|w\|^2.         \tag{2}
$$
La diferencia es el producto de traza de dos matrices semidefinidas positivas, la de Gram y $\Gamma-pp^\top$. La segunda lo es por el complemento de Schur en la matriz aumentada. La diagonal de la suma doble es exactamente $\sum_i p_i\|v_i\|^2$.

Para $r>0$, $K\ge0$ y cualquier subfamilia $\mathcal B$ de pares $i<j$,
$$
 \sum_{(i,j)\in\mathcal B}\Gamma_{ij}K((j-i)/r)
                \le\sum_{d\ge1}K(d/r).                          \tag{3}
$$
Basta la no negatividad y el presupuesto por distancia. Para $K$ decreciente en sentido amplio el lado derecho es a lo sumo $r\int_0^\infty K$. Para $K$ continua de soporte compacto y variación acotada se añade a esa cota $\operatorname{Var}_{[0,\infty)}K$, por comparación con la integral en cada celda. Aplicando (2) a $v_i=1,w=0$ se obtiene $P^2\le P+2Y$.

## 2. Cota asintótica

Detallamos los cambios a la [prueba por traslaciones](traslaciones.md). Su parámetro $n$ es ahora $P$, el número de reglas es uno y $b=1$. Usamos puntos $i/P$ con masas $p_i$ y tabla recortada en $s=Y/P$, aunque los extremos tengan masa nula. Basta $P$ grande con $B=s-P+4W/3\le2$, $W=\sqrt{2P}$, pues para $B>2$ ya se supera $16/9$. Entonces
$$
                      P/3\le (P-1)/2\le s\le P.
$$
La regla se trata como larga en toda la prueba. El umbral $P/2$ en las estimaciones de tabla solo garantizaba que $s/W$ creciera al menos como una constante positiva por $W$. Aquí $s/W\ge W/6$, de modo que siguen valiendo (3) y (7) de aquella prueba, con un exponente absoluto posiblemente menor.

Tomar $f(x)=\sum_i p_i g(i/P-x)$. Para su norma usar (2) con las traslaciones de $g$, seguido de (3) con $r=P$ y $K=g*\widetilde g$. La cota es $P\|g\|^2+P+O(1/W)$ porque $K$ es par de integral uno y de variación $O(1/W)$. Se obtiene (6) de la prueba de referencia.

Para la sección 4 de esa prueba sustituir $C(x)$ por la masa de $(x,x+W]$. Usar (2) para los indicadores sobre $[-W,s]$ con $w=W$ constante en ese intervalo. Los productos cruzados son $(W-|i-j|/P)_+$ y (3) da
$$
          \int_{-W}^s(C-W)^2\le PW+(s-P+W)W^2=O(W^3).
$$
Por tanto cada intervalo de longitud $W$ contiene masa $O(W)$. Para el recuento de los dos bordes izquierdo y derecho se sustituye cada sumando de $m_e$ por el mismo sumando multiplicado por $p_i$. En (2) tomar valores en la suma directa de los dos espacios de funciones, cada índice en el borde que le corresponde o con vector cero si queda fuera. Cada par se usa a lo sumo una vez porque $s>2a$ con $a=4/3$. Por (3) con $K(t)=(\delta-t)_+/\delta^2$,
$$
              \sum_e\int m_e^2\le P+O(W/\delta).
$$
La contribución diagonal usa la masa $O(W)$ de los bordes. Esto da (8) con los pesos $p_i$ por el mismo Cauchy. Toda la cuenta de cobertura de la sección 5 es lineal en estos pesos. En la sección 6 solo intervienen la desigualdad del cuadrado para $f$ y la tabla de la regla larga. Resulta $B\ge16/9-O(W^{-1/3})$, es decir,
$$
                Y\ge P^2-2cP^{3/2}+2c^2 P-O(P^{5/6}).
$$
La [inversión](incrementos.md#inversión) usa derivadas y vale para $P$ real. Esto prueba la primera línea de (1).

## 3. Cota numérica

En la [prueba efectiva](efectiva.md) tomar $u=\sqrt Y$, $W=\sqrt{2u}$ y los puntos $i/u\in[0,u]$. También se permite $Y=N$ desde aquí. La norma de $f$ se estima por (2) y (3) con $r=u$ y el núcleo decreciente de la sección 2 de esa prueba. Así $\|f\|^2\le P G+u$. La tabla $V$ no cambia y la pérdida de cobertura se suma con pesos $p_i$.

Para la sección 4 de aquella prueba usar de nuevo la suma directa de los bordes, ahora con $w=1/(2\delta)$ en cada copia de $I$. En (2) cada índice del borde aporta $p_i/\delta$ en la diagonal y $-p_i/\delta$ en el término cruzado con $w$. Quedan los pares distintos, acotados por (3) como antes, y la constante. Por tanto
$$
        \sum_e\int_I(m_e-1/(2\delta))^2
                      \le u+\frac{2(2+\delta)}{4\delta^2}.
$$
La convexidad y Cauchy dan exactamente la misma cota para $A$. La conclusión de la sección 5 usa $P$ en lugar de $n$ y en ningún paso redondea. Así se obtiene la segunda línea de (1).

# A5 · Aproximación relativa para cualquier tamaño

[Objetivo exacto](../rutas/optimos.md) · [Patrones de A2](digitos.md) · [Cajas grandes](cajas.md) · [Implementación de referencia](../experiments/aproximacion.py)

Pongamos $f(A)=1-D(A)$ y $f_k^*=1-S_k=\inf_{|A|=k}f(A)$. Una cota aditiva para la densidad puede superar al fallo entero de un buen candidato. Aquí aproximamos **el fallo en términos relativos**.

**Teorema.** Dados $k\ge2$ y $b\ge0$ enteros, con $\varepsilon=2^{-b}$, se pueden producir $k$ exponentes distintos positivos tales que

$$
f_k^*\le f(A)\le (1+\varepsilon)f_k^*.
$$

Bastan $O(k(\log k+b))$ bits por exponente y $2^{O(k^2\log k+kb)}$ operaciones de bit deterministas. Con muestreo y verificación se obtiene la misma garantía en $2^{O(k^2\log k+b)}$ operaciones esperadas. Para $k=1$ basta entregar el exponente 1. Los costes son cotas teóricas. La búsqueda exacta de [casos pequeños](finalistas.md) es mucho más barata.

## 1. Cuánto cuesta juntar dos etiquetas

En el modelo de bloques de [A2](digitos.md#5-de-las-particiones-a-la-densidad) usemos cualquier familia de particiones con a lo sumo $p^2$ bloques en el primo impar $p$. Cada bloque se elimina con probabilidad $1/p^2$, se elige a lo sumo uno por primo y los primos actúan independientemente. Escribamos $F(S)$ para la probabilidad de eliminar todas las etiquetas de $S$. Podemos omitir primos si conservamos la reserva siguiente.

Tomamos como reserva los primeros $2k$ primos impares mayores que $k$, con último $L$, y ponemos $\alpha=k/(2L^2)$. Para $i\notin S$ y $|S|<k$,

$$
F(S\cup\{i\})\ge\alpha F(S).
\tag{1}
$$

En la reserva podemos separar $i$ como bloque individual. Hay capacidad y el refinamiento solo puede disminuir el lado izquierdo, dejando fijo el derecho. En el suceso de que se elimina todo $S$, fijemos el primer primo que elimina cada etiqueta de $S$. Hay a lo sumo $k-1$ primos designados, con posibles coincidencias. Al condicionar por una asignación de probabilidad positiva, las restricciones se imponen primo por primo. En cada primo de reserva no designado solo se prohíbe eliminar ciertas etiquetas de $S$. La opción individual de $i$ sigue disponible con probabilidad al menos $1/L^2$, independientemente en cada uno. La probabilidad de acertar al menos una vez es al menos $1-(1-1/L^2)^k\ge\alpha$ por los dos primeros términos de inclusión y exclusión. Sumamos sobre las asignaciones. Sirve también con $S$ vacío.

En particular $f_k^*\ge\alpha^k$. Otra cota es $k!/\prod_{p\in J}p^2$, con $J$ los primeros $k$ primos impares tales que $p^2>k$. Después de separar todas las etiquetas en esos primos hay $k!$ asignaciones disjuntas que ya garantizan el fallo. Sea $\lambda$ el máximo de ambas cotas.

Si en un primo $p>L$ juntamos dos bloques individuales $i,j$, el incremento exacto del fallo es

$$
p^{-2}\Pr(\text{sobreviven exactamente }i,j\text{ al omitir }p).
$$

Para verificarlo basta condicionar por los supervivientes de los demás primos. Si queda una sola de esas etiquetas la probabilidad sigue siendo $1/p^2$. Si quedan otras, el nuevo bloque no puede eliminarlas. Por (1) dos veces, la probabilidad de eliminar al resto omitiendo $p$ es a lo sumo $\alpha^{-2}$ veces la de eliminar a todos omitiendo $p$, que a su vez no supera el fallo de partida. El factor de deterioro es por tanto a lo sumo $1+\alpha^{-2}/p^2$. La misma reserva sirve tras cada modificación. Si todos los cambios son de este tipo en distintos primos $p>B>L$, el factor total es a lo sumo

$$
\exp\left(\alpha^{-2}\sum_{p\text{ cambiado}}p^{-2}\right)
\le \exp(\alpha^{-2}/B).
\tag{2}
$$

## 2. Un representante con colisiones adicionales aisladas

Sea $P$ un patrón cualquiera de A2. Para cada primo auxiliar $q\le k$ tomemos $h_q=1+\lfloor(k-2)/(q-1)\rfloor$ y $T=\prod_{q\le k}q^{h_q}$. Si $k$ es primo usamos $c_k(i)=i$, con etiquetas $0,\ldots,k-1$. Combinamos los códigos por el teorema chino en $0\le r_i<T$. Tenemos

$$
\gcd(r_j-r_i,T)=g_{ij},\qquad T\le (k!)^6,
$$

pues $h_q\le 3k/q\le6\lfloor k/q\rfloor$. La inyectividad da $v_q(g_{ij})<h_q$ en cada base.

Para $B=2^{2^s}\ge 2^{16}k^4$ y $H=B^{430k}$ elegiremos sucesivamente

$$
a_i=1+r_i+T y_i,\qquad 0\le y_i<H.
$$

Exigimos que ningún primo $k<q\le B$ divida diferencia alguna y que cada primo $q>B$ divida a lo sumo una diferencia entre parejas no ordenadas. Equivale a que los enteros $|a_j-a_i|/g_{ij}$ sean coprimos dos a dos y no tengan factores primos hasta $B$. La sección 3 prueba que nunca nos atascamos, sea cual sea la elección anterior válida.

En cada diferencia se conservan **exactamente** las valuaciones de $g_{ij}$ hasta $k$. Un periodo $d_p$ que divida una diferencia sin dividir su $g_{ij}$ contiene entonces un primo $q>B$. Como $d_p\mid p(p-1)$, también $p>B$. Ese $d_p$ no divide ningún $g$ y divide una sola diferencia. En ese primo la modificación consiste en juntar dos etiquetas individuales, exactamente la situación de (2). Hay finitos cambios porque $p^2$ divide algún $2^{|a_i-a_j|}-1$.

## 3. Criba elemental del siguiente exponente

En un paso, para cada primo $k<q\le B$ prohibimos $\nu_q\le k$ residuos de $y$ módulo $q$, los que repetirían un exponente anterior módulo $q$. Es posible porque $T$ es invertible. Escribamos $V=\prod_q(1-\nu_q/q)$. Demostraremos dos estimaciones para la fracción de $0\le y<H$.

- Al menos $V/4$ evita todas las prohibiciones.
- A lo sumo $3V/B$ las evita y cae en un residuo prefijado de un primo adicional $q>B$.

Dividimos los primos en bandas $B^{1/2^{j+1}}<q\le B^{1/2^j}$, $0\le j<s$, siempre con $q>k$. En cada banda la suma de $1/q$ es a lo sumo 4. En efecto, $\sum_{q\le X}(\log q)/q\le 2\log X$ para $X\ge2$ por $\lfloor X/q\rfloor\ge X/(2q)$ y el logaritmo de $\lfloor X\rfloor!$. Aplicamos la cota con el extremo superior $X$ y usamos $\log q>\frac12\log X$.

El producto local $V_j$ de cada banda es al menos $e^{-10k}$. Para $k<q\le2k$ basta el producto de $1-k/n$ sobre **todos** los enteros $k<n\le2k$, que vale $\binom{2k}k^{-1}\ge4^{-k}$. En el resto usamos $\log(1-k/q)\ge-2k/q$. Así $V\ge e^{-10ks}\ge B^{-20k}$.

Si $N_j$ cuenta los primos de la banda cuya prohibición se incumple, tomemos $r_j=64(k+j)$ y

$$
U_j=\sum_{i=0}^{r_j}(-1)^i\binom{N_j}i,\qquad
D_j=\binom{N_j}{r_j+1}.
$$

Por Bonferroni, $0\le1_{N_j=0}\le U_j$ y la diferencia es a lo sumo $D_j$. Al multiplicar y restar por pasos, el indicador de éxito queda entre

$$
W=\prod_j U_j-\sum_j D_j\prod_{\ell\ne j}U_\ell
\quad\text{y}\quad \prod_j U_j.
$$

Bajo residuos uniformes independientes módulo todos esos primos,

$$
\mathbb E D_j\le\frac{(4k)^{r_j+1}}{(r_j+1)!}
\le\left(\frac{4ek}{r_j+1}\right)^{r_j+1}
\le 4^{-64(k+j)}.
$$

Luego $\sum_j\mathbb E D_j/V_j\le1/4$. Por independencia de bandas, $\mathbb E\prod U_j\le V e^{1/4}<2V$ y $\mathbb E W\ge V/2$.

Cada sumando al expandir cualquiera de las dos cotas corresponde a un entero libre de cuadrados $d$ con coeficiente de valor absoluto 1. En los términos con $D_j$ la única banda que supera su nivel identifica a $j$. Por construcción

$$
d\le B^{\sum_{j\ge0}(64(k+j)+1)2^{-j}}
=B^{128k+130}\le B^{200k}=:D.
$$

El sumando selecciona a lo sumo $d$ residuos módulo $d$. La diferencia entre su media real y la independiente es a lo sumo $d/H$. Al imponer además un residuo módulo $q>B$ hay el mismo número de residuos módulo $dq$ por el teorema chino, con el mismo error. El error total no supera $D^2/H=B^{-30k}\le V/B$. Resultan las dos estimaciones, pues con la restricción adicional la media independiente de la cota superior es a lo sumo $2V/q$.

Cada diferencia anterior es menor que $TH\le B^{436k}$, así que entre todas aparecen a lo sumo $218k^3$ primos $q>B$. Por cada uno evitamos los residuos de los exponentes anteriores, a lo sumo $k$. Si el mismo primo dividiese dos diferencias que usan el nuevo exponente, dividiría también una diferencia anterior. El coste adicional es a lo sumo $654k^4 V/B<V/8$. Quedan al menos $HV/8$ elecciones.

## 4. Algoritmo y coste

1. Tomar el menor $B=2^{2^s}$ con $B\ge\max(2^{16}k^4,L+1,4\alpha^{-2}/\varepsilon)$. Entonces $\log B=O(\log k+b)$, pues $L=O(k\log(2k))$ por el teorema de los números primos.
2. Enumerar los patrones de A2 y minimizar el fallo racional al cribar solo por los primos impares $p\le Y=\lceil4k/(\varepsilon\lambda)\rceil$. Hay a lo sumo $T^k\le(k!)^{6k}$ patrones. El denominador común es $\prod_{3\le p\le Y}p^2$ sobre primos. Por [A3](comparador.md) basta propagar las uniones de etiquetas eliminadas, a lo sumo $2^k$ estados, calculando cada colisión por exponenciación modular con $g_{ij}$. Se pueden comparar numeradores enteros, incluso en los empates.
3. Levantar un minimizador $P$ como en la sección 2 y devolver la lista. Su fallo cumple

$$
f(A)\le e^{\varepsilon/4}f(P)
\le e^{\varepsilon/4}(f_k^*+k/Y)
\le (1+\varepsilon) f_k^* .
$$

La segunda desigualdad usa que omitir primos solo disminuye el fallo y que la probabilidad de que afecten a alguna etiqueta es a lo sumo $k/Y$. La tercera usa $\lambda\le f_k^*$ y $e^{\varepsilon/4}\le1+\varepsilon/2$ para $0\le\varepsilon\le1$.

El coste por patrón es $2^k$ por un polinomio en $Y,k,\log T$ con denominadores de $O(Y\log Y)$ bits. Como $\log Y=O(k\log k+b)$, la segunda etapa requiere $2^{O(k^2\log k+b)}$ operaciones de bit. Para cada $y$ basta dividir por los primos hasta $B$ y comprobar los máximos comunes divisores entre cocientes. No se factoriza la parte grande. Explorar $H$ posiciones en cada paso cuesta $2^{O(k(\log k+b))}$ operaciones y $\log(TH)=O(k(\log k+b))$.

También se puede probar con $y$ uniformes independientes hasta verificar las condiciones. Por la sección 3 bastan en esperanza $8/V\le8e^{10ks}$ intentos por paso. Como $s=O(\log(2+\log B))$ y $k\log(2+b)\ll k\log k+b$, se obtiene el coste esperado indicado. La validez de la lista nunca depende del azar.

**Límite.** Hacer tender $\varepsilon$ a cero cambia tanto el patrón como el representante. Incluso si el patrón se estabiliza, el teorema permite colisiones nuevas cada vez más lejanas. No decide si se puede evitar la última de ellas.

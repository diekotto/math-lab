# A5 · Qué patrones admiten muchos representantes enteros

[Objetivo](../rutas/optimos.md) · [Dígitos de A2](digitos.md) · [Comparación](decision.md)

Una lista de tamaño $k$ es **óptima** si alcanza el supremo $S_k$ de la densidad relativa entre impares. Para contar listas tomamos tuplas etiquetadas en $[1,N]^k$ y dividimos por $N^k$. Las coordenadas repetidas no cuentan como listas válidas. Escribimos $u_k(N)$ para la proporción de óptimas. Esta proporción es distinta de la densidad $D$ que se maximiza.

**Teorema.** Son equivalentes las afirmaciones siguientes.

1. Para tamaños $k$ arbitrariamente grandes se cumple $\limsup_{N\to\infty}u_k(N)>0$.
2. Para todo $k$, toda tabla de A2 admite una proporción superior positiva de listas que reproducen sus particiones en todos los periodos $d_p=\operatorname{ord}_{p^2}(2)$.
3. Para cada $m\ge1$ los índices $n\ge1$ para los que el número
   $R_m(n)=(2^{mn}-1)/(2^m-1)$ es libre de cuadrados tienen densidad logarítmica positiva.

En 1 y 2 la proporción superior se puede sustituir por la media logarítmica de las proporciones. La condición 3 para $m=1$ ya exige densidad logarítmica positiva de los índices de Mersenne libres de cuadrados. No damos por probada esa condición. La negación de 1 permite óptimos aislados. Para A5 basta encontrar uno para cada $k$ y certificar la comparación.

## 1. Un conjunto de múltiplos por pareja

Usamos $p$ para los primos impares de la criba. Para una pareja de etiquetas distintas el [entero $g=g_{ij}$ de A2](digitos.md#4-qué-módulos-pueden-juntar-etiquetas) satisface

$$
i\sim_{P,d}j\quad\Longleftrightarrow\quad d\mid g.
$$

Basta imponer las equivalencias de la derecha para $d=d_p$. Sea

$$
L(g)=\operatorname{mcm}\{d_p:d_p\mid g\},\qquad
B_m=\left\{\frac{d_p}{\gcd(d_p,m)}:d_p\nmid m\right\}.
$$

El mínimo común múltiplo vacío es 1. Los periodos que dividen a $g$ son finitos porque $p^2\mid 2^g-1$. Para una diferencia positiva $x$ tenemos el criterio exacto

$$
(\forall p,\ d_p\mid x\ \Longleftrightarrow\ d_p\mid g)
\quad\Longleftrightarrow\quad
x=L(g)n,\quad n\notin\mathcal M(B_{L(g)}),
$$

donde $\mathcal M(B)$ es el conjunto de múltiplos positivos de elementos de $B$. En efecto, $L(g)\mid g$, y para cualquier $m$ vale $d\mid mn\iff d/\gcd(d,m)\mid n$. Es necesario que todas las diferencias procedan de **una misma** lista.

Hay una condición suficiente más fuerte, $x=gn$ con $n\notin\mathcal M(B_g)$. En una lista óptima se cumple para alguna tabla ganadora. En efecto, usamos la tabla que [refina la lista en todos los módulos](digitos.md#2-refinamiento-simultáneo). Al tomar $d=g$ obtenemos $g\mid x$. En los periodos de la criba no puede separar ninguna pareja antes junta, pues [eso mejoraría estrictamente la densidad](digitos.md#6-cuándo-se-alcanza-el-supremo).

## 2. Qué quiere decir que queden suficientes diferencias

Para cualquier $B\subseteq\{2,3,\ldots\}$ ponemos

$$
\delta(B)=\sup_{F\subseteq B,\ F\ \mathrm{finito}}d(\mathcal M(F)).
$$

Cada término se cuenta en un periodo. Por el teorema de Davenport y Erdős, en la [formulación de Keller, (1)](https://arxiv.org/pdf/1802.08309#page=2), este supremo es la densidad logarítmica de $\mathcal M(B)$, es decir, el límite de $\sum_{n\le X,\ n\in\mathcal M(B)}1/n$ dividido por $H_X=\sum_{n\le X}1/n$. Llamaremos **admisible** a $m$ si $\delta(B_m)<1$.

Utilizamos tres propiedades.

- Añadir o quitar finitos enteros mayores que uno en $B$ no altera la condición $\delta(B)<1$. En cada periodo finito, evitar los múltiplos se hace más probable al imponer que el entero sea coprimo con un producto fijo de primos. Por el teorema chino se pueden generar independientemente las valuaciones en los primos del periodo. Sustituir algunas por cero solo puede quitar divisores. Por tanto la proporción que evita $B$ y es coprima con $C$ es al menos $(1-\delta(B))\prod_{q\mid C}(1-1/q)$, con $q$ primo, pasando al límite en los periodos finitos.
- Si $r\mid m$ y $m$ es admisible, $r$ también lo es. Para $d_p\nmid m$, el cociente correspondiente a $m$ divide al de $r$. Los periodos que dividen a $m$ solo aportan un conjunto finito de excepciones.
- Si $\delta(B)<1$ y $B^{>z}$ conserva los $b\in B$ sin factores primos $\le z$, entonces $\delta(B^{>z})\to0$. Fijamos $F\subset B$ finito y $z$ mayor que todos sus factores primos. Por independencia entre módulos coprimos,
  $1-\delta(B)\le(1-\delta(F))(1-\delta(B^{>z}))$.
  Tomamos $F$ con $\delta(F)$ tan próximo como queramos a $\delta(B)$. Es la dirección que usamos de la dicotomía de [Keller, teorema 1](https://arxiv.org/pdf/1802.08309#page=2). Aquí se eliminan los múltiplos con **algún factor pequeño**, no solo los módulos pequeños.

Para $p\nmid 2^m-1$, la condición $p^2\mid R_m(n)$ equivale a $d_p/\gcd(d_p,m)\mid n$. Para $p\mid 2^m-1$ equivale a $p^2\mid n$. En efecto, escribiendo $b=2^m-1$, se tiene

$$
R_m(n)\equiv n+\binom n2 b
          \equiv n\left(1+(n-1)b/2\right)\pmod {p^2}
$$

con 2 invertible y el paréntesis una unidad. El número $R_m(n)$ es impar. Por la primera propiedad, los índices libres de cuadrados tienen densidad logarítmica positiva si y solo si $m$ es admisible.

## 3. Pasar de residuos a listas enteras

Para cada pareja fijamos un divisor exigido $g_{ij}$ y pedimos que $x=|a_i-a_j|$ sea positivo, múltiplo de $g_{ij}$ y no divisible por ningún $d_p\nmid g_{ij}$. Sea $v(N)$ la proporción de tuplas válidas en $[1,N]^k$. Sea $\rho_Y$ la fracción de tuplas de residuos que cumplen las divisibilidades exigidas y las prohibiciones hasta $p\le Y$, con módulo común múltiplo de todos los $g_{ij}$ y de esos periodos. Podemos permitir diferencias nulas en el cálculo periódico. Su contribución en las cajas es a lo sumo $\binom{k}{2}/N$. Entonces

$$
\lim_{X\to\infty}\frac1{H_X}\sum_{N\le X}\frac{v(N)}N
=\lim_{Y\to\infty}\rho_Y=\inf_Y\rho_Y.
$$

En un corte fijo la proporción converge a $\rho_Y$ por periodicidad. Para acotar el error de una pareja, sean $E=\{d_p:d_p\nmid g_{ij}\}$ y $E_Y$ el subconjunto del corte. Una diferencia positiva que viola por primera vez la condición tras el corte pertenece a $W=\mathcal M(E)\setminus\mathcal M(E_Y)$. Cada diferencia tiene a lo sumo $2N$ representaciones ordenadas. Su coste medio total queda acotado por

$$
\frac{2}{H_X}\sum_{n\le X,\ n\in W}\sum_{N=n}^X\frac1{N^2}
\le\frac4{H_X}\sum_{n\le X,\ n\in W}\frac1n.
$$

Al tomar primero $X\to\infty$ el extremo derecho tiende a $4(\delta(E)-\delta(E_Y))$, que tiende a cero con $Y$. Sumamos sobre las parejas. Para uniones finitas de familias de este tipo vale la misma prueba, sumando los errores. Además $\limsup v(N)\le\inf_Y\rho_Y$ por las cotas periódicas. Como la media alcanza ese valor, **la proporción superior es igual a la media**. No hemos supuesto que exista densidad natural.

## 4. El criterio simultáneo para una tabla

**Proposición.** Para los $g_{ij}$ de una tabla de A2, la proporción superior de la sección 3 es positiva si y solo si todos los $g_{ij}$ son admisibles.

Si algún $g$ falla, en los múltiplos de $g$ la fracción que evita las prohibiciones del corte se aproxima a cero por la definición de $\delta(B_g)$. Una diferencia de residuos uniformes independientes es uniforme, así que una sola pareja basta para forzar $\inf_Y\rho_Y=0$.

Supongamos admisibles todos los $g_{ij}$. Tomamos $z\ge k$ mayor que sus factores primos y tal que

$$
\sum_{i<j}\delta(B_{g_{ij}}^{>z})<1/2.
$$

Para cada primo $q\le z$ fijamos los códigos $c_q(i)$ de la tabla módulo $q^{e_q}$ con $e_q=1+\max_{i<j}v_q(g_{ij})$. Para $q\ge k$ se usa $i$. Las diferencias tienen exactamente las valuaciones prescritas en todos estos primos. El caso $k=1$ es inmediato. Sea $T$ el producto de las potencias fijadas.

En **cualquier** corte finito ampliamos el módulo para incluir $T$ y condicionamos todas las etiquetas a estos residuos, lo cual cuesta el mismo factor $T^{-k}$. Para cada pareja, el cociente de la diferencia por $g$ es coprimo con todos los primos hasta $z$. Solo quedan prohibiciones de $B_g^{>z}$. Fuera de esos primos, la diferencia de residuos independientes sigue siendo uniforme y dividir por $g$ es invertir una unidad. Por tanto, en cada pareja la probabilidad condicional de alguna prohibición del corte está acotada por $\delta(B_g^{>z})$. La cota de la unión da

$$
\rho_Y\ge \tfrac12 T^{-k}\qquad\text{para todo }Y.
$$

No se requiere independencia entre diferencias que comparten etiquetas. La sección 3 permite pasar de esta cota para residuos a listas enteras. Hay infinitas listas de la tabla y se encuentra una por búsqueda en cajas crecientes, comprobando cada diferencia por los divisores cuadrados de $2^x-1$ y $2^g-1$. El algoritmo no necesita conocer $z$.

## 5. Qué implica para los ganadores

Por la sección 1 el conjunto de listas óptimas es la **unión finita**, sobre las tablas ganadoras de A2, de las familias de la sección 3. Una familia de proporción superior positiva basta y, si todas tienen proporción superior cero, la unión también. Por tanto

$$
\limsup u_k(N)>0\quad\Longleftrightarrow\quad
\text{alguna tabla ganadora tiene todos sus }g_{ij}\text{ admisibles}.
$$

Si todo $m$ es admisible, la sección 4 se aplica a cada tabla. Esto da 3 ⇒ 2 ⇒ 1 del teorema inicial. Para el segundo paso basta elegir una tabla ganadora. La afirmación sobre la media para las particiones sin exigir $g\mid x$ se sigue aplicando la sección 3 con $L(g)$ en lugar de $g$, pues los periodos que dividen a ambos son los mismos.

En sentido contrario, si falla la condición para $m$, tomemos $k>m$. Cualquier tabla de A2 tiene a lo sumo $m$ clases módulo $m$, por el teorema chino. Hay una pareja con $m\mid g_{ij}$, por lo que también falla su admisibilidad. Así **todos los tamaños mayores que $m$ tienen proporción superior cero de óptimos**. Esto prueba 1 ⇒ 3, sin afirmar que falte un óptimo en ninguno de ellos.

## 6. Dos condiciones aritméticas

Una condición suficiente para 3 es

$$
\sum_{p\ \mathrm{impar}}\frac1{d_p}<\infty.
$$

En efecto, $1/(d_p/\gcd(d_p,m))\le m/d_p$. Una cola de suma menor que uno deja una proporción positiva por la unión. Añadir los términos restantes conserva la positividad por la sección 2. Para un tamaño concreto basta la admisibilidad de $M_k$ de A2, pues cada $g_{ij}$ lo divide.

Escribamos $t_p=\operatorname{ord}_p(2)$. Se tiene $t_p\mid p-1$ y $d_p=t_p$ o $p t_p$, al desarrollar $(2^{t_p})^p$ módulo $p^2$. El primer caso equivale a $2^{p-1}\equiv1\bmod p^2$ y define los primos de Wieferich en base 2. En los demás $t_p\ge\log_2(p+1)$ y $\sum_p1/(p\log p)$ converge. Por ejemplo, el producto de los primos entre $2^j$ y $2^{j+1}$ divide $\binom{2^{j+1}}{2^j}<4^{2^j}$, lo que da una contribución $O(1/j^2)$ por franja. Solo queda como hipótesis la suma sobre los de Wieferich. [Granville y Soundararajan, lema 1](https://dms.umontreal.ca/~andrew/PDF/wieferich.pdf#page=6) la obtienen bajo su conjetura 3.

También se puede prescindir de la convergencia de la suma sobre los de Wieferich si sus cocientes forman un conjunto que no sea de Behrend para cada $m$. En efecto, en $B_m^{>z}$ la contribución de los demás tiende a cero por convergencia y la de Wieferich tiende a cero por la sección 2. Para un $z$ fijo suficientemente grande queda una fracción positiva. Exigir además coprimalidad con los primos hasta $z$ la multiplica por un factor positivo y evita las prohibiciones restantes.

## 7. Un límite del argumento que intenta realizar todo

Para cada $k\ge3$ se puede tomar una tabla de A2 que deje la etiqueta cero separada de todas las demás en todos los módulos $d>1$. En cada base $q<k$ se asigna a cero el código cero y a las demás códigos distintos no divisibles por $q$. Hay $(q-1)q^{h_q-1}\ge k-1$ tales códigos, ya que $q^{h_q-1}\ge h_q$ y $(q-1)h_q\ge k-1$. Para $q\ge k$ se usa la etiqueta misma.

Entonces $g_{0j}=1$ y **realizar las particiones efectivas** exige que cada $2^{|a_0-a_j|}-1$ sea libre de cuadrados. Una misma diferencia positiva se usa a lo sumo dos veces. Realizar estas tablas para tamaños arbitrariamente grandes implicaría infinitos índices de Mersenne libres de cuadrados, incluso sin pedir proporción positiva. El argumento se conserva al refinar la tabla hasta que ya no se puedan separar más etiquetas. No se ha probado que una tabla ganadora tenga esta forma.

## 8. Una consecuencia para la escasez de los propios óptimos

La medida positiva de la cabecera se puede debilitar para deducir **existencia** para todos los tamaños. Esta vez solo se cuentan listas óptimas. Para un entero $m$ sean $\mathcal E_m$ los primos $\ell$ con algún $d_p\mid m\ell$ que no divide a $m$, y

$$
\beta_m=\liminf_{Y\to\infty}
\frac{1}{\log\log Y}\sum_{\substack{\ell\le Y\\ \ell\in\mathcal E_m}}\frac1\ell.
$$

**Proposición.** Para $k,m$ fijos escribimos $k=am+b$, $0\le b<m$, y $t_{k,m}=m\binom a2+ab$. Entonces, para todo $\epsilon>0$,

$$
u_k(X)\ll_{k,m,\epsilon}(\log X)^{-t_{k,m}\beta_m+\epsilon}.
\tag{5}
$$

En particular, si para tamaños $k$ arbitrariamente grandes existe $\alpha_k=o(k^2)$ tal que $u_k(X)\ge(\log X)^{-\alpha_k}$ para $X$ arbitrariamente grandes, **se realizan todas las tablas de A2 para todo tamaño** y en particular existen listas óptimas para todo tamaño. No se presupone que los óptimos sean típicos, ni siquiera que las proporciones no tiendan a cero.

**Prueba de (5).** Fijamos los residuos de las $k$ etiquetas módulo $m$. El número $t$ de parejas en una misma clase es al menos $t_{k,m}$ por equilibrado. Para cada primo $\ell>\max(m,k)$ de $\mathcal E_m$ ninguna de esas parejas puede coincidir módulo $\ell$ en una lista óptima. En efecto la diferencia sería múltiplo de $m\ell$, con un periodo efectivo divisible por $\ell$. Ese periodo no divide a $M_k$ y el refinamiento de A2 separaría estrictamente la pareja.

Basta cribar en la caja completa por las $t$ parejas fijadas, incluso olvidando los residuos que las definieron. Para un primo $\ell$ la fracción de tuplas prohibidas en su periodo es

$$
w_\ell=1-\prod_{i=1}^{m}\prod_{j=0}^{k_i-1}(1-j/\ell)
      =t/\ell+O_k(1/\ell^2),
$$

donde $k_i$ son los tamaños de las clases. Por el teorema chino la fracción prohibida simultáneamente por todos los primos de un subconjunto de producto $d$ es el producto de los $w_\ell$ en un periodo. En la caja de lado $X$ hay un error absoluto a lo sumo $kd/X$ en esa proporción, por separar en cada coordenada el último periodo incompleto.

Damos el detalle de la truncación para no suponer independencia en la caja. Tomamos $r$ par del orden de $C_k\log\log X$ y $Y=X^{1/(4r)}$. Usamos inclusión y exclusión hasta $r$ para los primos indicados hasta $Y$. Es una cota superior por Bonferroni. Como $d\le X^{1/4}$ y cada producto identifica un subconjunto, la suma de errores de caja es $O_k(X^{-1/2})$. La diferencia entre la cota periódica truncada y el producto completo $\prod(1-w_\ell)$ es a lo sumo

$$
\frac{(\sum w_\ell)^{r+1}}{(r+1)!}
\le\left(\frac{e\sum w_\ell}{r+1}\right)^{r+1}.
$$

Por el teorema de los números primos y sumación parcial $\sum w_\ell=O_k(\log\log X)$, así que eligiendo $C_k$ suficientemente grande ese error es menor que $(\log X)^{-k^2-1}$. El producto es a lo sumo $\exp(-\sum w_\ell)$. Como $\log\log Y\sim\log\log X$, la definición de $\beta_m$ da (5), incluyendo el coste constante de sumar sobre las clases iniciales.

**Consecuencias.** Como $t_{k,m}/k^2\to1/(2m)$ para $m$ fijo, la condición sobre $\alpha_k$ obliga a que $\beta_m=0$ para cada $m$. En cualquier tabla tomamos $m$ igual al mínimo común múltiplo de sus $g_{ij}$. Entonces $\mathcal E_{g_{ij}}\subseteq\mathcal E_m$ salvo excepciones finitas. La [construcción con cocientes primos](cocientes-primos.md) realiza la tabla.

Más aún, por la [disyuntiva de las escalas](escalas.md#1-resultado), **si falla la existencia para un solo tamaño**, hay algún $m$ fijo con $\beta_m\ge1/2$. En la primera alternativa basta tomar una fracción de malos superior a $3/4$, y en la segunda basta la mitad de las clases por el teorema de los números primos en progresiones y sumación parcial. En ese caso hay una constante $c>0$ tal que, para cada $k$ suficientemente grande y todo $X$ suficientemente grande según $k$,

$$
u_k(X)\le (\log X)^{-c k^2}.
$$

Esta conclusión sigue permitiendo óptimos aislados para esos tamaños. La proposición no resuelve la comparación de densidades empatadas.

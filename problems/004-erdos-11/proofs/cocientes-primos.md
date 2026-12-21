# A5 · Realizar una tabla con cocientes primos

[Realización con frecuencia positiva](realizacion.md) · [Objetivo de A5](../rutas/optimos.md) · [Fuentes](../literature.md)

Esta vía busca una lista aunque las listas buscadas sean escasas. Separa un resultado incondicional sobre formas lineales de la hipótesis que falta sobre los índices de Mersenne.

Para $m\ge1$ sea

$$
\mathcal E_m=\{\ell\ \text{primo}: \exists p\ \text{primo impar},\
d_p\mid m\ell,\ d_p\nmid m\},
\qquad d_p=\operatorname{ord}_{p^2}(2).
$$

Son los elementos primos del conjunto $B_m$ de la [primera vía](realizacion.md#1-un-conjunto-de-múltiplos-por-pareja). Salvo finitas excepciones son los primos $\ell$ para los que $(2^{m\ell}-1)/(2^m-1)$ tiene algún divisor cuadrado primo.

**Teorema.** Sean $k\ge2$ y $P$ una tabla de A2. Escribamos $s=\binom k2$ y $M=\operatorname{mcm}_{i<j}g_{ij}$. Si

$$
\liminf_{X\to\infty}\frac1{\log\log X}
\sum_{i<j}\ \sum_{\substack{\ell\le X\\\ell\in\mathcal E_{g_{ij}}}}\frac1\ell<1,
\tag{1}
$$

entonces hay listas de exponentes positivos con todas las diferencias $a_j-a_i=g_{ij}\ell_{ij}$ para $i<j$, donde los $\ell_{ij}$ son primos arbitrariamente grandes y ninguna pareja tiene una colisión adicional. En particular se realizan las particiones de $P$ para todos los $d_p$. Basta que el límite inferior correspondiente a $\mathcal E_M$ sea menor que $1/s$. También sirve $M_k$ de A2 en lugar de $M$.

**Otra condición suficiente.** Basta que el número $W(x)$ de primos de Wieferich en base 2 hasta $x$ satisfaga

$$
\liminf_{x\to\infty}\frac{W(x)\log\log x}{\log x}=0.
\tag{2}
$$

La condición (2) sirve simultáneamente para todo tamaño. Ninguna de las dos condiciones se presupone demostrada.

## 1. Qué primos pueden estropear la construcción

Para $\ell>M$ y $g\mid M$, si $d_p\mid g\ell$ pero $d_p\nmid g$, entonces $d_p=b\ell$ con $b\mid g$ y $d_p\nmid M$. Por tanto $\mathcal E_g$ está contenido en $\mathcal E_M$ salvo finitas excepciones. El mismo argumento sirve para cualquier múltiplo fijo de $M$.

Si $p$ no es de Wieferich, $d_p=p\operatorname{ord}_p(2)$. Para $\ell\in\mathcal E_M$ y $\ell>M$ ese $p$ divide a $M$ o es $\ell$. El primer caso solo da finitas posibilidades. En el segundo, $\operatorname{ord}_\ell(2)\mid M$ y $\ell\mid 2^M-1$. Así, para $\ell$ suficientemente grande, cada primo malo obliga a un primo de Wieferich de orden $b\ell$ con $b\mid M$ y

$$
p^2\le 2^{M\ell}-1.
$$

Distintos $\ell>M$ exigen distintos $p$, pues $\ell$ es el mayor factor primo de $d_p$.

## 2. Un sistema de formas de complejidad a lo sumo uno

Fijamos $P$. Para cada primo auxiliar $q\le k$ sea $e_q=1+\max_{i<j}v_q(g_{ij})$ y sea $T=\prod_{q\le k}q^{e_q}$. Los códigos de A2, combinados por el teorema chino, dan $0\le r_i<T$ con $\gcd(r_j-r_i,T)=g_{ij}$. Las mismas igualdades valen si multiplicamos todos los códigos por una unidad $\lambda$ módulo $T$ y volvemos a elegir representantes $r_i(\lambda)$ entre 0 y $T-1$.

Para $i=0,\ldots,k-1$ y un parámetro real $N$ grande tomamos enteros $t_i\in[(2i+1)N,(2i+2)N)$ y ponemos $a_i=r_i(\lambda)+Tt_i$. A cada arista $e=ij$, $i<j$, asociamos

$$
\psi_e=\frac{a_j-a_i}{g_{ij}}=H_e(t_j-t_i)+c_e,\qquad
H_e=T/g_{ij},\quad c_e=(r_j(\lambda)-r_i(\lambda))/g_{ij}.
$$

Son formas enteras de tamaño comparable con $N$, con coeficientes fijos y $\gcd(c_e,H_e)=1$. **Todo primo que divide a $T$ divide a cada $H_e$** por el nivel adicional de cada base.

Aplicamos [Green y Tao, *Linear equations in primes*, corolario 1.7 y (1.8)](https://arxiv.org/pdf/math/0606088#page=10). Para una arista $ij$ separamos las otras en las que no usan $i$ y las que sí lo usan. Estas últimas no usan $j$. El coeficiente que falta en cada clase impide generar la forma de $ij$ en su espacio afín. Esto prueba complejidad a lo sumo uno para cualquier grafo simple de estas formas, como en el ejemplo 4 de la página 8. El resultado que necesitamos es incondicional.

Para $q\mid T$ todas las formas son unidades módulo $q$. Para $q\nmid T$ basta elegir los $a_i$ distintos módulo $q$, posible porque $q>k$. Las cajas son convexas y todas las formas son positivas. Los factores locales $\beta_q$ son la probabilidad de que ninguna forma se anule módulo $q$, dividida por $(1-1/q)^s$. El producto converge a una constante positiva por la independencia lineal de cada par de partes lineales, que da $\beta_q=1+O_k(q^{-2})$ para $q\nmid T$.

Por tanto el número $A$ de tuplas que dan **todos** los cocientes primos es

$$
A\sim C\,N^k/(\log N)^s,\qquad C=\prod_q\beta_q>0.
$$

Esto ya prueba sin hipótesis que se pueden imponer cocientes primos arbitrariamente grandes. Las colisiones nuevas por primos de Wieferich son el único obstáculo que deja esta construcción.

## 3. Cuánto pesa una arista en las soluciones

No basta con contar los valores prohibidos de una arista. Podrían concentrar muchas más extensiones que los demás valores.

Fijamos $e=ij$. Hay $B\sim C_e N^2/\log N$ pares de extremos para los que $\psi_e$ es primo, donde $C_e=H_e/\varphi(H_e)$ por los factores locales para una sola arista. Sea $f(u)$ el número de extensiones de cada par de extremos $u$ a soluciones del sistema completo. Tenemos $\sum_u f(u)=A$. Para calcular $\sum_u f(u)^2$ pegamos dos copias del grafo a lo largo de la arista $e$, compartiendo ambos extremos y contando la arista solo una vez. Son $2k-2$ variables y $2s-1$ formas. Sigue siendo un grafo simple. No se prohíben coincidencias entre vértices no adyacentes de copias distintas.

Su constante local en $q$ es $\beta_q^2/\beta_{q,e}$, donde $\beta_{q,e}$ es el factor para la arista sola. Para $q\mid T$ se lee directamente de los exponentes de $1-1/q$. Para $q\nmid T$, condicionados dos colores distintos en los extremos, el número de extensiones a una coloración propia es independiente de cuáles sean, por simetría de los $q$ colores. Las dos copias se completan independientemente. Es posible hacerlo, incluso si $q<2k-2$, porque no hay aristas entre los vértices libres de las dos copias. Al multiplicar,

$$
\sum_u f(u)^2\sim\frac{C^2}{C_e}\frac{N^{2k-2}}{(\log N)^{2s-1}}
\sim A^2/B.
$$

Por Cauchy y Schwarz,

$$
\sum_u\left|\frac{f(u)}A-\frac1B\right|
\le\sqrt{\frac{B\sum_u f(u)^2}{A^2}-1}=o(1).
$$

Así, elegir una solución uniforme proyecta sobre cualquier arista la distribución uniforme de sus extremos con cociente primo, con error $o(1)$ para cualquier conjunto de valores prohibidos. Las constantes y los errores se pueden tomar uniformes entre las finitas unidades $\lambda$.

## 4. Quitar el sesgo de las progresiones

Elegimos primero $\lambda$ uniformemente entre las unidades módulo $T$, y luego una solución uniforme para esa $\lambda$. Para una arista $e=ij$ ponemos $w_e(v)=\max(0,1-|v-2(j-i)|)$. Es una función triangular de integral 1, con soporte compacto dentro de los reales positivos.

Para cada primo $\ell\equiv c_e\bmod H_e$ hay $Nw_e((\ell-c_e)/(H_eN))+O(1)$ pares de extremos con ese cociente, por intersección de los dos intervalos desplazados. Cambiar el argumento a $\ell/(H_eN)$ cuesta $O(1)$ en el recuento por primo. Solo intervienen $O(N)$ enteros. Al dividir por $B$ el error total tiende a cero.

La clase de $c_e$ es la inicial multiplicada por $\lambda$ módulo $H_e$. Recorre uniformemente las $\varphi(H_e)$ unidades, pues $H_e\mid T$ y la reducción entre los grupos de unidades es sobreyectiva por el teorema chino. Los primos que dividen a $H_e$ ya quedan fuera del soporte para $N$ grande. Usando la sección 3 y $C_e=H_e/\varphi(H_e)$, la probabilidad de que el primo de esta arista pertenezca a cualquier conjunto $E$ resulta

$$
P_{e,N}(E)=\frac{\log N}{H_eN}\sum_{\ell\in E}
w_e\!\left(\frac{\ell}{H_eN}\right)+o(1).
$$

## 5. Conclusión

Si no hubiera soluciones sin nuevas colisiones con todos los cocientes arbitrariamente grandes, para todo $N$ suficientemente grande sería $1\le\sum_e P_{e,N}(\mathcal E_{g_e})$. Integramos entre $N_0>1$ y $X$ con peso $dN/(N\log N)$. El error integrado es $o(\log\log X)$. Cada primo aporta a lo sumo

$$
\int_{N_0}^X w_e\!\left(\frac{\ell}{H_eN}\right)\frac{dN}{H_eN^2}
\le\frac1\ell\int_0^\infty w_e(v)\,dv=\frac1\ell .
$$

Solo aparecen primos hasta $C'X$ para una constante fija $C'$. Se sigue que
$\sum_e\sum_{\ell\le C'X,\ \ell\in\mathcal E_{g_e}}1/\ell\ge (1-o(1))\log\log X$.
Al renombrar $C'X$ obtenemos la contradicción con (1).

Además, sin integrar, $0\le w_e\le1$ implica que para todo $N$ grande se necesitarían al menos $cN/\log N$ primos distintos de $\mathcal E_M$ hasta $C'N$, para alguna constante $c>0$. Por la sección 1 se necesitarían tantos primos distintos de Wieferich hasta $2^{MC'N/2}$. Poniendo $N=2\log_2(x)/(MC')$ se contradice (2).

La [condición de frecuencia positiva](realizacion.md#4-el-criterio-simultáneo-para-una-tabla) para los $g$ también implica (1). En efecto, evitar todos los múltiplos de los primos $\ell\in\mathcal E_g$ tiene proporción en los cortes $\prod_\ell(1-1/\ell)$, que debe permanecer positiva. Así $\sum_{\ell\in\mathcal E_g}1/\ell$ converge. La prueba por formas lineales permite incluso algunas sumas divergentes. No establece si hay divergencia en la criba real.

## 6. Una condición necesaria para realizar todas las tablas

**Proposición.** Si para tamaños arbitrariamente grandes se pueden realizar todas las tablas de A2 en los periodos efectivos, entonces **para cada entero fijo $m\ge1$ hay infinitos primos $\ell$ con $R_m(\ell)=(2^{m\ell}-1)/(2^m-1)$ libre de cuadrados**. Basta pedir las tablas que ya no se pueden refinar en las bases auxiliares. No se exige que haya una proporción positiva de representantes.

La clave es tener dos centros. Usamos el [teorema 1.1 de Beukers y Schlickewei](https://webspace.science.uu.nl/~beuke106/s-units.pdf#page=1). En un subgrupo de $(\mathbb C^\times)^2$ de rango $r$ hay a lo sumo $2^{8r+8}$ soluciones de $x+y=1$. El teorema vale incluso en su clausura por raíces.

**Lema para cualquier tabla.** Fijemos $m$ y un entero $z\ge2$. En una realización, sean $a,b$ dos exponentes distintos. Contemos los otros exponentes $c$ para los que las dos diferencias con $a,b$ son múltiplos de $m$ y los dos $g$ correspondientes solo tienen factores primos $\le z$. Sea $S$ el conjunto de primos $\le z$ junto con todos los primos fuera de $\mathcal E_m$. Si $S$ es finito, el recuento es a lo sumo

$$
2^{16|S|+16}.
$$

En efecto, si un primo $\ell>z$ de $\mathcal E_m$ divide $(c-a)/m$, entonces algún $d_p\mid m\ell$ que no divide a $m$ divide a $c-a$. Ese periodo es múltiplo de $\ell$. La realización obliga a que divida a $g_{ac}$, imposible. Lo mismo vale en $b$. Por tanto $(c-a)/m$ y $(b-c)/m$ son enteros con signo y con todos sus factores primos en $S$. Los pares

$$
(x,y)=\left(\frac{c-a}{b-a},\frac{b-c}{b-a}\right)
$$

son soluciones distintas de $x+y=1$. Están en el grupo generado por $(q,1),(1,q)$ para $q\in S$, los signos y el único generador adicional $(m/(b-a),m/(b-a))$. Su rango es a lo sumo $2|S|+1$, independientemente del tamaño de $b-a$. Esto da la cota. Para una lista óptima y la tabla que la refina basta comprobar $m\mid g_{ac},g_{bc}$, pues estos enteros dividen las diferencias.

**Forzar el múltiplo correcto.** Existe $G$ múltiplo de $m$ que es mínimo común múltiplo de finitos periodos efectivos. Para cada potencia prima exacta $q^v$ de $m$ elegimos un primo $p$ que divida

$$
\frac{2^{q^v}-1}{2^{q^{v-1}}-1}.
$$

El propio $q$ no divide al numerador, porque $2^{q^v}\equiv2\bmod q$. Si $p$ dividiese el denominador, el cociente sería congruente con $q$ módulo $p$, imposible. Luego el orden de 2 módulo $p$ es exactamente $q^v$ y divide a $d_p$. Tomamos el mínimo común múltiplo de los $d_p$ elegidos, con $G=1$ cuando $m=1$. Así $L(G)=G$ en la [notación de realización](realizacion.md#1-un-conjunto-de-múltiplos-por-pareja).

**Construcción.** Sean $e_q=v_q(G)$ y $J=\max_{q} (q-1)e_q$, tomando cero si $G=1$. Para todo $k$ suficientemente grande reservamos dos etiquetas centrales, $k-2-J$ vecinas y $J$ auxiliares. Podemos imponer $g=G$ desde cada centro a cada vecina mediante árboles con el número máximo de hijos de A2.

- En la base $q<k$, durante $e_q$ niveles dejamos una auxiliar distinta en cada uno de $q-1$ hijos y continuamos con el resto en el último. Se reutilizan las auxiliares en bases diferentes. Como $G$ es fijo, para $k$ grande siempre quedan al menos $q$ etiquetas al llegar al nivel en que se separan los centros de las vecinas si $e_q>0$. Si $e_q=0$ estamos en la raíz.
- En base 2 ponemos ambos centros en un hijo y las demás etiquetas restantes en el otro. En toda base $q\ge3$ dejamos un centro solo en cada uno de dos hijos y repartimos las demás etiquetas ocupando los $q-2$ hijos libres. En ambos casos las parejas indicadas comparten exactamente $e_q$ dígitos.
- Completamos cada rama con $\min(q,s)$ hijos para un grupo de $s>1$ etiquetas, lo que respeta la [altura probada en A2](digitos.md#2-refinamiento-simultáneo). Para $q\ge k$ los códigos son las etiquetas.

Cualquier realización de estas particiones obliga a que las diferencias indicadas sean múltiplos de $G$, por construcción de $G$. Aplicamos el lema con $z=\max(2,G)$. Si hubiera solo finitos primos fuera de $\mathcal E_m$, quedaría acotado $k-2-J$ independientemente de $k$. Esto contradice la hipótesis. La equivalencia con $R_m(\ell)$ salvo finitas excepciones da la proposición.

**Alcance.** Con $m=1$ se obtienen infinitos índices **primos** de Mersenne libres de cuadrados. Para el objetivo original bastaría una ganadora por tamaño. El lema se aplica a ella, pero no sabemos si alguna ganadora fuerza tantos vecinos comunes como las tablas construidas aquí.

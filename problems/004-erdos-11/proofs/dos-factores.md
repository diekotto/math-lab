# A5 · Dos factores primos por diferencia

[Realización](realizacion.md) · [Un factor primo](cocientes-primos.md) · [Alcance](../review/2026-12-21-a5.md)

**Esbozo condicional.** La [revisión interna](../review/2026-12-21-a5-adversarial.md#estado-de-cada-resultado) deja pendiente completar la sección 4. Con un factor primo por pareja, la cota de la unión requiere que los primos malos sean escasos. Con dos factores se busca que baste una fracción positiva, por pequeña que sea, de primos buenos bien repartidos en las progresiones. No hemos demostrado que la base 2 cumpla esa hipótesis.

## 1. Enunciado

Sea $P$ una tabla de A2 de $k\ge2$ etiquetas, $g_{ij}$ sus enteros y $M$ su mínimo común múltiplo. Para todo $m$ sean

$$
G_m=\{\ell\ \text{primo}: \forall p\ \text{primo impar},\
               d_p\mid m\ell\ \Longrightarrow\ d_p\mid m\}.
$$

Son los primos fuera de $\mathcal E_m$ de [la primera construcción](cocientes-primos.md). Escribimos $\Lambda'(\ell)=\log\ell$ en los primos y cero en los demás enteros, y $\varphi$ para la función de Euler.

Decimos que $G_m$ satisface la siguiente condición con parámetro $\delta>0$ si existe una sucesión $L\to\infty$ tal que, para **cada** módulo fijo $h\ge1$, cada clase reducida $b\bmod h$ y cada intervalo fijo $0\le u<v\le1$ de extremos racionales,

$$
\liminf_{L}\frac{\varphi(h)}{L}
\sum_{\substack{uL<\ell\le vL\\ \ell\in G_m,\ \ell\equiv b\bmod h}}\log\ell
\ \ge\ \delta(v-u).
\tag{1}
$$

La sucesión es común a las clases y los intervalos, pero puede depender de $m$. Por ejemplo, basta la existencia de densidades relativas de primos buenos en cada progresión reducida, acotadas inferiormente por $\delta$.

**Teorema.** Supongamos que existen $\delta>0$ y $B$ tales que se cumple (1) con el mismo $\delta$ para $m=M$ y para $m=MD$ cuando $D$ es producto de primos distintos mayores que $B$, todos en algún intervalo $[R,2R]$. Entonces hay listas de exponentes positivos cuyas diferencias son

$$
a_j-a_i=g_{ij}\,u_{ij}\ell_{ij}\quad(i<j),
$$

con los dos factores adicionales primos arbitrariamente grandes y sin ninguna colisión nueva. En particular realizan $P$ en todos los periodos efectivos.

La dificultad es que una fracción positiva de los valores de cada diferencia puede ser incompatible con las otras diferencias. No se puede multiplicar esas fracciones. Vamos a promediar sobre muchos factores $u$ y controlar las interacciones con el [lema de recuento relativo de Conlon, Fox y Zhao, teorema 2.17](https://arxiv.org/pdf/1305.5440#page=7).

## 2. Elegir los primos y las formas

Fijamos $0<\eta<\min(1,\delta)$. Por (1) para $M$ podemos elegir $R$ arbitrariamente grande con

$$
U=G_M\cap[R,2R],\qquad J=|U|\gg_\delta R/\log R.
$$

Basta tomar $R=L/2$. Ponemos $D=\prod_{u\in U}u$. Para $MD$ elegimos una sucesión de longitudes $L$ y subconjuntos $S_L\subseteq G_{MD}\cap[1,L]$ con

$$
\frac1L \sum_{\substack{n\le L\\ n\equiv b\bmod h}}
\big({\bf 1}_{S_L}(n)-\eta\big)\Lambda'(n)F(n/L)\longrightarrow0
\tag{2}
$$

para cada $h,b$ fijos y cada función continua $F$ en $[0,1]$. En efecto, para cada entero $j$ se toma el módulo $j!$ y se divide $[0,1]$ en $j$ intervalos iguales. En cada intervalo y clase reducida se toman primos buenos hasta alcanzar el peso $\eta L/(j\varphi(j!))$. Por (1) se puede y el exceso por grupo es a lo sumo $\log L$. Elegimos $L$ tan grande que la suma de excesos sea $o(L)$ al crecer $j$. Para cada módulo fijo, la reducción de unidades desde $j!$ da el mismo peso en cada clase reducida en el límite. Por aproximación por escalones y el teorema de los números primos en progresiones se obtiene (2). Las clases no reducidas solo contienen un número finito de primos. Podemos quitar todos los primos $\le MD$ sin cambiar (2), pues aquí $R$ es fijo.

Para un entero auxiliar $w\ge k$ usamos la [construcción de residuos](cocientes-primos.md#2-un-sistema-de-formas-de-complejidad-a-lo-sumo-uno) incluyendo en $T$ todos los primos $q\le w$, siempre con un nivel adicional. Elegimos $R>\max(B,T,M)$. Para $0\le i<k$ sean $x_i$ enteros independientes uniformes en

$$
V_i=[(2i+1)N,(2i+2)N)\cap\mathbb Z,\qquad
N=\left\lfloor\frac{RL}{4kT}\right\rfloor,\qquad a_i=r_i+Tx_i.
$$

Para cada arista $e=ij$, $i<j$, escribimos

$$
h_e=\frac{a_j-a_i}{g_{ij}}=H_e(x_j-x_i)+c_e,\quad
H_e=T/g_{ij},\quad c_e=(r_j-r_i)/g_{ij}.
$$

Tenemos $\gcd(c_e,H_e)=1$ y cada primo $\le w$ divide a $H_e$. Para todo $u\in U$ se cumple $0<h_e/u\le L$ si $L$ es grande. Con $w,R$ fijos, $h_e/u$ es comparable con $L$.

Si $h_e=u\ell$ con $u\in U$ y $\ell\in S_L$, no hay colisión nueva. En efecto $d_p\mid g_{ij}u\ell$ implica $d_p\mid MD$ por la elección de $\ell$. Como $\ell>MD$, ya $d_p\mid g_{ij}u$. Luego $d_p\mid M$ por la elección de $u$ y, al ser $u>M$, necesariamente $d_p\mid g_{ij}$.

## 3. Pesos y recuento relativo

Sea $c(w)=\prod_{q\le w}(1-1/q)$ sobre todos los primos. Definimos en $V_i\times V_j$

$$
\nu_e=\frac{c(w)}{J}\sum_{\substack{u\in U\\u\mid h_e}}u\Lambda'(h_e/u),\qquad
f_e=\frac{c(w)}{J}\sum_{\substack{u\in U\\u\mid h_e}}u\Lambda'(h_e/u){\bf1}_{S_L}(h_e/u).
$$

En particular $0\le f_e\le\nu_e$. Usamos esta forma del teorema de recuento para el grafo completo $K_k$, con $s=\binom k2$ aristas.

- Se duplica cada vértice, con variables independientes en la misma parte. Para cualquier subconjunto de las $4s$ posibles aristas entre partes distintas, la esperanza del producto de los pesos $\nu$ correspondientes debe ser $1+o(1)$. Esta es la [condición de formas lineales, definición 2.8](https://arxiv.org/pdf/1305.5440#page=5).
- Para cada arista se necesita $\sup_{A\subseteq V_i,\,C\subseteq V_j}|\mathbb E[(f_e-\eta){\bf1}_A(x_i){\bf1}_C(x_j)]|=o(1)$. Es la discrepancia de la definición 2.13 con el modelo constante $\eta$.

Con esas dos hipótesis, el teorema 2.17 da $\mathbb E\prod_e f_e=\eta^s+o(1)>0$. Existe por tanto una elección de todos los $x_i$ como la requerida. En las comprobaciones tomamos primero $L$ grande para $w,R$ fijos, después $R$ grande para $w$ fijo y finalmente $w$ grande. Equivalentemente se escoge una sucesión diagonal. Solo hay finitos grafos que comprobar para $k$ fijo.

## 4. Comprobar la condición de formas lineales

Fijemos uno de esos grafos simples con $b$ aristas. Al desarrollar los productos elegimos un multiplicador $u_e$ uniforme en $U$ para cada arista, **independientemente incluso en copias de una misma arista**. Fijada la elección, separamos las variables por sus residuos módulo el producto de los multiplicadores distintos. En las clases con todas las divisibilidades las formas $h_e/u_e$ son afines enteras, con coeficientes fijos al tender $L$ a infinito.

Aplicamos [Green y Tao, corolario 1.7](https://arxiv.org/pdf/math/0606088#page=10) en cada caja de estas progresiones. Las formas tienen complejidad a lo sumo uno por el [argumento de los extremos](cocientes-primos.md#2-un-sistema-de-formas-de-complejidad-a-lo-sumo-uno), pues cada arista usa dos vértices y el grafo es simple. Las potencias primas de exponente mayor que uno se eliminan del peso de von Mangoldt con error $o(1)$ en la media, ya que cada forma toma esos valores solo en $O_{w,R,k}(N^{v-1/2}\log N)$ puntos para $v$ variables, y los pesos son a lo sumo potencias fijas de $\log N$.

Los factores locales, tras promediar sobre las clases, se calculan así.

1. En $q\le w$ todas las formas son unidades. La normalización $c(w)^b$ cancela estos factores.
2. En $q>w$ que no sea multiplicador elegido no hay condiciones previas. En las variables $a_i\bmod q$ se pide una coloración propia. Cada par de aristas da dos condiciones lineales independientes. Al dividir por $(1-1/q)^b$ el factor es $1+O_k(q^{-2})$. El producto aporta $1+O_k(1/w)$.
3. En $q=u_e$ elegido $t$ veces, las divisibilidades exigen igualar los colores de los extremos de las $t$ aristas. Si forman un subgrafo de rango $\rho$ (vértices utilizados menos componentes), cuestan $q^{-\rho}$. Los multiplicadores en el peso aportan $q^t$. Falta la probabilidad condicional de que todas las formas sean unidades, dividida por $(1-1/q)^b$. Esta es a lo sumo $(1-1/q)^{-b}$. Para $t=1$ es $1+O_k(1/q)$, porque la única arista contraída exige una unidad en el siguiente dígito módulo $q^2$ y ninguna otra es un lazo al contraerla. Cada arista restante falla con probabilidad $1/q$. Los recuentos se multiplican entre primos por el teorema chino, también al promediar sobre los residuos fijados.

Cuando todos los multiplicadores son distintos, el resultado es $1+O_k(1/w+1/R)+o_L(1)$. La probabilidad de esa elección tiende a uno. Para una partición fija de las aristas en grupos de multiplicadores iguales, cada grupo de tamaño $t\ge2$ aporta al producto de probabilidad y cota a lo sumo un factor

$$
O_k(J^{1-t}R^{t-\rho})=O_{k,\delta}((\log R)^{t-1}/R),
$$

pues dos aristas distintas de un grafo simple tienen rango al menos dos. Hay solo finitas particiones. Todas las contribuciones con repeticiones tienden a cero. Esto verifica la primera hipótesis y explica por qué no basta con ignorar sin más las elecciones repetidas.

## 5. Quitar el sesgo en los subconjuntos de extremos

Por la primera hipótesis, $\nu_e$ tiene discrepancia $o(1)$ respecto a 1. En efecto, al desarrollar el producto de cuatro copias de $\nu_e-1$ en el rectángulo con dos copias de cada extremo se cancelan los términos principales. Dos aplicaciones de Cauchy y Schwarz acotan la cuarta potencia de la discrepancia por ese promedio.

Falta comparar $f_e$ con $\eta\nu_e$. Fijamos una arista y escribimos $H=H_e$, $c=c_e$, $e(t)=\exp(2\pi i t)$. Sea

$$
S_b(\alpha)=\frac1L\sum_{\substack{n\le L\\n\equiv b\bmod H}}
  ({\bf1}_{S_L}(n)-\eta)\Lambda'(n)e(n\alpha).
$$

Para cada racional fijo $\alpha$ y cada $K$ fijo, (2) da $S_b(\alpha+\theta/L)=o(1)$ uniformemente en $|\theta|\le K$. Basta separar por residuos del denominador y aplicar (2) a las exponenciales continuas. La uniformidad se sigue de una red finita, pues $\sum_{n\le L}\Lambda'(n)=O(L)$.

Además, para cada $\epsilon>0$ los puntos con $|S_b|>\epsilon$ están cubiertos por $O_\epsilon(1)$ arcos de longitud $O(1/L)$. En efecto, la derivada está acotada por $O(L)$ y

$$
\int_0^1 |S_b(\alpha)|^4\,d\alpha\ll 1/L .
$$

Al desarrollar y quitar las restricciones, la integral es a lo sumo $L^{-4}$ veces la suma de los pesos $\prod_{i=1}^4\Lambda'(n_i)$ para $n_1+n_2=n_3+n_4$ con $1\le n_i\le L$. Es $O(L^3)$ antes de normalizar por Green y Tao, aplicado a $x,y,z,x+y-z$ en la región convexa correspondiente, de complejidad uno. Cada máximo mayor que $\epsilon$ exige un intervalo de longitud $\gg\epsilon/L$ con módulo al menos $\epsilon/2$. Un empaquetamiento de intervalos disjuntos da el recubrimiento.

Extendemos $f_e-\eta\nu_e$ como función $F(d)$ de la diferencia $d=x_j-x_i$, usando todos los términos $1\le n\le L$ y $d=(un-c)/H$ entero. La extensión coincide en las cajas. Su transformada es

$$
\frac1N\sum_{d\in\mathbb Z}F(d)e(d\theta)
 = \frac{c(w)L}{JN} e(-c\theta/H)
    \sum_{u\in U} u\,S_{b_u}(u\theta/H),
 \qquad b_u\equiv c u^{-1}\pmod H.
$$

Fijados $\epsilon,w,R$ y $L$ grande, para cada $\theta$ solo $O_{\epsilon,H}(1)$ multiplicadores pueden dar un sumando con $|S_{b_u}|>\epsilon$. Si dos distintos $u,v$ usan la misma clase y el mismo arco grande, entonces $(u-v)\theta/H$ está a distancia $O(1/L)$ de un entero. Así $u\theta/H$ está a distancia $O_R(1/L)$ de un racional de denominador a lo sumo $2R$, imposible por la estimación cerca de racionales. Solo hay finitas clases y arcos.

Como $u\le2R$ y $RL/N=O_k(T)$, el supremo de la transformada normalizada queda acotado por

$$
O_{k,w}(\epsilon)+O_{\epsilon,k,w}(1/J).
$$

Para $w$ fijo hacemos pequeño $\epsilon$, después elegimos $R$ suficientemente grande y finalmente $L$ suficientemente grande para esos parámetros. Por inversión de Fourier y Cauchy y Schwarz, la discrepancia en cualquier rectángulo de las cajas es a lo sumo ese supremo. En efecto, las transformadas de los indicadores tienen normas $L^2$ a lo sumo $\sqrt N$ cada una y la media divide por $N^2$. Esto completa la segunda hipótesis y la prueba.

## 6. Consecuencia si falla la realización

Si una tabla no tiene representante, para cada $\delta>0$ y cada $B$ hay un $m$ de la forma indicada para el que falla (1). Más explícitamente, para ese $m$ existen un módulo $h$ y una división en $j$ intervalos iguales, fijos, tales que para todo $L$ suficientemente grande alguna de esas clases reducidas en alguno de esos intervalos tiene peso de primos buenos menor que $\delta L/(j\varphi(h))$. Si no, eligiendo $h=j!$ y un $L$ grande en cada paso, la misma aproximación que en la sección 2 daría (1).

La falta de un óptimo fuerza este fenómeno para toda tabla ganadora. No se deduce que deban faltar primos buenos en una misma progresión para todos los tamaños ni que la infinitud de primos buenos, por sí sola, garantice la realización.

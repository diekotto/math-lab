# Iterar la cota de coincidencias

**Teorema.** Sean $D\subset[0,v)$ los $n$ representantes ordinarios de una copia afín invertible de un conjunto de Singer, Bose–Chowla o Ruzsa. Sea $A\subset[0,v)$ una regla de Sidon entera con $|A|\sim n$ y $A\not\subseteq D$. Para toda sucesión de tales elecciones,
$$
 |A\cap D|\le\left(\frac{\sqrt5-1}{2}+o(1)\right)n
 \qquad(n\to\infty).
$$
Como en el [teorema anterior](cinco-octavos.md), se permiten reglas en ventanas de diámetro a lo sumo $v+o(v)$ contando las coincidencias modulares si hay algún residuo exterior a $D$. En un fallo de paso tres de $n+1$ marcas, la conclusión se aplica al óptimo de $n$ que se obtiene borrando el extremo con hueco 2, frente a cualquier modelo clásico de $n$ marcas cuando exista. Se aplica al conjunto grande y se conservan las desigualdades al borrar la marca. Se tiene $G(n)+2<v$ para $n$ grande cortando el modelo circular en el mayor hueco.

## 1. Objetivo de una iteración

Usamos los [conjuntos de altas y bajas](cinco-octavos.md#1-qué-hay-que-descontar-de-la-cuenta-anterior) $X=A\setminus D$, $Y=D\setminus A$, $y=\mathbf1_Y$, una subsucesión con $|Y|/n\to\alpha$ y la medida límite común $\mu$ de altas y bajas. Sabemos que $\mu$ tiene soporte pleno, $\mu\le du$ y $\alpha\ge1/3$ por [la primera cuenta](interseccion.md). Basta trabajar con $\alpha<(3-\sqrt5)/2$. No necesitaremos suponer ya la cota de cinco octavos.

Diremos que se cumple $P(\lambda)$ si para cada intervalo fijo $I\subset[0,1]$ y cualquier sucesión de funciones reales $g$ sobre un grupo de una [coordenada regular](haces-campos.md#2-haces-con-muchas-altas) con
$$
 |g|\le1,\qquad \|\widehat g\|_1\le q^{1/100},\qquad \mathbb E_\Gamma g_-=o(1)
$$
se cumple, con $\langle\cdot\rangle$ para la media en $D$ y $g(a)=g(u(a))$,
$$
 \langle (y(a)-\lambda)\mathbf1_{a/v\in I}\,g(a)\rangle\ge-o(1).
$$
Las identificaciones de $D$ con el grupo $\Gamma$ omiten $O(1)$ parámetros como antes. Se cumple $P(0)$ y $P(\lambda)$ implica $\lambda\le\alpha$ tomando $g=1$ e $I=[0,1]$. Vamos a demostrar que si $0\le\lambda\le\alpha$, entonces
$$
 P(\lambda)\ \Longrightarrow\ P(1-2\alpha+2\lambda\alpha-\lambda^2). \tag{1}
$$

## 2. Qué efectos del peso en el resultado desaparecen

Escribimos $\bar g=\mathbb E_\Gamma g$. Tomemos cualquier grupo $X_0$ de altas con $|X_0|\gg q$ y las ternas modulares ordenadas $a+b=x+c$ en las que $b=\tau_x(a)$ y $c=\phi_x(a)$. Escribiremos $M$ para la media sobre $x\in X_0$ y sobre $a\in D$, con las convenciones anteriores en los términos omitidos. Para funciones $f_1,f_2$ de módulo a lo sumo uno y todo intervalo fijo $J\subset[0,1]$,
$$
 M\left(f_1(a)f_2(b)\mathbf1_{c/v\in J}\,(g(c)-\bar g)\right)=o(1). \tag{2}
$$

En efecto, como en la [aproximación por polinomios trigonométricos](cinco-octavos.md#2-qué-distribución-se-necesita-para-los-resultados), la multiplicidad a lo sumo dos del resultado y la equidistribución de $D$ permiten aproximar el indicador, con coste arbitrariamente pequeño uniforme en los pesos. Para cada frecuencia fija se escribe
$$
 e_j(c)=e_j(a)e_j(b)e_{-j}(x),\qquad e_j(z)=\exp(2\pi i jz/v).
$$
Las tres fases se absorben en los pesos del [lema de las palabras de seis pasos](palabras.md). Al desarrollar $g-\bar g$ solo hay caracteres no triviales y el coste por frecuencia es $O(q^{1/100-1/30})=o(1)$. Los parámetros omitidos cuestan a lo sumo $O(q^{1/100}/n)$. Se concluye tomando primero el límite en $q$ y después haciendo tender a cero el error de aproximación.

También se tiene
$$
 \langle \mathbf1_{c/v\in J}g(c)\rangle=|J|\bar g+o(1),\qquad
 M\left(\mathbf1_{c/v\in J}y(c)g(c)\right)
 =\left\langle \mathbf1_{c/v\in J}y(c)g(c)\right\rangle+o(1). \tag{3}
$$
La primera igualdad se obtiene por la [estimación (2) en una sola marca](haces-campos.md#3-un-carácter-en-el-parámetro-del-resultado) con la misma aproximación. La segunda usa el [segundo momento de los indicadores de representación](interseccion.md#2-dos-promedios-en-un-grupo-de-altas), válido contra cualquier peso acotado del resultado.

## 3. Efecto de la doble baja en una franja

Supongamos $P(\lambda)$. Para cada rectángulo fijo $I_1\times I_2$, el [argumento de las dos aplicaciones de positividad](cinco-octavos.md#3-las-dos-bajas-como-sumandos) da
$$
 M\big((y(a)-\lambda)(y(b)-\lambda)\mathbf1_{a/v\in I_1}
                          \mathbf1_{b/v\in I_2}\big)\ge-o(1).
$$
En esa prueba solo se requiere $P(\lambda)$ y la norma de Fourier después de promediar en un haz es a lo sumo $(1+o(1))q^{1/200}\le q^{1/100}$. Las [medias marginales](cinco-octavos.md#4-la-franja-central) y la misma aproximación por rectángulos permiten contar en la franja centrada en 1 y de anchura $h$,
$$
 M\big(y(a)y(b)\mathbf1_{|(a+b)/v-1|<h/2}\big)
 \ge h(2\lambda\alpha-\lambda^2)-O(h^2)-o(1). \tag{4}
$$
En efecto, la medida inferior para la pareja de bajas es
$\lambda(d\mu(u)\,dw+du\,d\mu(w))-\lambda^2\,du\,dw$, no negativa por $P(\lambda)$ con peso constante. El error cuadrático es uniforme en $0<h<1$.

Sea ahora $J$ un intervalo de longitud $\ell\in(0,1/2)$ con centro $s$. Usamos en (2)–(4) las altas
$$
 X_0=\{x\in X: |x/v-(1-s)|<\ell^2/2\}.
$$
Para $J$ fijo hay una fracción positiva de altas por el soporte pleno. Con $h=\ell-\ell^2$ las ternas de (4) son enteras y satisfacen $c/v\in J$. En consecuencia
$$
 M\big(y(a)y(b)\mathbf1_{c/v\in J}\big)
 \ge \ell(2\lambda\alpha-\lambda^2)-O(\ell^2)-o(1).
$$
Por (2) el mismo promedio con el peso adicional $g(c)$ es el anterior multiplicado por $\bar g$ salvo $o(1)$. Como $-o(1)\le\bar g\le1$, su cota inferior es
$$
 (2\lambda\alpha-\lambda^2)\langle\mathbf1_{c/v\in J}g(c)\rangle-O(\ell^2)-o(1) \tag{5}
$$
por (3). Este paso es donde se necesita la estimación con dos pesos libres.

## 4. Cierre

Si $c/v\in J$, una terna modular del grupo elegido que no sea entera tiene los dos sumandos en $[0,\ell]$ o los dos en $[1-\ell,1]$ a escala $v$. Por la distribución de parejas su coste total normalizado es $O(\ell^2)+o(1)$. Para las ternas enteras se usa
$$
 1+y(a)y(b)\le y(a)+y(b)+y(c).
$$
Multiplicamos por $\mathbf1_{c/v\in J}g(c)$, con coste $o(1)$ debido a la parte negativa, y tomamos medias. Por [la estimación (4) de cinco octavos](cinco-octavos.md#2-qué-distribución-se-necesita-para-los-resultados) cada sumando individual aporta $\alpha\langle\mathbf1_{c/v\in J}g(c)\rangle+o(1)$. El término del resultado se trata con (3) y la pareja de bajas con (5). Resulta
$$
 \langle (y(c)-(1-2\alpha+2\lambda\alpha-\lambda^2))
       \mathbf1_{c/v\in J}g(c)\rangle
 \ge-O(\ell^2)-o(1).
$$
Al partir $I$ en $m$ intervalos de igual longitud, sumar y pasar al límite con $m$ fijo, la pérdida total es $O(|I|^2/m)$. Los intervalos de longitud cero no aportan nada en el límite. Hacemos crecer $m$ y obtenemos (1).

Partimos ahora de $\lambda_0=0$ y aplicamos sucesivamente (1) con
$$
 \lambda_{j+1}=1-2\alpha+2\lambda_j\alpha-\lambda_j^2.
$$
Para cada $j$ fijo tendríamos $0\le\lambda_j\le\alpha$. Pero en $0\le\lambda\le\alpha<1/2$ el incremento $1-2\alpha+(2\alpha-1)\lambda-\lambda^2$ es decreciente y en $\lambda=\alpha$ vale $1-3\alpha+\alpha^2>0$. Tras un número finito de pasos, dependiente solo de $\alpha$, se supera $\alpha$. Esta contradicción prueba $\alpha\ge(3-\sqrt5)/2$ y el teorema.

Esta cota limita la intersección con tres familias, sin clasificar las reglas óptimas. Las conclusiones son asintóticas. No permiten sustituir la [comprobación finita para el periodo 757](mitad.md).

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

## 2. Dos marcas conservadas

Sea $z=1-y$, el indicador de las marcas conservadas de $D$. Supongamos $P(\lambda)$. Tomemos cualquier grupo $X_0$ de altas con $|X_0|\gg q$ y las ternas modulares ordenadas $a+b=x+c$ en las que $b=\tau_x(a)$ y $c=\phi_x(a)$. Escribiremos $M$ para la media sobre $x\in X_0$ y sobre $a\in D$, con las convenciones anteriores en los términos omitidos. Para cada rectángulo fijo $R=I_1\times I_2$, escribimos $\mathbf1_R$ para su indicador en las coordenadas $(a/v,b/v)$. El [argumento de las dos aplicaciones de positividad](cinco-octavos.md#3-las-dos-bajas-como-sumandos) da
$$
 M\big((y(a)-\lambda)(y(b)-\lambda)\mathbf1_R\big)\ge-o(1).
$$
En esa prueba solo se requiere $P(\lambda)$ y la norma de Fourier después de promediar en un haz es a lo sumo $(1+o(1))q^{1/200}\le q^{1/100}$. Al desarrollar y usar las [medias marginales](cinco-octavos.md#4-la-franja-central) obtenemos
$$
 M(z(a)z(b)\mathbf1_R)\ge \nu(R)-o(1),\qquad
 d\nu=(1-\lambda^2)\,du\,dw-(1-\lambda)(d\mu(u)\,dw+du\,d\mu(w)). \tag{2}
$$
La medida $\nu$ puede tener signo, pero su densidad es acotada porque $\mu\le du$.

Sea $g$ cualquiera de los pesos de $P(\lambda)$ y $\bar g=\mathbb E_\Gamma g$. La observación nueva es que para cada tal rectángulo
$$
 M(z(a)z(b)\mathbf1_R\,g(c))=\bar g\,M(z(a)z(b)\mathbf1_R)+o(1). \tag{3}
$$
En efecto, al desarrollar $g-\bar g$ solo hay caracteres no triviales. Se aplica el [lema de las palabras de seis pasos](palabras.md) con los dos pesos $z\mathbf1_{I_i}$ sobre los sumandos y peso constante en las altas. El coste total es $O(q^{1/100-1/30})=o(1)$. Los parámetros omitidos cuestan a lo sumo $O(q^{1/100}/n)$.

## 3. Una franja que obliga a eliminar el resultado

Sea $J\subset[0,1]$ un intervalo de longitud $\ell\in(0,1/2)$ con centro $s$. Usamos las altas
$$
 X_0=\{x\in X: |x/v-(1-s)|<\ell^2/2\}.
$$
Para $J$ fijo hay una fracción positiva de altas por el soporte pleno. Con $h=\ell-\ell^2$, todas las ternas de la franja
$$
 S_h=\{(u,w)\in[0,1]^2:|u+w-1|<h/2\}
$$
son enteras y satisfacen $c/v\in J$. En ellas $y(c)\ge z(a)z(b)$, pues de conservarse los tres puntos de $D$ tendríamos una colisión en $A$. Tomemos una unión finita $E$ de rectángulos disjuntos contenidos en la franja. Usando el [segundo momento de los indicadores de representación](interseccion.md#2-dos-promedios-en-un-grupo-de-altas), válido contra cualquier peso acotado del resultado,
$$
\begin{aligned}
 \langle \mathbf1_{c/v\in J}y(c)g(c)\rangle
 &= M(\mathbf1_{c/v\in J}y(c)g(c))+o(1)\\
 &\ge M(\mathbf1_E z(a)z(b)g(c))-o(1)\\
 &=\bar g\, M(\mathbf1_E z(a)z(b))+o(1)\\
 &\ge \bar g\,\nu(E)-o(1).
\end{aligned}
$$
El coste de la parte negativa en la segunda línea es a lo sumo $M(g_-(c))=o(1)$ por la multiplicidad a lo sumo dos. En la tercera y la cuarta líneas se han usado (3), (2) y $\bar g\ge-o(1)$.

La franja tiene área $h-h^2/4$ y sus secciones tienen longitud a lo sumo $h$. Así
$$
 \nu(S_h)\ge h(1-2\alpha+2\lambda\alpha-\lambda^2)-(1-\lambda^2)h^2/4.
$$
Para cada $J$ fijo elegimos $E$ de modo que el área omitida sea a lo sumo $\ell^2$. Esto cuesta $O(\ell^2)$ también al integrar la densidad acotada de $\nu$. Asimismo
$$
 \langle\mathbf1_{c/v\in J}g(c)\rangle=\ell\bar g+O(\ell^2)+o(1).
$$
Para verlo, el segundo momento anterior da la misma media en las ternas salvo $o(1)$. La condición $c/v\in J$ tiene masa $\ell+o(1)$ por ese segundo momento y la equidistribución de $D$, y contiene la condición $\mathbf1_E=1$, de masa $\ell+O(\ell^2)+o(1)$ por el área y la distribución de parejas. Se sustituye una por otra a ese coste y se aplica (3) con $z$ reemplazada por la función constante uno en ambos lados. Resulta
$$
 \langle (y(c)-(1-2\alpha+2\lambda\alpha-\lambda^2))
       \mathbf1_{c/v\in J}g(c)\rangle
 \ge-O(\ell^2)-o(1).
$$
Al partir $I$ en $m$ intervalos de igual longitud, sumar y pasar al límite con $m$ fijo, la pérdida total es $O(|I|^2/m)$. Los intervalos de longitud cero no aportan nada en el límite. Hacemos crecer $m$ y obtenemos (1).

## 4. Cierre

Partimos ahora de $\lambda_0=0$ y aplicamos sucesivamente (1) con
$$
 \lambda_{j+1}=1-2\alpha+2\lambda_j\alpha-\lambda_j^2.
$$
Para cada $j$ fijo tendríamos $0\le\lambda_j\le\alpha$. Pero en $0\le\lambda\le\alpha<1/2$ el incremento $1-2\alpha+(2\alpha-1)\lambda-\lambda^2$ es decreciente y en $\lambda=\alpha$ vale $1-3\alpha+\alpha^2>0$. Tras un número finito de pasos, dependiente solo de $\alpha$, se supera $\alpha$. Esta contradicción prueba $\alpha\ge(3-\sqrt5)/2$ y el teorema.

Esta cota limita la intersección con tres familias, sin clasificar las reglas óptimas. Las conclusiones son asintóticas. No permiten sustituir la [comprobación finita para el periodo 757](mitad.md).

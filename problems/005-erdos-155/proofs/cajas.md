# Mezcla para familias algebraicas de aplicaciones cuadráticas

Este lema trata un conjunto de parámetros elegido arbitrariamente **dentro** de una curva de grado acotado. Lo aplicamos a [las marcas ajenas a un modelo clásico](curvas.md). Usamos el [método de los cuatro valores de Tao y las cotas de puntos de Lang–Weil](../literature.md#cuatro-valores-y-cubiertas). La función que probaremos contra una cubierta del cuarto valor será la media condicionada de los dos pesos de entrada.

Sea $K=\mathbb F_q$, $\Omega=\mathbb P^1(K)$ y $k$ una clausura algebraica de $K$. Fijamos una cota $d$ independiente de $q$. Las constantes implícitas pueden depender de $d$. La complejidad de un conjunto algebraico se mide por el número de variables, el número de ecuaciones o inequaciones y sus grados.

Sea $U$ el conjunto de todas las soluciones en $K^2$ de una ecuación de curva plana dada por un polinomio no nulo de grado a lo sumo $d$, junto con posibles ecuaciones e inequaciones adicionales de complejidad acotada en función de $d$, todas definidas sobre $K$. En particular $|U|\ll_d q$. Para cada $x\in U$ sea $\phi_x:\mathbb P^1\to\mathbb P^1$ una aplicación separable de grado dos, dada por formas cuadráticas sobre $K$ en el argumento con coeficientes polinómicos en $x$ de grados a lo sumo $d$. Suponemos las siguientes condiciones, con todas las cotas uniformes.

1. Las involuciones no triviales de las cubiertas son distintas para parámetros distintos. Salvo isomorfismo sobre la recta **de llegada** en $k$, cada cubierta aparece a lo sumo $d$ veces.
2. Hay un conjunto $E\subset\mathbb P^1(k)$ de tamaño a lo sumo $d$ tal que cada $\phi_x$ fija cada $e\in E$ y la fibra de $e$ consta de dos puntos distintos, uno de ellos fuera de $E$.
3. Dados $a\in\mathbb P^1(k)\setminus E$ y $c\in\mathbb P^1(k)$ hay a lo sumo $d$ parámetros $x\in U$ con $\phi_x(a)=c$.

**Lema.** Sean $X\subseteq U$, $N=|X|\ge\sqrt q$, y $f,g,l$ funciones reales de valor absoluto a lo sumo uno en $X,\Omega,\Omega$, respectivamente. Para las medias uniformes se tiene
$$
 \left|\mathbb E_{x\in X,a\in\Omega}
        f(x)g(a)\big(l(\phi_x(a))-\mathbb E_\Omega l\big)\right|
          \ll_d \left(\frac{q^{7/8}}{N}\right)^{1/4}.       \tag{1}
$$
La estimación sirve en particular cuando $X$ está definido por una restricción sin descripción algebraica de grado acotado. Se necesita que el conjunto ambiente $U$ sí tenga esa descripción.

## 1. Cuatro resultados y sus multiplicidades

Sea $R(c_1,c_2,c_3,c_4)$ la cuenta de $(x,y,a,b)\in U^2\times\Omega^2$ tales que
$$
       (\phi_x(a),\phi_y(a),\phi_x(b),\phi_y(b))
                         =(c_1,c_2,c_3,c_4).
$$
Afirmamos que
$$
                        \sum R^2\ll_d q^4 .                  \tag{2}
$$

Para cada $(x,y)$ se tiene una curva irreducible $L_{xy}$ en $\mathbb P^1\times\mathbb P^1$, parametrizada por $(\phi_x,\phi_y)$. Su grado bajo la inclusión de Segre es a lo sumo cuatro, por las formas de grado cuatro que la parametrizan. Cada punto tiene a lo sumo dos preimágenes. Si $x\ne y$, la parametrización es birracional. El cuerpo generado por las dos funciones en $k(a)$ contiene el de $\phi_x$ de índice dos. Si coincidiera con este último, la involución de $\phi_x$ fijaría también a $\phi_y$, contra la hipótesis 1.

Por tanto, la normalización de $L_{xy}$ con sus dos proyecciones determina los dos tipos de cubierta en orden. Fuera de la diagonal $x=y$ cada curva aparece $O_d(1)$ veces. En la diagonal hay una sola curva con $O_d(q)$ repeticiones. Para dos elecciones de índices con curvas distintas, cada uno de los dos puntos comunes tiene $O(1)$ opciones por Bézout, contando sus preimágenes en ambas parametrizaciones. Esto aporta $O_d(q^4)$ al segundo momento. Para curvas iguales hay $O_d(q^2)$ parejas de elecciones, incluida la diagonal. En cada pareja se eligen libremente $a,b$ en la primera copia y quedan a lo sumo cuatro opciones en la segunda. Más explícitamente, las curvas fuera de la diagonal tienen bigrado $(2,2)$ por sus dos proyecciones y la diagonal $(1,1)$. Hay a lo sumo ocho puntos comunes para curvas distintas, cada uno con a lo sumo cuatro parejas de preimágenes. Se obtiene
$$
     \sum R^2\le32^2 |U|^4+4(q+1)^2(d^2+1)|U|^2 .
$$
Esto prueba (2).

## 2. Dejar libre un solo resultado

Podemos eliminar $O_d(q^{7/2})$ cuádruplas de entrada para obtener un recuento $R_0$ con las siguientes propiedades. Para cada $s=(c_2,c_3,c_4)$, la función $r(c)=R_0(c,s)$ es acotada por una constante y se obtiene contando puntos racionales sobre $c$ en una variedad afín $V_s$ sobre $K$, de complejidad acotada y con fibras geométricas finitas. Para cada una de las seis coordenadas de entrada $u$ hay una ecuación no nula $P(c,u)=0$ de grado acotado, de coeficiente principal no nulo para cada valor permitido de $c$.

Primero omitimos entradas con $a,b$ o alguna salida en el infinito. Hay $O_d(q^3)$ por el grado dos. Las cuatro funciones de salida son ahora fracciones de grado acotado en seis coordenadas de entrada, a saber las dos de $x$, las dos de $y$, $a$ y $b$. Para cada una de las seis coordenadas $u$ hay una relación polinómica no idénticamente nula
$$
                  P_u(c_1,c_2,c_3,c_4,u)=0
$$
de grado acotado que se cumple en todas las entradas geométricas permitidas. En efecto, sustituimos las fracciones en los monomios de grado a lo sumo $m$ en esas cinco variables, con un denominador común. Quedan polinomios de grado $O_d(m)$. Módulo las dos ecuaciones de curva, una en $x$ y otra en $y$, el espacio de tales polinomios tiene dimensión $O_d(m^4)$. Basta reducir por los monomios iniciales en orden graduado. En cada par de variables una de las dos tiene exponente menor que $d$ en los monomios restantes. Si la ecuación es constante no nula no hay entradas. Como hay $\binom{m+5}{5}$ monomios iniciales en cinco variables, basta tomar un $m$ suficientemente grande en función de $d$.

Quitamos las salidas donde se anule alguno de los coeficientes principales al ver $P_u$ como polinomio en $u$. Si la relación no depende de $u$, se quitan las salidas que la satisfacen, lo que deja el recuento vacío. En cualquier caso el conjunto quitado tiene $O_d(q^3)$ salidas. Por (2) y Cauchy, se pierden $O_d(q^{7/2})$ entradas. En lo que queda, fijar los cuatro resultados deja un número acotado de opciones por coordenada, también sobre $k$. Fijamos $s$. Si no queda ninguna salida permitida tomamos $r=0$. En los demás casos se imponen los denominadores y coeficientes principales no nulos junto con las ecuaciones iniciales. Se puede imponer $D\ne0$ mediante $Dv=1$ con una variable nueva, sin cambiar el recuento ni los cuerpos de funciones de las componentes. La función $r$ vale cero en el infinito.

## 3. Probar contra una de las cubiertas

Para cualquiera de las $r$ anteriores, con $\bar r=\mathbb E_\Omega r$, probaremos
$$
 \left|\mathbb E_{x\in X,a\in\Omega}
       f(x)g(a)(r(\phi_x(a))-\bar r)\right|
                \ll_d q^{-1/4}+N^{-1/2}.                    \tag{3}
$$

Trabajamos primero sobre $k$. Las componentes de dimensión uno de $V_s$ dominan la recta de $c$ porque las fibras son finitas. Hay $O_d(1)$ componentes por la [cota de complejidad](../literature.md#cuatro-valores-y-cubiertas). Para sus cuerpos de funciones, tomamos una extensión de Galois común $L/k(c)$ que contiene las partes separables. El grado y el número de valores de ramificación son acotados solo en función de $d$.

Para verlo, factorizamos cada $P_u(c,u)$ especializado en $s$ sobre $k[c,u]$. Para un factor irreducible dependiente de $u$, se saca la mayor potencia $p^i$ de la característica común a sus exponentes de $u$, escribiendo el factor como $B(c,u^{p^i})$. El polinomio $B$ es separable sobre $k(c)$ por irreducibilidad y derivada no nula. Tomamos el cuerpo de escisión de todos esos $B$. Los grados y la cantidad de factores son acotados. Fuera de los ceros de los coeficientes principales, los discriminantes y el infinito no hay ramificación, por el criterio de raíces simples en el anillo local completo con cuerpo residual algebraicamente cerrado. El cuerpo de cada componente se obtiene, tras la composición con $L$, añadiendo a lo sumo raíces puramente inseparables. Esto da las dos cotas y la afirmación sobre las partes separables. Sea $S$ el conjunto de valores de ramificación de $L$.

La sustitución $c=\phi_x(a)$ define una extensión cuadrática separable $k(a)/k(c)$. Salvo $O_d(1)$ valores de $x$ es linealmente disjunta de $L$, pues en caso contrario sería una de las subextensiones cuadráticas de $L$ y se aplica la hipótesis 1. Para los demás $x$ la extensión $L_x$ obtenida sobre $k(a)$ tiene el mismo grupo de Galois que $L/k(c)$.

**Separación de dos sustituciones.** Para cada uno de esos $x$ y salvo $O_d(1)$ valores de $y$ también admisibles, se tiene
$$
          \big(\phi_x^{-1}(S)\setminus E\big)\cap\phi_y^{-1}(S)
                          =\varnothing
$$
por la hipótesis 3. Entonces $L_x,L_y$ son linealmente disjuntas sobre $k(a)$. En efecto, la intersección es de Galois y solo puede ramificar en $E$, pues no nace ramificación sobre lugares donde la extensión original es no ramificada. Por la identificación de grupos corresponde a una subextensión de Galois de $L/k(c)$ mediante el cambio $c=\phi_x(a)$. Si la intersección ramificara en $e\in E$, esa subextensión ramificaría en $e$. Pero los dos puntos de $\phi_x^{-1}(e)$ son simples por la hipótesis 2. En ambos la aplicación induce un isomorfismo de los cuerpos locales completos, así que la misma ramificación aparecería en el segundo punto, que está fuera de $E$. Se sigue que la intersección es no ramificada en toda la recta proyectiva. Es trivial por Riemann–Hurwitz aplicado a la curva proyectiva lisa de esa extensión separable. Este razonamiento incluye ramificación salvaje.

Sea $m$ el número de componentes geométricas de dimensión uno de $V_s$ fijas por Frobenius. Por [Lang–Weil](../literature.md#cuatro-valores-y-cubiertas) se tiene $\bar r=m+O_d(q^{-1/2})$. Para las elecciones no excluidas,
$$
 \begin{aligned}
 \mathbb E_a r(\phi_x(a)) &=m+O_d(q^{-1/2}),\\
 \mathbb E_a r(\phi_x(a))r(\phi_y(a)) &=m^2+O_d(q^{-1/2}).
 \end{aligned}                                                    \tag{4}
$$
En efecto, la primera suma cuenta puntos de la variedad obtenida sustituyendo $c=\phi_x(a)$. La segunda usa dos copias con el mismo $a$, una con cada sustitución. Son conjuntos de complejidad acotada y fibras finitas sobre $a$. Trabajar en la carta afín omite $O_d(1)$ puntos. Por disjunción lineal, cada componente geométrica dominante da una sola componente dominante tras la primera sustitución. Cada pareja ordenada de tales componentes da una sola tras las dos sustituciones. Esto se comprueba en el punto genérico tensorizando los cuerpos de funciones sobre $k(a)$. Las partes separables dan un cuerpo y añadir raíces puramente inseparables deja un único primo, aunque pueda introducir nilpotentes. Así las correspondencias de componentes son biyectivas y compatibles con Frobenius. Las componentes puntuales solo cuestan $O_d(1)$ puntos. Esto prueba (4), también si $m=0$.

Por tanto, salvo $O_d(N)$ pares ordenados de $X^2$, la media sobre $a$ del producto centrado es $O_d(q^{-1/2})$. En las excepciones basta la cota constante. Cauchy en $a$ y desarrollo del cuadrado prueban (3).

## 4. La media condicionada

Escribimos $Q=q+1$ y definimos
$$
 w(c)=\frac1N\sum_{x\in X} f(x)\sum_{\phi_x(a)=c}g(a),\qquad
 h=w-\mathbb E_\Omega w,\qquad I=\mathbb E_\Omega h^2 .
$$
Se tiene $|h|\le4$, y para cualquier $r$,
$$
     \mathbb E_\Omega h r
        =\mathbb E_{x\in X,a\in\Omega}
                  f(x)g(a)\big(r(\phi_x(a))-\mathbb E_\Omega r\big).
$$
En particular el lado izquierdo de (1) es a lo sumo $\sqrt I$. Con $r=h$ el lado derecho sin valor absoluto vale $I$. Aplicamos Cauchy primero en $a$, eliminando $g$, y luego en el par $x,y$, eliminando $f$. Al ampliar la suma de cuadrados de $X^2$ a $U^2$ resulta
$$
 \begin{aligned}
 I^4
 &\le N^{-2}\sum_{x,y\in U}
             \left(\mathbb E_a h(\phi_x(a))h(\phi_y(a))\right)^2\\
 &=\frac{1}{N^2 Q^2}\sum_{c_1,c_2,c_3,c_4}
     R(c_1,c_2,c_3,c_4)\prod_{i=1}^4h(c_i).
 \end{aligned}
$$
En el numerador podemos reemplazar $R$ por $R_0$ a coste $O_d(q^{7/2})$. Para cada $s$ la suma en $c_1$ con $R_0$ es $Q\mathbb E_\Omega h r=O_d(q^{3/4})$ por (3) y $N\ge\sqrt q$. Hay $Q^3$ elecciones de $s$ y los otros tres factores están acotados. Se concluye
$$
                  I^4\ll_d q^{7/4}/N^2.
$$
Al tomar la raíz octava obtenemos (1).

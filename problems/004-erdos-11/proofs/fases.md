# A5 · Una obstrucción de Fourier para una tabla fija

[Cocientes primos](cocientes-primos.md) · [Otra vía con varias escalas](escalas.md) · [Objetivo y límites](../review/2026-12-21-a5.md)

En esta prueba solo se estudian los conjuntos $G_{g_{ij}}$ de las parejas de **una tabla dada**. No se requiere una cota positiva de densidad común para todos los enteros $m$. A cambio hay que controlar dónde aparecen los primos válidos, incluso en regiones determinadas por varias fases aditivas. Demostramos una consecuencia necesaria de la falta de representantes y una condición suficiente. No sabemos excluir la obstrucción aritmética para la base 2.

## 1. Primos y ventanas

Fijemos $k\ge2$ y una tabla $P$ de A2 con datos $g_e=g_{ij}$ en las $s=\binom k2$ parejas $e=ij$, $0\le i<j<k$. Usamos

$$
G_m=\{\ell\ \text{primo}:d_p\mid m\ell\Longrightarrow d_p\mid m
\text{ para todo primo impar }p\},\qquad d_p=\operatorname{ord}_{p^2}(2).
$$

Para cada entero $w\ge k$ tomamos
$$
T=\prod_{q\le w}q^{1+\max_e v_q(g_e)},\quad
c(w)=\prod_{q\le w}(1-1/q),\quad H_e=T/g_e,
$$
con productos sobre primos. Fijamos los códigos de [A2](digitos.md) en las bases $q\le k$ con la precisión de $T$. Para cada $k<q\le w$ elegimos una inyección de las etiquetas en los residuos módulo $q$. Combinamos por el teorema chino en $0\le r_i<T$. Entonces $c_e=(r_j-r_i)/g_e$ es entero, $|c_e|<H_e$ y $\gcd(c_e,H_e)=1$.

Sean $N$ entero grande, $V=\{0,\ldots,N-1\}$, $D_N=\{d\in\mathbb Z:|d|<N\}$. Con $x_i\in V$ tomamos
$$
a_i=r_i+T((2i+1)N+x_i),\qquad
\psi_e(d)=H_e(2(j-i)N+d)+c_e,\qquad
a_j-a_i=g_e\psi_e(x_j-x_i).
$$
Si $\psi_e(x_j-x_i)\in G_{g_e}$ en todas las aristas, hemos realizado exactamente las particiones requeridas. Sobre $D_N$ ponemos
$$
\nu_e(d)=c(w)\Lambda'(\psi_e(d)),\qquad
f_e(d)=\nu_e(d)\,{\bf1}_{G_{g_e}}(\psi_e(d)),
$$
donde $\Lambda'(\ell)=\log\ell$ en los primos y cero en los demás enteros.

Una **ventana de orden $m$** es un conjunto $U\subset D_N$ con $|U|\ge N/m$ dado por a lo sumo $m$ restricciones
$$
\xi_j d/(4N)\bmod1\ \in I_j
$$
con $\xi_j$ enteros e $I_j$ arcos abiertos de $\mathbb R/\mathbb Z$. Se permiten frecuencias y posiciones variables con $N$. El primer carácter $\xi=1$ permite recortar intervalos ordinarios. Otros caracteres permiten seleccionar residuos o fases que no tienen un periodo pequeño.

## 2. Qué obligaría a ocurrir la falta de una lista

Los límites se toman con $w\to\infty$ y $N$ suficientemente grande en función de $w$. En la sección 3 se precisa la condición sobre $N$ usando solo el conjunto de **todos** los primos. Para cada $w$ tomamos las inyecciones en bases $k<q\le w$ uniformes e independientes. Los datos de las bases hasta $k$ se mantienen fijos.

**Teorema.** Si $P$ no tiene representante, en cualquier sucesión de esos tamaños hay una subsucesión, una arista fija $e$, un entero fijo $m$ y una constante $\eta>0$ con la propiedad siguiente. Para al menos una fracción $\eta$ de las elecciones de residuos en cada tamaño de la subsucesión hay una ventana de orden $m$ en que
$$
\frac1N\sum_{d\in U}f_e(d)=o(1),\qquad
\frac1N\sum_{d\in U}\nu_e(d)\ \ge\ 1/(2m).
\tag{1}
$$
El primer error es uniforme entre las elecciones indicadas. Las ventanas pueden depender de ellas. El mismo resultado vale si no hay realizaciones de la forma indicada para esos tamaños, aunque existan representantes de otro tipo.

En particular el obstáculo afecta a una proporción positiva de las clases disponibles de $c_e\bmod H_e$. En las bases $q>k$ su distribución es uniforme entre las clases no nulas, independientemente de las demás bases, por la distribución de la diferencia de dos residuos distintos. En las bases anteriores la clase está fijada. Para cada clase se permite aquí uno de sus dos posibles representantes enteros con $|c_e|<H_e$.

**Criterio suficiente.** Basta encontrar una sucesión de tamaños y de elecciones de residuos tal que para cada $m$ fijo exista $\delta_m>0$ con $\sum_{d\in U}f_e(d)\ge\delta_m N$ finalmente en toda arista y toda ventana de orden $m$. De hecho en esa sucesión la media sobre $V^k$ del producto de los $f_e(x_j-x_i)$ tiene límite inferior positivo. Este criterio incluye ventanas con sesgos de densidad. No pide una proporción fija para ventanas cada vez más complejas.

## 3. Qué aportan los primos sin seleccionar

Identificamos $D_N$ con su imagen en $A_N=\mathbb Z/(4N)\mathbb Z$ y extendemos $\nu_e,f_e$ por cero fuera. Usamos Fourier con media normalizada en $A_N$. Se pueden exigir simultáneamente las dos propiedades siguientes, con errores que tienden a cero con $w$, uniformes en las inyecciones.

1. Los pesos $\nu_e(x_j-x_i)$ satisfacen la condición de formas lineales de [Conlon, Fox y Zhao](https://arxiv.org/pdf/1305.5440#page=5) en las partes $V$. La esperanza para cada subgrafo del grafo con los vértices duplicados es $1+o(1)$.
2. Para cada arista,
$$
\sum_{\xi\in A_N}|\widehat{\nu_e-{\bf1}_{D_N}}(\xi)|^4=o(1),
\qquad \sum_{\xi\in A_N}|\widehat f_e(\xi)|^4=O_k(1).
\tag{2}
$$

Para 1 se aplica [Green y Tao, corolario 1.7](https://arxiv.org/pdf/math/0606088#page=10) como en el [cálculo con dos factores](dos-factores.md#4-comprobar-la-condición-de-formas-lineales), aquí sin multiplicadores. Son grafos simples incluso después de duplicar. Los factores locales para $q\le w$ se cancelan con $c(w)$ y los restantes valen $1+O_k(q^{-2})$ por la independencia de dos aristas cualesquiera. El producto de estos últimos es $1+O_k(1/w)$.

Para 2 se expande la cuarta potencia por ortogonalidad. Aparecen $d_1+d_2=d_3+d_4$ con los cuatro $d_i$ en $D_N$. La igualdad modular es entera porque la diferencia absoluta es menor que $4N$. Para cualquier subconjunto de las cuatro posiciones, el peso de los correspondientes $\nu_e$ da la misma media que con unos sobre esa región, con error $O_k(1/w)+o_{w,P}(1)$. En efecto, se trasladan los cuatro argumentos por la misma cantidad $2(j-i)N$. Las formas sobre la región convexa son la misma transformación afín de $u,v,t,u+v-t$, de complejidad uno, y se repite el cálculo local anterior. La sustitución de von Mangoldt por $\Lambda'$ cuesta $o(1)$ para $w$ fijo. Al expandir los cuatro factores $\nu_e-{\bf1}_{D_N}$ se cancelan los términos principales. Para $f_e$ basta dominar el producto por el de los cuatro $\nu_e$.

Para cada $w$ hay finitos casos de estas aplicaciones. Basta tomar $N$ tan grande que todos los errores que tienden a cero para ese $w$ sean menores que $1/w$. Esto **no exige información de los primos buenos** y fija el sentido de las sucesiones de tamaños en el teorema.

## 4. Un límite común en un grupo compacto

Tomemos cualquier sucesión de elecciones de residuos y tamaños como antes. Para cada arista ordenamos los caracteres de $A_N$ de mayor a menor módulo de $\widehat f_e$, con cualquier desempate. Formamos un homomorfismo
$$
\iota_N:A_N\longrightarrow\mathbb T^{\mathbb N_0},
\qquad \mathbb T=\mathbb R/\mathbb Z,
$$
con primera coordenada $d/(4N)$ y a continuación los caracteres ordenados, intercalando los de las $s$ aristas por turnos y completando con ceros. Por (2), después de los primeros $r$ caracteres de una arista, los coeficientes restantes tienen módulo $O_k(r^{-1/4})$.

Extraemos una subsucesión en la que para cada carácter del toro de soporte finito su composición con $\iota_N$ acaba siendo trivial en todos los índices o en ninguno. Basta una diagonal sobre un conjunto numerable. La imagen de la probabilidad uniforme de $A_N$ converge débilmente a la medida de Haar $\mu$ de un subgrupo compacto $K$. En efecto, por ortogonalidad los coeficientes límite valen 0 o 1. La medida límite está soportada en la intersección de los núcleos de los caracteres con coeficiente 1 y es invariante por las traslaciones en esa intersección, como se comprueba sobre los caracteres. Los polinomios trigonométricos son densos en las funciones continuas por Stone y Weierstrass. Esto demuestra la afirmación con $K$ igual a dicha intersección.

La primera coordenada de $\mu$ es uniforme. Escribamos $B$ para la parte de $K$ con primera coordenada en $[0,1/4)$ y $D$ para la que está en $(-1/4,1/4)$ módulo 1. Las fronteras tienen medida cero. La distribución de $\iota_N(x)$ para $x$ uniforme en $V$ converge a $4{\bf1}_B\mu$. Por (2), la imagen de la medida de densidad $\nu_e$ respecto a la probabilidad uniforme de $A_N$ converge a $\mathbf1_D\mu$. Basta otra vez probarlo sobre los caracteres. Puesto que $0\le f_e\le\nu_e$, en una subsucesión común las medidas de densidad $f_e$ convergen a $F_e\mu$ con $0\le F_e\le{\bf1}_D$.

Aunque las imágenes de $\iota_N$ no tienen por qué estar contenidas en $K$, se trabaja siempre en el toro ambiente y solo se restringen a $K$ las integrales límite.

## 5. Convergencia del recuento

Con estas elecciones se cumple
$$
\lim \mathbb E_{x_i\in V}\prod_{i<j}f_{ij}(x_j-x_i)
=4^k\int_{B^k}\prod_{i<j}F_{ij}(z_j-z_i)\,d\mu^k.
\tag{3}
$$

Para cada $\epsilon>0$ aproximamos $F_e$ en $L^1(\mu)$ con error menor que $\epsilon$ por un polinomio trigonométrico real $P_e$ del toro ambiente, con $0\le P_e\le1$ en todo el toro. Se puede aproximar primero por una función continua con ese rango, después por un polinomio y ajustar afínmente los extremos. Para la primera aproximación basta regularidad de la medida sobre el toro compacto.

Se tiene
$$
\limsup\ \sup_{\xi\in A_N}
|\widehat{f_e-P_e\circ\iota_N}(\xi)|\le \epsilon.
$$
Para los primeros $r$ caracteres registrados y las frecuencias del polinomio, la convergencia débil da la integral de la diferencia contra un carácter, acotada por el error en $L^1$. Son finitos para $r$ fijo. Fuera de ellos rige la cota $O_k(r^{-1/4})$, y hacemos crecer $r$.

Por Fourier y Cauchy y Schwarz, para $A,C\subseteq V$ la media normalizada en $V^2$ de la diferencia en $x_j-x_i$ multiplicada por $\mathbf1_A(x_i){\bf1}_C(x_j)$ tiene módulo a lo sumo 16 veces ese supremo. El 16 basta al pasar de $A_N^2$ a $V^2$. Esta es la discrepancia requerida en el [teorema 2.17 de Conlon, Fox y Zhao](https://arxiv.org/pdf/1305.5440#page=7). Por la condición 1 de la sección 3, el error de sustituir todos los $f_e$ por los $P_e\circ\iota_N$ se hace arbitrariamente pequeño al elegir primero $\epsilon$ suficientemente pequeño y después avanzar en la subsucesión.

Para polinomios fijos el recuento converge al de la derecha con $P_e$ en vez de $F_e$, por convergencia débil de las distribuciones producto. La diferencia de dos puntos independientes de densidad $4{\bf1}_B$ tiene densidad a lo sumo 4 respecto a $\mu$. El error al volver a los $F_e$ es por tanto a lo sumo $4s\epsilon$, restando un factor cada vez. Esto prueba (3).

## 6. Por qué tiene que faltar una región abierta

Supongamos que en todo abierto relativo no vacío de $D$, cada $F_e$ tiene integral positiva. Entonces la integral de (3) es positiva. Lo comprobamos introduciendo las aristas una a una. Sin aristas vale $\mu(B)^k>0$ antes del factor $4^k$. Si el producto previo tiene integral positiva, queremos añadir $e=ij$. Cambiamos $z_j$ por $z_i+z$ e integramos el producto previo, con los indicadores de $B$, sobre todos los vértices salvo $j$. El resultado $V_e(z)$ es no negativo y de integral positiva.

Además **$V_e$ es continuo**. Al mover $z$ solo cambian el indicador de $z_i+z$ y los factores de aristas anteriores incidentes en $j$. Como el grafo es simple, ninguno depende únicamente de $z$. Antes de las restricciones de los indicadores, cada argumento variable tiene distribución de Haar bajo las variables libres. Al restar un factor cada vez y acotar los demás por 1, el cambio de la integral queda dominado por una suma de diferencias de traslaciones en $L^1(K)$, que tienden a cero. La restricción de los dos extremos a $B$ obliga a que $z$ pertenezca a $D$ cuando $V_e(z)>0$. Así, $V_e$ es positiva en un abierto de $D$ y su integral contra $F_e$ es positiva. Esto prueba la inducción.

En ausencia de soluciones, (3) da cero. Por tanto alguna arista fija tiene $F_e$ de integral cero en un abierto relativo no vacío de $D$. En el toro ambiente escogemos un cilindro abierto definido por finitos arcos, con intersección no vacía con $K$ y con clausura que en $K$ está contenida en ese abierto de $D$. Podemos exigir que la primera coordenada quede estrictamente dentro de la franja. Un cilindro más pequeño tiene medida de Haar positiva, pues todo abierto no vacío de $K$ tiene medida positiva.

Sus preimágenes por $\iota_N$ son ventanas para algún $m$ fijo y todo índice suficientemente grande. En efecto, por convergencia débil la medida uniforme y la ponderada por $\nu_e$ tienen límites inferiores positivos en el cilindro, y la ponderada por $f_e$ tiene límite superior cero por la clausura. Podemos aumentar $m$ para cumplir las dos cotas inferiores de (1). Esto demuestra la obstrucción en una subsucesión para cualquier elección de residuos. El mismo argumento aplicado a una subsucesión con recuento tendiendo a cero prueba el criterio suficiente de la sección 2.

## 7. Cuántas elecciones de residuos se ven afectadas

Para un tamaño de índice $n$ en la sucesión y cada elección de residuos sea $Z_{m,n}$ el mínimo de $\sum_U f_e/N$ entre las aristas y ventanas de orden $m$ que cumplen la segunda cota de (1), con valor $+\infty$ si no hay ninguna. Si para cada $m$ se tuviera
$$
\lim_{\delta\downarrow0}\limsup_n\Pr(Z_{m,n}<\delta)=0,
$$
podríamos elegir $\delta_m>0$ con probabilidad límite superior menor que $2^{-m-1}$. Para todo $r$, en todos los índices suficientemente grandes habría alguna elección de residuos con $Z_{m,n}\ge\delta_m$ simultáneamente para $m\le r$, por la cota de la unión. Tomando $r\to\infty$ en diagonal contradiríamos la sección 6.

Así, para algún $m$ el límite anterior es positivo. Tomamos $\delta\downarrow0$ y extraemos índices crecientes con al menos una fracción positiva de elecciones afectadas. Una de las $s$ aristas da al menos una fracción $1/s$ de esa cota, y podemos fijarla pasando a otra subsucesión. Esto prueba (1) con la uniformidad anunciada.

## 8. Una condición suficiente más sencilla de expresar

Para $g\ge1$ fijo supongamos que hay $\rho_g>0$ tal que, con $e(t)=\exp(2\pi i t)$,
$$
\sup_{\alpha\in\mathbb R}
\left|\sum_{\ell\le X\ \mathrm{primo}}
     \big({\bf1}_{G_g}(\ell)-\rho_g\big)\log\ell\,e(\alpha\ell)\right|=o_g(X).
\tag{4}
$$
Basta (4) para los finitos $g_e$ de la tabla. También basta (4) para su mínimo común múltiplo $M$ solo, usando $G_M$ en vez de $G_{g_e}$, pues las inclusiones valen salvo finitas excepciones. En particular, si (4) se cumple para cada $g$ **sin exigir $\inf_g\rho_g>0$**, todas las tablas de A2 se realizan.

Para verlo fijamos $w$ y unas inyecciones. Al calcular un coeficiente de Fourier de $f_e-\rho_{g_e}\nu_e$ se restringe la suma de (4) a un intervalo y a una clase módulo $H_e$ y se cambia la frecuencia. La restricción a una clase es una media finita de caracteres y la del intervalo se obtiene restando dos sumas iniciales. Con $w$ fijo los extremos son $O_{w,P}(N)$, de modo que el coeficiente es $o_{w,P}(1)$ uniformemente. Elegimos $N$ suficientemente grande en cada paso para que estos errores tiendan a cero con $w$. En (3) se obtiene $F_e=\rho_{g_e}\mathbf1_D$ y el límite del recuento es $\prod_e\rho_{g_e}>0$.

(4) es más fuerte que una afirmación de densidad. Una concentración en unas pocas clases o fases puede impedirla. La prueba no demuestra (4) ni supone que se siga del teorema de los números primos. La aplicación a A5 exige solo una tabla ganadora por tamaño, y aún quedaría el [problema de las igualdades](decision.md).

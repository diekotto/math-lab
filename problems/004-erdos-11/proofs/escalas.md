# A5 · Qué obligaría a pasar con los índices primos si faltara un óptimo

[Objetivo](../rutas/optimos.md) · [Un factor primo](cocientes-primos.md) · [Dos factores y lemas de recuento](dos-factores.md) · [Conclusiones y límites](../review/2026-12-21-a5.md)

## 1. Resultado

Para un entero $m\ge1$ sea
$$
G_m=\{\ell\ \text{primo}: d_p\mid m\ell\ \Longrightarrow\ d_p\mid m
\text{ para todo primo impar }p\},\qquad d_p=\operatorname{ord}_{p^2}(2).
$$

Salvo finitas excepciones para cada $m$, son los índices primos para los que $R_m(\ell)=(2^{m\ell}-1)/(2^m-1)$ es libre de cuadrados. Por la [reducción a primos de Wieferich](cocientes-primos.md#1-qué-primos-pueden-estropear-la-construcción), todo índice primo suficientemente grande fuera de $G_m$ exige un primo de Wieferich de orden $b\ell$ para algún $b\mid m$. Sea

$$
\theta=\inf_{m\ge1}\limsup_{X\to\infty}
\frac{|G_m\cap[1,X]|}{\pi(X)}.
$$

**Esbozo pendiente de prueba.** La [revisión interna](../review/2026-12-21-a5-adversarial.md#bloqueantes-antes-de-enviar) identifica pasos pendientes en las secciones 5 a 7. Las consecuencias que usan este argumento quedan sujetas a su demostración.

Supongamos que

1. $\theta>0$,
2. para cada $m,h\ge1$ y cada subgrupo propio de $(\mathbb Z/h\mathbb Z)^\times$ hay infinitos primos de $G_m$ cuyas clases quedan fuera de ese subgrupo.

Entonces para todo $k$ se realiza **cada** tabla de A2, con las diferencias múltiplos de sus $g_{ij}$ y sin nuevas colisiones. Para cada tabla hay incluso una constante $c>0$ y tamaños de caja $X$ arbitrariamente grandes en los que hay al menos
$$
c\, X^k/(\log X)^{\binom{k}{2}}
$$
tuplas ordenadas de exponentes en $[1,X]$ que la realizan.

En particular **basta $\theta>1/2$**. Un subgrupo propio ocupa como máximo la mitad de las clases, y se aplica el [teorema de los números primos en progresiones, teorema 7.4](https://pub.math.leidenuniv.nl/~evertsejh/ant16-7.pdf#page=4). No se exige una proporción mínima en cada clase. La condición 2 solo pide que las clases que se repiten infinitas veces generen el grupo de unidades.

**Consecuencia incondicional.** Si para algún tamaño no se alcanza el supremo, se cumple al menos una de estas dos afirmaciones.

- Para cada $\epsilon>0$ existe $m$ tal que, para **todo** $X$ suficientemente grande, más de la fracción $1-\epsilon$ de los primos $\ell\le X$ dan $R_m(\ell)$ con un divisor cuadrado primo.
- Hay enteros fijos $m,h$ y un subgrupo propio de las unidades módulo $h$ tales que **todo** primo $\ell$ suficientemente grande fuera del subgrupo da $R_m(\ell)$ con un divisor cuadrado primo.

Esto sigue por contraposición, eligiendo cualquier tabla máxima de [A2](digitos.md). La disyuntiva vale ya si falla la realización exigida de una sola tabla. No se han excluido esas alternativas para la base 2. Tampoco se deduce de ninguna de ellas que falte un óptimo. El teorema atañe a la existencia, no a la [decisión de los empates](decision.md).

## 2. Un suministro común de primos

El caso $k=1$ es inmediato. Fijemos $k\ge2$ y una tabla $P$. Usaremos un número fijo de factores primos por diferencia. Se eligen en escalas separadas para que los factores posteriores no estropeen una divisibilidad ya resuelta.

Si $g\mid m$ y $\ell>m$ pertenece a $G_m$, todo $d_p$ que divide a $g\ell$ divide a $g$. En efecto, divide a $m$ y no contiene a $\ell$. En particular $G_m$ está contenido en $G_g$ salvo finitas excepciones. Podemos poner $m=n!$ con $n$ tan grande como sea necesario después de fijar los factores de escalas anteriores.

Sea $\mathcal U=\widehat{\mathbb Z}^{\,\times}$, el grupo compacto de sistemas compatibles de clases reducidas para todos los módulos, con probabilidad de Haar $dz$. Cada clase reducida módulo $h$ tiene medida $1/\varphi(h)$. Para ver un primo $\ell$ como punto $z_\ell$ del grupo usamos su valor habitual en cada coordenada $q$-ádica salvo en $\ell$, donde ponemos 1. Para cualquier módulo fijo todos los primos suficientemente grandes tienen así su clase habitual.

Fijamos $0<\delta<\theta$ y un racional $0<\lambda<\delta/4$. Para $n\to\infty$ se pueden elegir $R_n$ arbitrariamente grandes de forma que
$$
U_n=\{\ell\in G_{n!}:\lambda R_n\le\ell\le R_n,\ \ell>n!\}
$$
tenga masa $\sum_{\ell\in U_n}(\log\ell)/R_n\ge\delta/2$. Basta tomar escalas con proporción superior a $\delta$ y aplicar el teorema de los números primos. En $[\lambda R_n,R_n]$ los logaritmos son $\log R_n+O_\lambda(1)$.

Tras pasar a una subsucesión, las medidas
$$
\frac1{R_n}\sum_{\ell\in U_n}(\log\ell)\,\delta_{(\ell/R_n,z_\ell)}
\quad\text{convergen débilmente a}\quad \rho(t,z)\,dt\,dz,\qquad
0\le \rho\le1,\quad \gamma=\int\rho\ge\delta/2 .
\tag{3}
$$

En efecto, el espacio es compacto metrizable y al usar **todos** los primos de la franja se obtiene $dt\,dz$ por el teorema de los números primos en progresiones, primero en intervalos y clases y después por aproximación uniforme. Toda medida límite queda dominada por esa medida. Extendemos $\rho$ por cero fuera de $[\lambda,1]$. La distribución uniforme de un elemento de $U_n$ converge a $\rho\,dt\,dz/\gamma$ y $|U_n|\sim\gamma R_n/\log R_n$. Los extremos de intervalos tienen medida cero.

## 3. Obtener una franja ancha y corregir las clases

En $\mathbb R\times\mathcal U$, con suma en la primera coordenada y producto en la segunda, ponemos
$$
F(s,z)=\rho(e^{-s},z).
$$
Es no negativa, acotada, de soporte compacto en la coordenada real y de integral positiva. La convolución $F*F$ es continua por continuidad de las traslaciones en $L^2$ y Cauchy y Schwarz. Su integral es positiva. Hay por tanto un intervalo abierto acotado $I\subset(0,\infty)$, una clase reducida $z_0\bmod h$ y $\eta>0$ tales que $F*F\ge\eta$ en esa caja. Las clases reducidas forman una base de abiertos.

Para $r=2a$ con $a$ múltiplo del orden de $z_0$ módulo $h$, $F^{*r}$ queda acotada inferiormente por una constante positiva en
$$
K\times\{z:z\equiv1\bmod h\}
\tag{4}
$$
para todo intervalo compacto $K$ interior a $aI$. En efecto, la convolución de $a$ indicadores de $I$ es positiva en el interior de $aI$, y la de $a$ indicadores de la clase es $\varphi(h)^{1-a}$ en la clase producto. Podemos conseguir cualquier anchura fija aumentando $a$. La constante puede depender de $r$ y $K$.

Falta que todas las diferencias normalizadas estén en la clase de (4). Para cada arista $e=ij$, $0\le i<j<k$, escribimos $g_e=g_{ij}$. Tomamos representantes $s_i$ de los códigos de A2 por el teorema chino para todos los primos $q\le\max(k,h)$, hasta la profundidad
$$
1+v_q(h)+\max_e v_q(g_e).
$$
Se usan los códigos como enteros, prolongándolos con ceros si es necesario. Entonces $(s_j-s_i)/g_e$ es entero y unidad módulo $h$.

Para este $h$ las clases que contienen infinitos primos de $G_{n!}$ forman conjuntos decrecientes que se estabilizan, porque el grupo es finito. El conjunto estable genera todas las unidades por la hipótesis 2. Cada clase estable contiene infinitos primos de $G_m$ para **cualquier** $m$ fijo. Cada unidad es un producto finito de clases estables, ya que las inversas son potencias.

Para cada arista elegimos ahora un producto $v_e$ de primos nuevos de modo que
$$
v_e\equiv(s_j-s_i)/g_e\bmod h,\qquad b_e=g_ev_e,\qquad
d_p\mid b_e\ \Longleftrightarrow\ d_p\mid g_e .
$$
Elegimos los factores uno a uno en las clases indicadas, mayores que $k,h$ y que el producto acumulado de los $g_e$ y de los primos elegidos, y en $G_m$ para $m$ igual a ese producto acumulado. La primera observación de la sección 2 conserva la equivalencia. Todos los factores nuevos son distintos, incluso entre aristas.

Para un parámetro $w$ mayor que todos los primos mencionados y que $k,h$, sea
$$
T=\prod_{q\le w}q^{1+v_q(h)+\max_e v_q(b_e)}.
$$
Tomamos representantes $0\le r_i<T$ conservando los códigos anteriores, usando etiquetas distintas en bases nuevas salvo para los factores de los $v_e$. En la base de un factor de $v_e$ podemos juntar solo los dos extremos de $e$ en el primer dígito y separarlos en el segundo, pues el primo es mayor que $k$. Así
$$
\gcd(r_j-r_i,T)=b_e,\qquad H_e=T/b_e,\qquad c_e=(r_j-r_i)/b_e\equiv1\bmod h .
$$
Cada $H_e$ tiene exactamente los factores primos de $T$, y $c_e$ es coprimo con $H_e$. En las bases de $h$ la precisión adicional asegura la congruencia del cociente.

## 4. Las cajas y los pesos

Fijados los $b_e$, elegimos $r$ como en (4) y $\sigma>0$ de forma que
$$
[\sigma/(2\max_e b_e),\, 3k\sigma]\subset \exp(-K)
$$
para un $K$ de (4). Basta que su longitud supere $\log(6k\max_e b_e)$. Ahora fijamos $w$. Tomamos $r-1$ escalas de (3), con tamaños $R_1,\ldots,R_{r-1}$ y conjuntos $U_1,\ldots,U_{r-1}$, y luego una última escala $L$ con conjunto $S_L$. Aquí numeramos las escalas elegidas, no los índices factoriales originales. Se eligen sucesivamente, de modo que en cada una su factorial sea divisible por $T$ y por todos los primos de los conjuntos anteriores y supere su producto junto con $T$. Es posible porque cada conjunto anterior ya está fijado y es finito. Escribimos
$$
A=\prod_{i<r} R_i,\quad U=\{u_1\cdots u_{r-1}:u_i\in U_i\},\quad J=|U|=\prod_{i<r}|U_i|.
$$

Sean $N=\lfloor \sigma AL/T\rfloor$, $V_i=[(2i+1)N,(2i+2)N)\cap\mathbb Z$, y para $x_i\in V_i$ tomemos $a_i=r_i+Tx_i$. Las formas
$$
h_e(x)=\frac{a_j-a_i}{b_e}=H_e(x_j-x_i)+c_e,\qquad
\tau_e=h_e(x)/(AL)
$$
son positivas y $-\log\tau_e\in K$ para $L$ grande, por las holguras elegidas. Si $h_e=u\ell$ con $u\in U$, $\ell\in S_L$, no hay nuevas colisiones. Se retiran los factores en orden inverso por la sección 2.

Con $c(w)=\prod_{q\le w}(1-1/q)$ sobre todos los primos y $\Lambda'(n)=\log n$ en los primos y cero en los demás enteros, ponemos
$$
\xi_{e,u}=c(w)u\,{\bf1}_{u\mid h_e}\Lambda'(h_e/u),\quad
\nu_e=J^{-1}\sum_{u\in U}\xi_{e,u},\qquad
f_e=J^{-1}\sum_{u\in U}\xi_{e,u}{\bf1}_{S_L}(h_e/u).
$$
Se interpreta como cero cada sumando no entero. No se trunca $\nu_e$ en $L$. Para escalas auxiliares fijas, las formas divididas por $u$ tienen tamaño comparable con $L$ y el teorema de Green y Tao se aplica en todas las cajas.

Seguimos el [lema de recuento relativo usado con dos factores](dos-factores.md#3-pesos-y-recuento-relativo). Probaremos que los $\nu_e$ cumplen la condición de formas lineales y que $0\le f_e\le\nu_e$ tienen discrepancia de rectángulos arbitrariamente pequeña respecto a pesos $0\le g_e^*\le1$ acotados inferiormente por una constante positiva **independiente de las escalas y de $w$**. Los límites son sucesivos. Se toma $L$ tan grande como sea preciso después de las escalas auxiliares, estas tan grandes como sea preciso después de $w$, y $w$ arbitrariamente grande. La función $\rho$ y los datos de las secciones 2 y 3 se mantienen fijos.

## 5. La condición de formas lineales con multiplicadores compuestos

Para cualquier subgrafo del grafo completo con cada vértice duplicado, se elige un $u\in U$ por arista del subgrafo de forma independiente. Se aplica el [cálculo local con dos factores](dos-factores.md#4-comprobar-la-condición-de-formas-lineales) separando por residuos módulo el producto de todos los primos elegidos, sin repetirlos. La razón de que se pueda repetir el cálculo es que los multiplicadores son libres de cuadrados y sus factores son mayores que $w$. Al dividir por un factor elegido $q$ los otros son unidades módulo $q$. La complejidad sigue siendo a lo sumo uno porque cada arista usa dos vértices y el grafo sigue siendo simple.

Los factores hasta $w$ se cancelan. Los mayores que $w$ que no se han elegido dan en conjunto $1+O_k(1/w)$. En una capa $i<r$, si un primo de $U_i$ se usa en $t$ aristas que forman un subgrafo de rango $d$ (número de vértices usados menos componentes), el factor es a lo sumo $q^{t-d}(1-1/q)^{-4\binom{k}{2}}$. Para $t=1$ es $1+O_k(1/q)$. Si $t\ge2$ entonces $d\ge2$ y, al promediar, cada grupo repetido cuesta a lo sumo
$$
O_{k,\gamma,\lambda}(|U_i|^{1-t}R_i^{t-d})=
O_{k,\gamma,\lambda}((\log R_i)^{t-1}/R_i).
$$
Los recuentos se multiplican entre capas porque las elecciones son independientes y los conjuntos disjuntos. El número de capas y de posibles particiones de las aristas es fijo. Las repeticiones son por tanto despreciables. Los errores de Green y Tao tienden a cero con $L$ para elecciones anteriores fijas. Esto da la condición requerida.

Necesitamos también una versión ponderada para una sola arista. Para cualesquiera $0\le d_u\le1$ fijos respecto de los extremos,
$$
\left\|\frac1J\sum_u d_u(\xi_{e,u}-1)\right\|_\square=o(1),
\tag{5}
$$
donde $\|D\|_\square=\sup_{P\subset V_i,Q\subset V_j}|\mathbb E D\,{\bf1}_P{\bf1}_Q|$. En efecto, dos aplicaciones de Cauchy y Schwarz acotan la cuarta potencia por la media del producto en un rectángulo de cuatro aristas. Al expandir los cuatro factores $\xi-1$ y fijar los cuatro multiplicadores sin primos comunes, cada término tiene media $1+O_{k,r}(1/w+\sum_i1/R_i)+o_L(1)$ antes de aplicar su signo y su peso común. Los términos principales se cancelan. Las elecciones con repeticiones aportan $o(1)$ en valor absoluto por la cota anterior. Si se omiten aristas en un término, el exceso $t-d$ de cualquier grupo de factores solo puede disminuir, así que la misma cota sirve. La estimación es uniforme en los pesos.

## 6. Pasar de primos a un modelo acotado

Aproximamos $\rho$ en $L^1(dt\,dz)$ con error $\epsilon$ por una función $0\le P\le1$ constante por intervalos en $[\lambda,1]$ y por clases reducidas de un mismo módulo $D$, y cero fuera de la franja. Esto es posible por la base de abiertos de $\mathcal U$ y la aproximación por escalones. Elegimos esta aproximación **antes** de hacer grande $w$, y luego exigimos $D\mid T/b_e$ en cada arista. Si hace falta se aumentan los exponentes de $T$ hasta $1+v_q(h)+v_q(D)+\max_e v_q(b_e)$, manteniendo las congruencias anteriores. No se añade ningún primo mayor que $w$.

En una arista abreviamos $H=H_e$, $c=c_e$. El modelo propuesto es
$$
g_e^*(x_i,x_j)=\frac1J\sum_{u\in U}
P\!\left(\frac{\tau_e}{u/A},\,c u^{-1}\bmod D\right).
\tag{6}
$$
Se interpreta el segundo argumento por clases. Compararemos primero $f_e$ con la expresión en (6) que tiene cada sumando multiplicado por $\xi_{e,u}$. Al imponer $u\mid h_e$ el residuo de $h_e/u$ módulo $D$ es el usado en (6).

Para cada clase reducida $b\bmod H$, sea
$$
S_b(\alpha)=\frac1L\sum_{\substack{\ell\le L\\\ell\equiv b\bmod H}}
\big({\bf1}_{S_L}(\ell)-P(\ell/L,z_\ell)\big)\Lambda'(\ell)e^{2\pi i\ell\alpha},
\quad
\epsilon_b=\int_{z\equiv b\bmod H}|\rho-P|\,dt\,dz .
$$
En esta suma solo intervienen primos. Para cualquier racional fijo $\alpha_0$ y $C$ fijo, (3) y el teorema de los números primos en progresiones dan
$$
\sup_{|\beta|\le C}|S_b(\alpha_0+\beta/L)|\le \epsilon_b+o_L(1).
$$
Se separan las clases del denominador y se usa una red finita de valores de $\beta$ por equicontinuidad. Las fronteras de los escalones tienen medida cero. Tenemos $\sum_b\epsilon_b\le\epsilon$.

Para cada $\zeta>0$, los puntos con $|S_b|>\epsilon_b+\zeta$ están cubiertos por $O_\zeta(1)$ arcos de longitud $O(1/L)$. Sirve el [mismo cuarto momento y la misma cota de derivada](dos-factores.md#5-quitar-el-sesgo-en-los-subconjuntos-de-extremos), pues los pesos tienen módulo a lo sumo $\Lambda'$. Fijada una frecuencia real $\alpha$, para $b_u\equiv c u^{-1}\bmod H$ solo $O_{\zeta,H}(1)$ multiplicadores pueden dar
$$
|S_{b_u}(u\alpha/H)|>\epsilon_{b_u}+\zeta.
$$
Si dos distintos usasen la misma clase y arco, $u\alpha/H$ quedaría a distancia $O_A(1/L)$ de un racional de denominador acotado por $A$, contradicción cuando $L$ es grande. Aquí $A$ ya está fijo.

Como en el [argumento de Fourier con dos factores](dos-factores.md#5-quitar-el-sesgo-en-los-subconjuntos-de-extremos), la discrepancia está acotada por
$$
\frac{c(w)L}{JN}\sup_\alpha
\left|\sum_u u\,S_{b_u}(u\alpha/H)\right|
\le \frac{c(w)AL}{N}\left(
   \frac1J\sum_u\epsilon_{b_u}+\zeta+O_{\zeta,H}(1/J)\right).
\tag{7}
$$
En la extensión por diferencias se incluyen todos los $\ell\le L$. Cuando $h_e/u>L$ ambos términos son cero. El posible factor de fase común tiene módulo uno.

Es importante que el primer error no se multiplique por un factor creciente con $w$. Fijado $H$, por (3) la fracción de $U_1$ en cada clase reducida es a lo sumo $2/(\gamma\varphi(H))$ para la primera escala suficientemente grande. Lo mismo vale en $U$ al fijar los otros factores. Por tanto
$$
\frac1J\sum_u\epsilon_{b_u}\le \frac{2\epsilon}{\gamma\varphi(H)}.
$$
Ahora $c(w)AL/N\sim c(w)T/\sigma$ y $\varphi(H)=c(w)T/b_e$. Así la parte debida a $\epsilon$ en (7) está acotada por $O_{b_e,\sigma,\gamma}(\epsilon)$ **uniformemente en $w$ y $D$**. Elegido $w$, se hace pequeño $\zeta$, se hacen grandes las escalas auxiliares y por último $L$.

Falta quitar los pesos $\xi_{e,u}$ de (6). Para ello dividimos el intervalo posible de $\tau_e$ en una malla fija de paso menor que $\alpha_1>0$. Para cada $u$ sustituimos la función por su valor en un punto de cada celda de la malla. Para ese $u$ hay a lo sumo un número fijo de celdas que contienen un salto, acotado por el número de extremos de $P$. En cada celda la probabilidad sin peso es $O_{P,k,\sigma}(\alpha_1)+o_L(1)$, con constantes que pueden depender también de los $b_e$. Con peso $\xi_{e,u}$ se obtiene la misma estimación por el teorema de los números primos en la clase $c u^{-1}\bmod H$ y la distribución triangular de $x_j-x_i$. En efecto, cada valor de la diferencia tiene a lo sumo $N$ representaciones y el intervalo para $\ell=h_e/u$ tiene longitud a lo sumo $\alpha_1 AL/u$. El factor al normalizar es $c(w)AL/(N\varphi(H))\sim b_e/\sigma$.

Para la malla fija, en cada celda se aplica (5) con los valores constantes elegidos para cada $u$. El indicador de esa celda es una franja diagonal en $V_i\times V_j$. Se aproxima por una unión de rectángulos de una partición fija en ambos ejes. Los rectángulos que tocan el borde tienen área relativa arbitrariamente pequeña al refinar la partición. Su coste con pesos también es pequeño por (5) con $d_u=1$, aplicado al número fijo de rectángulos de borde. Elegimos primero la malla y la partición para el error deseado, después $w$ suficientemente grande y luego las escalas. Esto prueba que se pueden hacer simultáneamente arbitrarias las precisiones de la condición de formas lineales y de $\|f_e-g_e^*\|_\square$.

## 7. El modelo acotado es positivo en todas las cajas

Para $\tau$ en el intervalo fijado y cualquier $z\in\mathcal U$ que represente $c$ en los módulos $D$ y $h$, la expresión (6) converge al hacer grandes las escalas auxiliares a
$$
\gamma^{1-r}\int P\!\left(\frac{\tau}{\prod_i t_i},\,z\prod_i z_i^{-1}\right)
                 \prod_{i<r}\rho(t_i,z_i)\,dt_i\,dz_i .
\tag{8}
$$
Esto se sigue de (3) y del producto de las distribuciones independientes. La convergencia es uniforme en las clases, que son finitas, y en $\tau$. En efecto, en cada clase la distribución límite de $\prod t_i$ carece de átomos, así que sus funciones de distribución convergen uniformemente por monotonía y una malla finita. La integral de una función escalonada como $P$ se obtiene por diferencias de esas funciones.

Sustituir $P$ por $\rho$ en (8) cuesta $O_{\gamma,r,\lambda}(\epsilon)$ uniformemente. Fijados todos los factores salvo el primero, el cambio de variable $y=\tau/(t_1\prod_{2\le i<r}t_i)$ satisface $|dt_1/dy|=t_1/y\le1/\lambda$ en el soporte del error. En la otra coordenada se conserva la medida de Haar. Basta usar $\rho\le1$ para el primer factor e integrar los demás.

En la integral con $\rho$ hacemos $t_i=e^{-s_i}$. Cada jacobiano es al menos $\lambda$ en el soporte. Obtenemos como cota inferior
$$
\gamma^{1-r}\lambda^{r-1} F^{*r}(-\log\tau,z).
$$
Es uniformemente positiva por (4), ya que $c\equiv1\bmod h$. Por tanto se puede fijar una constante $\kappa>0$ independiente de la aproximación y conseguir $g_e^*\ge\kappa$ en todas las aristas, tomando $\epsilon$ pequeño y las escalas grandes. Para elegir $z$ basta la compatibilidad de las clases, pues $c$ es unidad en ambos módulos.

Con $s=\binom k2$, el [teorema 2.17 de Conlon, Fox y Zhao](https://arxiv.org/pdf/1305.5440#page=7) da $\mathbb E\prod_e f_e\ge\kappa^s/2$ eligiendo las precisiones anteriores para un error menor que $\kappa^s/2$. Es legítimo fijar primero $\kappa$ por (4), escoger la precisión del teorema y solo entonces la aproximación por escalones. Fijadas $w$ y las escalas auxiliares lo bastante grandes, la desigualdad vale para $L$ arbitrariamente grande en la sucesión. También se puede ver este último paso por contradicción tomando una diagonal en la que ambas precisiones tiendan a cero.

Cada peso es a lo sumo $c(w)A\log L$. Hay al menos una constante positiva por $N^k/(\log L)^s$ tuplas válidas, y sus exponentes están en $[1,(2k+1)TN]$. Todos son distintos y cada tupla de parámetros da una tupla distinta de exponentes. Como solo varía $L$ en este último paso, se obtiene la cota de la sección 1 y termina la demostración.

## 8. Qué parte de las hipótesis es necesaria

La [obstrucción por subgrupos](subgrupos.md) prueba la necesidad de la condición 2 si se quieren realizar todas las tablas, incluso limitándose a las que llenan las ramas de A2. Bajo la condición 1 se obtiene así una equivalencia para ese problema. Para la existencia de óptimos basta una tabla máxima por tamaño. La [cota de escasez](realizacion.md#8-una-consecuencia-para-la-escasez-de-los-propios-óptimos) se aplica directamente a las listas óptimas.

**Si ya hay un representante.** Bajo la sola hipótesis 1, para una tabla fija la existencia de una lista que realiza sus particiones efectivas equivale a disponer de al menos $cX^k/(\log X)^{\binom{k}{2}}$ representantes en cajas arbitrariamente grandes. En efecto, reordenamos las etiquetas según una realización $s_0<\cdots<s_{k-1}$ y tomamos directamente $b_e=s_j-s_i$. Ya se tiene $(s_j-s_i)/b_e=1$ para cada arista. En la sección 3, una vez obtenido (4), se omite la elección de factores correctores y se toman $r_i\equiv s_i\bmod T$, con $w$ mayor que todos los factores de las diferencias. Se cumplen las condiciones de máximo común divisor y de clase 1 para todas las aristas. La prueba desde la sección 4 conserva ahora los periodos de los $b_e$ y da la misma cuenta. Se puede imponer además cualquier módulo fijo en $T$.

En particular, bajo $\theta>0$ para cada tamaño hay o bien **ninguna lista óptima**, o bien al menos esa cantidad en una sucesión de cajas. Esta afirmación se aplica aunque se desconozca si las clases de los primos buenos generan todas las unidades.

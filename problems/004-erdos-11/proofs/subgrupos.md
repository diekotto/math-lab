# A5 · Una obstrucción por clases de residuos

[Objetivo](../rutas/optimos.md) · [Criterio suficiente](escalas.md) · [Lema formalizado](../lean/Erdos11/Realizacion.lean)

Escribimos $d_p=\operatorname{ord}_{p^2}(2)$ y

$$
G_m=\{\ell\ \text{primo}:d_p\mid m\ell\Longrightarrow d_p\mid m\ \text{para todo primo impar }p\}.
$$

**Teorema.** Si para tamaños arbitrariamente grandes se realizan **todas** las tablas de A2 en los periodos efectivos, para cada $m,h\ge1$ y cada subgrupo propio $H$ de las unidades módulo $h$ hay infinitos primos de $G_m$ fuera de $H$. Basta suponerlo para las tablas que usan en cada nodo todos los hijos posibles. No se piden proporciones positivas ni divisibilidades adicionales.

Así, bajo la hipótesis $\theta=\inf_m\limsup_X |G_m\cap[1,X]|/\pi(X)>0$, la condición de subgrupos es **necesaria y suficiente** para la realización de todas las tablas, por el [teorema de las escalas](escalas.md#1-resultado). La necesidad no usa $\theta$. Tomar $h=3$ y $H=\{1\}$ ya fuerza infinitos índices primos $\ell\equiv2\bmod3$ con $(2^{m\ell}-1)/(2^m-1)$ libre de cuadrados, para cada $m$ fijo. Esto refuerza el [argumento de las unidades](cocientes-primos.md#6-una-condición-necesaria-para-realizar-todas-las-tablas).

## 1. Cómo fijar exactamente varias valuaciones

Llamemos $L(g)$ al mínimo común múltiplo de los periodos $d_p$ que dividen a $g$. En una pareja con dato $g$ de A2, una diferencia positiva $x$ que realiza sus particiones tiene $L(x)=L(g)$. Usaremos que se pueden fabricar múltiplos $G$ de $m$ con $L(G)=G$ y para los que cualquier $x$ con $L(x)=G$ tenga las mismas valuaciones que $G$ en un conjunto finito de primos.

Fijemos $z>\max(6,m,h)$ y $B=z!$. Para todo múltiplo $t$ de $B$ podemos elegir un primo de orden ordinario $t$ en base 2, por [Bang y Zsigmondy](https://mathworld.wolfram.com/ZsigmondyTheorem.html) para $2^t-1$ con $t>6$. Cada primo $p$ así elegido es mayor que $z$, congruente con 1 módulo $B$ y por tanto con 1 módulo $h$. Además $d_p=t$ o $p t$ por el [lema de levantamiento](../lean/Erdos11/Elevacion.lean).

Para cada primo $q\le z$ elegimos $p_q$ de orden ordinario $Bq$ y $r_q$ de orden ordinario $Bp_q$. Sea

$$
G_0=\operatorname{mcm}_{q\le z}d_{r_q}.
$$

Entonces $B\mid G_0$ y $L(G_0)=G_0$. Cada $d_{r_q}$ es $B p_q$ o $B p_q r_q$. En particular $G_0$ tiene exactamente las mismas valuaciones que $B$ en los primos hasta $z$ y todos sus factores primos mayores que $z$ están en la clase 1 módulo $h$. Por otra parte, $d_{p_q}$ es $Bq$ o $Bq p_q$. Divide a $qG_0$ y no a $G_0$. Así, cuando una diferencia múltiplo de $G_0$ tiene prohibido ese periodo, su cociente por $G_0$ no puede contener $q$.

Es importante imponer el múltiplo común $B$ en los **dos** órdenes ordinarios. Si se eligieran simplemente potencias de $q$ y luego el orden $p_q$, podrían entrar en $G_0$ nuevos primos fuera de $H$ sin control sobre sus potencias en las diferencias.

## 2. Dos clases disjuntas de diferencias

Supongamos que la conclusión del teorema es falsa para $m,h,H$. Podemos tomar $z>2(2h+1)$ en la construcción anterior tan grande que todos los primos $\ell>z$ de $G_m$ tengan clase en $H$.

Tomamos un primo $a>G_0$ fuera de $H$, por [Dirichlet](https://math.mit.edu/classes/18.785/2021fa/LectureNotes18.pdf#page=1) en una clase reducida exterior. Entonces $a\notin G_m$. Existe un periodo que divide a $ma$ y no a $m$, necesariamente $ba$ con $b\mid m$.

Elegimos $p$ de orden ordinario $Ba^2$ y $r$ de orden ordinario $Bp$. Ponemos $G=\operatorname{mcm}(G_0,d_r)$. De nuevo los factores que se añaden son congruentes con 1 módulo $B$ y esta vez mayores que $a$. Así $a\nmid G$ y $d_p$ divide a $Ga^2$ pero no a $Ga$. Ahora $L(G)=G$ y $L(Ga)=Ga$, pues el periodo $ba$ fuerza el factor $a$ en la segunda igualdad.

Para $g=G$ o $Ga$, toda diferencia positiva $x$ con $L(x)=g$ es $g n$ con las siguientes propiedades.

- El entero $n$ no contiene ningún primo $q\le z$ por la sección 1. Ninguna ampliación de $G_0$ ha cambiado esas valuaciones.
- Tampoco contiene $a$. Para $g=G$ lo impide el periodo $ba$, y para $g=Ga$ lo impide $d_p$.
- Si $\ell>z$ es un primo fuera de $H$ distinto de $a$, hay un periodo $b'\ell$ con $b'\mid m$. Este primo $\ell$ no divide a $g$ porque todos los factores de $G$ mayores que $z$ tienen clase 1. Si $\ell\mid n$ aparecería el periodo adicional $b'\ell$.

En consecuencia $n$ es unidad módulo $h$ con clase en $H$, por factorización. La diferencia **absoluta** $x/G$ tiene clase en $H$ si $g=G$ y en $aH$ si $g=Ga$. Estas clases laterales son disjuntas. No se presupone que $-1$ esté en $H$.

## 3. Una tabla que exige demasiadas parejas

Sea $s=2h+1$. Distinguimos $s$ etiquetas de la izquierda y $s$ de la derecha. Para todo $k$ suficientemente grande existe una tabla de A2, con todas las ramas llenas en el sentido de [A2, sección 2](digitos.md#2-refinamiento-simultáneo), que tiene entre sus dos lados los valores

$$
g_{ij}=\begin{cases}Ga&i=j,\\ G&i\ne j.\end{cases}
$$

Para cada primo $q\mid G$ se mantienen juntas las $2s$ etiquetas durante $v_q(G)$ niveles. En cada nivel se ponen $q-1$ auxiliares en los otros hijos. Después se separan los dos lados en dos hijos, ocupando con auxiliares los restantes si los hay. En la base $a>2s$ cada pareja diagonal tiene su propio hijo en el primer nivel y sus dos etiquetas se separan en el segundo. Se pueden usar auxiliares para llenar los demás hijos del primer nivel. Estas son finitísimas exigencias y las mismas auxiliares se reutilizan en bases distintas. En toda otra base prima $q$ se tiene $q>z>2s$, así que las $2s$ etiquetas pueden tener primeros dígitos distintos. Se completa cada árbol con $\min(q,t)$ hijos en cada nodo de $t$ etiquetas, lo que respeta la profundidad de A2. En las bases $q\ge k$ se usa directamente el índice de la etiqueta.

Supongamos que hay una realización en los periodos efectivos. Todos los exponentes de los dos lados son congruentes módulo $G$, pues lo son en cada pareja cruzada y el grafo bipartito es conexo. Restamos el residuo común y dividimos por $G$. Ahora las distancias de cada pareja diagonal tienen clase en $aH$ y todas las distancias cruzadas entre índices distintos tienen clase en $H$.

En cada pareja diagonal llamamos $u_i$ al extremo mayor y $v_i$ al menor. Coloreamos por el lado del extremo mayor y por $u_i\bmod h$. Hay a lo sumo $2h$ colores. Si dos índices $i\ne j$ repiten color, podemos suponer $u_i\ge u_j$. Entonces $u_i-v_j$ es una distancia cruzada positiva y es congruente con $u_j-v_j$ módulo $h$. Es imposible que la primera tenga clase en $H$ y la segunda en $aH$. El lema [paresResiduo](../lean/Erdos11/Realizacion.lean) comprueba esta última cota con predicados arbitrarios de residuos.

La contradicción excluye la realización de la tabla para **cada** tamaño suficientemente grande. Prueba el teorema. Para refutar la existencia de óptimos con esta vía sería necesario excluir todas las tablas ganadoras de un mismo tamaño. No se ha demostrado que unas tablas ganadoras deban contener la configuración de esta sección.

# Un giro de tres coordenadas impide llegar a 1533

**Teorema.** Sea $G\subset Q_9$ sin ciclos de longitud cuatro, invariante al permutar cíclicamente tres coordenadas dejando fijas las otras seis. Entonces $|E(G)|\le1532$. No hay hipótesis sobre la paridad de los cuadrados.

Esto vale también después de permutar los bits o intercambiar cero y uno en cualquier conjunto de ellos. El teorema se refiere a **un solo** ciclo de longitud tres. No cubre una rotación simultánea de tres ternas.

**Antecedente utilizado.** Por el [teorema 1.2 de Zhou y colaboradores](https://arxiv.org/abs/2611.27284v3), cada cara de dimensión ocho contiene a lo sumo 682 aristas. La única aplicación es (1).

## 1. Cuatro grafos y cuatro conjuntos

Escribimos $Q_9=Q_3\times Q_6$ y llamamos posición a un vértice de $Q_6$. Las caras paralelas a $Q_6$ son, por niveles de peso en los tres primeros bits,

$$A,\quad B,B,B,\quad C,C,C,\quad D.$$

Escribimos $a,b,c,d$ para sus números de aristas. Los tres enlaces desde 000 están elegidos en el mismo conjunto de posiciones $S$, y los tres desde 111 en $T$. Las seis aristas intermedias de $Q_3$ forman un hexágono. Los dos tríos alternos tienen conjuntos de posiciones $L,R$. Sean

$$X=V(Q_6)\setminus S,\qquad Y=V(Q_6)\setminus T,\qquad U=L\cap R,\qquad W=V(Q_6)\setminus(L\cup R).$$

Ponemos $p=|X|,\ q=|Y|,\ u=|U|,\ w=|W|,\ k=p+q$. En $U$ están elegidos los seis lados del hexágono, así que ninguno de los dos tríos exteriores puede aparecer. Por tanto $U\subset X\cap Y$. Además todo vecino de $U$ en $J=B\cap C$ pertenece a $W$, pues cada uno de $L,R$ es independiente en $J$. En particular $U$ es independiente en $J$.

Supongamos que $m=|E(G)|\ge1533$. Cada dirección del giro contiene $|S|+|T|+|L|+|R|=192-k+u-w$ aristas. Las otras aristas están en dos caras opuestas. Así $192-k+u-w\ge1533-2\cdot682=169$. Obtenemos

$$k\le23+u-w,\qquad p,q\ge u,\qquad p,q,u\le23-w.\tag{1}$$

## 2. Dos estimaciones en seis dimensiones

**Grados altos.** Si $B$ tiene $b$ aristas y $n_6(B)$ vértices de grado seis, entonces

$$2b+n_6(B)\le264.\tag{2}$$

Usamos la cuenta de estrellas de tres brazos de [Zhou y colaboradores](../literature.md#pregunta-y-cotas). En una clase de paridad de $Q_6$, $\sum\binom{d_v}3\le160$. Cada una de las 160 caras de dimensión tres admite a lo sumo una estrella completa de esa paridad, porque dos centros distintos de la misma paridad están a distancia dos y cerrarían un cuadrado. Restando $6d_v-20$ a cada término queda un presupuesto por paridad de $800-6b$. Los costes para grados de cero a seis son $20,14,8,3,0,0,4$.

De aquí $b\le133$. Si $b=133$, todos los grados son cuatro o cinco y faltan dos estrellas por paridad. Dentro de cada cara de dimensión cinco los grados son tres, cuatro o cinco, de modo que cada uno aporta uno módulo tres al número de estrellas. Las que faltan en esa paridad son $40-16=24$ módulo tres, es decir cero módulo tres, y como mucho dos. No faltaría ninguna en ninguna cara de dimensión cinco, imposible porque cada cara de tres está contenida en alguna de cinco.

Los seis vecinos de un vértice de grado seis tienen suma de grados a lo sumo $6+\binom62=21$. Por cada pareja de direcciones a lo sumo uno de los dos lados lejanos está elegido. Esto consume al menos nueve unidades en grados por debajo de cuatro en la otra paridad. Los entornos de dos centros de grado seis no se solapan, porque dos centros a distancia dos cerrarían un cuadrado. En $b=132$ el presupuesto de ocho por paridad excluye todo centro. Para $b\le131$ tenemos $13n_6(B)\le1600-12b$ contando centros y déficits por separado. Redondear hacia abajo da (2).

**Aristas que faltan junto a un conjunto.** Para el grafo $A$ y $X\supset U$, sea $\ell_A$ el número de aristas de $Q_6$ ausentes de $A$ con al menos un extremo en $X$. Escribimos $e(U)$ para las aristas del cubo dentro de $U$ y $d_X^Q(v)$ para el número de vecinos de $v$ en $X$ dentro del cubo. Con $z_+=\max(z,0)$ definimos

$$r_X=e(U)+\sum_{v\in X\setminus U}(d_X^Q(v)-1)_+,\qquad
\rho_X=p-\ell_A-\tfrac12 r_X.$$

Existe un conjunto $F_X\subset X$ de $f$ vértices, sin dos a distancia dos, tal que

$$\rho_X\le\min\left(g(p), f+\frac{p-u}{2}\right),\qquad
g(p)=\max\left(8,\frac{p+35}6,\frac{p+18}4\right),\qquad f\le8.\tag{3}$$

Para probarlo reducimos $X$ y modificamos una copia de $A$ sin disminuir la diferencia entre el tamaño del conjunto y el número de ausencias incidentes. $r_X$ se mide siempre en el conjunto original.

1. Si una arista ausente sale del conjunto, quitamos su extremo interior del conjunto. Se descuenta al menos una ausencia.
2. Cuando ninguna sale, descartamos las componentes con ciclos del grafo de aristas ausentes en el conjunto. Cada una tiene al menos tantas aristas como vértices.
3. Si una hoja de un árbol no trivial tiene un solo vecino del cubo en el conjunto, quitamos la hoja del conjunto y añadimos su arista ausente al grafo elegido. Borramos del grafo elegido las aristas con ambos extremos fuera del conjunto reducido. Cada cuadrado por la arista añadida tiene un lado desde la hoja hacia el exterior, ahora borrado. El número de ausencias incidentes y el tamaño disminuyen ambos en uno.

Repetimos hasta que no haya ningún paso aplicable. La diferencia resultante es $f+t$, donde $f$ cuenta los vértices aislados del bosque de ausencias y $t$ los árboles no triviales. Los aislados tienen grado seis en la copia modificada de $A$. Forman el conjunto $F_X$. Por paridad hay a lo sumo cuatro. En efecto, entre $s$ de ellos de la misma paridad, las distancias son al menos cuatro y su suma es a lo sumo $6\lfloor s^2/4\rfloor$ contando coordenada a coordenada. Esto da $s\le4$.

Si hay cuatro en una paridad, cada coordenada separa dos y dos por igualdad. Cualquier otro punto de esa paridad está a distancia dos de al menos dos de los cuatro, pues la suma de las distancias vale doce. Las dos parejas de direcciones que los separan del punto son disjuntas, dado que los cuatro distan al menos cuatro entre sí. Para no cerrar los dos cuadrados, el punto necesita al menos dos aristas ausentes. Por ello ningún árbol no trivial tiene una hoja en esa paridad.

Todos los vértices de los árboles no triviales tienen al menos dos vecinos en el conjunto original, por el paso 3. Cada árbol aporta al menos uno a $r_X$, bien por un vértice fuera de $U$, bien por una arista dentro de $U$. Luego $\rho_X\le f+t/2$. Si $f=8$, no puede haber hojas y $t=0$. Si $f=7$, cada árbol no trivial tiene al menos tres vértices, luego $t\le(p-7)/3$. Para $f\le6$ basta $t\le(p-f)/2$. Se obtiene $g(p)$.

Finalmente, si los árboles no triviales tienen $n_1$ vértices en $U$ y $n_2$ fuera, entonces $n_1\le e(U)+e(U,X\setminus U)/2$ y $n_2\le\sum_{X\setminus U} d_X^Q(v)/2$, contando sus dos vecinos mínimos. De aquí $r_X\ge n_1+n_2-(p-u)\ge2t-(p-u)$. Resulta la segunda cota de (3). Usaremos la misma estimación para $D,Y$, con notación $r_Y,\rho_Y,F_Y$.

## 3. Cuánto cuestan los enlaces repetidos

Sea $J'$ el grafo de las aristas de $J$ entre $U$ y $W$, quitando una arista arbitraria en cada punto de $W$ que tenga seis vecinos en $U$ dentro de $J$. Sea $E=|E(J')|$. En particular $E\le5w$. Vamos a probar

$$m\le1488+k-u-3w+E+\rho_X+\rho_Y
\le1511+E-4w+\rho_X+\rho_Y.\tag{4}$$

En $S$ no puede haber una arista común a $A,B$. Como $Q_6$ tiene 192 aristas, contando las ausencias con ambos extremos en $S$ y las demás por separado obtenemos

$$a\le192-b+\sum_{v\in X}d_B(v)-e_B(X)-\ell_A,$$

donde $e_B(X)$ cuenta las aristas de $B$ dentro de $X$. Análogamente para $D,C,Y$. Sumamos en $m=a+d+3b+3c+3(192-k+u-w)$. En $X\setminus U$ escribimos $d_B=5+[d_B=6]-(5-d_B)_+$, y análogamente para $C$ en $Y\setminus U$. En $U$ tenemos

$$\sum_{v\in U}(d_B(v)+d_C(v))=6u+E_0-Z,$$

donde $E_0$ es el número de aristas entre $U$ y $W$ antes de recortar $J$, y $Z$ cuenta las incidencias desde $U$ en aristas ausentes en ambos grafos. Esto vale porque los únicos vecinos comunes de $B,C$ desde $U$ están en $W$.

Por (2), $2b$ más los grados seis en $X\setminus U$ es a lo sumo 264 menos el número $n_B$ de grados seis fuera de $X\setminus U$. Definimos $n_C$ del mismo modo para $Y\setminus U$. Sustituyendo queda

$$m\le1488+2k-u-3w+E_0-\ell_A-\ell_D-P,$$

$$P=n_B+n_C+Z+e_B(X)+e_C(Y)
+\sum_{v\in X\setminus U}(5-d_B(v))_+
+\sum_{v\in Y\setminus U}(5-d_C(v))_+.$$

Afirmamos que $P\ge(r_X+r_Y)/2+E_0-E$. Para comprobar que no se gasta dos veces el mismo término, repartimos así las contribuciones.

- Cada arista del cubo dentro de $U$ aporta al menos uno, en $e_B(X)$, $e_C(Y)$ o, si falta en ambos, en $Z$. Esto cubre las dos medias copias de $e(U)$.
- A cada vértice $v\in X\setminus U$ le asignamos la mitad de cada arista de $B$ que lo une a $X$. Si $h$ es el número de tales aristas, $(5-d_B(v))_++h/2\ge (d_X^Q(v)-1)_+/2$, pues $d_X^Q(v)-h\le6-d_B(v)$. Los dos extremos de una arista reciben a lo sumo su valor completo. Hacemos lo mismo en $Y\setminus U$ con $C$.
- Por cada vértice de $W$ recortado al formar $J'$ basta recuperar una unidad. Si no está en $X\setminus U$, se cuenta en $n_B$. Si está, sus seis aristas de $B$ a $U$ tienen todavía media unidad libre cada una. Los vértices recortados son distintos y disjuntos de $U$.

Esto prueba la primera desigualdad de (4) por definición de $\rho_X,\rho_Y$. La segunda usa (1).

## 4. La contradicción numérica

De (4) necesitamos
$$22\le E-4w+\rho_X+\rho_Y\le w+2g(23-w).\tag{5}$$

En un grafo bipartito sin cuadrados con $l$ aristas y partes de tamaños $s,w$, todo par de la segunda parte tiene a lo sumo un vecino común. Por tanto

$$l-s\le\binom w2,\qquad 2l-3s\le\binom w2.\tag{6}$$

Basta sumar $\binom{d}2\ge d-1$ o $\binom{d}2\ge2d-3$ en la primera parte. Se admite una parte vacía.

- Para $w=0,1,2$ el último miembro de (5) es menor que 22. Para $w=3$ se necesita igualdad, luego $p=q=20$ y por (1) $u=20$. Pero (3) da entonces $\rho_X,\rho_Y\le8$.
- Si $8\le w\le11$, aplicando (6) a $J'$ con $s=u\le23-w$ obtenemos $E-4w\le(3(23-w)+\binom w2)/2-4w\le 9/2$. Si $w\ge12$, al intercambiar partes obtenemos $E-4w\le(55-5w)/2$ porque $u\le11$. En ambos casos $\rho_X+\rho_Y\le2g(15)=50/3$, insuficiente.

Queda $4\le w\le7$. Los vértices de $F_X\cap U$ tienen vecindarios disjuntos en $W$ por (3), así que al quitarlos de $J'$ se pierden a lo sumo $w$ aristas. Quedan como mucho $p-|F_X|$ vértices del lado de $U$. Por (6),

$$p-|F_X|\ge R=\max\left(E-w-\binom w2,\ \left\lceil\frac{2(E-w)-\binom w2}{3}\right\rceil\right).$$

Análogamente $q-|F_Y|\ge R$. Usando (3) y (1) otra vez,

$$\rho_X+\rho_Y\le 3k/2-u-2R\le46-2w-2R.\tag{7}$$

La cota inferior de $E$ se obtiene de $22+4w-2g(23-w)$ redondeando hacia arriba.

| $w$ | $E$ mínimo | $R$ mínimo | Cota de (7) | Cota para $E-4w+\rho_X+\rho_Y$ usando $E\le5w$ |
|---:|---:|---:|---:|---:|
| 4 | 20 | 10 | 18 | 22 |
| 5 | 24 | 10 | 16 | 21 |
| 6 | 29 | 11 | 12 | 18 |
| 7 | 33 | 11 | 10 | 17 |

La primera fila exige igualdad en (7), en particular $u=23-w=19$, con $p=q=u$. De nuevo (3) da $\rho_X+\rho_Y\le16$. En todos los casos se contradice (5).

La prueba usa la cota general en dimensión ocho, pero no requiere clasificar los grafos que la alcanzan ni enumerar grafos de seis dimensiones.

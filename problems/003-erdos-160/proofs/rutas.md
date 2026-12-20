# Reducción a enteros de tamaño casi lineal

Para $k\ge3$ fijo usamos la [pieza $T$ con contactos $x<y$](complejidad.md#de-una-igualdad-forzada-a-una-desigualdad-forzada). Necesita $k$ colores, con ellos admite cualquier pareja de colores distintos en los contactos y ninguna pareja igual. Con $k+1$ admite también una pareja igual. Escribamos $D=y-x$ y $M=\max T-\min T$.

**Teorema.** Dado un grafo simple de $r\ge1$ aristas sin aislados, se puede construir en tiempo polinómico un conjunto de enteros positivos $S$, junto con una coloración válida de $k+1$ colores, tal que

$$
\begin{aligned}
 h(S)&\in\{k,k+1\}, \qquad h(S)=k\ \Longleftrightarrow\ G\text{ admite una coloración propia con }k\text{ colores},\\
 |S|&=O_k(r\sqrt{\log(r+2)}),\\
 \max S&\le r\exp(O_k(\sqrt{\log(r+2)})).
\end{aligned}
$$

Cada punto está en al menos una progresión y en a lo sumo una constante que solo depende de $k$. El tamaño se mide frente al grafo de partida. Para la afirmación de incidencia mínima quitamos de $T$ cualquier punto ajeno a todas sus filas. Ningún contacto puede estar aislado porque se podría recolorear para igualarlo al otro. La pieza sigue teniendo las mismas propiedades.

La dificultad es codificar una red grande de copias sin introducir filas entre ellas. Se asigna a cada vértice una dirección de varias cifras. Cada arista solo puede alterar una cifra de dirección. La suma de cuadrados evita que las direcciones introduzcan progresiones entre copias que comparten etiquetas.

## 1. Direcciones que cambian de cifra en cifra

Por la [sustitución de vértices por copias](complejidad.md#pasar-a-enteros-pequeños) podemos empezar con un grafo de grado acotado por $2k-1$ y $n=O_k(r)$ vértices, $n\ge2$. Asignamos a sus vértices direcciones distintas en $\{0,\ldots,b-1\}^d$, donde

$$d=\left\lceil\sqrt{\log_2 n}\right\rceil,\qquad b=2^d,\qquad n\le b^d<n\,2^{2d}.$$

Orientamos las aristas y separamos en un número acotado de grupos de modo que en cada uno los orígenes sean distintos y los destinos sean distintos. Basta numerar las salidas y las entradas de cada vértice y agrupar por las dos etiquetas de puerto. En cada grupo, las parejas de direcciones forman una biyección parcial que extendemos arbitrariamente a una permutación de las $b^d$ direcciones.

**Rutas de Beneš.** Para cualquier permutación basta una sucesión de $2d-1$ etapas que solo pueden modificar las cifras

$$1,2,\ldots,d-1,d,d-1,\ldots,2,1,$$

en este orden. En cada capa las direcciones de las rutas son distintas. Para $d=1$ basta una etapa. En otro caso se forma un multigrafo bipartito con los sufijos de longitud $d-1$ a izquierda y derecha. Cada ruta pedida es una arista entre los sufijos inicial y final. Cada lado tiene grado $b$. Por el teorema de Hall se puede dividir en $b$ emparejamientos perfectos. En efecto, por conteo de aristas cada conjunto de $t$ vértices de la izquierda tiene al menos $t$ vecinos. Al quitar el emparejamiento, el grado disminuye en uno en ambos lados. Se repite el argumento mientras el grado sea positivo.

La primera etapa escribe como primera cifra el índice del emparejamiento. En cada emparejamiento los sufijos se permutan por inducción sin tocar esa primera cifra. En la última etapa se escribe la primera cifra de destino. Este es el argumento clásico de reordenación de la red. Encontrar los emparejamientos por caminos aumentantes basta para el tiempo polinómico. Las rutas auxiliares solo sirven para obtener la permutación y no se incluyen en el grafo.

## 2. Un grafo equivalente con pocas funciones distintas

Para cada arista original orientada $u\to v$ de un grupo, tomamos su ruta de direcciones $a_0,\ldots,a_{2d-1}$. Partimos del propio vértice $p_0=u$. Por cada etapa $i$ creamos un nuevo vértice $p_i$ de dirección $a_i$. Forzamos $p_{i-1}$ y $p_i$ a tener el mismo color conectando ambos a todos los vértices de un nuevo grafo completo de $k-1$ vértices, de dirección $a_{i-1}$. Se termina con la arista $p_{2d-1}v$. Esta es la única arista que pide colores distintos entre el final de la ruta y el destino. Debe mantenerse también cuando $d=1$.

El grafo $H$ obtenido es sencillo, de grado acotado en función de $k$, con $O_k(rd)$ aristas. La coloración propia con $k$ se transporta en ambos sentidos. La igualdad forzada lleva el color de $u$ hasta el final de la ruta, y los vértices de cada grafo completo disponen de los otros $k-1$ colores.

Llamaremos **función** de un vértice al dato que indica si es un vértice inicial del grafo o, en caso contrario, su grupo, etapa y puesto dentro de la etapa. El puesto indica si es $p_i$ o uno de los $k-1$ miembros numerados del grafo completo. Hay $O_k(d)$ funciones. La pareja de función y dirección identifica unívocamente a un vértice. Para los vértices $p_i$ lo garantiza que las rutas de una misma capa no se cruzan, y para los de cada grafo completo se aplica la misma propiedad a la capa anterior.

Para cada función $s$, sea $J_s$ el conjunto de índices de cifras que cambian en alguna arista incidente a esa función. Cada $J_s$ tiene a lo sumo dos elementos. Un vértice intermedio solo ve dos etapas consecutivas, un miembro de un grafo completo solo ve el cambio de su etapa y un vértice inicial solo ve la primera cifra o direcciones idénticas. Los dos extremos de una arista siempre tienen funciones distintas.

## 3. Separar las copias con etiquetas

La etiqueta de un vértice de función $s$ y dirección $a$ es

$$\tau=\left(s,\sum_{j=1}^d a_j^2,(a_j)_{j\in J_s}\right).$$

Solo hay $R=O_k(d^2 b^4)$ etiquetas distintas. Fijada una pareja de etiquetas adyacentes $\tau,\nu$ con funciones $s,t$, pongamos $I=J_s\cap J_t$. En **cada** arista de esas etiquetas, las direcciones coinciden fuera de $I$. Dentro de $I$ las cifras de cada extremo están determinadas por su etiqueta. Al restar sus cuadrados de la norma cuadrada obtenemos la misma suma de cuadrados exterior en los dos extremos y en todas las aristas con esas etiquetas.

Orientamos todas las aristas según un mismo orden de etiquetas. Para dos direcciones $a,c$ adyacentes de etiquetas $\tau<\nu$ y parámetro $z\in T$, usamos el vector

$$
\left((y-z)e_\tau+(z-x)e_\nu,\quad (y-z)a+(z-x)c\right).
$$

La primera parte es la representación en [vectores unitarios](complejidad.md) del grafo simple de etiquetas. La segunda son las $d$ cifras de dirección con los mismos coeficientes. El vector de un contacto es $(D e_\tau,Da)$ o $(D e_\nu,Dc)$ y solo depende del vértice.

**Inyectividad.** La primera parte distingue los contactos de los puntos interiores de las copias, donde por interior entendemos cualquier $z\notin\{x,y\}$, incluso si está fuera del intervalo entre los contactos. Un contacto recupera su vértice por la dirección. En un interior se recuperan las dos etiquetas y $z$. Fuera de $I$ se recupera la dirección común dividiendo por $D$, y dentro de $I$ ambas etiquetas dan las cifras restantes. Se recupera así la arista concreta y el punto dentro de ella.

**Progresiones.** Una progresión vectorial de cuatro puntos distintos proyecta en la primera parte a una constante o a cuatro vectores distintos en progresión.

- Si es un contacto constante, las cuatro direcciones se encuentran en una misma esfera y forman una progresión. Deben ser iguales. Esto contradice que los puntos sean distintos.
- Si es un interior constante, se conocen la arista de etiquetas y el parámetro. En la segunda parte, las cifras fuera de $I$ son $D$ veces las de una dirección de norma exterior fija. Vuelven a ser iguales y se recupera el mismo punto cuatro veces.
- Si la primera parte varía, se usan solo dos etiquetas. En efecto, entre los cuatro vectores hay a lo sumo ocho coordenadas no nulas contadas con multiplicidad. Cada coordenada que aparece lo hace al menos tres veces, porque varía linealmente. Una sola etiqueta obligaría a la constante $D e_\tau$. Las dos etiquetas identifican una arista del grafo de etiquetas porque al menos uno de los cuatro puntos es interior. Todos los contactos que aparezcan tienen una de esas dos etiquetas, aun sin suponer de antemano que pertenecen a la misma copia. Las cuatro direcciones exteriores, una vez dividido por $D$, forman una progresión y tienen la misma norma por el argumento del comienzo de la sección. Por tanto coinciden. Dentro de $I$ se conocen las cifras de ambos extremos. Hay una sola arista real compatible con esos datos. Los cuatro puntos proceden de su copia.

En los tres casos se usa que si $a+c=2b$ y las tres normas cuadradas son iguales, entonces $\sum_j(a_j-c_j)^2=0$. El razonamiento vale también cuando el conjunto de índices exteriores está vacío. El parámetro $z$ interviene de forma afín e inyectiva, así que las progresiones de una copia son exactamente las de $T$.

## 4. Escribir un entero por punto

Para las primeras coordenadas usamos la [proyección por pesos](complejidad.md#pasar-a-enteros-pequeños) sobre el **grafo de etiquetas**, omitiendo aristas duplicadas. Hay como máximo $O_k(R^2)$ puntos en ese grafo. Cada forma no nula $p+q-2r$ prohíbe un solo valor de su último peso de coeficiente no nulo. Hay $O_k(R^6)$ formas en total, por lo que bastan pesos enteros de tamaño $O_k(R^6)$. La imagen escalar $h$ de la primera parte tiene el mismo orden de magnitud. Quedan preservadas y reflejadas las igualdades de dos puntos y las de sumas que caracterizan a las progresiones.

Hay también pesos explícitos que evitan la búsqueda y bastan para la misma cota final. Numeramos las etiquetas de 1 a $R$. Usamos

$$H_0=8MR^5+1,\qquad w_i=\sum_{j=0}^5 i^j H_0^j.$$

Una forma $p+q-2r$ usa como máximo seis índices y la suma de valores absolutos de sus coeficientes es a lo sumo $8M$. Por reducción sucesiva módulo $H_0$, si se anula el producto escalar se anulan todos los momentos de órdenes cero a cinco de esos coeficientes. Con $t\le6$ índices distintos, los primeros $t$ momentos forman un sistema de Vandermonde invertible. Así la forma ya era cero. Esta variante da $O_k(R^{30})$ en lugar de $O_k(R^6)$, que sigue siendo $\exp(O_k(\sqrt{\log n}))$. En dimensión constante basta elegir $d\ge120/\delta$ si se emplean estos pesos en lugar de los primeros. Es la variante usada en los [controles pequeños](../experiments/direcciones.py).

Si $v_1,\ldots,v_d$ son las últimas coordenadas del vector, elegimos base $B=8Mb$ y usamos

$$hB^d+\sum_{j=1}^d v_j B^{d-j}.$$

Pueden aparecer cifras negativas, pero $|v_j|\le 2M(b-1)$. En una igualdad de tres términos, cada diferencia de cifras $v_j+v'_j-2v''_j$ tiene valor absoluto menor que $B$. Al reducir módulo $B$ esa diferencia es cero, y se puede dividir por $B$ y repetir. El mismo argumento se aplica a la inyectividad. Una traslación al final deja el mínimo en uno y mantiene todas las progresiones.

El mayor entero queda acotado por

$$O_k(R^6 B^d)\le O_k((d^2 b^4)^6(8M)^d b^d)
    = n\exp(O_k(\sqrt{\log n})).$$

Cada arista de $H$ aporta una copia del conjunto fijo $T$, y cada vértice se comparte entre un número acotado de copias. Se obtienen la cota de posiciones y las dos de incidencia. Por la propiedad de los contactos, la coloración con $k$ es equivalente a la de $H$, y la de $k+1$ se produce igualando todos los contactos. El número de direcciones, el trabajo para las rutas, la proyección y la escritura de los enteros son polinómicos en el tamaño del grafo original para cada $k$ fijo. $\square$

## 5. Si se pide un número lineal de puntos

Fijemos $\delta>0$. En lugar de ajustar $d$ a $n$, elegimos una dimensión constante $d\ge 24/\delta$ y tomamos $b=\lceil n^{1/d}\rceil$. El argumento de los emparejamientos sirve en cualquier base entera. Entonces $|S|=O_{k,\delta}(r)$ y

$\max S=O_{k,\delta}(b^{24+d})=O_{k,\delta}(r^{1+\delta}).$

En un grafo simple sin aristas repetidas queda por lo menos un punto propio de cada copia. La reducción de grado retiene las aristas de partida y por cada una se conserva al menos una arista en $H$. Así $r\le |S|$ y la condición también puede expresarse en función de $|S|$.

## 6. Qué implica para el tiempo de cálculo

Usamos la hipótesis del tiempo exponencial en la versión que da un exponente positivo para 3-SAT en el número de variables. El corolario 1 de Impagliazzo, Paturi y Zane permite restringirse a fórmulas con un número lineal de cláusulas. En efecto, para cada $\eta>0$ permite una disyunción de a lo sumo $2^{\eta n}$ de estas fórmulas, con constante de linealidad dependiente de $\eta$. Resolver en tiempo subexponencial cada familia lineal permitiría hacer arbitrariamente pequeño el exponente general.

Recordamos por qué bastan $O(n)$ aristas para una fórmula así. Un triángulo da nombres $F,V,B$ a los tres colores. Una variable y su negación se representan con vértices adyacentes, ambos unidos a $B$. Un triángulo nuevo cuyos vértices se unen respectivamente a tres literales admite extensión si y solo si los tres valores no son todos iguales. Con los tres iguales solo quedarían dos colores. Si aparecen $F$ y $V$, se usa $V$ junto a un $F$, $F$ junto a un $V$ y $B$ en el tercero.

Se completan las cláusulas cortas no vacías con literales repetidos. Una cláusula $a\lor b\lor c$ equivale a poder elegir una variable nueva $u$ para que ni $(a,b,u)$ ni $(\neg u,c,F)$ sean constantes. Si $a=b=F$, la primera condición obliga a $u=V$ y la segunda exige $c=V$. En otro caso sirve $u=F$. Cada cláusula emplea una variable y dos triángulos. La cláusula vacía se detecta directamente. Así un algoritmo de tiempo $2^{o(r)}$ para grafos de tres colores contradiría la hipótesis.

Sea $U$ el mayor entero de la entrada, que se puede dar como un vector de presencia de $U$ bits. Si para algún $\varepsilon>0$ hubiera un algoritmo determinista de tiempo $2^{O(U^{1-\varepsilon})}$ para la decisión anterior, la coloración propia de grafos con $k$ colores se decidiría en tiempo $2^{o(r)}$ tras quitar los aislados. En efecto, $U^{1-\varepsilon}=o(r)$ para la reducción anterior cuando $0<\varepsilon<1$, lo que cubre también tiempos todavía menores. Bajo la hipótesis del tiempo exponencial, esto es imposible incluso para tres colores. Para $k>3$ se añaden $k-3$ vértices adicionales todos adyacentes entre sí y a todos los originales, con un aumento lineal en aristas si no hay aislados.

La versión de dimensión fija da además, bajo esa misma hipótesis, que para cada $\delta>0$ no existe un algoritmo de tiempo $2^{o(|S|)}$ ni siquiera con $U=O_{k,\delta}(|S|^{1+\delta})$. La [reducción desde 3-SAT y la dispersión de fórmulas](../literature.md#direcciones-y-progresiones) justifican el uso del número de aristas como parámetro.

La hipótesis del tiempo exponencial se usa solo en esta sección. El resto de la reducción es incondicional. Ninguna de sus afirmaciones de dificultad trata intervalos completos, incluido el de 79.

[Controles y objeciones](../review/2026-12-20-rutas.md) · [Las direcciones en Lean](../lean/Erdos160/Direcciones.lean) · [Ensayos](../experiments/direcciones.py) · [Antecedentes](../literature.md#direcciones-y-progresiones)

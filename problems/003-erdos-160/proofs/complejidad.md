# Colorear progresiones en un conjunto de enteros

**Pregunta separada.** Para un conjunto finito $S\subset\mathbb N_{>0}$, llamamos $h(S)$ al menor número de colores que permite dar al menos tres colores a cada progresión aritmética de cuatro términos distintos contenida en $S$. Los colores se eligen libremente.

**Teorema.** Para cada $k\ge3$ fijo es NP-completo decidir si $h(S)\le k$. La reducción produce conjuntos de $m$ puntos en $[1,C_k m^2]$, con a lo sumo $D_k$ progresiones por punto. Siempre cumple $h(S)\in\{k,k+1\}$ y proporciona una coloración válida con $k+1$ colores. Las constantes dependen solo de $k$. En particular se pueden escribir los enteros en unario.

La afirmación de dureza se refiere a conjuntos elegidos como entrada. No decide $h([1,79])$ ni prueba que el problema para intervalos tenga la misma complejidad.

La idea es fabricar dos posiciones que deban llevar colores diferentes, sin fijar ningún color. Primero forzaremos una igualdad. Después colocaremos dos puntos entre los que son iguales. Por último construiremos una copia por arista de un grafo.

## Una familia de progresiones con un punto privado por fila

Consideremos palabras de longitud $N$ sobre $\{0,1,2,3\}$. Representamos cada una por el entero $1+\sum_{j=0}^{N-1}w_j7^j$. Las llamaremos **básicas** si solo usan $0,1,2$. Añadimos palabras **privadas** que, al borrar los unos, tienen la forma

$$2^a\,3^d\,0^b,\qquad a,b\ge0,\quad d\ge1,$$

donde los exponentes significan repeticiones. Podemos añadir cualquier subfamilia de esas palabras. Para una privada $z$ llamamos $z_t$ a la palabra que reemplaza todos sus treses por $t$.

**Lema.** Las únicas progresiones de cuatro términos son $(z_0,z_1,z_2,z)$ para las privadas presentes.

**Prueba.** La representación es inyectiva. Las dos igualdades de sumas que caracterizan a una progresión se leen cifra a cifra porque cada suma de dos cifras es a lo sumo seis. En toda coordenada variable se lee $0123$ o $3210$.

Una coordenada constante igual a tres haría privadas a las cuatro palabras. Antes de ella no se podría escribir ningún cero y después no se podría escribir ningún dos. Cada coordenada variable necesita ambas cifras, así que no podría haber ninguna. Es imposible.

Si hubiese dos coordenadas variables de sentidos opuestos, un extremo tendría un tres antes de un cero y el otro tendría un cero antes de un tres. Este último orden está prohibido. Por tanto todas las coordenadas variables tienen el mismo sentido. Ordenadas las palabras por valor creciente, ese sentido es $0123$. El último punto determina los otros tres. Recíprocamente, cada privada genera su fila, de paso $\sum_{j:z_j=3}7^j>0$. En particular cada privada interviene en una única fila. $\square$

## Toda coloración de las palabras básicas deja una terna igual

**Lema.** Para cada $k$ existe $N$ tal que, al colorear las palabras básicas con $k$ colores, alguna privada $z$ tiene $z_0,z_1,z_2$ del mismo color.

**Prueba.** Por el [teorema de Gallai y Witt](../literature.md#complejidad-en-subconjuntos) hay un $B\ge1$ tal que toda coloración de $\{0,\ldots,B\}^2$ con $k$ colores contiene tres puntos del mismo color

$$(a,b),\quad(a+d,b),\quad(a,b+d),\qquad d\ge1.$$

Tomamos $N$ suficientemente grande por el [teorema finito de Ramsey](../literature.md#complejidad-en-subconjuntos). A cada conjunto de $2B$ índices le asignamos la tabla de $(B+1)^2$ colores siguiente. En la casilla $(i,j)$ está el color de la palabra que pone un dos en los primeros $i$ índices del conjunto, un cero en los $j$ siguientes y un uno en todas las demás posiciones de la palabra. Hay a lo sumo $k^{(B+1)^2}$ tablas.

Encontramos $4B$ índices tales que todos sus subconjuntos de $2B$ tienen la misma tabla. En los primeros $2B$ índices del grupo podemos elegir **cualquier** soporte de $i+j$ posiciones, escribir $i$ doses y luego $j$ ceros en ese soporte y unos fuera. El color será el de la casilla $(i,j)$, pues podemos completar el soporte por la derecha usando los últimos $2B$ índices del grupo.

Tomamos la esquina monocromática de la tabla. En los primeros $2B$ índices caben $a+d+b$ símbolos porque $a+d\le B$ y $b\le B$. Escribimos en ese orden $a$ doses, $d$ treses y $b$ ceros, dejando unos en todo lo demás. Al sustituir los treses por $1,2,0$ se obtienen respectivamente los colores de las tres casillas elegidas. $\square$

## De una igualdad forzada a una desigualdad forzada

Tomemos todas las básicas. Con todas las privadas son imposibles los $k$ colores, por los lemas anteriores. Sin privadas no hay filas. Añadimos las privadas una a una y paramos la primera vez que sean imposibles los $k$ colores. Retiramos la última privada, $z$. El conjunto restante $E$ admite $k$ colores.

En **toda** coloración válida de $E$ con $k$ colores, $z_0,z_1,z_2$ tienen el mismo color. En caso contrario, se podría reponer $z$ usando, si hiciera falta, un tercer color. Solo se añadiría una fila, contradicción. Además $h(E)=k$. Si bastasen $k-1$, dar a $z_0$ un color nuevo mantendría todas las filas válidas y rompería la igualdad.

Para el paso siguiente elegimos un índice $i$ donde $z$ tiene un tres. Codificamos de nuevo todas las palabras como

$$1+w_i+9\sum_{j=0}^{N-1} w_j9^j.$$

La cifra elegida se repite en las unidades antes de sumar uno. Las igualdades de sumas equivalen en ambas bases a las mismas igualdades por coordenadas. El sentido de una progresión no afecta a su validez. Los enteros $u<v$ de $z_0,z_1$ satisfacen ahora $v-u\equiv1\pmod3$.

Multiplicamos ese conjunto por tres y añadimos los puntos

$$x=2u+v,\qquad y=u+2v.$$

Los puntos antiguos son múltiplos de tres, $x$ tiene resto uno e $y$ resto dos. Una progresión con algún punto nuevo debe tener paso no divisible por tres, pues no hay cuatro puntos de su clase residual. Los extremos de tal progresión tienen el mismo resto, que solo puede ser cero. Los dos puntos nuevos tienen que estar en el interior. Por tanto **la única fila añadida** es $(3u,x,y,3v)$.

Llamemos $T$ al conjunto obtenido. En toda coloración válida con $k$ colores los extremos de esa fila son iguales, así que $x,y$ son diferentes entre sí y de los extremos. Hay tal coloración porque quedan dos colores para $x,y$. Una permutación de los nombres permite elegir **cualquier par ordenado de colores diferentes** para ellos. Con $k+1$ colores también se pueden hacer iguales. Basta dar a $3u$ un color nuevo y elegir para los dos puntos interiores otro color distinto de los dos extremos. Se obtiene así $h(T)=k$.

Todo este paso depende solo de $k$. Se puede encontrar $T$ por búsqueda finita, incluso sin calcular los números de Ramsey. Se enumeran intervalos crecientes, sus subconjuntos, las parejas de puntos y sus coloraciones hasta satisfacer las propiedades que acabamos de demostrar. Esta forma de construir la constante no pretende ser práctica.

[Lean](../lean/Erdos160/Pieza.lean) comprueba la existencia de $T$ para todo $k\ge3$, incluidas las dos afirmaciones de extensión. El desarrollo parte de [Ramsey finito y la esquina](../lean/Erdos160/Ramsey.lean), [las palabras privadas](../lean/Erdos160/Privadas.lean) y [la igualdad obligada](../lean/Erdos160/Iguales.lean). [Revisión formal](../review/2026-12-20-complejidad.md#la-pieza-en-lean).

## Una copia por arista

Partimos de un grafo simple $G$ con al menos una arista. Numeramos sus vértices y usamos un vector unitario $e_i$ por vértice. Sea $D=y-x$. Al vértice $i$ le asignamos $D e_i$ y a cada arista $i<j$ la copia de $T$ formada por los vectores

$$p_{ij}(t)=(y-t)e_i+(t-x)e_j,\qquad t\in T.$$

Los puntos $x,y$ son los vectores de los dos vértices. Los demás tienen exactamente dos coordenadas no nulas, incluso cuando $t$ queda fuera de $[x,y]$. Dos copias solo se cortan en sus vértices comunes.

En cuatro puntos distintos en progresión cada coordenada es una sucesión afín. Si no es idénticamente nula, se anula a lo sumo una vez. Hay a lo sumo ocho entradas no nulas entre los cuatro vectores, así que se usan a lo sumo $\lfloor8/3\rfloor=2$ coordenadas. Una sola daría cuatro puntos idénticos, porque la suma de coordenadas es $D$. En dos coordenadas solo hay dos vértices. Por tanto hay un punto de soporte dos, que identifica la arista, y los cuatro pertenecen a la misma copia. En ella las progresiones son exactamente las de $T$ por la fórmula afín.

Una coloración válida con $k$ colores da pues una coloración propia de $G$. Y toda coloración propia se extiende, eligiendo por separado en cada copia la coloración con los colores pedidos en $x,y$. Como hay al menos una copia, son necesarios al menos $k$ colores. Para disponer siempre de $k+1$ damos un único color común a los vértices y usamos las coloraciones con $x,y$ iguales.

## Pasar a enteros pequeños

Podemos partir de grafos de grado acotado en función de $k$. En un grafo arbitrario, sustituimos cada vértice de grado $d>0$ por $d$ copias, una por incidencia. Conectamos cada pareja consecutiva de copias a todos los vértices de un nuevo grafo completo de $k-1$ vértices. La pareja debe compartir el color sobrante. A la inversa, cualquier color compartido se extiende al grafo completo. Se conservan las aristas originales usando las copias correspondientes. El grado máximo es a lo sumo $2k-1$. Se pueden quitar los aislados y añadir una arista disjunta para asegurar que hay alguna.

Sean $P$ el conjunto de vectores y $m=|P|$. Cada coordenada figura con coeficiente no nulo en a lo sumo $L=1+(2k-1)(|T|-2)$ puntos. Queremos proyectar por $p\mapsto p\cdot w$ sin anular ninguno de los vectores no nulos

$$p-q,\qquad p+q-2r,\qquad p,q,r\in P.$$

Fijamos $w_i$ en orden creciente de $i$. Al elegirlo atendemos a los vectores de la lista cuya última coordenada no nula es $i$. Cada uno prohíbe a lo sumo un valor, pues el coeficiente de $w_i$ no es cero. Hay a lo sumo $2Lm+3Lm^2$ restricciones en este paso, contando repeticiones. Alguno de los dos o tres puntos implicados debe usar la coordenada. Basta probar los enteros desde uno hasta $2Lm+3Lm^2+1$.

La proyección es inyectiva y la igualdad $p+q=2r$ se da exactamente cuando se da en las imágenes. Por tanto no se gana ni pierde ninguna progresión de cuatro términos. Como las coordenadas de cada punto son a lo sumo dos en número y de valor absoluto acotado en función de $T$, tras una traslación se obtienen enteros en $[1,C_k m^2]$. Cada punto pertenece a lo sumo a $2k-1$ copias, cada una de tamaño constante. Esto también acota las filas por punto.

## Complejidad y alcance

Para $k$ fijo, la sustitución de vértices, las copias, la proyección y la escritura de un testigo de $k+1$ colores toman tiempo polinómico. Las constantes de la construcción pueden ser muy grandes. La [NP-completitud de la coloración propia de grafos con $k$ colores](../literature.md#complejidad-en-subconjuntos) da la dureza. La pertenencia a NP se comprueba enumerando las parejas de extremos y verificando los dos puntos interiores cuando corresponda. Si se incluye un testigo con $k+1$ colores, también se verifica en tiempo polinómico.

Para ser precisos con la promesa, se puede definir el lenguaje de las entradas bien formadas con testigo válido de $k+1$ colores que además admiten $k$ colores. No hace falta decidir como parte de la entrada que $h(S)\ge k$. La construcción garantiza esa propiedad en todas las instancias producidas.

Para $k=1,2$ y conjuntos no vacíos, la pregunta se reduce a que no haya progresiones de cuatro términos. Con $k=3$ basta usar $T=[1,12]$ con sus extremos como puntos distinguidos. Es un caso pequeño que se puede comprobar sin recurrir a los lemas de Ramsey.

## Correspondencia con Lean

El [resultado final](../lean/Erdos160/Union.lean) usa una lista de aristas orientadas por índice creciente y una copia de tamaño $t$ contenida en $[1,M]$. Llama $r$ al número de aristas de la lista y $L$ a la máxima incidencia permitida. La cota es $1+12 M L r^2 t^3$. Se cuentan las copias con repeticiones de los vértices, lo que sigue dando una cota cuadrática en el número de aristas. Sin repeticiones de aristas hay al menos un punto propio de cada copia, pues cada pieza tiene más de dos posiciones y los puntos distintos de los dos contactos no se identifican con otra copia. Así $r\le m$.

En [la proyección formal](../lean/Erdos160/Proyeccion.lean) basta considerar $p+r-2q$ con los tres puntos elegidos con repetición. Tomar $r=q$ cubre $p-q$. En lugar de enumerar las formas por su última coordenada no nula, se mantienen las igualdades de cada prefijo. Al añadir una coordenada, las formas en que tiene coeficiente cero siguen igual. Las otras prohíben a lo sumo un valor cada una. Se admite también el cero como peso. Se comprueban [las intersecciones entre copias](../lean/Erdos160/Copias.lean) y la equivalencia entre progresiones en ambas orientaciones y la formulación con paso positivo.

[La revisión](../review/2026-12-20-complejidad.md#unión-y-proyección) delimita la prueba formal. Hay también una [construcción elemental si se permite fijar un color](grafos.md).

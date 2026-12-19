# Ocho cambios como mínimo desde cualquier grafo impar

**Teorema.** Sean $G\subseteq Q_9$ sin cuadrados completos y de al menos 1533 aristas, y $H$ cualquier grafo que elige uno o tres lados de cada cuadrado. Entonces $|G\triangle H|\ge8$.

Llamaremos inversión en un punto al cambio de sus nueve aristas en una referencia impar. Conserva todas las paridades. Usamos el [máximo impar y el nivel 1531](rigidez-1531.md) y la [exclusión de cuatro retiradas desde el óptimo](rigidez-1532.md). En particular, el teorema es independiente de la cota externa para $Q_8$.

## 1. Dos propiedades del nivel 1531

En un óptimo impar $K$ las hojas de grado cinco no están unidas entre sí por aristas elegidas. Cualquier vértice unido a dos de ellas es su centro de grado ocho. En efecto, por paridad las dos hojas tendrían el mismo centro y un segundo vecino común cerraría un cuadrado.

**Lema.** En un grafo impar de 1531 tampoco se elige ninguna arista entre dos grados cinco. Cada grado seis está unido por aristas elegidas a lo sumo a un grado cinco.

Escribamos el grafo como la inversión de $K$ en la hoja $z$ de grado cinco. Ella pasa a grado cuatro. Los grados cinco nuevos son vecinos de $z$ que tenían grado seis y estaban unidos a $z$ en $K$. No se tocan entre sí por paridad. Tampoco se pueden unir a hojas antiguas de grado cinco, pues un grado seis de $K$ no se une a dos hojas.

Sea $v$ de grado seis tras la inversión. Si tiene paridad distinta de $z$, sus vecinos de grado cinco son antiguos y en $K$ tenía grado cinco, seis o siete. Si tiene la paridad de $z$, en $K$ era de grado seis. Solo puede estar unido a un grado cinco antiguo y a uno nuevo, pues dos nuevos tendrían dos vecinos comunes elegidos en $K$.

Si se diesen ambos, en $K$ habría un camino elegido de grados $5,6,6,5$ desde una hoja hasta $z$. Los extremos pertenecen a estrellas opuestas con centros $a,b$.

Escribamos los extremos $a^i,b^j$ en la notación de cambio de bits. De hecho $i=j$ exigiría que ambas hojas, que ya son vecinas en el cubo, tengan signo negativo entre ellas en $K$. La hoja antigua conserva su grado cinco al invertir en $z$, así que no puede ser vecina de $z$. Por tanto $i\ne j$. Las tres direcciones del camino son $i,j$ y la central. En el cubo de esas tres direcciones, desde cada hoja los pasos al centro y a la hoja enfrentada llevan a un grado ocho, cinco o siete. Solo queda como camino posible

$$a^i,\ a^{ij},\ b^{ij},\ b^j.$$

Pero sus signos tienen producto negativo. En efecto, el camino alternativo por $a,b$ tiene tres signos positivos y ambos forman un ciclo de seis sin cuerda, borde de tres cuadrados con un vértice común. Esto demuestra el lema.

## 2. Cuántos grados cuatro puede haber

Denotemos por $h$ el tamaño de una referencia impar de grado mínimo cuatro y por $n_4$ el número de grados cuatro. En cada paridad hay a lo sumo $1532-h$ de ellos, pues se pueden invertir simultáneamente.

| $h$ | 1528 | 1529 | 1530 | 1531 |
|---|---:|---:|---:|---:|
| $n_4$ a lo sumo | 5 | 4 | 2 | 1 |

Si invertir todos los grados cuatro de una paridad da un óptimo, cada grado cuatro de la otra clase debe aumentar. Subir a cinco exige una arista elegida hacia una de las hojas recién obtenidas. Subir a seis o siete exige dos o tres de esas aristas. Nada de ello es posible. Para subir a ocho necesitaría cuatro de las hojas como vecinas comunes, así que a lo sumo uno puede hacerlo. Esto da las cotas para $h=1530,1529$ y el caso de cuatro en una paridad para $h=1528$.

Si $h=1528$ y hay tres en una paridad, invertirlos da 1531. Por el lema, ningún grado cuatro de la paridad opuesta puede convertirse en grado cinco o seis. A lo sumo uno puede permanecer en cuatro y a lo sumo uno llegar a siete, pues necesitaría los tres nuevos grados cinco como vecinos elegidos.

Con 1530 dos grados cuatro no son vecinos en el cubo. Si la arista está elegida, invertir en ambos gana cuatro. Si falta, invertir en uno da en 1531 dos grados cinco unidos por una arista elegida.

## 3. Límite de siete cambios

Supongamos que $P=G\setminus H$, $R=H\setminus G$ tienen tamaños $p,r$ con $p+r\le7$. Si $|H|=1532$ tendríamos $r\le3$, ya excluido. En otro caso $p-r\ge2$ y $r\le2$. Los grados que siguen son los de $H$.

Por cada $e=xy\in P$ las [listas de retiradas](rigidez-1532.md#3-qué-hace-falta-quitar) dan

$$L_e=d_x+d_y-8+c_e\le r,$$

donde $c_e$ es el número de direcciones transversales ausentes en ambos extremos. Se elige una retirada por cada uno de los $L_e$ cuadrados cuya única ausencia era $e$. Cada pareja de adiciones que se tocan consume una unidad de $c_e$ en una de las dos, por la paridad de su cuadrado.

### Ninguna retirada

El [reparto para adiciones solas](treinta-y-dos.md#sin-retiradas) excluye el grado mínimo tres para cualquier $p$. Con $p\le7$ no cabe grado uno o inferior, pues su inversión ganaría al menos siete y $1532-|H|\le p-1$. A lo sumo hay un grado dos, pues dos inversiones ganarían al menos ocho. Su aporte en aquel reparto excede en una unidad la ganancia de la inversión. La suma sigue siendo a lo sumo $2(p-1)+1<2p$.

### Una retirada

Tenemos $3\le p\le6$ y $|H|\ge1534-p\ge1528$. Todos los grados son al menos tres. En cualquier subfamilia de adiciones con extremos de grado al menos cuatro solo hay parejas $4,5$ con $c_e=0$ y $4,4$ con $c_e\le1$. Si $t_x$ cuenta la incidencia de esa subfamilia en cada grado cuatro, se tiene

$$\sum_{d_x=4}\binom{t_x}2\le\#\{\text{adiciones }4,4\}.$$

Como $t_x\le1+\binom{t_x}2$, la subfamilia tiene tamaño a lo sumo $n_4$. Si no hay grado tres, la tabla ya contradice el valor necesario de $p$.

Un grado tres exige $p\ge5$. Si hay uno solo, al invertirlo queda un vértice de grado seis en un grafo de 1531 o 1532. Por el lema y la propiedad del óptimo, como mucho un grado cuatro era vecino suyo, pues ahora sería un grado cinco unido a él. Como mucho queda otro grado cuatro si el nuevo tamaño es 1531, y ninguno si es 1532. Por tanto hacen falta al menos cuatro adiciones por el grado tres. Si son $t$, la suma de sus $c_e$ es como máximo $t+1$ por la lista de retiradas y la existencia de a lo sumo un vecino de grado cuatro. Contradice $\binom t2\le t+1$ para $t\ge4$.

Dos grados tres solo caben con $p=6$, $|H|=1528$ y una arista ausente entre ellos. Las dos inversiones ganan al menos cuatro y la igualdad requiere esa ausencia. Se obtiene un óptimo donde ambos son hojas de grado cinco. No había ningún grado cuatro. Si lo hubiera solo podría subir a cinco y quedaría unido a una de esas hojas. Cada adición pasa pues por uno de los dos grados tres.

En cada extremo, las adiciones distintas de la arista entre ellos tienen $c_e\le1$. Como máximo tres pasan por cada extremo y, si son tres, las tres tienen $c_e=1$ y $L_e=1$. Si no se añade la arista entre los dos, tienen que ser tres por extremo. La única retirada debería tocar ambos extremos, imposible. Usamos aquí que una retirada común para dos adiciones que se tocan debe pasar por su encuentro. Si se añade la arista entre ellos, se reparten las otras cinco en tres y dos. Las tres del primer grupo agotan su $c_e$ entre ellas. La adición central consume por tanto al menos tres y tiene $L_e=1$. En el otro grupo al menos una adición consume una unidad y también tiene $L_e=1$. De nuevo la retirada tendría que tocar ambos extremos.

### Dos retiradas

Ahora $p=4,5$ y $|H|\ge1535-p\ge1530$. Hay a lo sumo $p-3$ grados cuatro, y no son vecinos. Una adición de lista corta, $L_e\le1$, va de grado cuatro a cinco y tiene $c_e=0$. Solo puede haber una por grado cuatro. Se necesitan al menos tres listas de tamaño dos, todas con las mismas dos retiradas.

Tres adiciones así tienen necesariamente un extremo común. Si dos se tocan, ambas retiradas pasan por su encuentro y una tercera que lo evite solo puede usar una de ellas. Si las tres son disjuntas, [compartir dos retiradas](rigidez-1532.md#3-qué-hace-falta-quitar) exige que sus direcciones sean distintas dos a dos y que cada pareja de direcciones sea la de las dos retiradas. Es imposible.

Las adiciones por un punto tienen $c_e\le1$, con igualdad solo entre grados cuatro y cinco. Las tres listas largas obligan entonces a tres aristas de grados cuatro y cinco, con centro de grado cuatro porque solo hay dos grados cuatro como máximo. No caben cuatro adiciones en el centro. Fuera de él solo pueden quedar listas cortas, a lo sumo una por cada **otro** grado cuatro. En total caben a lo sumo $3+(p-3)-1=p-1$, la contradicción final.

[Aplicación a los cuadrados pares](cuarenta.md) · [Revisión y controles](../review/2026-12-19-cuarenta.md)

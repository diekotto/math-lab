# Tres retiradas no bastan desde 1530 ni desde 1531

**Teorema.** Sean $H$ un subgrafo impar de $Q_9$ con 1530 o 1531 aristas y $G$ un subgrafo sin cuadrados completos con al menos 1533. Entonces $|H\setminus G|\ge4$. Por tanto hacen falta al menos siete adiciones desde 1530 y seis desde 1531. Se permite cambiar las paridades en cualquier dirección.

Por el [límite de siete cambios](ocho-cambios.md), basta estudiar exactamente tres retiradas. En efecto, con menos se podrían conservar solo las adiciones necesarias para 1533. Escogemos de ese modo seis adiciones desde 1530 o cinco desde 1531. Llamemos $R$ a las tres retiradas y $P$ a esas adiciones.

## 1. Listas y grados bajos

Usamos los [tres tipos de 1530](rigidez-1530.md) y el [lema de 1531](ocho-cambios.md#1-dos-propiedades-del-nivel-1531). El grado mínimo de $H$ es cuatro y no hay grados cuatro vecinos. Escribamos $B_e\subseteq R$ para una elección de una retirada por cada cuadrado cuya única ausencia era $e=uv\in P$. Por la [geometría de las listas](rigidez-1532.md#3-qué-hace-falta-quitar),

$$L_e=|B_e|=d_u+d_v-8+c_e\le3,$$

donde $c_e$ cuenta las direcciones transversales ausentes en ambos extremos. Cada pareja de adiciones que se tocan consume una unidad de $c_e$ en una de las dos. Si sumamos sobre una familia, la suma de los $c_e$ es al menos el número de parejas que se tocan.

- Si dos adiciones se tocan, las retiradas comunes pasan por el encuentro. Una adición que evite ese punto usa a lo sumo una retirada que pase por él.
- Si son disjuntas, solo pueden compartir dos retiradas cuando se escriben $0,i$ y $k,kj$ en tres direcciones distintas. Las retiradas comunes son $0,j$ y $k,ki$. Importa que el enlace $0,k$ está elegido, por ser lado de un cuadrado de la lista. Cada retirada común toca un extremo de una de las dos adiciones.

Llamaremos exteriores a las adiciones que evitan los grados cuatro. Una exterior de lista dos tiene grados cinco y cinco con $c_e=0$. Las de lista tres tienen grados cinco y cinco con $c_e=1$ o cinco y seis con $c_e=0$. Todas las exteriores de lista dos son disjuntas.

## 2. Cuando hay grados cuatro

En 1531 no se elige ninguna arista entre grados cinco. Tampoco se elige una entre grados cuatro y cinco, porque invertir en el grado cuatro dejaría un grado cuatro en 1532.

En 1530 con algún grado cuatro tampoco hay aristas elegidas entre grados cinco. En efecto, pasamos de 1531 a 1530 invirtiendo en un grado cinco $z$. Los grados cinco nuevos que bajan desde seis tenían a $z$ como único vecino elegido de grado cinco por el lema de 1531. Si el antiguo grado cuatro sube a cinco, no estaba unido por una arista elegida a ningún grado cinco. Todos los nuevos son de la misma paridad y $z$ pasa a cuatro. Además, cuando hay dos grados cuatro en 1530, tampoco hay enlaces elegidos de cuatro a cinco. Invertir en el cuatro de tal enlace dejaría dos grados cuatro en 1531, pues el otro cuatro no es vecino.

### Límite por grado cuatro

Primero se resuelve 1531. Al tratar 1530 podremos usar la exclusión para 1531 ya demostrada. Si en un grado cuatro $x$ inciden $t$ adiciones y $r_x$ retiradas, invertir en $x$ sube el tamaño de la referencia en uno y el número de retiradas respecto de la nueva referencia es

$$3-r_x+5-t.$$

Desde 1531 esta cantidad debe ser al menos cinco por la [exclusión desde 1532](rigidez-1532.md). Desde 1530 deberá ser al menos cuatro. En ambos casos $t+r_x\le4$.

Por tanto $t\le2$. Si hubiera tres adiciones por $x$, sus listas sumarían al menos $3+\binom32=6$, pues los otros extremos tienen grado al menos cinco. A lo sumo una retirada pasa por $x$, por lo que sumarían como mucho $3+2=5$. Si hay dos adiciones y $r_x=0$, sus listas son disjuntas y suman al menos tres. Necesariamente tienen tamaños uno y dos y usan entre ambas todo $R$.

### Límite para las exteriores

Hay a lo sumo tres exteriores de lista dos. En efecto, dos de ellas no pueden usar la misma pareja de retiradas, por el enlace elegido $0,k$ entre grados cinco que ello exigiría. Si son tres, las tres retiradas son paralelas. Para verlo, cada retirada sirve a dos adiciones disjuntas de grados cinco y cinco. No puede tocar ninguna de ellas, pues para servir a la otra tendría que tocarla también o estar enfrente, y en ambos casos se elegiría una arista entre grados cinco. Por tanto es paralela a ambas. Cada pareja de las tres listas se corta.

Si hay dos exteriores de lista tres, necesariamente se tocan y todo $R$ pasa por su encuentro. Todas las exteriores pasan entonces por ese punto. No caben cuatro, pues $\binom42>4$ y cada una tiene $c_e\le1$. Si hay exactamente una de lista tres, no puede coexistir con tres de lista dos. Las retiradas serían paralelas y la lista tres exigiría una adición paralela a ellas, que no puede compartir dos retiradas con otra paralela.

### El caso de 1531

Tiene un solo grado cuatro, luego hacen falta dos adiciones en él y tres exteriores.

1. Si las tres exteriores tienen lista dos, las retiradas son paralelas y ninguna pasa por el grado cuatro, que carece de enlaces elegidos a grados cinco. Las dos adiciones por el cuatro tienen por tanto listas uno y dos. La de lista dos ha de ser paralela a las retiradas. La de lista uno necesitaría una transversal elegida en esa misma dirección desde el cuatro, donde precisamente falta.
2. Si hay una sola exterior de lista tres y tiene grados cinco y seis, no toca a las otras dos exteriores, pues los tres valores $c_e$ son cero. Al compartir dos retiradas con cada una, su extremo de grado seis debería estar unido a dos grados cinco distintos. El lema de 1531 lo impide. Si sus grados son cinco y cinco tiene que tocar a las otras dos para evitar el enlace elegido entre grados cinco, pero solo dispone de una unidad en $c_e$.
3. Si hay dos o más exteriores de lista tres, todo $R$ pasa por un punto común de las tres exteriores. Al menos una adición por el cuatro requiere dos retiradas, así que también pasa por ese punto. Entre estas cuatro adiciones la suma de $c_e$ es como máximo $3+2=5$, menor que seis.

### El caso de 1530 con grados cuatro

Las seis adiciones requieren dos grados cuatro $x,y$ con dos adiciones en cada uno y dos exteriores. Ninguna retirada puede pasar por $x$ o $y$ si ambas exteriores tienen lista tres. En ese caso todas las retiradas pasan por su encuentro de grado cinco, pues un encuentro de grado seis exigiría ambos $c_e=0$.

En otro caso una exterior de lista dos consume dos retiradas que no pasan por $x,y$, por la ausencia de enlaces elegidos entre cuatro y cinco. Queda a lo sumo una que pueda pasar por uno de los dos. El otro necesita las tres en sus listas. Pero según la clasificación, $x,y$ son dos hojas de grado cinco no vecinas de un óptimo $K$ en las que hemos invertido. Distan dos o tres. Si distan dos tienen el mismo centro $a$ y al cuadrado que las contiene le faltan al menos $xa,ya$. Ningún cuadrado de las listas puede contener a ambas. Luego tampoco en este caso hay retiradas por $x,y$.

Así en los dos puntos las listas tienen tamaños uno y dos y usan las tres retiradas. Cada retirada pertenece por tanto a un cuadrado por $x$ y a otro por $y$.

- **Distancia tres.** Cada retirada tiene que ser una arista intermedia de un camino mínimo entre $x,y$. Las dos adiciones por $x$ y alguna arista elegida desde $x$ usan por tanto las tres direcciones del camino. Una de esas direcciones lleva al centro de $x$ en $K$. Ahora tiene grado siete y ese enlace falta. Añadirlo exigiría al menos tres retiradas, imposible.
- **Distancia dos.** Escribamos $x=a^i,y=a^j$ y $w=a^{ij}$. Toda retirada toca a $a$ o a $w$, pues debe tener un extremo vecino de cada uno de $x,y$ y estos tienen la misma paridad. Si toca a $a$ deben añadirse $xa,ya$ pues ambas faltan. Como $a$ tiene ahora grado seis, ambas necesitan $c_e=0$. Esto exige que $xw,yw$ estén elegidas, cuando exactamente una lo está por paridad. Si todas las retiradas tocan a $w$, desde el extremo que carece del enlace hacia $w$ solo se podría añadir ese enlace, pues cada cuadrado de su lista contiene a $w$. También es imposible.

## 3. Cuando no hay grados cuatro

En los otros dos tipos de 1530 las aristas elegidas entre grados cinco forman un emparejamiento.

- Con dos centros de grado nueve, los grados cinco de un mismo centro no se tocan. Entre los de centros distintos solo hay vecindades a distancia tres entre centros. Las aristas elegidas en los dos niveles intermedios de ese cubo forman el emparejamiento de la [clasificación](rigidez-1530.md#si-todos-los-grados-son-al-menos-cinco).
- Con dos centros de grado ocho se ha invertido en los dos puntos interiores $b,f$ de un camino elegido $a,b,f,c$ del caso anterior. Dentro del cubo de tres direcciones, $b,f$ siguen en grado cinco. Cada uno tiene en el otro nivel intermedio un vecino distinto de su pareja, que gana una arista y pasa a seis. Los otros dos puntos intermedios de grado cinco han perdido así sus parejas de grado cinco. Fuera de ese cubo, para cada dirección exterior $j$, los únicos posibles grados cinco son $a^j,b^j,f^j,c^j$. Entre direcciones exteriores distintas no hay vecindades. El enlace desde $a$ o $c$ a su copia va a un grado ocho, y desde $b$ o $f$ a una copia que queda en cinco falta tras la inversión. Dos copias vecinas de grado cinco tampoco están unidas. Antes de invertir, los dos enlaces hasta las copias y el enlace del camino estaban elegidos, así que el lado opuesto faltaba y no ha cambiado.

Las seis adiciones son exteriores. Dos listas de tres obligarían a pasar todas por un punto, imposible ya por el grado mínimo cinco. Hay al menos cinco listas de dos, de adiciones disjuntas. A lo sumo dos pueden usar una misma pareja de retiradas, pues tres direcciones de adiciones disjuntas que compartan dos retiradas deberían ser distintas dos a dos y usar solo las dos direcciones de la pareja. Luego hay dos parejas de retiradas usadas dos veces.

Esas parejas comparten una retirada. Por la geometría del apartado 1, esta toca en un extremo una adición de la primera pareja y en el otro una de la segunda, pues las adiciones son disjuntas. Sus dos extremos tienen grado cinco y además cada uno tiene el enlace elegido $0,k$ de su pareja, distinto de la retirada. Esto contradice el emparejamiento.

[Revisión y contraste en ejemplos](../review/2026-12-19-tres-retiradas.md)

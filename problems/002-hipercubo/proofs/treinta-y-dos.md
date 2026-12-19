# Hacen falta al menos 32 cuadrados pares

**Teorema.** En cualquier subgrafo $G\subseteq Q_9$ sin ciclos de longitud cuatro, si $m\ge1533$, al menos 32 de sus 4608 cuadrados tienen cero o dos lados elegidos. El resultado vale para cualquier disposición de esos lados. Tampoco se llega a 1533 alterando a lo sumo cinco aristas de **ningún** grafo de cuadrados impares.

Usamos la [clasificación de los dos primeros niveles impares](rigidez-1531.md) y la [exclusión de cuatro retiradas desde un óptimo](rigidez-1532.md). No usamos la cota para $Q_8$, simetrías ni enumeración de grafos.

## 1. De pocos cuadrados pares a pocos cambios de arista

En $Q_n$ llamamos $E$ al conjunto de los cuadrados pares y $s=|E|$. Una corrección es un conjunto $F$ de aristas tal que cada cuadrado de $E$ contiene un número impar de aristas de $F$ y los demás contienen un número par. Invertir $F$ deja todos los cuadrados impares. Siempre existe una corrección. Por ejemplo, se puede comparar con el grafo que elige una arista en dirección $i$ cuando la suma de los bits de índice menor que $i$ es par.

Si $s>0$ entonces $s\ge n-1$. Cada cubo de dimensión tres tiene un número par de cuadrados pares, pues cada lado se cuenta dos veces. A un primer cuadrado par le corresponde por tanto otro distinto en cada uno de los $n-2$ cubos que lo contienen.

Cortamos en una dirección que use el mínimo número $c$ de cuadrados de $E$, así que $c\le 2s/n$. En las dos caras quedan $a\le b$ cuadrados pares, $a+b+c=s$. Las posiciones de los cuadrados transversales pares forman un conjunto $C$ de $c$ aristas de $Q_{n-1}$. Supongamos que en las dos caras hemos encontrado correcciones $U,V$. Hay dos formas de proceder.

1. Usar $U$ en la primera cara y $U\triangle C$ en la otra. Se corrigen todos los cuadrados transversales. Cada cuadrado de la segunda cara también queda impar, por el cubo de dimensión tres que forma con su opuesto. Coste a lo sumo $2|U|+c$.
2. Usar $U,V$ y corregir los puentes. Queda por arreglar $U\triangle V\triangle C$, que corta cada cuadrado de $Q_{n-1}$ en un número par de lados por la misma cuenta en dimensión tres. Por tanto es un corte $\delta S$. Basta marcar los vértices según la paridad de intersección de un camino desde el origen con ese conjunto de aristas. Intercambiar pasos consecutivos o cancelar pasos repetidos no cambia la marca. Se invierten los puentes de $S$ o los de su complemento, el menor de los dos.

En $Q_k$ un corte no vacío tiene al menos $k$ aristas. Si su lado menor tiene al menos dos vértices, tiene al menos $2(k-1)$ aristas. En efecto, por inducción, un único vértice da $k$ y en el otro caso se toma una dirección en la que varíe el lado menor. Cada mitad contiene una parte propia no vacía de ese lado y aporta al menos $k-1$ aristas. El inicio $k=1$ es inmediato. Así en el segundo método basta comparar $|U|+|V|+c$ con $n-1$ y $2(n-2)$ para certificar que se necesitan cero o a lo sumo un puente.

Las siguientes cotas superiores bastan. Una casilla para $s$ incluye también los tamaños menores.

| $n$ | $s$ a lo sumo | Aristas de la corrección a lo sumo |
|---:|:---:|:---:|
| 6 | 7 | 1 |
| 7 | 9, 12 | 1, 3 |
| 8 | 11, 14, 15, 18 | 1, 2, 3, 4 |
| 9 | 30 | 6 |

Si $a=0$, el primer método da exactamente $c$ cambios. En cualquier conjunto de $c$ aristas, dos de ellas comparten a lo sumo un cuadrado. Así

$$s\ge (n-1)c-2\binom c2=c(n-c).$$

En efecto, un cuadrado con $j$ aristas cambiadas pierde $2\lfloor j/2\rfloor$ respecto de contar incidencias y esto es a lo sumo $2\binom j2$. Junto con $c\le 2s/n$, esta cota da toda la tabla cuando $a=0$. En los demás casos tenemos $a,b\ge n-2$.

- En dimensión seis no caben esas dos caras. En dimensión siete con $s\le12$ ambas tienen a lo sumo siete cuadrados pares y $c\le2$. Basta una arista en cada una y no se necesita ningún puente.
- En dimensión ocho con $s\le18$ tenemos $a\le9$ y $b\le12$. Si $b\le9$ basta una arista por cara y $c\le4$. Si $b\ge10$ bastan una y tres, y $c\le2$. En ambos casos la suma es menor que siete, luego no hacen falta puentes. Para $s\le15$ y $a>0$ siempre se tiene $b\le9$.
- En dimensión nueve con $s\le30$ tenemos $c\le6$. Si $c\le2$ aplicamos el primer método. Para $c=0$ basta $a\le15$ y para $c=1,2$ basta $a\le14$. Si $c\ge3$ y $a\ge12$, entonces $a\le13$, $b\le15$ y bastan dos y tres aristas respectivamente. Si $c\ge3$, $a\le11$ y $c\le4$, el primer método basta. Por último, para $c=5,6$ y $7\le a\le11$ tenemos $b\le18$, así que bastan una y cuatro aristas. En ambos usos del segundo método se necesita a lo sumo un puente adicional, pues $5+6<14$.

## 2. Cómo tienen que tocarse seis cambios

Supongamos $s\le30$ y escojamos una corrección mínima $F$. Tiene a lo sumo seis aristas y a lo sumo cuatro en cada vértice, pues invertir las nueve incidentes conserva todas las paridades. Si $|F|=6$, emparejamos en cada cuadrado tantas aristas de $F$ como sea posible. Obtenemos un grafo simple $J$ sobre los seis cambios. Un cambio se puede emparejar solo una vez en cada cuadrado, y

$$s=48-2|E(J)|,\qquad |E(J)|\ge9.$$

Un triángulo de $J$ exige que los tres cambios tengan un extremo común. Tres aristas paralelas no pueden ser vecinas dos a dos en el cubo transversal. Si dos son paralelas y la tercera se apoya en ambas, las tres están en un mismo cuadrado y no se pueden emparejar dos veces. Con direcciones todas distintas se tienen que tocar dos a dos y el cubo no tiene triángulos.

Si hay cuatro cambios en una estrella, al quitar un cambio cualquiera quedan al menos tres en una estrella. Si el máximo es tres, fijemos una estrella de tres. Cualquier arista de fuera puede emparejarse con a lo sumo una de la estrella. En efecto, si comparte cuadrado con dos de ellas, las tres pertenecen al mismo cuadrado, como se ve poniendo el centro en cero. El máximo de parejas es, pues, $3+3+3=9$. Para alcanzarlo los tres cambios restantes también forman un triángulo en $J$, de modo que al quitar cualquiera queda una estrella de tres.

Falta el caso de grado máximo dos en $F$. Aquí $J$ no tiene triángulos y nueve aristas exigen $K_{3,3}$ por el caso de igualdad del teorema de Mantel. Si todos los cambios son paralelos, dos posiciones del cubo transversal tendrían tres vecinos comunes, imposible. Por conexidad hay dos emparejados de direcciones distintas. Escribámoslos $0i,0j$. En lo que sigue un índice indica un bit cambiado y $ik$ un vértice de peso dos.

Los otros dos vecinos de $0i$ en $J$ están en cuadrados con direcciones $i,k$ para dos valores distintos de $k\notin\{i,j\}$. Cada uno es $i$ a $ik$ o $k$ a $ik$, pues en cero ya hay dos cambios. Los otros dos vecinos de $0j$ tienen la misma descripción con $j,l$. Para que un cambio de la primera lista y otro de la segunda compartan cuadrado es necesario $k=l$. En efecto, si son distintos no se tocan ni son paralelos. No pueden darse los cuatro emparejamientos de $K_{3,3}$.

**Conclusión.** Si hay seis cambios, al retirar cualquiera de ellos quedan tres con un extremo común.

## 3. Comparación con el grafo impar

Sea $H=G\triangle F$. Escribimos $P=G\setminus H$, $R=H\setminus G$, $p=|P|$ y $r=|R|$. Supongamos $m\ge1533$. Tenemos $p>r$, pues $|H|\le1532$, y $p+r\le6$. Si $|H|=1532$ ya se ha excluido la mejora con [cuatro retiradas o menos](rigidez-1532.md#4-imposibilidad-de-ganar-con-cuatro-retiradas-o-menos). En adelante $|H|\le1531$, $p-r\ge2$ y $r\le2$.

Los grados $d$ de esta sección son los de $H$. Para $e=xy\in P$ sea $c_e$ el número de direcciones transversales ausentes en ambos extremos. Como en la [cuenta de las listas](rigidez-1532.md#3-qué-hace-falta-quitar), el número $L_e$ de cuadrados en que $e$ era la única ausencia cumple

$$L_e=d_x+d_y-8+c_e\le r.$$

Cada cuadrado necesita una retirada distinta. Dos adiciones que se tocan aportan una unidad a $c_e$ para exactamente una de las dos, pues en el cuadrado de ambas $H$ elegía exactamente un lado. En particular $t$ adiciones en un vértice necesitan una suma de $c_e$ de al menos $\binom t2$.

### Sin retiradas

Esta parte sirve también para **cualquier** número de adiciones si el grado mínimo de $H$ es al menos tres. Ponemos $g_x=4-d_x$. Para cada pareja de adiciones en $x$ asignamos su unidad a la arista que la cuenta en $c_e$ y llamamos $j_{x,e}$ al número de unidades que se le asignan en $x$. Al ser $L_e=0$,

$$j_{x,e}+j_{y,e}\le c_e=g_x+g_y.$$

Por tanto las cantidades $\max(0,1+g_x-j_{x,e})$ en los dos extremos suman al menos dos. En $x$, si hay $t$ términos positivos, sus $j$ suman al menos $\binom t2$. La aportación total de $x$ es a lo sumo $t(1+g_x)-\binom t2$. Con $g_x<0$ no se aporta nada. Para $g_x=0,1,2$ los máximos son $1,3,6$.

Invertir las aristas de $x$ en $H$ gana $2g_x+1$. En cada clase de paridad se pueden hacer simultáneamente todas las inversiones de ganancia positiva, con ganancia total a lo sumo $1532-|H|\le p-1$. Si $p\le6$ no puede haber $g_x\ge3$ y como máximo un vértice tiene $g_x=2$. Dos de estos últimos ganarían al menos ocho al invertirlos juntos, descontando dos por su posible arista común. La aportación total es a lo sumo $2(p-1)+1<2p$, contradicción. Si el grado mínimo es tres, la misma cuenta vale sin la condición $p\le6$.

Hay otra consecuencia sin límite de tamaño. Si las adiciones son disjuntas, sumar $d_x+d_y\le8$ en ellas da una ganancia de al menos $2p$ entre las inversiones individuales de sus extremos. Una clase de paridad gana al menos $p$ y conserva todos los cuadrados impares.

### Una retirada

Tenemos $3\le p\le5$ y $|H|\ge1529$. Usaremos que en un óptimo impar un vértice unido por aristas elegidas a dos hojas de grado cinco tiene grado ocho. En efecto, por la [rigidez](rigidez-1531.md#3-cota-e-igualdad-por-el-mismo-argumento), ambas hojas pertenecen a la misma estrella, y un segundo vecino común cerraría un cuadrado.

Si $p\le4$, entonces $|H|\ge1530$ y el grado mínimo es al menos cuatro por la ganancia de invertir un vértice. Con 1531 hay un único grado cuatro. Con 1530 hay a lo sumo dos. En efecto, tres en una misma paridad ganarían tres. Al invertir dos de la misma paridad se alcanza un óptimo, donde esos dos pasan a grado cinco. Si hubiera un grado cuatro en la otra paridad, tendría que subir al menos a cinco. Si sube a cinco quedaría unido a una hoja de grado cinco. Si sube a seis quedaría unido a dos hojas. Ambas cosas son imposibles.

Cada adición necesita un extremo de grado cuatro, pues $L_e\le1$. En las que van a grado cinco se exige $c_e=0$, por lo que hay a lo sumo una de estas por vértice de grado cuatro. Con 1531 en $H$ cabe a lo sumo una adición y con 1530 a lo sumo tres, contando la posible arista entre los dos de grado cuatro. En el segundo caso se necesitan al menos cuatro.

Si $p=5$ hay seis cambios, así que por la sección 2 tres adiciones tienen un extremo común. Si todos los grados son al menos cuatro, cada $c_e\le1$ y alcanzar la suma tres exige tres vecinos de grado cuatro y un centro de grado cuatro. Invertir los tres vecinos gana tres y da un óptimo en el que el centro tiene grado siete y está unido a tres hojas de grado cinco, imposible.

Solo queda la posibilidad de grado tres en $v$, que al invertir da un óptimo y deja $v$ con grado seis. Así hay a lo sumo otro vértice de grado menor que cinco, necesariamente de grado cuatro, porque $v$ en el óptimo está unido a lo sumo a una hoja de grado cinco. Si tres adiciones inciden en $v$, al pasar al óptimo faltarían en $G$ como máximo $1+6-3=4$ de sus aristas. Si inciden en otro vértice, un centro de grado al menos cinco solo dispone de dos posibles vecinos de grado bajo. Un centro de grado cuatro tiene $c_e=0$ hacia los de grado cinco y a lo sumo dos hacia $v$. Tampoco suma tres.

### Dos retiradas

Necesariamente $p=4$, $|H|=1531$. Hay un único vértice $v$ de grado cuatro. Si tres adiciones inciden en él, al invertirlo faltan en $G$ a lo sumo $2+5-3=4$ aristas del óptimo. Por tanto al menos dos adiciones no pasan por $v$. Todas las que lo evitan tienen $L_e=2$, $c_e=0$, ambos extremos de grado cinco y son disjuntas entre sí. Si hay exactamente dos de estas, las otras dos se tocan en $v$ y una de ellas tiene $c_e\ge1$, luego también $L_e=2$.

Hay entonces tres adiciones con $L_e=2$, dos de ellas disjuntas. Las tres necesitan las mismas dos retiradas. Recordemos la [geometría de las listas](rigidez-1532.md#3-qué-hace-falta-quitar), que para estas propiedades no usa el tamaño de $H$. Si dos adiciones se tocan, ambas retiradas comunes tienen que pasar por ese punto. Una tercera que no pasa por él solo puede usar una de ellas. Si las tres son disjuntas, compartir dos retiradas exige para cada pareja direcciones distintas y que las direcciones de las retiradas sean precisamente las de esa pareja. No se puede cumplir en las tres parejas.

Esto agota los casos. Para cinco cambios o menos no hizo falta la hipótesis sobre $s$. Para $s\le30$ la corrección mínima siempre cae en los casos excluidos. Por último, $s$ es par, porque al sumar las aristas elegidas sobre todos los cuadrados cada arista cuenta ocho veces y hay 4608 cuadrados. Se sigue $s\ge32$.

[Revisión y comprobaciones de las cotas locales](../review/2026-12-19-treinta-y-dos.md).

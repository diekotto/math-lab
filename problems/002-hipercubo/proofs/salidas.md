# Cambiar las salidas de una cara no basta

**Teorema.** Sean $G\subseteq Q_9$ sin cuadrados completos y $D$ las direcciones que intervienen en algún cuadrado par, con cero o dos lados elegidos. Fijemos las coordenadas fuera de $D$, obteniendo un bloque $Q_d$, $d=|D|$. Si en ese bloque cada pareja de direcciones tiene a lo sumo un cuadrado par, entonces $|G|\le1532$, donde $|G|$ cuenta las aristas.

**Interpretación.** En particular, partiendo de cualquier grafo con todos sus cuadrados impares, elegir una cara cualquiera y cambiar la presencia de todas sus aristas salientes en un subconjunto fijo de direcciones no permite mejorar 1532 sin completar un cuadrado. Se incluye el cambio de cualquier subconjunto de las aristas de un vértice.

La prueba usa la [exclusión de dos caras impares](dos-mitades-impares.md) y, para un solo vértice, la [rigidez de los óptimos impares](rigidez-1532.md). Es independiente de la cota general en dimensión ocho. La [comprobación aritmética](../experiments/contraste_salidas.py) es opcional.

## 1. Por qué hay una cara central

En cualquier cubo de dimensión tres hay un número par de cuadrados pares, pues cada lado se cuenta dos veces. Por tanto el conjunto de cuadrados pares en un bloque se repite en los demás al trasladar en cualquiera de las $h=9-d$ direcciones exteriores a $D$. En el bloque, la paridad del número correspondiente a una pareja es la de la suma de las aristas de esas dos direcciones. Como hay a lo sumo uno, los cuadrados pares corresponden exactamente a los pares que cruzan una partición $A,B$ de $D$.

Si no hay cuadrados pares o una dirección interviene en todos, se aplica la exclusión de dos caras impares. Quedan $s=|A|$, $t=|B|$ con $2\le s\le t$. Todos los cuadrados pares de un bloque pasan por un punto común. En efecto, dos parejas que compartan una dirección dan dos cuadrados que coinciden en los bits exteriores a su terna, por paridad en el cubo de tres dimensiones y ausencia de un tercero. Para cada bit $k$, las parejas que no lo contienen forman un grafo bipartito completo con las dos partes no vacías. Encadenando parejas que se tocan, el bit $k$ queda fijado al mismo valor en todos esos cuadrados. Esos $d$ valores especifican el punto.

Lo trasladamos al origen. Escribimos los vértices como $(I,z)$ con $I\subseteq D$ y $z\in Q_h$. La cara central consta de los $(\varnothing,z)$. El nivel es $|I|$ y una fila fija $z$. Invertir todos los enlaces centrales en las direcciones de $A$ corrige la paridad de todos los cuadrados. Los cuadrados con una dirección exterior a $D$ cambian en cero o dos lados. Lo mismo vale invirtiendo el grupo $B$. Las dos correcciones producen grafos impares, necesariamente sin cuadrados completos.

Supongamos $m=|G|\ge1533$. Sean $a_z,b_z$ los números de enlaces elegidos en ambos grupos desde el centro de la fila. Ambas correcciones tienen que perder aristas. Con $N=2^h$ se obtiene

$$2\sum a_z>sN,\qquad 2\sum b_z>tN.\tag{1}$$

## 2. Cuánto margen queda lejos de la cara

Ponemos $y=6-\deg_G$, $\Delta=1536-m$, y llamamos $Z,O$ a los números de cuadrados vacíos y de cuadrados con solo dos lados opuestos elegidos. Recordemos la [cuenta de parejas](grados.md#1-qué-se-reparte)

$$\sum y=2\Delta,\qquad \sum y^2=6\Delta+2Z-2O.$$

El interior consta de los niveles cero y uno. Definimos $Y=\sum_{\rm int}y$, $P=\sum_{\rm int}\phi(y)$ con $\phi(x)=x(x-1)/2$, y $W=\sum_{\rm ext} y^2$ en los niveles de dos en adelante. Todos los sumandos de $P$ son enteros no negativos, incluso para $y<0$.

Sobre cada posición interior corre una copia vertical de $Q_h$ con todos los cuadrados impares. Usamos como cotas para sus aristas

$$ (f_0,f_1,f_2,f_3,f_4,f_5)=(0,1,3,9,24,56). $$

Hasta dimensión tres basta contar cuadrados. Para cuatro y cinco, si hay $e$ aristas y grados $g$, contar parejas incidentes da respectivamente $\sum(g-3)^2=96-4e$ y $\sum(g-3)(g-4)=224-4e$. En particular 24 obliga a grado tres en todo $Q_4$. Sea $F$ la suma de los déficits respecto a $f_h$ de esas $d+1$ copias.

En una fila omitimos el índice $z$. Cada pareja del mismo grupo tiene a lo sumo un lado elegido lejos del centro, más otro si exactamente uno de los dos lados cercanos está elegido. En una pareja cruzada el número de lados lejanos elegidos es dos menos los elegidos cerca, menos otros dos si el cuadrado está vacío. Sumando y añadiendo dos veces el grado horizontal del centro, la suma de grados horizontales del interior es a lo sumo

$$\binom d2+st-a(a-2-s+t)-b(b-2-t+s)-2Z_z.$$

Por tanto $Y\ge Q+2Z$, donde

$$Q=(6N-2f_h)(d+1)-N\left(\binom d2+st\right)
 +\sum_z\big[a_z(a_z-2-s+t)+b_z(b_z-2-t+s)\big]+2F.$$

Como $W=6\Delta+2Z-2O-Y-2P\ge Y-2\Delta$, obtenemos

$$ Q+P+Z+O\le12,\qquad W+Q+2P+2O\le18,\qquad Y+2P\le24-Q-2O.\tag{2}$$

Con $h=5$ tenemos $s=t=2$ y $Q\ge80-2N=16$, imposible. Para los casos pequeños usaremos otra cota local. Sea $u_z$ el grado vertical del centro. Su aportación a $P$ es $\phi(6-a-b-u_z)$. Entre los $a$ vecinos elegidos del grupo $A$, cada uno pierde todos los enlaces transversales hacia los $b$ elegidos de $B$, pues esos cuadrados son pares. Además por cada pareja de los $a$ falta un lado lejano. Si en esos $a$ vértices faltan en total $r$ aristas verticales, contando incidencias, se sigue que

$$\sum_{\text{esos }a}y\ge a(b-3)+\binom a2+r.\tag{3}$$

Vale la versión intercambiada para $B$. Para una suma de $a$ enteros de valor al menos $L$, la suma de sus $\phi$ es como mínimo la obtenida repartiendo $\max(0,L)$ lo más uniformemente posible, por convexidad. Con cero términos usamos cero.

## 3. Un lema de localización

Supongamos $1\le h\le3$ y $W\le10$, con $W\le9$ si $h=3$. Usamos la corrección por $A$, llamamos $M$ a su matriz de adyacencia con signos $+1$ para arista elegida y $-1$ para ausente, y $v$ a su vector de seis menos grado. Al ser impar cada cuadrado, los caminos de dos pasos entre puntos distintos se cancelan por parejas. Así $M^2=9I$ y, como $2v=(3I-M)\mathbf1$,

$$Mv=-3v.$$

En el exterior $v=y$. Probaremos que allí solo puede haber entradas no nulas en el nivel dos y en una sola fila. Si las hay, valen $\pm1$ y sus posiciones son los pares que cruzan una partición de tamaños $k,d-k$ de las direcciones, $1\le k\le d/2$. Entonces $W=k(d-k)$.

**Niveles de cuatro en adelante.** Tomemos $x$ en uno de esos niveles con $v_x\ne0$. Su bola de radio dos está en el exterior. Sus vecinos necesitan masa absoluta al menos $3|v_x|$. Si $|v_x|\ge2$, solo cabe un dos y seis unos, pues $W\le10$. La ecuación en uno de esos vecinos exige tres y solo recibe dos.

Si $|v_x|=1$, llamemos favorables a los vecinos que aportan positivamente a la ecuación $-Mv=3v$ en $x$ tras multiplicar por el signo de $v_x$. Entre ellos suman masa absoluta $R\ge3$. Cada favorable $w$ necesita de los puntos a distancia dos al menos $3|v_w|-1$ de masa favorable para su propia ecuación. Un punto a distancia dos solo puede ayudar a uno de los dos intermediarios favorables, porque los productos de signos por ambos caminos son opuestos. Por tanto

$$W\ge 1+R+2R\ge10.$$

La igualdad da tres vecinos favorables y seis puntos de peso uno a distancia dos. Cada uno de estos seis toca un único favorable. Si también tocase otro, le restaría una unidad y la cuenta sería estricta. No hay otras entradas exteriores no nulas. Cada punto de los seis tiene que estar en el nivel dos, pues en un nivel superior su ecuación exigiría tres y solo recibiría uno. Así $x$ estaría en el nivel cuatro y los seis caminos tendrían que bajar dos veces. Solo hay cuatro direcciones que bajan desde $x$, tres de ellas favorables, y cada camino debe usar una favorable y una de las otras. Solo hay tres pares posibles.

**Nivel tres.** Cada fila con una entrada no nula en un triple tiene al menos $d-2$ triples no nulos, pues cada uno de los $d-3$ conjuntos de tamaño cuatro que lo contienen exige otro triple distinto por la ecuación en ese conjunto. Como $d\ge6$, caben a lo sumo dos filas. Si hay dos, todos esos pesos son uno y quedan como máximo dos unidades de masa en el nivel dos. Cada triple no nulo recibe como máximo uno de la otra fila y necesita al menos dos unidades del nivel dos de su propia fila, imposible.

Supongamos que queda una fila con triples. Cada una de sus $h$ filas vecinas requiere al menos una entrada de nivel dos, aplicando la ecuación en un triple que allí vale cero. En la propia fila los valores en pares tienen que producir, con signos, múltiplos de tres en cada triple. No pueden ser todos cero. Si son múltiplos de tres gastan al menos nueve unidades cuadráticas. Si algún par es no nulo módulo tres, cada triple que lo contiene requiere otro par distinto no nulo módulo tres. Esto cuesta al menos $d-1$. En ambos casos $W\ge(d-2)+h+(d-1)>10$.

**Nivel dos.** Se puede conjugar $M$ por signos en los vértices, aplicándolos también a $v$, de modo que añadir $j$ en horizontal tenga signo $(-1)^{|\{i\in I:i<j\}|}$. Basta dejar fijo el centro y propagar los signos dentro de cada fila. Es consistente porque ambas asignaciones son impares en todos los cuadrados horizontales. Las aristas verticales tienen ahora el signo de la arista central correspondiente multiplicado por $(-1)^{|I|}$, por los cuadrados mixtos.

La ecuación en cada triple $i<j<l$ queda $v_{jl}-v_{il}+v_{ij}=0$ en estos signos. Los valores en pares son diferencias de $d$ enteros, tomando uno como referencia. Si no son todos cero hay al menos $d-1$ diferencias no nulas. Dos filas así costarían al menos diez y solo son posibles con $d=6$, $W=10$. Lo excluye la hipótesis para $h=3$. Queda una sola fila. Si el recorrido de los enteros es al menos dos, entre sus extremos gastan al menos cuatro y cada otro entero aporta al menos dos contra los extremos, superando diez. Son por tanto dos valores consecutivos. Esto prueba la descripción anunciada.

## 4. Qué cuesta la localización

Antes de conjugar, escribamos $p_i(z)=\pm1$ para el signo en $G$ del enlace en la dirección $i$ desde el centro. Después de conjugar, los valores en los vecinos de nivel uno son

$$l_i(z)=
\begin{cases}
 -p_i(z)y_i(z)-1 & i\in A,\\
 p_i(z)y_i(z)& i\in B.
\end{cases}$$

Sea $H$ la matriz vertical de signos en la cara central. Por la ecuación en los pares,

$$l_i-l_j=(3I+H)v_{ij}\qquad(i<j),\tag{4}$$

con vectores sobre las filas. Así, si $W=0$, todos los $l_i$ de cada fila coinciden. En caso contrario, en la fila de los pares no nulos y sus $h$ vecinas coinciden al menos $d-k$ de ellos, los correspondientes a la parte mayor. En las demás filas coinciden todos. En la fila de los pares no nulos los dos valores difieren en tres.

Si hay un valor común, cada enlace elegido de $A$ con ese valor aporta al menos uno a $P$ cuando el valor es no negativo. Si es negativo, cada enlace elegido de $B$ con ese valor aporta al menos uno. En consecuencia, tomando $k=0$ para $W=0$,

$$P\ge \sum_z\min(a_z,b_z)-(h+1)k +\sum_z\phi(6-a_z-b_z-u_z).\tag{5}$$

En cada fila se puede truncar en cero la parte $\min(a_z,b_z)-k$. Además, la ecuación en el centro da, para $c_z=6-a_z-b_z-u_z+2a_z-s$,

$$ \sum_i l_i=-(3I+H)c.\tag{6}$$

**Observación.** Si $k=1$, $s=2$, $t\ge5$ y en la fila de los pares no nulos se tiene $1\le b\le t-2$, en esa fila no hay que descontar nada de $\min(a,b)$ en (5). Si $a=0$ no hay nada que probar. En otro caso, sea $l$ el valor repetido $d-1$ veces. Para $l=0,-1$ el excepcional difiere en tres y aporta al menos uno sea cual sea el signo de su enlace. Si $l\ge1$, cada elegido de $A$ con valor común aporta al menos tres. Si no queda ninguno, $a=1$ y queda un enlace no elegido de $B$ con valor común, que aporta al menos uno. Para $l\le-2$ todo enlace de $B$ con valor común aporta al menos uno, elegido o no.

## 5. Caras de cero a tres dimensiones

**Un vértice, $h=0$.** Con (1), (2) y (3), al ensayar $s=2,3,4$ solo quedan $(s,a,b)=(2,2,4),(3,2,4),(4,3,3)$. En cada caso corregir el grupo de tamaño impar cuesta una arista, de modo que el grafo corregido sería un óptimo impar de 1532. Para volver a $G$ se quitarían como mucho tres aristas de ese óptimo. Esto contradice la [cota de las cuatro retiradas](rigidez-1532.md#4-imposibilidad-de-ganar-con-cuatro-retiradas-o-menos).

**Una arista, $h=1$.** Sea $u=0,1$ según falte o esté elegida. En cada grupo, un enlace vertical vecino está elegido si los dos signos horizontales coinciden para $u=0$ o si difieren para $u=1$. Por tanto, para un grupo de tamaño $s$ con recuentos $a_0,a_1$, las ausencias verticales son al menos $|a_0-a_1|$ si $u=0$ y al menos $a_0+a_1-s$ si $u=1$. En el segundo caso al menos esas últimas ausencias inciden en vecinos elegidos en ambas filas. Usamos estas cotas para $F$ y (3), junto a sus análogas para $B$.

La tabla recoge todas las posibilidades con (1) y $Q+P\le12$, salvo intercambiar filas. Para reproducirla, tomar $s=2,3,4$, $t=8-s$ y todos los pares $0\le a_0,a_1\le s$, $0\le b_0,b_1\le t$. Se muestran cotas inferiores para $Q,P$, esta última por (3) y los centros. La última columna es $(3I+H)c$ módulo ocho.

| $s$ | $u$ | $a_0a_1$ | $b_0b_1$ | $Q$ | $P$ | Residuos |
|---:|---:|:---:|:---:|---:|---:|:---:|
| 2 | 0 | 12 | 34 | 10 | 2 | 44 |
| 2 | 0 | 12 | 43 | 10 | 0 | 00 |
| 2 | 0 | 12 | 44 | 9 | 1 | 15 |
| 2 | 1 | 12 | 34 | 8 | 3 | 44 |
| 2 | 1 | 12 | 43 | 8 | 1 | 26 |
| 3 | 0 | 22 | 33 | 8 | 0 | 44 |
| 3 | 1 | 22 | 33 | 10 | 0 | 44 |
| 4 | 1 | 23 | 32 | 12 | 0 | 26 |

Por (2), $W\le10$. El lema da $W=0$ o $7$. En el primer caso por (6) los residuos son cero. En el segundo $k=1$ y por (4) uno es $\pm3$ y el otro $\pm1$. Solo quedan las filas segunda y tercera. En la segunda, (5) exige $P\ge3$, contra $Q+P\le12$. En la tercera, por la observación del apartado 4 no se ahorra nada en la fila de los pares no nulos, luego $P\ge3-1=2$, contra $W+Q+2P\le18$.

**Dos dimensiones, $h=2$.** Para $s=3,t=4$ la expresión de $Q$ es $12+\sum[a(a-1)+b(b-3)]+2F$. Con (1) las sumas de los dos polinomios tienen cotas inferiores $6$ y $-6$ respectivamente, por convexidad. Así $Q=12$, $P=0$, $W\le6$. La igualdad obliga a que los recuentos sean permutaciones de $(1,2,2,2)$ y $(2,2,2,3)$. Como $k\le1$, (5) da $P\ge7-3$.

Para $s=2,t=5$ la expresión es

$$Q=-4+\sum[a(a+1)+(b-2)(b-3)]+2F\ge8+2L,\qquad L=\sum(2-b)_+.$$

Aquí $\sum a\ge5$ y $\sum a(a+1)\ge12$. Además $\sum\min(a,b)\ge5-L$. Por (2), $W\le10$. Con $k=0$, (5) da $Q+P\ge13$. Con $k=2$, $W=10$ exige $Q=8$ y $P=0$. En cada fila entonces $a\ge1,b\ge2$ y hay una fila sin excepciones en (4), imposible.

Con $k=1$ se tiene $W=6$, luego $18\ge W+Q+2P\ge6+8+2L+2(5-L-3)=18$. La igualdad exige que $a$ sea una permutación de $(1,1,1,2)$, que $1\le b\le3$ y que la fila de los pares no nulos ahorre una unidad respecto de $\min(a,b)$. Esto es imposible. Se aplica la observación del apartado 4.

**Tres dimensiones, $h=3$.** En una columna vecina de tamaño ocho, la paridad del número de aristas verticales difiere de la del centro precisamente cuando el número de enlaces elegidos entre ambas columnas es impar. En efecto, se complementan las doce aristas del centro y se invierte un corte, cuya paridad es la del número de vértices elegidos por ser tres el grado del cubo.

Para $s=t=3$ tenemos $Q=18+\sum[a(a-2)+b(b-2)]+2F\ge12$ por (1) y convexidad. La igualdad exige las dos sumas de enlaces iguales a trece y $F=0$, incompatible con esa paridad.

Para $s=2,t=4$,

$$Q=-6+\sum [a^2+(b-2)^2]+2F\ge9+2L,\qquad L=\sum(2-b)_+.$$

En detalle, $\sum a\ge9$ da $\sum a^2\ge11$, con tres unidades más si $\sum a$ es par. De $\sum b\ge17$ sale $\sum(b-2)^2\ge1+2L$, con una unidad más si $\sum b$ es par. Partimos de $6+2L+2F$. Si $F=0$ ambas sumas de enlaces son pares. Si $F=1$ al menos una es par, porque hay una única columna deficitaria y ambos grupos tienen tamaño par. Esto prueba la cota.

Entonces $W\le9$ y $\sum\min(a,b)\ge9-L$. Si $k\le1$, (5) da $Q+P\ge9+2L+9-L-4>12$. Si $k\ge2$, se tiene $W\ge8$ y la pérdida en (5) es como mucho ocho, pues solo se alteran cuatro filas y en cada una $\min(a,b)\le2$. Así $W+Q+2P\ge8+9+2L+2(1-L)=19$, imposible.

## 6. Cuatro dimensiones

Solo queda $s=2,t=3$. Tenemos

$$ Q=2(F+C),\qquad C=\#\{z:a_z=2\}+\#\{z:b_z\in\{0,3\}\}\ge1$$

por (1). Sobre cada vértice del nivel dos con un bit de cada grupo pasa un único cuadrado par. Por la [identidad de paridad de grados](direcciones.md#4-las-paridades-de-los-grados), cada una de esas $6\cdot16$ posiciones tiene un $y$ impar en su bola cerrada de radio uno. Un punto interior puede cubrir a lo sumo tres posiciones. Uno exterior cubre a lo sumo cinco, pues puede estar en el nivel dos y cubrir a lo sumo la posición propia y las cuatro verticales, o en el nivel tres y cubrir a lo sumo dos. Usando (2),

$$96\le 3(Y+2P)+5W\le3(24-Q)+5(18-Q).$$

Por tanto $Q\le8$ y $F+C\le4$. Todas las columnas tienen tamaño par en aristas, pues con cuadrados impares los cuatro recuentos por dirección tienen la misma paridad. Luego $F$ es cero o dos.

Si la columna central y una vecina tienen ambas 24 aristas, sus matrices de signos tienen suma dos en cada fila. La de la vecina es $-D_i H D_i$ donde $D_i$ tiene diagonal $p_i$. Así $H\mathbf1=2\mathbf1$ y $Hp_i=-2p_i$. Por ortogonalidad $p_i$ tiene ocho signos positivos. Si la columna central tuviera 24 aristas, (1) exigiría una columna deficitaria en cada grupo y $F\ge4$.

Por tanto $F=2$, la central tiene 22 aristas, todas las vecinas tienen 24 y $C\le2$. Consideremos los dos enlaces de $A$. El conjunto $T$ de posiciones donde sus signos coinciden tiene entre uno y tres elementos. En efecto, $\sum a_z>16$ implica que hay más doses que ceros y a lo sumo dos doses. Las dos matrices vecinas se obtienen una de otra por conjugación con $D_1D_2$. Como tienen los mismos grados, en cada vértice hay un número par de aristas del corte de $T$. Al ser cuatro el grado del cubo, cada vértice tiene un número par de vecinos en $T$.

Sumando sobre una cara de dimensión tres, cada elemento de $T$ contribuye una o tres veces. Así $|T|$ es par y solo podría ser dos. Pero dos puntos distintos tienen a lo sumo dos vecinos comunes y cada uno tiene cuatro vecinos. Contradicción.

Esto termina la prueba. Si se alcanzan 1533, dentro de cada bloque hay al menos **dos cuadrados pares paralelos** en posiciones distintas. La prueba no restringe los patrones con multiplicidades mayores salvo por esta condición necesaria.

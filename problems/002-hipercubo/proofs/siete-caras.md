# Siete caras impares de direcciones distintas bastan

**Teorema.** Si un grafo $G\subseteq Q_9$ sin cuadrados completos tiene en siete direcciones distintas una cara de dimensión ocho con todos sus cuadrados impares, tiene como máximo 1532 aristas. Se exige una cara por dirección, con elección libre del lado. No hace falta que las caras sean óptimas.

**Equivalencia.** Para cualquier cuadrado $C$ de $Q_9$ hay siete caras opuestas a él, una por cada bit fijo. Un cuadrado disjunto de $C$ está en alguna de ellas, pues debe fijar uno de esos siete bits al valor contrario. Así en cualquier candidato de 1533, **cada cuadrado del cubo tiene otro cuadrado disjunto con cero o dos lados elegidos**. Se excluye, entre otras cosas, cambiar arbitrariamente las 32 aristas que tocan los cuatro vértices de $C$ desde cualquier referencia impar.

**Extensión.** La misma cota vale si existe una familia de cuadrados a distancia mutua al menos tres que toca todos los cuadrados pares. La distancia entre dos caras es el mínimo de las distancias de Hamming entre sus vértices. La familia puede tener cualquier tamaño. El apartado 6 da la reducción.

La prueba usa la [clasificación de los dos primeros niveles impares](rigidez-1531.md) y una tabla local de enteros. Es independiente del límite de 682 en dimensión ocho.

## 1. Completar desde el exterior

Fijamos $C$ y suponemos impares todos los cuadrados disjuntos de él. Existen grafos impares $H$ que coinciden con $G$ en las aristas que no tocan $C$. Para verlo, comparamos las siete caras opuestas a $C$ con los mismos signos canónicos. En cada una la diferencia es un corte, determinado por signos en vértices salvo cambio global de signo. Normalizamos en un punto común de las siete caras. Las intersecciones dos a dos son conexas, así que las asignaciones coinciden en ellas. Se pueden elegir libremente los cuatro signos de $C$.

Entre las dieciséis extensiones elegimos una con el mayor número de aristas. Supondremos $|G|\ge1533$. Con $v=6-d_H$ y la matriz de signos $M$ de $H$ se tiene

$$g=1533-|H|\ge1,\qquad Mv=-3v,\qquad \|v\|^2=18+6g.$$

Cada clase de paridad aporta la mitad a la norma cuadrada, por $M^2=9I$. La maximización sobre $C$ se expresa, para todo $S\subseteq C$, por

$$\sum_{x\in S}(2d_H(x)-9)-2\sum_{xy\subset S}M(x,y)\ge0,$$

donde la segunda suma toma una vez cada arista. En particular $d_H(x)\ge5$ en $C$.

## 2. La masa fuera de las dos primeras capas

Escribimos $A=M[C]$, $w=v|_C$, $c=\|w\|^2$. Para cada dirección exterior $i$ y $x\in C$ sean $x_i$ su vecino y $z_i(x)=M(x,x_i)v(x_i)$. Llamamos $r=\sum_i\|z_i\|^2$ y $W=18+6g-c-r$ a la masa cuadrática en la primera capa y en el resto, respectivamente. Vamos a usar

$$7W\ge 2r+3D-7c,\qquad
D\ge\|(I-2A)w\|_1,\qquad D\equiv3r\pmod4.\tag{1}$$

Por la ecuación de $v$ en $C$, $\sum_i z_i=-(3I+A)w$. Al aplicarla en $x_i$ y multiplicar por $M(x,x_i)$, las contribuciones de la misma copia de $C$ llevan los signos de $-A$ por la paridad de los cuadrados. Las de la capa siguiente se leen con signos opuestos desde $x_i$ y $x_j$. Por tanto los vectores

$$b_i=(3I-A)z_i+w$$

son, salvo signo, sumas de incidencia orientada del grafo completo de siete direcciones en cada $x$. El producto de su matriz de incidencia por la traspuesta es $7I-J$, con $J$ de unos. De aquí $\sum_i\|b_i\|^2\le7W$.

Sea $D=\sum_i\|(A-I)z_i\|^2$. Como $A^2=2I$, al expandir la suma de $\|b_i\|^2$ queda $2r+3D-7c$. También $D=3r-2\sum_i z_i^\mathsf T A z_i\equiv3r\bmod 4$. La suma de los vectores $(A-I)z_i$ es $(I-2A)w$, y para enteros el cuadrado domina el valor absoluto. Esto prueba (1).

## 3. Qué puede elegir otra configuración

Para $x\in C$ sean $P_x,Q_x$ las direcciones exteriores elegidas desde $x$ en $H,G$, respectivamente. Las copias de las aristas de $C$ en la primera capa están fijadas. Para $xy$ en $C$ su signo en la copia $i$ es

$$-M(x,y)M(x,x_i)M(y,y_i).$$

En $G$ no se puede usar $xy$ si alguna copia elegida tiene $i\in Q_x\cap Q_y$. Contamos las aristas de $C$ que quedan disponibles y truncamos a tres, obteniendo $t$. Si $H$ usa $t_H$ de las cuatro, necesariamente

$$g\le t-t_H+\sum_{x\in C}(|Q_x|-|P_x|).\tag{2}$$

Fijemos una fila $x$. Partimos las siete direcciones en dos grupos según pertenezcan o no a $P_x$. En cada pareja de un mismo grupo falta exactamente uno de los dos enlaces desde la primera capa a la segunda en $H$. En una pareja cruzada faltan ambos o ninguno. Si ambas direcciones están en $Q_x$ han de faltar ambos para no completar el cuadrado en $G$. Sean $a,b$ los tamaños elegidos por $Q_x$ en los dos grupos y $j$ el número de parejas cruzadas con ambas ausencias. Si el primer grupo tiene tamaño $s$,

$$ab\le j\le s(7-s).$$

En un grupo de tamaño $n$, con $a'$ elecciones de $Q_x$, contemos en las copias de $C$ las ausencias incidentes en esos $n$ vértices. Sean $V$ la cuenta total y $U$ la de los $a'$ elegidos. El término $v(x_i)$ cuenta las ausencias en su copia y hacia la segunda capa, menos $q$, con $q=3$ para el grupo de $P_x$ y $q=2$ para el otro. La suma $L$ de esos términos en el grupo y la suma $B$ restringida a los $a'$ elegidos cumplen

$$L=\binom n2+V+j-qn,\qquad
\binom{a'}2+U+ab-qa'\le B\le L-\binom{n-a'}2-(V-U)+q(n-a').$$

Para cada $B$ calculamos el mínimo de la suma de cuadrados repartiendo $B$ y $L-B$ entre las respectivas cantidades de enteros lo más uniformemente posible. Minimizamos por separado en los dos grupos y luego en el valor compartido de $j$. El resultado $l_x$ es una cota inferior de $\sum_i v(x_i)^2$. No se impone que todos los mínimos sean realizables.

## 4. Tabla de cierre

[El verificador](../paper/square.cpp) recorre las dos posibilidades para $H$ en $C$ hasta simetría, un solo lado o tres. Las siete columnas de los $P_x$ se ordenan como máscaras de cuatro bits. Así se prueban $2\binom{22}7$ entradas. Tras las dieciséis desigualdades de inversión quedan 24 321. Para cada una se recorren las máscaras $Q_x$ de siete bits por filas, probando las condiciones siguientes.

1. Probar todos los enteros $g\ge1$ de (2). Debe quedar $\bar W=18+6g-c-\sum_x l_x\ge0$. También se contrasta cada paridad con $9+3g$, contando cada fila exterior en la paridad contraria a la de $x$.
2. Para cada entero $0\le W\le\bar W$, poner $r=18+6g-c-W$ y comprobar (1) con el menor $D$ admitido por las dos últimas condiciones. Basta un $W$ que pase.
3. En una rama aún incompleta, para acotar $g$ basta contar todas las direcciones por decidir y restar solo los lados centrales ya prohibidos. Para acotar $\bar W$ se añade la mejor contribución $6|Q_x|-l_x$ por fila pendiente. Dentro de cada fila las opciones se ensayan en orden decreciente de esa contribución. Las podas no exigen que las cotas se alcancen simultáneamente.

| $g$ | Filas de la tabla antes de agrupar | Grados en $C$ | $\bar W$ máxima | Perfiles con $\bar W=12$ |
|---:|---:|---|---:|---|
| 1 | 28 536 | de 5 a 7 | 12 | 5567, 5666 |
| 2 | 128 | de 5 a 6 | 10 | ninguno |
| $\ge3$ | 0 | | | |

Cada fila cuenta una opción local de los signos y de $g$, una sola vez aunque pasen varios $W$. El orden de las columnas de $H$ no obliga a ordenar las de $G$.

## 5. Contradicción con los dos niveles impares

Con $g=1$, en $H$ hay dos centros adyacentes de grado ocho y 16 hojas de peso cuadrático uno. Ningún centro está en $C$. Si un centro dista uno de $C$, solo tres de sus nueve vecinos están a distancia a lo sumo uno de $C$. Si dista dos son dos, y si dista más no hay ninguno. Con un centro a distancia al menos dos queda fuera de las dos primeras capas una masa mayor que doce, pues dentro habría como máximo $4+3+2=9$.

Si ambos centros distan uno, su arista es paralela a un lado de $C$. Entre los tres vecinos próximos de cada centro ya está el otro centro. Quedan dentro como máximo ocho unidades en los centros y cuatro en hojas, así que $W\ge12$. En este caso $C$ contiene dos hojas y dos vértices de grado seis. Ninguno de los dos perfiles que permiten doce tiene exactamente dos seises.

Con $g=2$, $H$ se obtiene de un óptimo impar al invertir en una hoja de grado cinco. La hoja pasa a grado cuatro, su centro a siete y el otro centro sigue en ocho. Todo el soporte está en las bolas de radio uno de esos tres vértices. Fuera de ellos cada peso cuadrático es a lo sumo uno. En efecto, la hoja correspondiente del otro centro queda de grado seis, por la paridad del cuadrado de ambos centros con las dos hojas. Los demás vecinos alterados tenían grado seis.

Ninguno de esos tres vértices pertenece a $C$, por la tabla. Cada bola aporta a las dos primeras capas como máximo cuatro vértices, incluido su centro si lo alcanza. Los dos centros de bola con peso cuatro pueden añadir en total seis unidades de peso sobre la cuenta de vértices. Así $W\ge30-12-6=12$, otra contradicción.

## 6. Varios cuadrados separados

### Separar las correcciones

Si todo cuadrado par toca un cuadrado de la familia, toca exactamente uno. Dividimos el conjunto de cuadrados pares según el cuadrado de la familia que tocan. Cada parte sigue teniendo tamaño par al restringirla a cualquier cubo de dimensión tres.

En efecto, la afirmación para la unión se sigue contando cada arista dos veces. La única dificultad sería un cubo de dimensión tres que tocase dos cuadrados de la familia. En ese caso los toca solo en dos vértices opuestos. Añadimos una cuarta dirección que no pertenezca al cubo ni a ninguno de los dos cuadrados. La copia trasladada del cubo no toca ninguno de los dos cuadrados, y todos sus puntos distan a lo sumo dos de uno de los dos vértices originales. Por tanto tampoco puede tocar un tercer cuadrado de la familia. Cada uno de los otros seis cubos laterales del nuevo $Q_4$ toca solo uno. Sumando las paridades en las otras siete caras de dimensión tres se obtiene la buscada en la primera, pues cada cuadrado está en dos caras.

Cualquier lista de cuadrados de paridad par en cada cubo de dimensión tres es la lista de cuadrados pares de algún grafo, sin pedir que sea admisible. Para verlo, partimos de signos con todos los cuadrados impares. Se corrige por inducción en una cara de codimensión uno, se fijan todos los puentes y se toma cada arista opuesta para imponer la paridad del cuadrado transversal. Los cubos de dimensión tres dan las paridades que faltan. El inicio en dimensión dos es inmediato.

Usando esto para cada parte y aplicando el apartado 1 a ese grafo auxiliar, conseguimos una corrección de sus paridades que solo cambia aristas que tocan el cuadrado correspondiente. La suma módulo dos de esas correcciones lleva $G$ a una referencia impar. Se pueden volver a optimizar los cuatro signos de cada cuadrado por separado. Fijada la referencia, también podemos maximizar las elecciones de $G$ en cada grupo de aristas sin perder tamaño ni completar cuadrados, pues ningún cuadrado toca dos grupos.

### El precio de cada cambio

Conservamos solo los grupos con ganancia estrictamente positiva sobre $H$, ya que los demás se pueden dejar iguales a la referencia. Para un cuadrado conservado llamamos $a$ a su ganancia real en aristas. Al elegir los lados centrales se conservan todos los lados de $H$ disponibles, completando hasta el máximo permitido. En caso de cuatro disponibles se pueden conservar los de $H$ porque son a lo sumo tres.

Ahora, en cada grupo, se alcanza el lado derecho de (2). El precio local es $L=c+\sum_x l_x-6a$. Los entornos de radio uno de los distintos cuadrados son disjuntos. Si $W_*$ suma $v^2$ fuera de todos ellos, se sigue

$W_*+\sum L\le 6(1536-|H|)-6\sum a\le18.$

La parte local del mismo programa, antes de exigir (1) o las cotas por paridad, da las siguientes condiciones para $a>0$, $L\le12$.

| $L$ | Ganancias posibles | Información usada |
|---:|---|---|
| 6 | 1 | Se retira como máximo una arista de $H$ |
| 8 | 1, 2 | Para dos, los perfiles son 5556 o 5566 |
| 10, 12 | 1, 2, 3 | No se requiere la lista de perfiles |

No hay otros precios por debajo de trece. En toda la tabla $w$ tiene entradas en $\{-1,0,1\}$ y no es cero. El límite de las ramas del programa es el del apartado 4, más permisivo que exigir $L\le12$. En la salida, las filas que empiezan por `Local` dan $a,L$, el máximo de retiradas y los perfiles centrales ordenados.

Así quedan a lo sumo tres grupos. Un solo grupo ya se ha excluido. Si hay al menos dos, todos tienen precio a lo sumo doce.

### El coste de las segundas capas

En uno de los grupos, llamemos libres a las direcciones exteriores $i$ para las cuales todos los $x_{ij}$ de su segunda capa, con $j\ne i$, quedan fuera de los entornos de radio uno de los demás grupos. Un segundo grupo solo puede quitar direcciones libres si está a distancia tres. En tal caso hay tres bits que las dos caras fijan de forma opuesta y para llegar a distancia uno hay que cambiar dos de esos tres bits. Se pierden a lo sumo tres direcciones por grupo adicional.

Escribamos $\Lambda=(3I-A)\mathbb Z^4$. Todo vector no nulo de $\Lambda$ tiene norma $\ell^1$ al menos cinco. En efecto, si $b=(3I-A)z$ tiene norma $\ell^1$ a lo sumo cuatro, entonces $7z=(3I+A)b$ da $\|z\|_1\le20/7$. Con norma $\ell^1$ de $z$ igual a uno el producto tiene norma $\ell^1$ cinco. Con norma $\ell^1$ igual a dos se comprueban un doble, dos entradas vecinas o dos opuestas, con norma resultante al menos seis.

Los $b_i$ del apartado 2 pertenecen a $w+\Lambda$. Como $1\le\|w\|_1\le4$, ninguno puede ser nulo. Si $\|w\|_1=2$ o $3$, cada uno tiene norma $\ell^1$ al menos dos. Para cualquier conjunto $F$ de direcciones libres,

$\sum_{i\in F}\|b_i\|_1\le 2W_*.$

En efecto, cada entrada de la segunda capa aporta a lo sumo dos veces su valor absoluto. La igualdad exige que cada aportación no nula se cuente en ambos extremos de su arista de incidencia, así que $\sum_{i\in F} b_i=0$. Esto es imposible con cuatro direcciones libres. Daría $4w\in\Lambda$ y también $7w\in\Lambda$ por $A^2=2I$, luego $w\in\Lambda$.

Con tres grupos queda una dirección libre y $W_*=0$, imposible. Con dos hay al menos cuatro direcciones libres, de modo que $W_*\ge3$. Si uno tiene perfil 5556 o 5566, aplicando la cota doble a cuatro direcciones en él se obtiene $W_*\ge5$. La suma de los dos precios no supera quince, así que solo quedan $6+6$ y $6+8$. En este último caso el segundo grupo no puede ganar dos porque entonces $W_*\le4$ y necesitaría cinco.

En consecuencia ambas ganancias son uno, $|H|\ge1531$ y en el grupo de precio seis se retira a lo sumo una arista para ganar otra. Con 1532 esto contradice la [exclusión de hasta cuatro retiradas](rigidez-1532.md#4-imposibilidad-de-ganar-con-cuatro-retiradas-o-menos). Con 1531 [hay un único grado cuatro](rigidez-1531.md) y todos los demás son mayores. Cada adición requiere al menos una retirada y, si solo hay una, tiene que unir ese grado cuatro a un grado cinco sin ausencias transversales comunes. Dos adiciones así no pueden tocarse, porque su cuadrado impar exige una ausencia común en una de ellas. Esto agota los casos.

[Reproducción y revisión](../review/2026-12-19-siete-caras.md).

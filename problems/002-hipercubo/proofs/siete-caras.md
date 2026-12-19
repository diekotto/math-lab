# Siete caras impares de direcciones distintas bastan

**Teorema.** Si un grafo $G\subseteq Q_9$ sin cuadrados completos tiene en siete direcciones distintas una cara de dimensión ocho con todos sus cuadrados impares, tiene como máximo 1532 aristas. Se exige una cara por dirección, con elección libre del lado. No hace falta que las caras sean óptimas.

**Equivalencia.** Para cualquier cuadrado $C$ de $Q_9$ hay siete caras opuestas a él, una por cada bit fijo. Un cuadrado disjunto de $C$ está en alguna de ellas, pues debe fijar uno de esos siete bits al valor contrario. Así en cualquier candidato de 1533, **cada cuadrado del cubo tiene otro cuadrado disjunto con cero o dos lados elegidos**. Se excluye, entre otras cosas, cambiar arbitrariamente las 32 aristas que tocan los cuatro vértices de $C$ desde cualquier referencia impar.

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

[Reproducción y revisión](../review/2026-12-19-siete-caras.md).

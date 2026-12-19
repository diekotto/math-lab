# Los cuadrados pares necesitan al menos cinco direcciones

**Teorema.** En cualquier subgrafo $G\subseteq Q_9$ sin ciclos de longitud cuatro, si $m=|E(G)|\ge1533$, al menos cinco de las nueve direcciones intervienen en cuadrados con cero o dos lados elegidos. Esto incluye los de dos lados adyacentes.

Usamos la [cota de 682 de Zhou y colaboradores](../literature.md#pregunta-y-cotas) y la [exclusión de dos caras impares](dos-mitades-impares.md). La prueba no usa la [cota general de grados](grados.md), solo la identidad de su primera sección.

## 1. Los únicos cuatro cuadrados posibles

Supongamos que los cuadrados pares solo usan cuatro direcciones, añadiendo alguna si hace falta. Escribamos $Q_9=Q_4\times Q_5$. El primer factor contiene esas cuatro direcciones. En cualquier cubo de tres dimensiones hay un número par de cuadrados pares, pues cada arista se cuenta dos veces. Así, al trasladar un cuadrado de $Q_4$ en una dirección de $Q_5$, su paridad se conserva. Los 32 bloques paralelos a $Q_4$ tienen el mismo conjunto de cuadrados pares.

Cada dirección tiene al menos $1533-2\cdot682=169$ aristas. Para una pareja de direcciones $i,j$ hay 128 cuadrados disjuntos y entre ellos suman todas las aristas de esas dos direcciones. A lo sumo $3\cdot128-2\cdot169=46$ de esos cuadrados son pares. Por tanto a cada pareja de $Q_4$ le corresponde **a lo sumo uno** en cada bloque.

En un bloque, la paridad del número de cuadrados pares de una pareja coincide con la paridad de la suma de las aristas en esas direcciones. Así hay un cuadrado par exactamente para las parejas que cruzan la partición de las cuatro direcciones según la paridad de sus recuentos en el bloque. Si una sola dirección bastara para tocar todos los cuadrados pares, las dos caras opuestas perpendiculares a ella serían impares. Queda solo la partición en dos grupos de dos.

Los cuatro cuadrados pares tienen un vértice común. En efecto, al fijar un bit, solo hay dos de ellos que no usan esa dirección. Deben estar en la misma cara de dimensión tres, por paridad en esa cara. Los cuatro valores de bit así fijados dan el vértice buscado. Lo trasladamos al origen y llamamos $A,B$ a los grupos. Escribimos $S$ para los cuatro vértices de peso dos con un bit en cada grupo y $N$ para los ocho vértices de peso impar en $Q_4$.

## 2. Un recuento en cada bloque

En un bloque paralelo a $Q_4$ sean $e$ el número de aristas elegidas, $d$ el grado interno del origen y $z$ el número de cuadrados vacíos. Entonces

$$e+2z\le22,\qquad e+2z+2d\le26.\tag{1}$$

Para verlo, dividimos las aristas por niveles de peso. En los seis cuadrados por el antípoda del origen, todos impares, sea $g$ el grado del antípoda. En las $g(4-g)$ parejas con un solo lado elegido en el antípoda hay a lo sumo dos lados lejanos elegidos. En cada pareja restante hay uno. Así los dos niveles superiores aportan como máximo $g+6+g(4-g)\le12$.

Sean $l$ las aristas elegidas entre los niveles uno y dos. En los seis cuadrados por el origen se cuentan $3d+l\le2\cdot3+4\cdot2-2z=14-2z$ lados elegidos. Se obtiene la segunda desigualdad y, para $d\ge2$, también la primera. Si $d=0$, los dos cuadrados impares tienen un lado elegido cada uno, luego $l\le10-2z$. Si $d=1$, los dos impares suman a lo sumo cuatro lados, pues solo uno de ellos tiene un lado elegido en el origen. Por tanto $3+l\le12-2z$, suficiente también en este caso.

Llamemos $Z$ al número total de vacíos y $O$ al número de cuadrados con solo dos lados opuestos elegidos. Sumando (1), las cuatro direcciones suman al menos 676 aristas, así que

$$Z\le14,\qquad \sum_{\text{bloques}} d\le78-Z.\tag{2}$$

En la copia de $Q_5$ sobre el origen hay a lo sumo 56 aristas. En efecto, todos sus cuadrados son impares, y en esa copia con $f$ aristas y grados $d'$ la cuenta de parejas elegidas da $\sum(d'-3)(d'-4)=224-4f\ge0$. Escribamos $y_x=6-d_G(x)$. Por (2),

$$\sum_{x\in\{0\}\times Q_5}y_x^2\ \ge\sum_{x\in\{0\}\times Q_5} y_x
\ \ge192-2\cdot56-(78-Z)=2+Z.\tag{3}$$

## 3. Bolas de radio uno en cinco dimensiones

Para $A'\subseteq Q_5$ escribimos $L A'$ para los puntos de $Q_5$ cuyas bolas cerradas de radio uno contienen un número impar de elementos de $A'$. Si $B'=Q_5\setminus L A'$, afirmamos que

$$2|A'|+|B'|\ge16.\tag{4}$$

Dos bolas distintas tienen cero o dos puntos en común. Una bola tiene seis. Por tanto $L(L A')$ es vacío, lo mismo que $L B'$. Si un conjunto no vacío $C$ satisface $LC=\varnothing$, su tamaño es par. Basta sumar sobre una cara de dimensión cuatro, donde cada centro de $C$ aporta uno o cinco. Además, para cada $x\in C$, los seis puntos de su bola deben estar cubiertos una segunda vez. Se necesitan al menos otros tres centros. Si son exactamente tres, sus intersecciones con la bola de $x$ la parten en tres parejas. Tras trasladar $x$ a cero, los centros tienen que ser un vector unidad y dos vectores de peso dos sobre parejas disjuntas de las otras cuatro coordenadas. El vector unidad queda sin vecino en $C$, contradicción. En consecuencia $|C|\ge6$.

Si $|A'|\le4$, basta $|B'|\ge32-6|A'|$. Para $|A'|\ge8$ no hay nada que probar. Entre cinco y siete basta descartar $B'=\varnothing$, pues de otro modo $|B'|\ge6$. Si cada punto está cubierto un número impar de veces, sumar en una cara como antes obliga a que $|A'|$ sea par, luego seis. Tiene que haber tres centros de cada paridad. Si hay $s$ centros de una paridad, esa paridad recibe $s+5(6-s)$ incidencias y la otra $5s+6-s$, ambas al menos dieciséis. Así cada una recibe dieciocho, con un único punto cubierto tres veces. Entre los tres centros que cubren ese punto hay dos de igual paridad. Distan dos y sus bolas se cortan en dos puntos de la misma paridad. Ambos deberían estar cubiertos al menos tres veces, imposible. Esto prueba (4).

## 4. Las paridades de los grados

En cada vértice $x$, el número de cuadrados pares que lo contienen tiene paridad

$$y_x+\sum_{w\sim_{Q_9} x}y_w\pmod2.$$

En efecto, hay 36 cuadrados por $x$, cada arista en $x$ se cuenta ocho veces y al sumar los lados lejanos se obtiene $\sum_{w\sim x}d_G(w)-d_G(x)$. En el patrón del apartado 1 ese número es impar precisamente sobre $S$. El origen está en cuatro cuadrados pares, los cuatro vectores unidad en dos cada uno y cada elemento de $S$ en uno.

Para $v\in Q_4$ ponemos $A_v=\{w\in Q_5:y_{(v,w)}\text{ es impar}\}$. Si $v\in S$, el complemento de $L A_v$ es la diferencia simétrica de los cuatro $A_u$ con $u$ vecino de $v$ en $Q_4$. Por (4),

$$2|A_v|+\sum_{u\sim_{Q_4} v}|A_u|\ge16.$$

Cada elemento de $N$ tiene exactamente dos vecinos en $S$. Sumando para los cuatro $v\in S$ obtenemos $\sum_{v\in S\cup N}|A_v|\ge32$. Cada posición contada aporta al menos uno al cuadrado de la desviación. Estos vértices son distintos de los de (3), por lo que

$$34+Z\le \sum_x y_x^2=6(1536-m)+2Z-2O\le18+2Z.$$

Esto exige $Z\ge16$, contra (2). Queda probado el teorema.

[Comprobación de las cuentas locales](../experiments/contraste_direcciones.py). El argumento no necesita ejecutar el programa.

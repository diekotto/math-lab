# El tercer nivel impar y las extensiones de 1530

**Resultado para la ruta A.** Sea $A$ una cara impar de 682 aristas de $Q_8$ cuyos dos vértices excepcionales no son vecinos. Sus grados son cuatro. El [máximo de una extensión impar](extensiones.md#1-completar-una-cara) a $Q_9$ es 1530. Con la posición de la cara y todas las etiquetas fijas, el número de extensiones de ese tamaño es

| Distancia de las excepciones | 3 | 5 | 7 |
|---|---:|---:|---:|
| Extensiones impares máximas | 4 | 1 | 1 |

La construcción básica coloca los puentes en los puntos de grado a lo sumo cinco. Las dos copias de las excepciones tienen grado nueve. Las otras tres opciones a distancia tres consisten en invertir simultáneamente en los dos vértices interiores de uno de tres caminos de longitud tres entre esas copias.

La demostración clasifica los grafos impares de 1530 sin exigir ninguna cara prefijada. No se aplica directamente a las extensiones con cuadrados pares.

## 1. Los tres tipos

Sea $H$ impar de 1530 aristas en $Q_9$. Escribimos $M$ para su matriz de signos, positivos en las aristas elegidas, y $y=6\mathbf1-d$. Como en el [lema módulo tres](rigidez-1531.md), $M^2=9I$, $My=-3y$ y en **cada** clase de paridad

$$\sum y_x=6,\qquad \sum y_x^2=18.$$

Invertir en un conjunto de vértices significa cambiar el estado de cada arista con exactamente un extremo en él. Hay tres posibilidades.

1. **Hay un grado cuatro.** Dos inversiones sucesivas, cada una en un vértice de grado cuatro en ese momento, llevan a un único óptimo de 1532.
2. **Dos grados nueve.** Los dos centros distan tres, cinco, siete o nueve. Sus dieciocho vecinos tienen grado cinco y todos los demás vértices tienen grado seis.
3. **Dos grados ocho.** Distan tres. El grafo se obtiene de uno del tipo 2 invirtiendo en los dos vértices interiores de un camino elegido de longitud tres entre los centros. La operación es reversible de manera única.

### Si hay un grado bajo

Un vértice de grado inferior a cinco tiene grado cuatro, pues invertir en él gana $9-2d$ aristas y el máximo impar es 1532. La primera inversión da 1531 y la [segunda es única](rigidez-1531.md#4-recuperar-el-óptimo-desde-1531).

Dos óptimos impares distintos no pueden diferir en la inversión de hasta cuatro puntos. En efecto, por la [estructura de la igualdad](rigidez-1531.md#3-cota-e-igualdad-por-el-mismo-argumento), la pérdida al invertir en $S$ vale

$$\sum_{x\in S}(2d_x-9)-2\sum_{xy\subset S}M(x,y).$$

Solo hay que considerar dos o cuatro puntos, por paridad. Con dos se necesitaría una arista elegida entre grados cinco, imposible. Con cuatro hay a lo sumo tres aristas elegidas internas. Por tanto hay al menos tres grados cinco. Si son cuatro no se elige ninguna interna. Si son tres se necesitaría un grado seis unido a las tres hojas de grado cinco. Estas tienen la misma paridad y por tanto el mismo centro. Basta un segundo vecino común de dos de ellas para cerrar un cuadrado. Esto prueba la unicidad del óptimo.

Hay exactamente **139 o 140** grafos de este tipo por óptimo etiquetado. Escribamos $k$ para el número de parejas de hojas de grado cinco que son vecinas entre sí en el cubo. Solo pueden estar enfrentadas en la dirección central, con la arista ausente. Vale $k=7$ cuando las dos hojas de grado siete se corresponden entre sí y $k=6$ en otro caso.

Al invertir primero en una hoja de grado cinco y luego en un punto de grado cinco del grafo intermedio, hay $\binom{14}2-k$ parejas no vecinas posibles. Para dos puntos vecinos, el segundo ha de tener grado seis en el óptimo y estar unido al primero. Cada hoja de grado cinco está unida a su centro. De sus cuatro enlaces restantes uno va a su hoja opuesta si esta tiene grado siete, por paridad del cuadrado central. Así hay $14\cdot4-(14-2k)$ parejas vecinas posibles. El total es $133+k$. Dos parejas distintas no dan el mismo corte porque el cubo es conexo.

### Si todos los grados son al menos cinco

Ahora $y\le1$. Como $\sum y_x(y_x-1)=12$ por paridad, los únicos perfiles por clase, omitiendo los ceros, son los siguientes.

| Pesos negativos | Unidades positivas | Soporte módulo tres |
|---|---:|---:|
| $-3$ | 9 | 9 |
| $-2,-2$ | 10 | 12 |
| $-2,-1,-1,-1$ | 11 | 15 |
| seis veces $-1$ | 12 | 18 |

El [lema módulo tres](rigidez-1531.md#1-un-lema-módulo-tres) excluye doce. Las secciones 2 y 3 excluyen dieciocho simultáneamente en las dos clases. Elegimos una restricción $u$ de $y$ con soporte modular de tamaño nueve o quince. La contraria es $-Mu/3$.

**Nueve.** Los nueve unos son los vecinos de un punto $b$ y tienen los signos de una columna de $M$ salvo signo global. Como no hay grado cero, $d_b=9$ y $u=Me_b-3e_a$ para algún $a$ que no es vecino de $b$. La otra restricción es $Me_a-3e_b$. Por su suma, $a$ también tiene grado nueve. Esto da el tipo 2.

**Quince.** Existen centros $b,c$ a distancia dos y $w=\beta e_b+\gamma e_c$, $\beta,\gamma\in\{\pm1\}$, tales que $u=Mw$ módulo tres. Las dos columnas se suman en $f$ y se cancelan en su otro vecino común. Escribamos $(Mw)_f=2\epsilon$ con $\epsilon=\pm1$.

El único $-2$ de $u$ no puede estar en $f$. En tal caso tendríamos $u=Mw$ sobre los enteros y la otra restricción sería $-3w$, incompatible con los perfiles. Por tanto está en un punto $a$ que es vecino de uno solo de los centros, digamos $b$, y $(Mw)_a=1$. Tenemos

$$u=Mw-3\epsilon e_f-3e_a,\qquad -Mu/3=M(\epsilon e_f+e_a)-3w.$$

En $c$ la segunda expresión vale $-2\gamma$, luego $\gamma=1$. En $b$ vale $-\beta$. Con $z=e_a+\beta e_b+\epsilon e_f+e_c$ se obtiene $y=(M-3I)z$. Por tanto $s=\mathbf1+2z$ cumple $Ms=3s$.

Sea $M_i$ la parte de $M$ en la dirección $i$. De $MM_i+M_iM=2I$ resulta $3s^\mathsf T M_i s=\|s\|^2$. Esta norma cuadrada vale $512+8p$, donde $p$ es el número de coeficientes positivos de $z$. Debe ser divisible por tres. Como $2\le p\le4$, se tiene $p=2$ y $\beta=\epsilon=-1$.

Así $a,b,f,c$ forman un camino de signos $-,+,-$ con grados $8,5,5,8$. Sus tres direcciones son distintas porque $a$ no es vecino de $c$. Invertir en $b,f$ conserva las 1530 aristas y da dos grados nueve en $a,c$. El perfil de la paridad de $a$ en el nuevo grafo queda determinado por ese grado nueve y las dos sumas, y lo mismo para $c$. Recuperamos el tipo 2. La pareja que hay que invertir se reconoce por las únicas ausencias en $a,c$.

Recíprocamente, con centros de grado nueve a distancia tres, en el cubo de sus tres direcciones están elegidas las seis aristas de los centros. Cada vértice intermedio tiene exactamente una segunda arista en ese cubo, por paridad en el cuadrado con el centro lejano. Así las aristas entre los dos niveles intermedios forman un emparejamiento perfecto de tamaño tres. Cualquiera de las tres inversiones dobles conserva el tamaño. Los centros pasan a ocho, los puntos invertidos siguen en cinco y los otros vecinos afectados tenían grado seis o eran hojas del otro centro que pierden una ausencia. En efecto, desde un punto intermedio sus dos vecinos en el otro nivel son la pareja invertida y una hoja a la que no estaba unido. No aparece ningún grado cuatro.

## 2. Por qué las dos clases no pueden tener solo pesos unitarios

Esta parte usa el signo de los ciclos de seis en el cubo. Supongamos que $y$ tiene 36 entradas no nulas, todas de magnitud uno. Para cada dirección $i$ tenemos $y^\mathsf T M_i y=-12$ por la misma anticonmutación. Tomemos la menor de las dos partes del soporte al cortar en esa dirección. Su tamaño es $t\le18$ y no es cero, por la suma anterior.

En ese conjunto $T$ tomemos todas las aristas del cubo con signo $-M(x,y)y_x y_y$. La misma fórmula en las aristas transversales del soporte da una suma de signos igual a seis. Por $My=-3y$ el grado con signos en $T$ está entre dos y cuatro. Si $e$ y $r$ cuentan respectivamente las aristas positivas y negativas internas,

$$2(e-r)=3t-6,\qquad e=3t/2-3+r.\tag{1}$$

En particular $t$ es par. Un cuadrado tiene producto negativo, por lo que las positivas no contienen cuadrados. Se excluye $t\le4$ por el grado positivo mínimo dos. Para $t=6$ hay a lo sumo siete aristas internas, luego $r=0$ y se necesitaría un ciclo de seis positivo sin cuerda.

**Ciclos de seis positivos.** Cada ciclo de seis usa tres direcciones dos veces cada una y deja sin usar dos vértices de paridad opuesta del cubo de dimensión tres. Si son antípodas, el ciclo es el borde de tres cuadrados con vértice común y su producto es negativo. Si son vecinos, tiene una sola cuerda, necesariamente negativa cuando sus seis aristas son positivas. Esto excluye el caso de seis puntos.

Supongamos $8\le t\le18$. Para una arista negativa $f$ sea $k_f$ el número de caminos positivos de longitud tres entre sus extremos. El grafo positivo es bipartito sin cuadrados. Si $d_x$ cuenta ahora solo sus grados positivos, el número $L$ de caminos positivos de longitud tres sin orientación satisface

$$
L=\sum_{xy\text{ positiva}}(d_x-1)(d_y-1)
\le t^2/4-e-r+\sum_{f\text{ negativa}} k_f^2.\tag{2}
$$

En efecto, no hay caminos de ese tipo entre extremos de una arista positiva. Entre extremos no vecinos del cubo contamos un camino por pareja como máximo inicial, con una unidad adicional por cada pareja de caminos distintos. Estos son disjuntos interiormente, pues de lo contrario habría un cuadrado positivo. Cada pareja determina un ciclo positivo de seis. Cada ciclo aporta dos parejas de caminos con extremos no vecinos y una con extremos en su cuerda. Hay $\sum_f\binom{k_f}2$ ciclos, pues la cuerda es única. En los extremos de las cuerdas contamos directamente los $k_f$ caminos. Sumando resulta (2).

Por abajo pongamos $a(2)=0$ y $a(d)=d-1$ para $d\ge3$. Para $d,d'\ge2$,

$$(d-1)(d'-1)\ge a(d)+a(d'),\qquad d\,a(d)\ge6(d-2).$$

Por tanto $L\ge6(2e-2t)$. Con (1) y (2) queda

$$B(t)=15t/2-39-t^2/4\le\sum_f(k_f^2-14).\tag{3}$$

La cuenta elemental $e+r\le t\log_2(t)/2$ se obtiene por inducción al partir en dos tamaños $u,t-u$, con a lo sumo $u$ enlaces si $u\le t/2$. Basta $-p\log_2p-(1-p)\log_2(1-p)\ge2p$ para $p=u/t\le1/2$, por concavidad.

| $t$ | 8 | 10 | 12 | 14 | 16 | 18 |
|---|---:|---:|---:|---:|---:|---:|
| $B(t)$ | 5 | 11 | 15 | 17 | 17 | 15 |
| $r$ a lo sumo por (1) | 1 | 2 | 3 | 4 | 5 | 6 |

Como $B(t)>2r$, alguna cuerda tiene $k_f\ge5$. Elegimos una con $k=k_f$ máximo.

## 3. Una cuerda con muchos caminos

Los $k$ caminos positivos por la cuerda forman $k$ cuadrados en direcciones distintas junto con ella. Sus $2k+2$ vértices inducen solo la cuerda y los $3k$ lados positivos. Quedan $s=t-2k-2$ puntos exteriores. Cada punto exterior tiene a lo sumo un vecino positivo en el conjunto anterior. En efecto, en coordenadas que ponen la cuerda en $0,1$, el conjunto es el producto de la dirección de la cuerda por una estrella de $k$ hojas. Dos vecinos posibles del exterior son dos hojas de la misma copia, ya unidas positivamente al centro.

Aquí $s\le6$ es par y el máximo de aristas positivas sobre $s=0,2,4,6$ puntos es a lo sumo $F(s)=0,1,3,6$, respectivamente, por la ausencia de cuadrados. Por (1),

$$r\le 3k+s+F(s)-(3t/2-3)=F(s)-s/2.$$

Así $s=4,6$. Si $k\ge6$ solo cabe $s=4$, con $r\le1$. Pero en los extremos de la cuerda hay al menos seis aristas positivas y grado con signos a lo sumo cuatro. Queda $k=5$. Con $s=4$ tenemos $t=16$ y $r\le1$, contradiciendo (3). Solo queda $t=18$, $r\le3$.

Llamemos $j$ al número de enlaces positivos hacia el exterior. Entonces $j\ge e-15-6=3+r$. La cota inferior de $L$ mejora en al menos $4+2j$.

- En cada centro, de grado positivo $5+q$ con $q$ enlaces exteriores, $d\,a(d)-6(d-2)=(d-3)(d-4)\ge2+2q$.
- En cada hoja, de grado $2+q$ con $q\ge1$ enlaces exteriores, el producto en la arista hacia el centro supera $a(d)+a(d')$ en al menos $4(1+q)-4-(1+q)=3q-1\ge2q$. Estas aristas son distintas y la mejora es adicional a la anterior.

Por (3) se necesitaría $15+4+2(3+r)\le11r$. Luego $r=3$ y se alcanza la cota de seis aristas positivas entre los seis puntos exteriores. Forman un ciclo de seis y cada vértice tiene a lo sumo tres vecinos positivos en total. En su cuerda negativa, por tanto, $k_f\le3$. El lado derecho de (3) baja al menos en $25-9=16$, imposible. Esto excluye los pesos exclusivamente unitarios.

## 4. Aplicación a una cara de 682

Volvamos a la cara $A$. Un grado cuatro en una extensión impar de 1530 permitiría llegar a 1531 invirtiendo en él. Si está fuera de $A$, deja la misma cara. Si está dentro, su grado interno sigue siendo cuatro tras la inversión y sigue habiendo 682 aristas. La excepción distante no cambia. Ambos casos contradicen la [exclusión de 1531](extensiones.md#1-completar-una-cara).

En el tipo 2 los centros están en la cara opuesta, pues en $A$ el grado interno no supera seis. En $A$ solo las copias de los dos centros tienen grado total cinco y el resto tiene grado seis. Los puentes están determinados por los grados internos. Las dos excepciones son necesariamente esas copias y se obtiene la construcción básica. En el tipo 3 los grados ocho también están fuera de $A$. Su camino de longitud tres está entero fuera de $A$, pues es una geodésica. Por tanto la inversión que recupera el tipo 2 conserva $A$ y solo puede darse a distancia tres. Las tres inversiones posibles producen extensiones distintas.

**Conteo etiquetado.** Para $d=3,5,7$ sean $a_d$ el número de caras impares de tamaño 682 en un $Q_8$ etiquetado con excepciones a distancia $d$, y $h_d$ el número de grafos de tipo 2 en $Q_9$ etiquetado con esa distancia. Entonces $(9-d)h_d=18a_d$. Para verlo, cada dirección que no separa los centros deja una cara con los dos vecinos de grado cinco y el resto de grado seis. Hay 170 puentes. En efecto en cada centro las otras ocho salidas de cada vecino dan un torneo regular sobre nueve direcciones, con cuatro elecciones por dirección. Así en una dirección dada faltan cuatro enlaces en las hojas de cada centro. La identidad $\sum_{x\text{ sin puente}}y_x=518-3p$ del [recuento de proyecciones](proyecciones.md) da $p=170$. La cara sin centros tiene por tanto $(1536-170-2)/2=682$ aristas. Una dirección que sí los separa deja un grado interno ocho en ambas caras. En sentido inverso acabamos de probar la unicidad del tipo 2 al fijar una de las dieciocho caras y su contenido.

[Revisión y controles](../review/2026-12-19-1530.md)

# ¿Cuántos puentes caben entre dos mitades?

## Con las mitades fijas

Fijamos un bit. Al borrarlo identificamos cada mitad con el mismo $Q_8$. Sean $A$ y $B$ dos conjuntos de aristas sin cuadrados en esas copias. Un **puente** en $x$ une las dos copias del vértice $x$. Hay 256 posiciones posibles.

Un cuadrado que atraviesa el corte consta de dos puentes en $x,y$ y dos copias de la arista $xy$. Se completa exactamente cuando elegimos ambos puentes y $xy$ pertenece a $A \cap B$. Los demás cuadrados están dentro de una mitad y ya los hemos descartado.

Por tanto, los puentes admisibles forman un conjunto independiente del grafo $H$ con **los 256 vértices**, incluidos los aislados, y aristas $A \cap B$. Su complemento es una cubierta de vértices. Como cada arista cambia la paridad del número de unos, $H$ es bipartito. Por el teorema de König, el tamaño mínimo de una cubierta coincide con el tamaño máximo $\nu(H)$ de un emparejamiento.

El máximo total para esas dos mitades en esa posición es

$$
|A| + |B| + 256 - \nu(H).
$$

**Cómo comprobar un máximo concreto.** Basta exhibir $m$ aristas comunes sin extremos compartidos y $256-m$ puentes compatibles. Cada una de esas aristas obliga a omitir un puente distinto. Así coinciden la cota y la construcción, incluso sin confiar en el algoritmo que encontró los pares.

## Qué mitades merece la pena buscar

Aquí sí usamos [el teorema 1.2 de Zhou y colaboradores](https://arxiv.org/html/2611.27284v3), que da un máximo de 682 por cara de dimensión ocho.

Supongamos que caben exactamente 1533 aristas. Sumamos en las 18 caras lo que le falta a cada una para llegar a 682. Cada arista cuenta en ocho caras, una por cada bit que no cambia. El déficit total es

$$
18 \cdot 682 - 8 \cdot 1533 = 12.
$$

Al menos seis caras alcanzan 682. Además, de las nueve parejas de caras opuestas, como máximo seis pueden consumir dos o más unidades de déficit cada una. **Al menos tres cortes tienen déficit conjunto 0 o 1.** En cualquiera de ellos, salvo intercambiar las mitades, se da una de estas posibilidades.

| Aristas en $A$ | Aristas en $B$ | Puentes necesarios | Máximo admisible de $\nu(H)$ |
|---:|---:|---:|---:|
| 682 | 682 | 169 | 87 |
| 682 | 681 | 170 | 86 |

Encontrar una sola pareja sin cuadrados que cumpla su umbral basta por la fórmula. Para excluir 1533 por esta vía hay que cubrir ambas filas y todas las posiciones relativas posibles. Una solución mayor también daría una de 1533 al quitar aristas.

Con 1534 el déficit sería 4. Al menos catorce caras y al menos cinco parejas completas alcanzarían 682 por cara. En cada pareja completa harían falta 170 puentes.

## Alcance del primer ensayo

En el [corte 0 de Bil812](../journal.md) hay 88 pares disjuntos y 168 puentes compatibles. Cambiar solo los puentes no permite ganar. El argumento tampoco permite ganar si solo quitamos aristas interiores y reajustamos puentes. Quitar $k$ aristas destruye como máximo $k$ de esos pares y recupera a lo sumo $k$ puentes. Recolocar una mitad sí puede cambiar la intersección sin perder aristas.

## Dos grupos de puentes compatibles

Supongamos que en cada mitad **todos los cuadrados tienen uno o tres lados**. Esto se cumple en las caras de [la lista de Bil812](../journal.md) y se conserva al permutar bits o aplicar XOR. La condición es más fuerte que la de la partida.

Queremos asignar un color $c(x)$ en $\{0,1\}$ a cada posición. Al recorrer una arista del cubo cambiamos de color si las dos mitades coinciden sobre ella, tanto si ambas la tienen como si ambas la omiten. En aritmética módulo dos, para los indicadores $a,b$ de presencia en cada mitad,

$$c(x)+c(y)=1+a(xy)+b(xy) \pmod 2.$$

La regla es consistente. Alrededor de un cuadrado la suma de la derecha es par, porque hay cuatro unos constantes y cada mitad aporta un número impar de lados. Por tanto, intercambiar dos pasos consecutivos en direcciones distintas conserva el color final. Dos pasos consecutivos en la misma dirección se cancelan. Ordenando los pasos y cancelando repeticiones, todo camino desde cero hasta $x$ da el mismo color.

Cada arista común cambia el color. Por eso podemos colocar puentes en **todos** los vértices de cualquiera de los dos colores sin cerrar un cuadrado. El grupo mayor da una cota inferior constructiva. Para certificar que es óptima basta un emparejamiento común que cubra el grupo menor. Esto se comprobó en las [2048 posiciones](../journal.md#18-de-diciembre-de-2026--otras-ocho-mitades).

**Por qué salen tamaños impares.** Sumamos la igualdad en las 128 aristas de una misma dirección. Cada vértice aparece una vez. Por tanto, la paridad del tamaño del grupo 1 es la suma módulo dos de los recuentos de aristas de ambas mitades en esa dirección. El otro grupo tiene la misma paridad porque hay 256 posiciones.

En cada dirección la mitad fija tiene un número par de aristas y cada una de las ocho alternativas tiene un número impar, según [los controles](../experiments/controles_otras_mitades.py). Así, incluso tras permutar las direcciones, cada grupo tendrá tamaño impar. La paridad por sí sola no determina el máximo de puentes si el grupo mayor deja de ser óptimo.

## El corte entre las dos mitades

Trabajamos en el corte 0 de Bil812. Llamamos $A$ a la mitad baja y $B$ a la alta, ambas en las mismas coordenadas de $Q_8$. Escribimos $\delta S$ para las aristas de $Q_8$ con un extremo en $S$ y otro fuera, y $\triangle$ para la diferencia simétrica.

**Representación.** Si cada cuadrado tiene uno o tres lados en cada mitad, entonces $B=A\triangle\delta S$ para algún conjunto de vértices $S$, único salvo complemento. En efecto, cada cuadrado tiene un número par de lados en $A\triangle B$. Partimos de $0\in S$ y cambiamos de pertenencia al cruzar una arista de la diferencia. Intercambiar dos pasos consecutivos en direcciones distintas conserva el resultado por esa paridad. Cancelar dos pasos iguales también. Así la pertenencia es independiente del camino, y la elección en cero determina todo el cubo. Equivale a sumar la paridad del vértice al [color anterior](#dos-grupos-de-puentes-compatibles), salvo complementar el resultado.

Cambiar la pertenencia de los vértices de $T$ da $B'=A\triangle\delta(S\triangle T)=B\triangle\delta T$. Todo cuadrado cruza un corte un número par de veces, así que sigue teniendo uno o tres lados. Además $|\delta T|$ es par porque los grados del cubo son ocho y cada arista interna cuenta dos veces. Por tanto $|B'|$ siempre es par. Esta familia no cubre la búsqueda de caras de 681.

### Cuánto cuesta cambiar el corte

En la lista estudiada, [el cálculo](../experiments/corte_delta.py) comprueba $|S|=120$, $|\delta S|=504$, $|A\cap B|=430$ y $\nu(A\cap B)=88$. En $B$ hay 174 vértices de grado 5, 80 de grado 6 y dos de grado 7. Cambiar solo $v$ añade las aristas ausentes incidentes y retira las presentes. La variación es $8-2d_B(v)$, de modo que quedan 680, 678 o 676 aristas, respectivamente.

Sean $e_B(T)$ y $e_{\bar B}(T)$ los números de aristas internas de $T$ presentes y ausentes en $B$, contando solo aristas de $Q_8$. Al sumar las variaciones individuales se cuentan dos veces las internas, que en realidad no cambian. Corrigiéndolas obtenemos

$$
|B'|-|B|=\sum_{v\in T}(8-2d_B(v))+2e_B(T)-2e_{\bar B}(T)
\le 2\big(e_B(T)-e_{\bar B}(T)-|T|\big).
$$

**Lema local.** Para $1\le |T|\le 7$ se cumple $|B'|\le 680$. Basta probar $e_B(T)-e_{\bar B}(T)\le |T|-1$.

- Si $B[T]$ es un bosque, tiene a lo sumo $|T|-1$ aristas. Esto cubre hasta cinco vértices, porque $B$ es bipartito y no tiene cuadrados completos.
- Si hay un ciclo, debe tener longitud seis. Carece de cuerdas en $B$, pues una cuerda cerraría un cuadrado. Un posible séptimo vértice tiene a lo sumo un vecino en el ciclo. Dos vecinos tendrían la misma paridad y estarían a distancia dos en el ciclo, formando otro cuadrado completo con ese vértice. Así $e_B(T)\le |T|$.
- Queda probar que al menos una arista del cubo entre los vértices del ciclo está ausente en $B$. El ciclo usa exactamente tres direcciones, pues cambia cada bit un número par de veces y dos direcciones solo dan cuatro vértices. En ese $Q_3$ quedan fuera del ciclo dos vértices de paridad opuesta. Si son adyacentes, entre los seis del ciclo quedan $12-2\cdot3+1=7$ aristas del cubo. La séptima es una cuerda ausente en $B$.
- Si los dos vértices omitidos son antípodas, las seis aristas del ciclo agotan las internas. En cada una de las tres caras que pasan por un vértice omitido hay dos lados del ciclo. Para que la cara tenga tres lados, de cada pareja de aristas incidentes en ese vértice debe estar presente exactamente una. Eso es imposible para tres aristas. Queda descartado este caso.

La prueba usa el grado mínimo de la mitad de partida y la paridad de sus cuadrados. Para conservar 682 cambiando ocho vértices, $B[T]$ debe ser conexo. Si tuviera varias componentes, aplicaríamos la desigualdad estricta a cada una, y las aristas ausentes entre componentes solo aumentarían la pérdida.

**Alcance.** Para compensar una pérdida de aristas interiores necesitaríamos más puentes. Si $d=682-|B'|$, el [máximo total](#con-las-mitades-fijas) es $1620-d-\nu(A\cap B')$. Llegar a 1533 equivale a $\nu(A\cap B')\le 87-d$. El lema excluye cambios pequeños que mantengan las 682 aristas, sin resolver la pregunta general.

## Cambios de ocho vértices

Fijamos $A$ y cambiamos $B$ por $B'=B\triangle\delta T$ con $|T|=8$. Queremos $|B'|=682$ y $\nu(A\cap B')\le87$. El [lema anterior](#cuánto-cuesta-cambiar-el-corte) da una clasificación para la primera condición.

**Reducción.** Escribimos $m=e_B(T)$, $r=e_{\bar B}(T)$ y $s=\sum_{v\in T}(d_B(v)-5)\ge0$. La igualdad de tamaños equivale a

$$m-r=8+s.$$

Como $m\ge8$, hay un ciclo en $B[T]$. El cubo es bipartito y $B$ no tiene cuadrados completos, de modo que un ciclo mínimo tiene longitud ocho o seis.

1. **Ciclo de ocho.** Si el ciclo mínimo tiene longitud ocho, una cuerda en $B$ produciría un ciclo más corto. Así $m=8$ y $r=s=0$. El ciclo debe ser inducido incluso en el cubo completo y sus ocho vértices deben tener grado cinco en $B$.
2. **Ciclo de seis.** Por el lema anterior ya falta una cuerda del cubo, luego $r\ge1$. Cada uno de los dos vértices restantes tiene a lo sumo un vecino del ciclo en $B$. Entre ellos hay a lo sumo una arista, así que $m\le6+2+1=9$. Forzosamente $m=9$, $r=1$ y $s=0$. Los dos vértices añaden un camino de longitud tres entre vértices del ciclo.

En el segundo caso, los extremos de ese camino son exactamente los de la cuerda ausente. En efecto, para cada $v\in T$ sean $p_v$ y $q_v$ sus grados dentro de $T$ por aristas presentes y ausentes. Al quitar $v$ del conjunto de cambios quedan siete vértices de grado cinco en $B$. La variación de tamaño respecto a $B$ es entonces $2(8-p_v+q_v-7)$, que debe ser como máximo $-2$. Por tanto $p_v-q_v\ge2$. Los dos extremos de la cuerda necesitan al menos tres aristas presentes cada uno, lo que obliga a conectar a ellos el camino añadido.

Quedan tres caminos de longitud tres entre dos vértices adyacentes del cubo. Cada camino forma un cuadrado con la cuerda. Si la cuerda es $xy$, los caminos son $x,x\oplus h,y\oplus h,y$ para tres máscaras distintas $h$ de un bit distinto del de $xy$. Entre dos de estos caminos no hay más aristas internas porque sus vértices intermedios difieren en al menos dos bits.

**Recíproco.** Un ciclo inducido del primer tipo o tres cuadrados con la misma arista ausente del segundo tipo, siempre con las ocho posiciones de grado cinco en $B$ y todos los lados indicados presentes, cumplen $m-r=8$ y $s=0$. Son suficientes. La operación de corte conserva la paridad de cada cuadrado.

### Dos formas de comprobar la cobertura

- [Enumeración por formas](../experiments/corte_ocho.py). En el grafo de vértices de grado cinco seguimos caminos simples de ocho vértices que cierran un ciclo. Partir del mínimo y ordenar sus dos vecinos evita repetir giros y sentidos. Se comprueba que en el cubo solo haya ocho aristas internas. Para la segunda forma recorremos cada arista ausente entre vértices de grado cinco y cada terna de cuadrados que tienen presentes los otros tres lados y cumplen la condición de grados.
- [Barrido directo](../experiments/verificar_corte_ocho.py). Hay una justificación de la cobertura que prescinde de identificar la cuerda. Ya sabemos que $B[T]$ es conexo y tiene a lo sumo nueve aristas. Su grado mínimo es al menos dos, pues quitar un vértice de grado interno cero o uno reduciría $m-r$ en como máximo uno y quedaría un conjunto de siete con diferencia al menos siete, imposible por el lema. Ninguna arista puede desconectarlo al borrarla. De hacerlo, cada parte contendría un ciclo (en cada parte a lo sumo un vértice podría tener grado menor que dos), lo que exigiría al menos doce vértices. Por tanto cada arista está en un ciclo y cada dirección usada aparece al menos dos veces. A lo sumo hay cuatro direcciones y $T$ está en alguna cara de dimensión cuatro.

   Fijamos cuatro de los ocho bits y sus valores. En las $\binom84 2^4=1120$ caras probamos los $\binom{16}8=12870$ subconjuntos, sin filtrar por grados ni por formas. Para cada uno invertimos por XOR las aristas incidentes en cada vértice, de modo que las internas se cancelan. Son 14 414 400 pruebas contando repeticiones. Guardamos los conjuntos distintos con 682 aristas.

**Resultado para Bil812.** Los [dos recuentos](../journal.md#18-de-diciembre-de-2026--ocho-vértices) dan únicamente $T=\{48,49,52,53,60,61,180,181\}$. La cuerda ausente es $52$–$53$ y las tres máscaras son $4,8,128$. El [certificado](../experiments/corte_ocho.txt) contiene 96 pares comunes disjuntos y 160 puentes compatibles. Por tanto el máximo exacto es $682+682+160=1524$ para esa pareja. La exclusión se limita a modificar la mitad alta en ocho posiciones y exigir que conserve 682 aristas.

## Cambios de nueve vértices

**Resultado.** Para la mitad alta $B$ del corte 0 de Bil812,

$$\max_{|T|=9}|B\triangle\delta T|=680.$$

Usamos la [fórmula de variación](#cuánto-cuesta-cambiar-el-corte). Con $m=e_B(T)$, $r=e_{\bar B}(T)$ y $s=\sum_{v\in T}(d_B(v)-5)\ge0$, el nuevo tamaño es $682+2(m-r-|T|-s)$. El [argumento de ocho vértices](#cambios-de-ocho-vértices) también da $m-r\le8$ para todo conjunto de ocho. En efecto, sin ciclos hay a lo sumo siete aristas, con ciclo mínimo de ocho hay ocho, y con uno de seis hay a lo sumo nueve y al menos una ausente.

### Si algún vértice tiene a lo sumo un vecino en B dentro del conjunto

Quitamos ese vértice $v$ de $T$ y llamamos $U$ a los ocho restantes. Sean $p$ y $q$ los números de aristas de $v$ hacia $U$ presentes y ausentes en $B$ dentro del cubo. Al pasar del cambio $U$ al cambio $T$ la diferencia de tamaños es

$$2(p-q-1-(d_B(v)-5))\le0.$$

Por tanto, para alcanzar 682, $U$ ya tendría que conservar 682. La [comprobación de ocho](../journal.md#18-de-diciembre-de-2026--ocho-vértices) solo deja $E=\{48,49,52,53,60,61,180,181\}$. En $B\triangle\delta E$ los 248 vértices exteriores tienen grados 5, 6 o 7, con frecuencias 166, 80 y 2, según el [contraste](../experiments/contraste_corte_nueve.py). Cambiar uno de ellos cuesta respectivamente 2, 4 o 6 aristas. En particular $E\cup\{0\}$ da 680.

### Si el grado mínimo en B dentro del conjunto es al menos dos

Esta parte solo usa las hipótesis de grado mínimo cinco en $B$, bipartición y paridad impar de los cuadrados. Separamos los nueve vértices por paridad. Llamemos $X$ al lado menor e $Y$ al mayor. Cada vértice de $Y$ determina al menos una pareja de vecinos en $X$. Dos vértices de $Y$ no pueden determinar la misma pareja, porque cerrarían un cuadrado. Así

$$5\le |Y|\le\sum_{y\in Y}\binom{d_{B[T]}(y)}2\le\binom{|X|}2\le6.$$

Se deduce $|X|=4$, $|Y|=5$. Todos los grados de $Y$ son dos, pues uno de grado tres consumiría tres parejas y los otros cuatro necesitarían cuatro más. Luego $m=10$.

Las cinco parejas forman un grafo completo de cuatro vértices salvo una arista. Si falta $cd$, los triángulos $abc$ y $abd$ dan dos ciclos de seis en $B[T]$ al insertar en cada pareja su vecino común en $Y$. Cada ciclo tiene una cuerda ausente por el [lema de los seis vértices](#cuánto-cuesta-cambiar-el-corte). Las cuerdas son distintas. Los ciclos solo comparten $a$, $b$ y el vecino común de ambos, y entre esos tres vértices las dos únicas aristas del cubo están presentes. Por tanto $r\ge2$ y $m-r\le8$. El nuevo tamaño es a lo sumo 680.

**Contraste de cobertura.** Cada ciclo de seis usa tres direcciones y los dos comparten los dos pasos del camino entre $a$ y $b$. Usan en conjunto a lo sumo cuatro direcciones, así que los nueve vértices caben en una cara de dimensión cuatro. El [barrido por caras](../experiments/contraste_corte_nueve.py) permite comparar las listas completas con la [enumeración por parejas](../experiments/corte_nueve.py). Los conjuntos con grado interno cero o uno pueden quedar fuera de esas caras. El primer caso de la prueba los cubre.

**Alcance.** Con 680 aristas harían falta 171 puentes y un emparejamiento máximo de a lo sumo 85. La cota es sobre el tamaño de la mitad alta. Sigue pendiente determinar si alguna pérdida interior puede compensarse con más puentes.

## Cambios de diez vértices

Mantenemos fija la mitad baja $A$ del corte 0 y buscamos $T$ con $|T|=10$ que conserve las 682 aristas de $B$ al invertir $\delta T$. Hay [exactamente dos cambios](../journal.md#18-de-diciembre-de-2026--diez-vértices), ambos de reparto 5 + 5. Admiten 158 y 160 puentes.

### Restricciones locales

Para $v\in T$ sean $p_v$ y $q_v$ las cantidades de aristas del cubo desde $v$ a otros vértices de $T$ presentes y ausentes en $B$. Al quitar $v$ del cambio quedan nueve vértices y [a lo sumo 680 aristas](#cambios-de-nueve-vértices). Añadirlo debe recuperar al menos dos. Por la [fórmula de variación](#cuánto-cuesta-cambiar-el-corte),

$$8-2d_B(v)+2(p_v-q_v)\ge2,\qquad p_v-q_v\ge 2+(d_B(v)-5).$$

En particular $p_v\ge2$. Si $p_v=2$, entonces $d_B(v)=5$ y $q_v=0$. Los extremos de toda arista interna ausente necesitan grado interno al menos tres.

Escribimos $m=e_B(T)$, $r=e_{\bar B}(T)$ y $s=\sum_{v\in T}(d_B(v)-5)$. La igualdad buscada equivale a $m-r=10+s$. Separamos por paridad en $X,Y$ con $|X|\le |Y|$. Como dos vértices no pueden compartir dos vecinos en $B$,

$$|Y|\le\sum_{y\in Y}\binom{p_y}2\le\binom{|X|}2.$$

Solo quedan 4 + 6 y 5 + 5. Además $B[T]$ es conexo, pues cada componente tendría un ciclo de al menos seis vértices. Usaremos que [cada ciclo de seis tiene exactamente una cuerda en el cubo](#cuánto-cuesta-cambiar-el-corte), ausente en $B$.

### Reparto 4 + 6

Los seis vértices de $Y$ usan las seis parejas de $X$, una cada uno. Así todos tienen grado interno dos. Cualquier triángulo entre las parejas de $X$ da un ciclo de seis al intercalar los tres vecinos correspondientes en $Y$. Su cuerda ausente necesitaría un extremo en $Y$ con grado interno al menos tres. Es imposible.

Incluso sin la desigualdad local, los cuatro triángulos exigirían cuatro cuerdas distintas porque dos de esos ciclos solo comparten un camino de longitud dos. Con $m=12$ y $r\ge4$ ya se perderían al menos cuatro aristas.

### Reparto 5 + 5

En cada lado hay diez parejas disponibles. Partiendo de cinco grados dos se consumen cinco parejas. Cada unidad adicional de grado consume al menos dos parejas más. Así $10\le m\le12$ y $s\le2$.

**Diez aristas internas.** Todos los grados internos son dos. Tenemos un ciclo de diez inducido en el cubo, con todos sus vértices de grado cinco en $B$.

**Con once o doce aristas hay un ciclo de seis.** Si el ciclo más corto fuera de diez, cualquier arista adicional lo acortaría. Si fuera de ocho, no tendría cuerdas en $B$ y cada vértice exterior tendría a lo sumo un vecino en el ciclo, pues dos vecinos cerrarían un ciclo de cuatro o seis. Para alcanzar grado dos los exteriores tendrían que formar un camino de longitud tres entre vértices del ciclo. Sus extremos tienen paridad opuesta y están a distancia uno o tres sobre el ciclo. De nuevo aparecería un ciclo de cuatro o seis.

**Once aristas internas.** Hay un vértice de grado tres en cada lado y el resto tiene grado dos. La cuerda del ciclo de seis debe unir esos dos vértices. Luego $r=1$, $s=0$. El ciclo aporta dos caminos de longitud tres entre los extremos de la cuerda. Los cuatro vértices restantes tienen grado dos y no pueden formar un ciclo propio. Completan un tercer camino de longitud cinco entre los mismos extremos.

**Doce aristas internas.** En cada lado sobra un total de dos unidades de grado sobre el mínimo.

- Si un vértice tiene grado cuatro, los otros cuatro del mismo lado tienen grado dos. Cada uno debe compartir exactamente un vecino con el primero y usar también el único vértice del otro lado que no es vecino del primero. Este último tiene grado cuatro. Quedan cuatro caminos de longitud tres, interiormente disjuntos, entre los dos vértices de grado cuatro. La única cuerda posible une esos extremos, luego $r=1$ y $s=1$. Uno de ellos tiene grado seis en $B$ y el otro cinco.
- En el otro caso, dos vértices $a,b$ de un lado tienen grado tres. Comparten exactamente un vecino $u$ porque el otro lado tiene tamaño cinco y no hay cuadrados. Denotemos sus otros vecinos por $l_1,l_2$ y $r_1,r_2$, respectivamente. Los otros tres vértices del lado de $a,b$ unen cada uno un $l_i$ con un $r_j$. Usar dos vecinos de $a$ o de $b$ cerraría un cuadrado. Las parejas son distintas y podemos nombrarlas $11,12,21$. Solo $l_1,r_1$ tienen grado tres en ese lado. Cada pareja $ij$ con su vértice intermedio $x_{ij}$ forma el ciclo $a,l_i,x_{ij},r_j,b,u,a$. El ciclo $12$ fuerza la cuerda $bl_1$ y el $21$ fuerza $ar_1$, por los grados de los extremos. El ciclo $11$ tendría ambas cuerdas, imposible.

### Cobertura y comprobación

El [generador](../experiments/corte_diez.py) recorre los ciclos de diez sobre vértices de grado cinco, empezando por el mínimo y fijando el sentido por el orden de sus vecinos. Para los otros dos tipos recorre las aristas ausentes y combina caminos de longitudes $3,3,5$ o $3,3,3,3$. Dos caminos distintos de longitud tres entre vértices adyacentes tienen interiores disjuntos porque corresponden a direcciones distintas de un cuadrado. El camino de cinco evita los interiores ya usados. En cada caso se invierte el corte completo y se comprueba el tamaño.

El [contraste](../experiments/verificar_corte_diez.py) solo usa el grado interno mínimo dos, la ausencia de cuadrados y $s\le2$. Parte de ciclos simples de seis, ocho o diez y añade caminos con extremos distintos en el conjunto ya elegido e interiores nuevos. Esto cubre cualquier candidato. Tras escoger un ciclo quedan a lo sumo cuatro vértices, que inducen un bosque. Un vértice aislado tiene dos vecinos ya elegidos. En una componente mayor, dos hojas tienen cada una un vecino ya elegido. Esos vecinos deben ser distintos porque, si coincidieran, se cerraría un ciclo de longitud a lo sumo cinco. Así siempre se puede añadir un camino hasta completar diez. Las contribuciones a $s$ son no negativas, de modo que podar al superar dos es seguro.

El contraste deduplica las selecciones, calcula el tamaño por máscaras de aristas y exige que la lista completa coincida con los [certificados](../experiments/corte_diez.txt). La cota de puentes para cada una se comprueba [con pares comunes disjuntos](#con-las-mitades-fijas).

## Cambios de once vértices

**Resultado.** Fijada la mitad baja del corte 0 de Bil812, exactamente tres conjuntos $T$ de once vértices conservan 682 aristas en $B'=B\triangle\delta T$. Los tres admiten un máximo de 159 puentes. Son [extensiones de los dos ciclos de diez](../journal.md#18-de-diciembre-de-2026--once-vértices).

### Extensiones de los ciclos

Si $T$ contiene uno de los [dos cambios de diez que conservan 682](#cambios-de-diez-vértices), primero aplicamos ese cambio y después añadimos el vértice restante $v$. En la mitad ya cambiada, de grado $d(v)$ en esa posición, la variación es $8-2d(v)$. Solo sirve el grado cuatro. El [recuento de grados](../experiments/verificar_corte_once.py) da una posición en el primer ciclo y dos en el segundo. Las demás tienen grado al menos cinco. Los ciclos son disjuntos, así que las $2\cdot246=492$ extensiones son distintas.

### Reparto 5 + 6 fuera de las extensiones

Supongamos que $T$ no contiene ninguno de esos ciclos y deja al menos 682 aristas. Al retirar cualquier vértice quedan a lo sumo 680, por el resultado de diez y la paridad del tamaño. Con la [notación anterior](#restricciones-locales),

$$p_v-q_v\ge2+(d_B(v)-5),\qquad m-r\ge11+s.$$

En particular, $p_v\ge2$ y si $p_v=2$ entonces $q_v=0$ y $d_B(v)=5$. Separamos por paridad en $X,Y$ con $|X|\le |Y|$. Los vecinos en $X$ de cada vértice de $Y$ consumen al menos una pareja de $X$. Repetir una pareja cerraría un cuadrado. Siete vértices necesitarían siete parejas entre cuatro, por lo que $|X|=5$ e $|Y|=6$.

Sumando $p_v-q_v$ en $Y$ obtenemos $m-r\ge12$. Hay diez parejas disponibles en $X$. Los seis grados mínimos consumen seis parejas y cada aumento de grado consume al menos dos más. Por tanto $12\le m\le14$. Ningún grado en $Y$ llega a cuatro, pues consumiría seis parejas y los otros cinco al menos cinco. Podemos describir cada vértice de $Y$ por su pareja o terna de vecinos en $X$.

**Doce aristas.** Las seis parejas forman un grafo sin triángulos en $X$. Un triángulo daría un ciclo de seis en $B[T]$ cuya cuerda ausente tocaría un vértice de grado interno dos en $Y$, imposible. El grafo de parejas es $K_{2,3}$. En efecto, algún vértice tiene grado al menos tres. Con grado cuatro sus vecinos serían independientes y solo habría cuatro aristas. Con grado tres sus vecinos son independientes y el quinto vértice debe unirse a los tres para alcanzar seis aristas.

Al intercalar los vértices de $Y$ quedan tres caminos de longitud cuatro, interiormente disjuntos, con extremos comunes. Como $m-r\ge12$, se tiene $r=0$. Eliminar cualquier vértice interior de grado dos cuesta exactamente dos aristas, así que el tamaño alcanzado es 682 y $s=1$. Un extremo tiene grado seis en $B$ y todos los demás vértices tienen grado cinco. El [generador](../experiments/corte_once.py) agrupa los caminos por sus extremos y exige once vértices distintos. Hay ocho conjuntos. Al invertir las aristas del corte, ninguno conserva 682.

**Trece aristas.** Hay una terna $abc$ y cinco parejas. Llamemos $d,e$ a los otros vértices de $X$. Las parejas dentro de $abc$ ya están usadas. Si aparece $de$, las otras cuatro parejas cruzan entre $\{d,e\}$ y $\{a,b,c\}$. Algún vértice de la terna se une a ambos y se forma un triángulo de parejas, imposible como antes.

Si no aparece $de$, tanto $d$ como $e$ se unen al menos a dos vértices de la terna. Por ejemplo, las parejas $da,db$ y el vértice de $Y$ que representa $abc$ cierran un ciclo de seis. Su cuerda ausente solo puede unir $d$ con ese vértice de $Y$, pues los otros dos vértices de $Y$ tienen grado dos. Lo mismo vale para $e$. Resultan dos ausencias y $m-r\le11$, contradicción.

**Catorce aristas.** Hay dos ternas y cuatro parejas. Las ternas comparten exactamente un vértice, pues hay cinco posiciones y no se repiten parejas. Escribámoslas $abc$ y $ade$. Las cuatro parejas restantes son $bd,be,cd,ce$. Como en el caso anterior, $bd,cd$ obligan a que falte la arista de $d$ al vértice de $Y$ que representa $abc$. También debe faltar la de $e$ a ese mismo vértice. Allí $p_v=3$ y $q_v\ge2$, contradicción.

### Contraste por extensión de ciclos

Para no depender de la clasificación por caminos, el [barrido](../experiments/verificar_corte_diez.py) usa grado interno mínimo dos y $s\le2$. Esta última poda se justifica directamente si $m\le13$. Con $m=14$, los dos ciclos de seis correspondientes a $d,e$ en el caso anterior comparten solo el camino de $b$ a $c$ por la terna $abc$. Sus cuerdas ausentes son distintas, luego $r\ge2$ y $s\le m-r-11\le1$.

Todo conjunto buscado es conexo, pues dos componentes de grado mínimo dos requerirían doce vértices. Desde un ciclo simple de seis, ocho o diez quedan a lo sumo cinco vértices. Inducen un bosque. Como en el [barrido de diez](#cobertura-y-comprobación), podemos añadir un camino entre dos vértices ya elegidos. Hay una posibilidad adicional. Si las dos hojas elegidas se unen al mismo vértice previo, el nuevo ciclo tiene longitud al menos seis, de modo que usa los cinco vértices restantes. El programa permite cerrar en el origen en ese caso. Así se cubren también dos ciclos de seis con un único vértice común.

Entre los 15 960 conjuntos recorridos, el máximo interior fue 680. El [verificador](../experiments/verificar_corte_once.py) reúne los resultados con las extensiones y contrasta la lista completa con los [certificados](../experiments/corte_once.txt). En cada caso, 97 aristas comunes disjuntas y 159 puentes compatibles suman 256 y [certifican el máximo](#con-las-mitades-fijas).

## Cambios de doce vértices

**Resultado para el corte 0 de Bil812.** Con la mitad baja fija, exactamente tres cambios de doce vértices mantienen las 682 aristas de la mitad alta. Los tres tienen reparto 6 + 6. Dos admiten 158 puentes y el otro, 160. La [comprobación](../journal.md#18-de-diciembre-de-2026--doce-vértices) combina una reducción matemática con dos enumeraciones.

### Extensiones y condición local

Probamos primero todos los conjuntos que contienen uno de los [tres cambios de once](#cambios-de-once-vértices) que conservan 682. Hay $3\cdot245=735$ elecciones. Añadir 132 y 133 al segundo ciclo de diez produce el mismo conjunto en ambos órdenes. Quedan 734 conjuntos distintos. Basta calcular el grado exterior tras el cambio de once, pues añadir $v$ cuesta $2d(v)-8$ aristas. Solo dos extensiones tienen grado cuatro y ninguna lo tiene menor.

Para cualquier otro $T$ que deje al menos 682, retirar un vértice deja a lo sumo 680. Con la [notación de diez](#restricciones-locales), ponemos $e_v=d_B(v)-5\ge0$, $s=\sum_{v\in T}e_v$, $m=e_B(T)$ y $r=e_{\bar B}(T)$. La [variación del tamaño](#cuánto-cuesta-cambiar-el-corte) exige

$$p_v-q_v\ge 2+e_v,\qquad m-r\ge12+s.$$

En particular, el grado interno mínimo en $B[T]$ es dos. Si $p_v=2$ entonces $q_v=e_v=0$. Separamos por paridad en $X,Y$ con $|X|\le |Y|$. Los vecindarios de los vértices de $Y$ consumen parejas distintas de $X$ porque no hay cuadrados completos. Así

$$|Y|\le\sum_{y\in Y}\binom{p_y}2\le\binom{|X|}2.$$

Solo son posibles 5 + 7 y 6 + 6.

### Reparto 5 + 7

Los siete vecindarios consumen al menos siete de las diez parejas. Pasar de grado dos a tres consume dos parejas adicionales y pasar a cuatro consumiría cinco adicionales. Hay dos casos.

- **Siete parejas.** El grafo de esas parejas sobre cinco vértices tiene un triángulo. Sin triángulos, un vértice de grado cuatro dejaría solo sus cuatro aristas, uno de grado máximo tres tendría tres vecinos independientes y habría a lo sumo seis aristas, y con grado máximo dos habría a lo sumo cinco. El triángulo da un ciclo de seis en $B[T]$. Su [cuerda ausente](#cuánto-cuesta-cambiar-el-corte) tocaría un vértice de $Y$ de grado dos, imposible.
- **Una terna y seis parejas.** Llamemos $abc$ a la terna y $d,e$ a los demás vértices de $X$. Si aparece $de$, las cinco parejas restantes cruzan entre $\{d,e\}$ y $\{a,b,c\}$. Algún vértice de la terna está unido a ambos y se obtiene el mismo triángulo prohibido. Si no aparece $de$, están las seis parejas cruzadas. Las parejas $da,db$ y la terna forman un ciclo de seis. Su cuerda solo puede unir $d$ al vértice que representa la terna, porque los otros dos vértices de $Y$ tienen grado dos. Ocurre lo mismo con $e$. El vértice de la terna tendría $p_v=3$ y $q_v\ge2$, contradicción.

### Reparto 6 + 6 y enumeración por formas

El [generador](../experiments/corte_doce.py) construye todos los grafos bipartitos necesarios para ambos repartos. Elige $|Y|$ subconjuntos de $X$ de tamaño al menos dos, sin repetir parejas. Exige que cada elemento de $X$ aparezca al menos dos veces. El orden de los subconjuntos solo cambia los nombres de $Y$. Toda forma admite una numeración de $X$ por grados decrecientes. Entre numeraciones así ordenadas basta marcar las permutaciones dentro de cada bloque de igual grado. Se mantienen diferenciados los lados, incluso cuando tienen el mismo tamaño.

| Reparto | $m=12$ | $m=13$ | $m=14$ | $m=15$ | $m=16$ |
|---|---:|---:|---:|---:|---:|
| 5 + 7 | 0 | 0 | 3 | 2 | 0 |
| 6 + 6 | 2 | 4 | 15 | 8 | 1 |

Para cada forma se prueban aplicaciones inyectivas en $B$. El primer vértice puede ocupar cualquiera de las 256 posiciones. Cada siguiente vértice debe ser vecino de todos sus vecinos ya colocados y no puede crear otras aristas de $B$ entre los elegidos. El orden de visita prioriza los vértices con más vecinos fijados. No se presupone conexión.

Se empieza con margen $m-12$. Al colocar $v$ se resta $e_v$ y se resta uno por cada arista interna del cubo ausente en $B$ hacia un vértice ya colocado. Así se cuenta cada ausencia una sola vez. Un margen negativo ya no se recupera. También se poda si las ausencias conocidas violan la condición local en el nuevo vértice o si tocan otro de grado interno dos. Finalmente se invierte $\delta T$ y se cuenta el tamaño de la mitad resultante.

Fuera de las extensiones solo queda un conjunto. En $B[T]$ hay tres caminos de 70 a 101, con interiores disjuntos.

- $70,71,69,101$
- $70,6,38,36,37,101$
- $70,78,110,108,109,101$

Aquí $m=13$, $r=0$ y $s=1$. El vértice 101 tiene grado seis en $B$ y los demás, cinco.

### Contraste por ciclos y caminos

El [segundo cálculo](../experiments/verificar_corte_doce.py) evita la clasificación por formas. Para 5 + 7 basta $s\le2$, pues $m\le15$ y con 15 aristas la terna y las seis parejas ya fuerzan un ciclo de seis y, por tanto, $r\ge1$.

Para 6 + 6 el recuento de parejas da $m\le16$. Vamos a justificar también $s\le2$. Basta tratar $m=15,16$. En $B[T]$ el número de caminos de longitud tres orientados de $X$ a $Y$ es

$$P=\sum_{xy\in B[T]}(p_x-1)(p_y-1)\ge m+\sum_{v\in T}p_v(p_v-2)\ge m+3(2m-24).$$

La primera cota descarta los productos no negativos $(p_x-2)(p_y-2)$ y la segunda usa $p_v\ge2$ entero. Los extremos no pueden ser adyacentes en $B[T]$. Hay a lo sumo $36-m$ parejas de extremos. Dos caminos distintos con los mismos extremos tienen interiores disjuntos, pues compartir un vértice interior cerraría un cuadrado. Forman un ciclo de seis. Cada ciclo aparece por sus tres parejas opuestas. Como $\binom{k}{2}\ge k-1$, hay al menos $(P-(36-m))/3$ ciclos.

Con $m=15$ hay ciclos de seis y $r\ge1$. Con $m=16$ hay al menos siete ciclos. Ningún grado llega a cinco, porque un grado cinco y los otros cinco grados dos agotan las quince parejas y solo suman quince aristas. Si todos los ciclos compartieran la única cuerda ausente, entre sus extremos habría a lo sumo cuatro caminos de longitud tres, que formarían a lo sumo seis ciclos. Por tanto $r\ge2$. En ambos casos $s\le m-r-12\le2$.

**Dos ciclos disjuntos.** Si el conjunto es inconexo, cada componente contiene un ciclo y solo caben dos de seis. Si hay una arista cuya retirada desconecta el grafo, cada parte contiene un ciclo, pues a lo sumo un vértice de cada parte queda con grado inferior a dos. De nuevo han de ser dos ciclos de seis. En ambos casos $m\le13$ y faltan al menos sus dos cuerdas distintas, así que $m-r<12$. El contraste puede omitir esos casos.

**Cobertura del recorrido.** Se parte de un ciclo simple. Si el más corto tiene longitud doce, no hay cuerdas presentes, $m=12$ y necesariamente $s=0$. Basta recorrer los ciclos de doce con todos sus vértices de grado cinco. Para los demás se puede empezar con uno de seis, ocho o diez. Las contribuciones a $s$ son no negativas, de modo que se puede detener una rama al superar dos.

Se añaden caminos con interiores nuevos. Una componente de los vértices restantes que sea un árbol se trata como en el [caso de once](#contraste-por-extensión-de-ciclos). Si dos hojas se conectan al mismo vértice elegido, el ciclo que cierran solo puede tener longitud seis, por paridad y tamaño. Si queda una componente con un ciclo, ocupa los seis vértices restantes. Debe haber al menos dos enlaces al primer ciclo. Dos enlaces no pueden compartir extremo porque un vértice con dos vecinos en un ciclo de seis cerraría un cuadrado. Un tramo del segundo ciclo entre los enlaces permite continuar el recorrido. Los conjuntos se deduplican y se verifica su tamaño mediante máscaras de aristas.

Ambos métodos dan los mismos [tres certificados](../experiments/corte_doce.txt). Su optimalidad se comprueba por [pares disjuntos y puentes compatibles](#con-las-mitades-fijas). La conclusión solo cubre los cambios de doce que mantienen 682 aristas en la mitad alta.

## Cambios de trece vértices

**Resultado para el corte 0 de Bil812.** Manteniendo fija la mitad baja, exactamente seis cambios de trece vértices conservan las 682 aristas de la mitad alta. Todos tienen reparto 6 + 7. Cuatro admiten 159 puentes y dos admiten 157. Los [certificados](../experiments/corte_trece.txt) y el [diario](../journal.md#18-de-diciembre-de-2026--trece-vértices) identifican cada caso.

### Separar las extensiones

Cada uno de los [tres cambios de doce](#cambios-de-doce-vértices) tiene 244 extensiones. Sus listas no se solapan porque ningún par de conjuntos comparte once vértices. Como antes, invertir el corte de una posición adicional de grado $d$ en la mitad ya cambiada aporta $8-2d$ aristas. De las 732 posiciones probadas, cuatro tienen grado cuatro y las demás tienen grado mayor.

Supongamos ahora que $T$ no es una extensión y alcanza al menos 682. Retirar cualquier vértice deja a lo sumo 680. Con la [notación anterior](#extensiones-y-condición-local) se requiere

$$p_v-q_v\ge2+e_v,\qquad m-r\ge13+s.$$

En particular, $p_v\ge2$. Un vértice de grado interno dos no puede tocar una arista interna ausente. Separamos por paridad en $X,Y$, con $|X|\le|Y|$. Los vecindarios de $Y$ consumen parejas distintas de $X$ porque no hay cuadrados completos. Solo caben 5 + 8 y 6 + 7. En el segundo reparto, sumando la primera desigualdad en $Y$ obtenemos $m-r\ge14$.

El [generador](../experiments/corte_trece.py) aplica la [enumeración por formas](#reparto-6--6-y-enumeración-por-formas) con trece posiciones, margen inicial $m-13$ y ambos tamaños de $X$. Recorre todas las formas sin asumir conexión, con los siguientes recuentos antes de colocarlas en la mitad alta.

| Reparto | $m=14$ | $m=15$ | $m=16$ | $m=17$ | $m=18$ |
|---|---:|---:|---:|---:|---:|
| 5 + 8 | 0 | 0 | 2 | 1 | 0 |
| 6 + 7 | 5 | 18 | 25 | 5 | 1 |

### Reparto 5 + 8

Los ocho vecindarios de $Y$ consumen al menos ocho de las diez parejas de $X$. A lo sumo uno puede tener tamaño tres y ninguno puede tener tamaño cuatro. Por tanto hay al menos siete parejas que corresponden a vecindarios de tamaño dos. Sobre cinco vértices fuerzan un triángulo, como en el [reparto 5 + 7](#reparto-5--7). Su ciclo de seis necesitaría una cuerda ausente que tocara un vértice de grado interno dos en $Y$, imposible.

### Reparto 6 + 7 y cota del exceso

Para contrastar el cálculo sin depender de la lista de formas probaremos que **$m-r=14$ y $s=1$** fuera de las extensiones. Sea $F$ el grafo sobre los seis vértices de $X$ que une a dos cuando tienen un vecino común en $Y$. Cada vecindario de $Y$ aporta una clique de aristas disjuntas de las de las demás. Un triángulo de $F$ o bien procede de un único vecindario o bien usa tres vecinos distintos y determina un ciclo de seis. En este último caso hay [exactamente una cuerda ausente](#cuánto-cuesta-cambiar-el-corte) en el cubo. Los triángulos formados solo por vecindarios de tamaño dos están prohibidos.

Los siete vecindarios consumen al menos siete de las quince parejas. Una terna consume dos parejas adicionales, un grupo de cuatro consume cinco adicionales y uno de cinco ya excedería el presupuesto.

**Sin grupos de cuatro.** Si hay $t$ ternas, $0\le t\le4$, entonces $m=14+t$ y $F$ tiene $7+2t$ aristas. Sea $C$ el número de ciclos de seis, igual al número de triángulos de $F$ menos $t$. Cada cuerda ausente puede servir a lo sumo a tres de esos ciclos. En efecto, su extremo en $Y$ pertenece a una terna, y entre los extremos hay a lo sumo tres caminos de longitud tres. Dos caminos distintos con esos extremos no pueden compartir un vértice interior porque cerrarían un cuadrado. Cada ciclo con esa cuerda usa dos de los caminos.

- Si $t=0$, basta $r\ge0$.
- Si $t=1$, la terna no puede ser el único triángulo. En tal caso habría a lo sumo tres aristas cruzadas entre la terna y los otros tres vértices, y a lo sumo dos entre estos últimos. Con las tres de la terna sumarían ocho, pero hay nueve. Luego $r\ge1$.
- Si $t=2$, faltan cuatro aristas de $K_6$. Cada una destruye cuatro de sus veinte triángulos. Al contar los solapamientos, hay que sumar las parejas de aristas faltantes incidentes y restar los triángulos de aristas faltantes. Hay al menos dos parejas incidentes, pues la suma de grados de las cuatro aristas es ocho sobre seis vértices. Si hay un triángulo faltante, es único y ya aporta tres parejas incidentes. Así sobreviven al menos $20-16+2=6$ triángulos, luego $C\ge4$ y $r\ge2$.
- Si $t=3$, faltan dos aristas, así que $C\ge20-8-3=9$ y $r\ge3$. Si $t=4$, $C=20-4=16$ y $r\ge6$.

Siempre $r\ge t$, de modo que $m-r\le14$.

**Con un grupo de cuatro.** Sea $D$ ese grupo y $a,b$ los dos vértices restantes de $X$. Puede haber a lo sumo una terna.

- Sin terna hay seis parejas. Si una es $ab$, las otras cinco cruzan hacia $D$, por lo que aparece un triángulo de parejas. Si no está $ab$, ambos vértices se unen por parejas a al menos dos puntos de $D$. Dos de esas parejas desde $a$ y el grupo $D$ forman un ciclo de seis. La cuerda debe ir de $a$ al vértice de $Y$ que representa $D$, ya que los otros dos vértices de $Y$ tienen grado dos. Ocurre lo mismo con $b$. Por tanto $r\ge2$ y $m-r\le16-2=14$.
- Con terna, esta debe ser $\{a,b,z\}$ con $z\in D$. Las cinco parejas restantes conectan $a,b$ con los tres puntos de $D$ distintos de $z$. Al menos dos de esos puntos están unidos por parejas tanto a $a$ como a $b$. Cada uno fuerza una cuerda ausente hacia el vértice que representa la terna. Allí $p_v=3$ y $q_v\ge2$, contradicción.

Así $m-r=14$. La variación de tamaño es $2(14-13-s)$. Si $s=0$, el tamaño sería 684. Cada vértice de $Y$ tendría $p_v-q_v=2$ porque los siete suman catorce. Retirar uno solo costaría dos aristas, dejando un cambio de doce de tamaño 682, contrario a la hipótesis. Por tanto $s=1$. Además, la suma en $Y$ obliga a que el único vértice de grado seis en la mitad original esté en $X$.

### Cobertura del contraste de trece

El [contraste](../experiments/verificar_corte_trece.py) permite exceso acumulado hasta uno. Como cada $e_v$ es no negativo, ningún candidato del caso anterior puede perderse por esta poda.

**Componentes y caminos de unión.** Si $B[T]$ es inconexo o una arista lo desconecta, uno de los lados tiene a lo sumo seis vértices. Debe contener un ciclo, pues a lo sumo un vértice de ese lado podría quedar con grado inferior a dos. Son exactamente seis vértices y forman un ciclo sin cuerdas presentes. Los dos extremos de su cuerda ausente necesitarían grado interno al menos tres. Una única arista hacia el resto no basta. Esto excluye también dos ciclos unidos por un solo camino.

**Ciclo inicial.** Basta partir de ciclos de seis u ocho. Si el ciclo mínimo fuera de diez o doce, no tendría cuerdas presentes y quedarían a lo sumo tres vértices fuera. Una componente exterior tendría al menos dos enlaces al ciclo. Al unirlos dentro de la componente se obtiene un camino de longitud a lo sumo cuatro. Con el arco más corto del ciclo de diez se cerraría un ciclo de longitud a lo sumo nueve. Para doce solo queda un vértice exterior, y se cerraría uno de longitud a lo sumo ocho. Ambos contradicen la minimalidad.

**Extensión.** Mientras queden vértices, cada componente exterior tiene al menos dos enlaces a los elegidos. Un camino simple dentro de la componente une dos de esos enlaces. Si ambos llegan al mismo vértice elegido, el camino cierra un ciclo de seis u ocho porque quedan a lo sumo siete vértices por añadir. El recorrido admite los dos cierres y también los caminos entre vértices distintos. Deduplicamos por las trece posiciones y calculamos el tamaño por máscaras de aristas.

Los dos métodos recuperan los mismos dos conjuntos adicionales. Junto con las cuatro extensiones, sus emparejamientos y puentes compatibles [certifican los seis máximos](#con-las-mitades-fijas). Esto deja abierta la posibilidad de compensar pérdidas interiores con más puentes.

## Cambios de catorce vértices

**Resultado para el corte 0 de Bil812.** Con la mitad baja fija, exactamente siete cambios de catorce vértices dejan al menos 682 aristas en la mitad alta. Todos dejan exactamente 682 y contienen un [cambio de trece](#cambios-de-trece-vértices) que ya las conservaba. Los [certificados](../experiments/corte_catorce.txt) dan cinco máximos de 158 puentes y dos de 156.

### Extensiones y repartos de catorce

Hay $6\cdot243=1458$ maneras de añadir una posición a los seis cambios de trece. Solo las dos primeras filas comparten doce posiciones. Su unión resulta de añadir 34 y 97 a la primera fila de doce en cualquiera de los dos órdenes. Entre las 1457 extensiones distintas, siete conservan el tamaño y las demás pierden dos o cuatro aristas. Se comprueba tanto invirtiendo el corte como por el grado de la posición añadida.

Fuera de estas extensiones, si quedan al menos 682 aristas, quitar cualquier vértice deja a lo sumo 680. La [condición local](#extensiones-y-condición-local) y la fórmula del tamaño dan

$$p_v-q_v\ge 2+e_v=d_B(v)-3,\qquad m-r\ge14+s.$$

Los vecindarios del lado mayor $Y$ consumen parejas distintas del menor $X$. De $14-|X|\le\binom{|X|}2$ quedan 5 + 9, 6 + 8 y 7 + 7. En 5 + 9 todos los vecindarios de $Y$ son parejas, pues una terna y ocho parejas consumirían once de las diez disponibles. Las nueve parejas forman $K_5$ menos una arista. Un triángulo da un ciclo de seis cuya cuerda ausente tocaría un vértice de $Y$ de grado dos, imposible.

### Descartar formas por sus cuerdas

El [generador](../experiments/corte_catorce.py) usa la [enumeración por formas](#reparto-6--6-y-enumeración-por-formas) con margen $m-14$. Genera primero los vecindarios grandes. Cuando solo quedan parejas disponibles, dos de ellas nunca comparten más de un punto y basta tomar combinaciones.

Si las parejas $bc,ac,ab$ de $X$ tienen vecinos comunes $i,j,k$ en $Y$, estos son todos iguales o todos distintos por ausencia de cuadrados. En el segundo caso forman un ciclo de seis. Por el [lema de la cuerda](#cuánto-cuesta-cambiar-el-corte) exactamente una de $ai,bj,ck$ es arista del cubo y falta en $B$. Probamos todas las elecciones para cada ciclo aún sin cuerda. Una misma cuerda puede cubrir varios ciclos. Descartamos una elección si deja dos cuerdas en un ciclo o más de $p_v-2$ en un vértice, pues $q_v\le p_v-2-e_v$. Toda realización válida induce una elección que sobrevive.

| Reparto | Formas | Admiten una elección de cuerdas | Cambios adicionales con al menos 682 |
|---|---:|---:|---:|
| 5 + 9 | 1 | 0 | 0 |
| 6 + 8 | 60 | 3 | 0 |
| 7 + 7 | 273 | 84 | 0 |

Al colocar las formas supervivientes se comprueban las aristas reales en $B$ sin imponer ninguna elección particular de cuerdas. Se permiten formas desconectadas.

### Contraste por grados pendientes

**Conexión.** Si $B[T]$ fuese inconexo, separamos una componente de tamaño a lo sumo siete del resto. La primera pierde al menos dos aristas por el [lema local](#cuánto-cuesta-cambiar-el-corte) y el resto, de tamaño a lo sumo trece, no gana ninguna por los resultados anteriores. En la fórmula $2(m-r-|T|-s)$, toda arista del cubo entre las partes suma uno a $r$ y ninguna a $m$. Así la unión también pierde al menos dos aristas. El argumento permite aristas cuya retirada desconecta el grafo.

El [contraste](../experiments/verificar_corte_catorce.py) parte de cada posible mínimo de $T$ y solo añade posiciones mayores que ese mínimo. Para el conjunto parcial $U$ calculamos cuánto falta en cada vértice elegido para cumplir la condición local,

$$f_x=\max(0,d_B(x)-3+q_x(U)-p_x(U)).$$

Si $f_x>0$, toda terminación válida debe añadir al menos $f_x$ vecinos de $x$ en $B$, pues $q_x$ no disminuye. Elegimos un vértice con déficit máximo y probamos todos los subconjuntos de ese tamaño entre sus vecinos disponibles. Se pueden añadir más después. La suma de los máximos de $f_x$ en cada paridad, contando cero para un lado vacío, no puede exceder las plazas libres porque los dos lados exigen vecinos de paridades distintas.

Si todos los déficits son cero y faltan posiciones, la conexión garantiza una arista desde $U$ hacia $T\setminus U$. Probamos todos los vecinos exteriores disponibles. Por inducción, toda solución tiene una rama que la alcanza. No hace falta una cota para $s$ ni distinguir ciclos o caminos de unión.

Al llegar a catorce se deduplican los conjuntos y se cuentan directamente las aristas tras el cambio. De los 134 conjuntos conexos que cumplen la condición local, 56 dejan 678 aristas y 78 dejan 680. Los [dos recorridos](../journal.md#18-de-diciembre-de-2026--catorce-vértices) coinciden. El máximo de puentes de cada extensión válida se acredita mediante [pares disjuntos y puentes compatibles](#con-las-mitades-fijas). Queda abierta la posibilidad de compensar pérdidas interiores con más puentes.

## Cambios de quince vértices

**Resultado para el corte 0 de Bil812.** Fijada la mitad baja, exactamente cuatro cambios de quince posiciones dejan al menos 682 aristas en la mitad alta. Todos dejan exactamente 682, tienen reparto 7 + 8 y admiten 157 puentes. Cada [certificado](../experiments/corte_quince.txt) contiene 99 aristas comunes disjuntas y 157 puestos compatibles. Como $256-99=157$, ambos testigos [certifican el máximo](#con-las-mitades-fijas).

### Extensiones y repartos de quince

Las [siete filas de catorce](../experiments/corte_catorce.txt) admiten 242 extensiones cada una. Solo dos pares de filas comparten trece posiciones. Las filas 3 y 4 dan una unión con 680 aristas, y las filas 6 y 7 otra con 682. Quedan $7\cdot242-2=1692$ extensiones distintas. El recuento por inversión del corte coincide con el de grados exteriores. Cuatro extensiones conservan 682 y las demás pierden al menos dos aristas.

Supongamos que otro $T$ alcanza al menos 682. Al retirar cualquier vértice quedan a lo sumo 680, por la [clasificación de catorce](#cambios-de-catorce-vértices) y la paridad del tamaño. Con la [notación anterior](#extensiones-y-condición-local) necesitamos

$$p_v-q_v\ge 2+e_v,\qquad m-r\ge15+s.$$

Cada vecindario del lado mayor $Y$ consume al menos una pareja del menor $X$. Repetir una pareja cerraría un cuadrado. Así $15-|X|\le\binom{|X|}2$, lo que deja tres repartos. En 5 + 10 los diez vecindarios deben ser todas las parejas de $X$. Cualquier triángulo da un ciclo de seis cuya [cuerda ausente](#cuánto-cuesta-cambiar-el-corte) tocaría un vértice de $Y$ de grado dos, imposible.

### Dos formas para 6 + 9

Sumando la condición local sobre $Y$ obtenemos $m-r\ge18$. Sobre los seis puntos de $X$ formamos el grafo $F$ de parejas que tienen vecino común en $Y$. Cada vecindario aporta una clique sin repetir aristas. Los nueve vecindarios consumen al menos nueve de las quince parejas. Una terna gasta dos parejas extra y un grupo de cuatro gasta cinco extra. No cabe un grupo de cinco.

**Sin grupos de cuatro.** Con $t$ ternas, $0\le t\le3$, tenemos $m=18+t$, $r\le t$ y $9+2t$ aristas en $F$. Si $t=1,2,3$, faltan respectivamente cuatro, dos o cero aristas de $K_6$. Por el [recuento de triángulos de trece](#reparto-6--7-y-cota-del-exceso) sobreviven al menos 6, 12 o 20 triángulos. Descontando las propias ternas quedan al menos 5, 10 o 17 ciclos de seis. Una cuerda ausente sirve a lo sumo a tres de ellos porque su extremo en $Y$ tiene grado a lo sumo tres. Esto exige más de $t$ cuerdas.

Luego $t=r=0$. El grafo $F$ tiene nueve aristas y ningún triángulo. Si un vértice tuviera grado al menos cuatro, sus vecinos serían independientes y habría a lo sumo ocho aristas. Así todos los grados son tres. Los tres vecinos de un vértice deben unirse a los otros dos puntos, luego $F=K_{3,3}$.

**Con un grupo de cuatro.** Sean $z\in Y$ su vértice, $D$ sus cuatro vecinos y $a,b$ los otros dos puntos de $X$. Los ocho vecindarios restantes son parejas. Si una fuese $ab$, las otras siete cruzarían hacia $D$, forzando un triángulo de parejas, imposible. Por tanto están las ocho parejas cruzadas. Para cada uno de $a,b$, dos de sus parejas y el grupo $D$ forman un ciclo de seis. Su única cuerda posible une ese punto a $z$. Así $r=2$, pues $m=20$ y $m-r\ge18$.

### Comprobación directa de 6 + 9 en el cubo

En la segunda forma los seis puntos de $X$ ya son vecinos de un centro $z$ en el cubo. En la primera también lo son, con $z$ fuera de $T$. Para verlo, representamos los vértices por conjuntos de bits y trasladamos un punto de $K_{3,3}$ al vacío. Sus tres vecinos en $F$ son pares de bits $P_i=\{a_i,b_i\}$ a distancia dos, con $\{a_i\}$ como posición intermedia en $Y$. Los tres $a_i$ son distintos y ninguno aparece en otro $P_j$, ya que $r=0$ y cada posición intermedia tiene exactamente dos vecinos en $X$.

Los otros dos puntos del lado del vacío en $K_{3,3}$ están a distancia dos de cada $P_i$. Cada uno tiene tamaño dos o cuatro. Uno de tamaño cuatro contendría los tres pares, por lo que todos los $b_i$ serían iguales. Cualquier posición intermedia entre ese punto y un par contendría también otro par y tendría un tercer vecino en $X$, imposible. Cada punto de tamaño dos evita todos los $a_i$ para no tocar las posiciones intermedias del vacío. Debe contener cada $b_i$ para cortar cada $P_i$ en un bit. Como son dos puntos distintos, los tres $b_i$ coinciden en un bit $b$. El centro es $z=\{b\}$.

En ambos casos cada pareja cruzada $x,y$ usa como posición intermedia el otro vecino común del cubo, $x\oplus y\oplus z$. Los dos lados del cuadrado que pasan por ella están presentes. Por paridad impar, exactamente uno de $xz,yz$ está presente. Así los seis vecinos del centro se separan en tres presentes y tres ausentes, o cuatro presentes y dos ausentes. En la segunda forma se incluye el centro en $T$.

En ambas formas $p_v-q_v$ vale tres en $X$ y dos en $Y$, de modo que $d_B(v)\le6$ en $X$ y $d_B(v)=5$ en $Y$. Como $m-r=18$, conservar al menos 682 exige $s\le3$. El [control por centros](../experiments/controles_corte_quince.py) prueba las selecciones de seis vecinos de los 256 centros, con las restricciones anteriores. Para tres presentes solo queda una selección con $s=5$. Para cuatro presentes quedan tres con $s=5$ y cuatro con $s=6$. Ninguna sirve.

### Cobertura de los tres repartos de quince

El [generador](../experiments/corte_quince.py) usa la [enumeración por formas](#reparto-6--6-y-enumeración-por-formas) con margen $m-15$ y la [poda de cuerdas](#descartar-formas-por-sus-cuerdas). El filtro recorre exactamente las etiquetas que aparecen en los vecindarios, pues todo vértice de $X$ tiene grado al menos dos. No se presupone conexión al colocar las formas.

| Reparto | Formas | Admiten cuerdas compatibles | Cambios adicionales con al menos 682 |
|---|---:|---:|---:|
| 5 + 10 | 1 | 0 | 0 |
| 6 + 9 | 50 | 2 | 0 |
| 7 + 8 | 691 | 108 | 0 |

El [contraste](../experiments/verificar_corte_quince.py) recorre los conjuntos conexos por [grados pendientes](#contraste-por-grados-pendientes), sin usar las formas ni la poda de cuerdas. Basta la conexión porque un $B[T]$ inconexo tendría una componente de tamaño a lo sumo siete. Esta perdería al menos dos aristas, el resto de tamaño a lo sumo catorce no ganaría ninguna y cada arista del cubo entre ambos solo aumentaría la pérdida.

De los 111 conjuntos conexos que cumplen la condición local, ocho son de 6 + 9 y reproducen las cuatro pérdidas de cuatro aristas y las cuatro de seis del cálculo por centros. En 7 + 8, 33 pierden cuatro aristas y 70 pierden dos. Así se recuperan únicamente las [cuatro extensiones](../journal.md#18-de-diciembre-de-2026--quince-vértices). Queda sin resolver si un cambio que pierde aristas interiores puede compensarlas con más puentes.

## Cambios de dieciséis vértices

**Resultado para el corte 0 de Bil812.** Fijada la mitad baja, exactamente cuatro cambios de dieciséis posiciones dejan al menos 682 aristas en la mitad alta. Todos dejan exactamente 682. Tres admiten 156 puentes y el cuarto admite 168. Este último da un [segundo grafo de 1532 aristas](../experiments/testigo_dieciseis.txt) sin cuadrados, no isomorfo al de Bil812. Su construcción y la diferencia entre ambos grafos se pueden comprobar sin repetir la búsqueda.

### Un segundo testigo de 1532

Sean $G$ el [grafo original](../experiments/bil812/edges_q9_1532.txt) y $B$ su mitad impar proyectada en $Q_8$. Los dos vértices de grado siete de $B$ son $a=198$ y $b=206$. Difieren en el bit 3 y la arista $ab$ falta en $B$. Tomamos

$$T=N_{Q_8}(a)\cup N_{Q_8}(b),\qquad R=\{2x+1:x\in T\},\qquad G'=G\triangle\delta_{Q_9}R.$$

Se usan los vecinos del cubo completo. Cada centro es vecino del otro y las dos listas tienen paridades opuestas, luego $T$ tiene dieciséis vértices y contiene ambos centros. En nueve bits están en 397 y 413. El [generador directo](../experiments/testigo_dieciseis.py) solo invierte las aristas con exactamente un extremo en $R$.

**Tamaño.** En $T$ hay siete cuadrados alrededor de $ab$. Aparte de la arista central, son siete caminos de tres pasos con interiores disjuntos. No hay más aristas internas porque puntos de ramas distintas difieren en al menos dos bits. Las catorce aristas incidentes en los centros están en $B$ y la paridad impar de cada cuadrado obliga a que los siete lados opuestos también estén presentes. Los catorce vecinos distintos de los centros tienen grado cinco en $B$, según la lista. Por tanto $m=21$, $r=1$, $s=4$ y la [variación interior](#cuánto-cuesta-cambiar-el-corte) es $2(21-1-16-4)=0$.

El corte de $R$ deja fija la mitad baja e invierte los dieciséis puentes sobre $T$. Había puentes en $\{70,134,194,196,199,206,214,230\}$, exactamente ocho. El total sigue siendo $682+682+168=1532$. Se sustituyen 50 aristas en total. Cada cuadrado corta $\delta R$ en un número par de lados. Como en $G$ todos los cuadrados tienen uno o tres lados, en $G'$ siguen teniendo uno o tres. El [control directo](../experiments/controles_corte_dieciseis.py) comprueba también los 4608 cuadrados de la lista resultante.

**No isomorfismo.** El grafo original tiene 7736 ciclos simples de longitud seis y $G'$ tiene 7733. Cualquier isomorfismo induciría una biyección entre estos ciclos. Esto excluye incluso un cambio arbitrario de nombres de los 512 vértices. No se presupone que preserve el cubo.

Para reproducir el recuento, para cada par no ordenado de extremos distintos contamos los caminos simples de tres pasos entre ellos. Si hay $h$ caminos, aportan $\binom h2$ pares. Dos caminos distintos con esos extremos no pueden compartir un vértice interior. Por bipartición tendría que ocupar la misma posición en ambos, y se formaría un cuadrado. Cada par da un ciclo simple de seis y cada ciclo se cuenta por sus tres pares de vértices opuestos. Dividimos la suma por tres. El control también enumera directamente los ciclos, empezando en su mínimo y exigiendo que el segundo vértice sea menor que el último.

### Cobertura de los cambios de dieciséis

**Extensiones.** Las cuatro [filas de quince](../experiments/corte_quince.txt) comparten a lo sumo trece posiciones dos a dos. Sus $4\cdot241=964$ extensiones son distintas. Dos conservan 682. Verificamos cada tamaño tanto por inversión del corte como por el grado exterior tras los primeros quince cambios.

**Condición necesaria fuera de las extensiones.** Si $B'=B\triangle\delta T$ alcanza al menos 682, retirar cualquier $v\in T$ deja a lo sumo 680, por la [clasificación anterior](#cambios-de-quince-vértices) y la paridad. Al retirarlo la variación es $8-2d_{B'}(v)$. Por tanto

$$d_{B'}(v)=8-d_B(v)+p_v-q_v\ge5,\qquad p_v-q_v\ge d_B(v)-3.$$

El grado interno en $B[T]$ es al menos dos. En la partición por paridad con $|X|\le|Y|$, cada vecindario de $Y$ consume al menos una pareja de $X$ y no se repiten parejas. De $16-|X|\le\binom{|X|}2$ quedan 6 + 10, 7 + 9 y 8 + 8.

**Conexión.** Si $B[T]$ tiene varias componentes, el cambio total de tamaño es la suma de las variaciones de cada una menos dos por cada arista del cubo entre componentes, pues estas últimas faltan en $B$. Ninguna componente puede ganar aristas por los resultados hasta quince. Una de tamaño a lo sumo siete obligaría a perder al menos dos. Solo quedarían dos componentes de ocho que conservasen 682 por separado. Esto exigiría dos copias disjuntas del [único conjunto de ocho](#cambios-de-ocho-vértices) que lo consigue en esta mitad fija, imposible.

### Dos recorridos sin enumerar las formas de 8 + 8

El [barrido en anchura](../experiments/barrido_dieciseis.cpp) prueba cada mínimo y excluye las posiciones menores. Recorre una cola de vértices ya incluidos. Al encontrar un vecino de la posición actual en el grafo original $B$ que aún no ha sido decidido, abre dos ramas, incluirlo al final de la cola o excluirlo definitivamente. La conexión asegura que ninguna solución necesita saltar a otra componente. Cada conjunto fija todas las decisiones en el orden de visita, por lo que aparece una sola vez.

Al incluir una posición se invierten sus ocho aristas y se actualizan los grados de ambos extremos. El retroceso repite la misma operación. Si quedan $h$ huecos, ningún grado puede subir más de $h$. Además, cuando se termina de explorar una posición elegida, todos sus vecinos originales ya están decididos. Una futura incorporación solo puede dejar su grado igual o reducirlo, porque una arista originalmente ausente hacia una posición aún libre ya se invirtió una vez. Se descartan las ramas que de este modo no pueden alcanzar grado cinco en cada posición elegida.

El [contraste en Python](../experiments/verificar_corte_dieciseis.py) usa [grados pendientes](#contraste-por-grados-pendientes). Calcula $p_v,q_v$ por intersección de máscaras y añade grupos de vecinos necesarios, sin fijar una cola ni actualizar los grados del grafo modificado. Los dos recorridos recuperan los mismos 377 conjuntos conexos que cumplen la condición local. Dos conservan 682, ambos de 8 + 8. Los [recuentos por reparto](../journal.md#18-de-diciembre-de-2026--dieciséis-vértices) separan estos casos de las extensiones.

Para los cuatro cambios, los [certificados](../experiments/corte_dieciseis.txt) dan 100, 100, 100 y 88 aristas comunes disjuntas. Las máscaras de puentes alcanzan en cada caso la [cota de 256 menos ese número](#con-las-mitades-fijas). Esto descarta los 169 puentes en este dominio. Queda abierta la posibilidad de compensar pérdidas interiores con más puentes.

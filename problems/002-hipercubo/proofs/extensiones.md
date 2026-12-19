# Qué determina una cara de 682

Llamamos *impar* a un grafo que elige uno o tres lados de cada cuadrado. Estos resultados describen la frontera de la búsqueda por mitades. La primera parte permite elegir toda la cara opuesta, imponiendo paridad impar en el cubo completo. La segunda permite cualquier paridad en los cuadrados transversales y mantiene fijas las dos caras.

## 1. Completar una cara

**Teorema.** En una cara impar $A\subseteq Q_8$ con 682 aristas hay exactamente dos vértices de grado distinto de cinco o seis. Sus grados son cuatro o siete. El máximo de aristas de una extensión impar a $Q_9$ vale

- **1532** si esos vértices son vecinos del cubo. Hay exactamente $1+q$ extensiones de ese tamaño, siendo $q$ el número de grados siete.
- **1530** en otro caso. Los dos grados son cuatro. La [clasificación del tercer nivel](rigidez-1530.md) da cuatro extensiones máximas a distancia tres y solo una a distancia cinco o siete.

Fijamos la posición de $A$ y las etiquetas de los vértices. La distancia se mide en el cubo, aunque la arista no esté elegida.

**Los dos grados.** Sea $M$ la matriz simétrica de signos de $A$, con signo positivo en las aristas elegidas y negativo en las ausentes. De $M^2=8I$ se sigue que en cada clase de paridad $\sum(d-5)(d-6)=2048-3\cdot682=2$, como en [dos mitades impares](dos-mitades-impares.md#3-restricciones-sobre-los-soportes). Hay una sola excepción por clase. Para $h=d-5\mathbf1$ se cumple

$$Mh=2\mathbf1-2h.$$

En un vértice $c$ de grado siete el lado derecho vale $-2$. Solo hay un término con signo negativo. O bien ese vecino tiene grado siete y los demás cinco, o bien tiene grado seis y hay un vecino unido de grado cuatro y seis de grado cinco. Dos excepciones de grado cuatro que sean vecinas no pueden estar unidas, ya que el lado derecho vale cuatro y la arista elegida hacia la otra aportaría $-1$ dejando solo tres términos positivos posibles.

**Construcción.** Para el indicador de puentes $b$, la paridad determina la otra cara. Se copia $A$ en el corte de $b$ y se complementa en el resto. Con $u=6\mathbf1-d-b$, el total de aristas es

$$1536-u^\mathsf T(3I+M)u$$

por la [identidad de extensión](cuadrados-impares.md#2-un-vector-entero-pequeño). Elijamos $b=[d\le5]$. Solo quedan las dos entradas de $u$ correspondientes a las excepciones, $+1$ para grado cuatro y $-1$ para grado siete. Si son vecinas, su producto por el signo entre ellas es $-1$ en los tres casos anteriores. La forma vale cuatro si son vecinas y seis si están separadas.

Para cada grado siete en $c$ sirve además $u=Me_c-2e_c$. La lista de vecinos anterior muestra que $6\mathbf1-d-u$ es binario. Como $\|u\|^2=12$ y $u^\mathsf T M u=-32$, también obtenemos 1532.

**Exhaustividad en 1532.** Por la [rigidez del óptimo](rigidez-1531.md#3-cota-e-igualdad-por-el-mismo-argumento), hay dos centros de grado ocho unidos entre sí. No pueden estar ambos en $A$, pues allí habrían de tener grado siete y estar unidos. Si están ambos fuera, los únicos déficits no nulos en $A$ están en las copias de los centros. Han de ser las dos excepciones, necesariamente vecinas, y la única opción es $b=[d\le5]$. Si hay un centro $c$ en $A$, tiene grado interno siete y sus ocho vecinos internos tienen los déficits $M_{xc}$. Es precisamente la construcción adicional.

**Exclusión de 1531 para excepciones separadas.** Por la [inversión única](rigidez-1531.md#4-recuperar-el-óptimo-desde-1531), invertir las aristas en el vértice de grado cuatro daría un óptimo de 1532. Si el vértice está fuera de $A$, esta cara no cambia. Si está dentro, tiene grado interno cuatro y carece de puente. La inversión deja su grado interno en cuatro y mantiene las 682 aristas. La excepción distante sigue en su sitio. En ambos casos se contradice lo ya probado.

## 2. Cambiar solo los puentes de un óptimo impar

**Teorema.** En cualquier óptimo impar de 1532 aristas de $Q_9$, las dos caras opuestas de cualquier corte determinan todos los puentes de forma única entre los grafos sin cuadrados completos con al menos 1532 aristas. En $Q_8$, a partir de un óptimo impar de 682, el único posible empate distinto consiste en intercambiar dos puentes vecinos. Se caracteriza abajo.

Identificamos las caras con $Q_n$, con $n=8$ o $7$. Sean $C$ las posiciones de puente del óptimo, $X,Y$ las caras y $F=(M_X+M_Y)/2$. Por paridad impar, $F$ es cero dentro de $C$ y de su complemento. Entre las clases vale $+1$ en las aristas comunes elegidas y $-1$ en las ausentes en ambas. Para cada vector $v$,

$$\|Fv\|\le\sqrt n\,\|v\|,\qquad
\rho_x=(F\mathbf1)_x=d_X(x)+d_Y(x)-n.$$

La primera desigualdad usa $M_X^2=M_Y^2=nI$. Las nuevas posiciones deben formar un conjunto independiente del grafo de las aristas comunes elegidas. Podemos suponer que el nuevo conjunto tiene tamaño $|C|$ y es distinto, quitando si hace falta puentes y conservando uno nuevo. Escribamos $D$ para las posiciones añadidas y $W$ para las retiradas, de tamaño común $s>0$. Para $x\in D$, **todos** sus vecinos con $F_{xy}=1$ deben estar en $W$. De aquí

$$(F\mathbf1_W)_x\ge\rho_x,\qquad
\sum_{x\in D}\max(0,\rho_x)^2\le ns.\tag{1}$$

### El empate en dimensión ocho

Fuera de $C$, los grados internos son los grados completos del óptimo. Por la primera parte, $\sum_{x\in D}\rho_x\ge3s-2$. Por Cauchy y (1), $3s-2\le\sqrt7\,s$, así que $s\le5$. Entre $D$ y $W$ se requieren al menos $3s-2$ aristas comunes elegidas. Como no hay cuadrados completos, para $s=1,\ldots,5$ hay a lo sumo $1,3,6,9,12$ respectivamente, contando pares de vecinos en una parte. Solo cabe $s=1$.

Es necesario que las dos copias de la posición añadida $x$ tengan grado cuatro y que haya un único vecino común elegido $w$. Recíprocamente, si esto ocurre, basta quitar el puente de $w$ y añadir el de $x$. El intercambio es único y cambia la paridad de doce cuadrados, los seis adicionales por cada uno de esos dos puentes. El [ejemplo de 682 con cuadrados pares](../review/2026-12-18-dos-mitades-impares.md#por-qué-queda-trabajo-en-la-ruta-a) se obtiene así.

### Unicidad en dimensión nueve

Si el corte no separa los dos centros, ningún par de copias tiene dos grados cinco. En efecto, dos hojas de grado cinco que sean vecinas del cubo solo difieren en la dirección central. Así $\rho_x\ge3$ para todo $x\in D$, incompatible con (1) para $n=8$.

En el corte central traslademos a cero la proyección de los dos centros. En las posiciones unitarias, o bien los dos grados son cinco, o ambos son siete, o son distintos. En el último caso hay puente por paridad, así que esa posición no está en $D$. En el primero $F_{x0}=1$, $\rho_x=2$ y en el segundo $F_{x0}=-1$, $\rho_x=6$. En toda posición restante fuera de $C$ se tiene $\rho_x=4$.

Sean $l$ las posiciones de $D$ con dos grados cinco y $t=s-l$ las demás. Debe ser $l>0$ por (1), y $0\in W$. Aplicamos la misma cota de norma a $\mathbf1_W+e_0$. Las $l$ posiciones reciben al menos tres y las otras al menos cuatro. Luego

$$9l+16t\le8(l+t+3),\qquad l+8t\le24.$$

En particular $t\le2$. Cada una de las $l$ posiciones necesita, además del cero, otro vecino común elegido en $W$. Es una pareja de coordenadas que contiene la suya. Dos de estas posiciones no pueden compartir tal pareja, pues formarían un cuadrado completo con cero en $X$. Reservemos una pareja por posición. Esto ya requiere $l+1$ sitios, de modo que $t\ge1$.

Supongamos primero que las $t$ posiciones adicionales tienen peso de Hamming al menos dos. Solo llegan a las parejas reservadas las posiciones de peso tres, con tres vecinos posibles entre las parejas. Necesitan al menos cuatro vecinos elegidos y no alcanzan el cero. Por tanto $t=1$ es imposible. Con $t=2$, las dos ternas han de usar sus tres parejas y el único sitio adicional de $W$. Asignemos a cada una de las $l$ coordenadas la otra coordenada de su pareja reservada. Las tres parejas de cada terna son distintas y las tres proceden de coordenadas de la terna. Las asignaciones sobre ella forman por tanto un ciclo dirigido de tres. Dos ciclos distintos de una función no se cortan. Pero las ternas disjuntas distan seis y no tienen un vecino común.

Queda una posición con dos grados siete. Por (1) exige $36+4l+16(t-1)\le8(l+t)$, es decir, $l\ge5+2t$. Como $l\le7$, resulta $t=1$, $l=7$. Sea $h$ la coordenada de los grados siete. No hay puente en su posición, por paridad con los dos enlaces negativos al centro. En cada cara los siete enlaces restantes desde esa posición son positivos. Por ello $W$ consiste en cero y las siete parejas que contienen $h$. Los enlaces desde una hoja de grado cinco a su pareja con $h$ son positivos en ambas caras por paridad en el cuadrado con cero.

### El último caso central

Numeremos de cero a seis las direcciones de las hojas de grado cinco, siete la central y ocho la dirección $h$. Para cada pareja de las siete primeras, exactamente una de las dos aristas desde las hojas hasta la pareja está elegida en cada cara, por paridad. Orientemos $i\to j$ si en la primera está elegida la arista desde $i$. Cada hoja tiene tres victorias, porque tiene grado cinco, no tiene puente y usa el cero y la pareja con $h$. La segunda cara ha de tener el torneo inverso. De lo contrario habría un vecino común elegido fuera de $W$.

El [control exacto](../paper/central.py) descarta estas condiciones. Escogemos $1,2,3$ como los vencidos por cero. Dentro de cada terna $123$ y $456$ podemos fijar un ciclo o un orden total. Quedan nueve orientaciones binarias entre las ternas. De $4\cdot512$ posibilidades, trece dan tres victorias por fila. No se presupone que los trece casos sean distintos salvo isomorfismo.

Para explicar la segunda parte del control, sea $b=2^i$ y sea $\epsilon(x,i)=(-1)^{|x\bmod b|}$, donde las barras cuentan bits. Estos signos canónicos tienen producto negativo en cada cuadrado. Cualquier otro sistema impar se escribe como $\epsilon(x,i)z_x z_{x\oplus b}$ con $z_x=\pm1$ y $z_0=1$, pues el cociente tiene producto positivo en los cuadrados y el producto por un camino desde cero no depende del camino. Las ecuaciones de grado son lineales en estos signos de vértice,

$$\sum_{i=0}^8\epsilon(x,i)z_{x\oplus 2^i}=(2d_x-9)z_x.$$

En $a=0,128$ se tiene $z_a=1$, $d_a=8$. En $a+256$ los signos respectivos son $-1,1$ y el grado es siete. En las siete hojas $a+2^i$ los signos son $+1$ y el grado cinco. En $a+256+2^i$ el signo es el de $a+256$, al estar elegida la arista que cambia el bit $i$. Para $i<j<7$ el signo de $2^i+2^j$ es $-1$ si $i\to j$ y $+1$ en el otro caso. En la copia desplazada por 128 se invierte ese signo. Todos los grados restantes son seis.

Tras sustituir los signos conocidos, en cada fila sea $B$ la suma requerida y $R$ la suma de valores absolutos de los coeficientes libres. Si $|B|>R$ se descarta la rama. Si $2|c|>R-|B|$ para un coeficiente libre, su término ha de tener el signo de $B$, pues si no los demás no alcanzarían la suma. En los estados con $B=0$ y $2|c|>R$ no vale ningún signo. Si no queda ninguna deducción se prueban los dos signos de una variable. La elección solo afecta al tamaño del árbol. En diez casos se visitan 31 nodos, en dos 2431 y en uno 2435. Ninguno tiene solución.

[Revisión y controles](../review/2026-12-19-extensiones.md). Esta última exclusión por cálculo se usa solo para la unicidad en dimensión nueve. La [imposibilidad de ganar una arista](dos-mitades-impares.md) con dos caras impares es independiente de ella.

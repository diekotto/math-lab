# Veinte cuadrados pares en una cara de 682

**Teorema.** En $Q_8$, un grafo sin cuadrados completos con 682 aristas y a lo sumo veinte cuadrados pares tiene cero, doce, catorce o veinte. En el último caso se obtiene de un grafo impar $H$ de 682 mediante el siguiente cambio, salvo simetrías. Dentro de un cubo de tres dimensiones, con etiquetas binarias de cero a siete,

$$G=H-\{02,45\}+\{01,46\}.$$

Los únicos grados cuatro de $H$ están en $1,6$. Los grados de $0,4$ son cinco, y los de $2,5$ son seis. Por tanto **todos** los grados de $G$ son cinco o seis. El [ejemplo verificable](../paper/four.py) tiene 18 cuadrados de dos lados adyacentes y dos de lados opuestos.

**Consecuencia.** Dos caras de 682 con hasta veinte cuadrados pares cada una admiten como máximo 168 puentes. En todo corte con 169 o 170 puentes de un hipotético grafo de 1533 o 1534 hay al menos una cara de 682 con **22** cuadrados pares o más, o una de 681 con **17** o más. El segundo enunciado usa la cota general de Zhou y colaboradores.

## 1. La clasificación local

Los casos de hasta catorce están en [caras](caras.md). Quedan 16, 18 y 20, pues el número es par. Por la [reducción a correcciones](treinta-y-dos.md#1-de-pocos-cuadrados-pares-a-pocos-cambios-de-arista) se necesitan como máximo cinco cambios. En efecto, al cortar por el mínimo $c\le5$, si una cara no tiene cuadrados pares basta con $c$. En caso contrario $6\le a\le b$ y $a+b+c\le20$. Si $a\le9$ y $c\le3$, el primer método da $2+c\le5$. En lo que queda $b\le10$. En dimensión siete con diez cuadrados pares bastan dos cambios, pues al cortar con $c'\le2$ hay una cara vacía o dos caras de dimensión seis con cinco cuadrados pares cada una, donde basta un cambio en cada una. Así en dimensión ocho bastan dos por cara y como máximo un cambio de puente, ya que $2+2+5<12$.

El número de aristas de todo grafo impar en dimensión ocho es par. Se necesitan entonces cuatro cambios, pues dos solo dan doce o catorce cuadrados pares. Si $F$ es el conjunto de los cuatro cambios, la cuenta de parejas en los cuadrados da

$$s=28-2\sum_q\left\lfloor |q\cap F|/2\right\rfloor.$$

Con $s\le20$ hay al menos cuatro parejas. El grafo de esas parejas en $F$ es simple y conexo, pues un grafo desconectado en cuatro vértices tiene a lo sumo tres aristas. Al recorrer un árbol desde una primera arista, cada nueva arista de $F$ añade como máximo una coordenada a la cara que las contiene a todas. Basta pues trabajar en $Q_4$.

### Comprobación finita

Escribimos $P=G\setminus H$, $R=H\setminus G$, $m=|P|-|R|=682-|H|\ge0$ y $W$ para los extremos de $P$. En [four.py](../paper/four.py) se recorren los $\binom{32}4$ conjuntos de cambios de $Q_4$. Cada arista aporta además cuatro cuadrados con un solo cambio en las direcciones exteriores. Quedan 520 conjuntos y 5720 maneras de distinguir las retiradas, de cero a dos. Tras traslaciones y permutaciones de bits hay 28 representantes.

En la cara mínima $Q_n$ de cada representante, $n\le4$, se recorren todas las referencias impares. Se parte de los signos canónicos y se asigna un signo a cada vértice salvo el origen. Esto cubre todas las posibilidades por la descripción de los cortes. Se comprueba que las aristas cambian en el sentido indicado y no queda ningún cuadrado completo en esa cara.

Para los grados $d$ de $H$ en $W$ se usan solo las siguientes condiciones necesarias.

1. Por la inversión de un vértice, $d_x\ge4-m/2$. En cada paridad la suma de $(d_x-5)(d_x-6)/2$ es a lo sumo $1+3m/2$ sobre $W$, por la [identidad de grados](extensiones.md#1-completar-una-cara).
2. Para cada $xy\in P$ sea $B_{xy}$ el número de cuadrados suyos que contienen una retirada. Entonces $c_{xy}\le7+B_{xy}-d_x-d_y$, donde $c_{xy}$ cuenta ausencias transversales comunes. Esto viene de $L_{xy}\le B_{xy}$. En particular $d_x\le5$. Los topes suman al menos $\sum_x\binom{d_P(x)}2$ por las parejas de adiciones que se tocan. Fuera de la cara mínima las elecciones de $x$ e $y$ son disjuntas, pues allí no hay retiradas. Sus cantidades exteriores suman a lo sumo $8-n$.
3. Para cualquier subconjunto $S$ de $W$, invertir el corte no puede ganar más de $m$. Es decir, $\sum_{x\in S}(8-2d_x)+2\sum_{xy\subset S}M_H(x,y)\le m$. La segunda suma recorre aristas sin orientación.
4. Si $8-2d_x=m$, invertir en $x$ da un óptimo impar $K$ de 682. Hay al menos $d_x-|R|=2$ direcciones $j$ elegidas en $H$ hacia $x_j$ tales que ninguno de los cuadrados con una adición incidente en $x$ y con $xx_j$ usa una retirada. Cada retirada estropea a lo sumo una dirección elegida, pues cualquier lado distinto del añadido en uno de esos cuadrados determina $j$. Para cada adición en dirección $i$ faltan en $H$ los dos lados lejanos de ese cuadrado, por paridad y por la prohibición de completarlo. En $K$ faltan por tanto en $x_j$ el enlace a $x$ y todos los enlaces en direcciones de adiciones en $x$. Con tres adiciones o más esto obliga a dos vértices de grado a lo sumo cuatro en la misma paridad. Con dos adiciones ocurre lo siguiente si $x$ ya tenía en $H$ un vecino de grado tres por un enlace ausente. Ese vecino es el único de grado cuatro de su paridad en $K$. Así los dos $x_j$ tienen grado cinco y han gastado las tres ausencias. El cuadrado por $x$ en esas dos direcciones tiene dos lados, contradicción.

Solo sobreviven dos disposiciones.

- **Estrella.** Los cuatro cambios tienen centro $x$ de grado cuatro, las adiciones $xy,xz$ acaban en grados cuatro y cinco respectivamente. Ambas necesitan las dos retiradas, ya que $c_{xz}=0$, $c_{xy}=1$ por la pareja de adiciones. En las otras dos direcciones $j$ ausentes en $x$, tanto $y$ como $z$ eligen $j$. Así $x_j$ no elige los enlaces hacia $x,y_j,z_j$. Como $y$ ya es la excepción en esa paridad, los dos $x_j$ tienen grado cinco y han gastado las ausencias. El cuadrado por $x$ en esas dos direcciones tiene dos lados, imposible.
- **Cubo.** Tras intercambiar dos bits se obtiene la disposición del enunciado con los grados especificados en $0,1,4,6$. Las dos adiciones tienen $L=2$ y $c=0$, por lo que ambas retiradas se usan para ambas. En particular están elegidos $26$ y $15$ en $H$. Como los grados cuatro de $H$ distan tres, cada uno tiene sus cuatro vecinos elegidos de grado seis por la [ecuación de los grados](extensiones.md#1-completar-una-cara). Así los grados en $2,5$ son seis. La comprobación de los 1792 cuadrados del ejemplo acredita la existencia.

## 2. El caso nuevo no admite 169 puentes

Usamos la [prueba para las caras de hasta catorce](169.md), conservando $I,b,u,a,f,g,z$ de allí. En particular $g(A)+g(B)+2z=12$ y $2f-a\ge5$. Llamemos $X$ a la nueva cara y $H$ a su referencia impar. Si ninguna retirada está dentro de $I$ podemos volver a $H$ sin crear conflictos. Suponemos que una al menos está dentro. Escribimos las dos filas del cambio

| Fila | Retirada | Adición |
|---|---|---|
| Primera | $02$ | $01$ |
| Segunda | $45$ | $46$ |

Cada retirada dentro de $I$ resta dos a $f$ y cada adición dentro suma dos para dar $g(X)$. Una fila solo da descuento si su vértice de grado cuatro está fuera de $I$. En tal caso ese vértice tiene $u=2$. Sea $l$ el número de estos pesos dos entre los dos grados cuatro, haya descuento o no. Todos los demás pesos no nulos son unitarios. Si $g(X)\le8$, entonces

$$f\le8+2l,\qquad a\le11+4l.$$

Por tanto hay a lo sumo once unidades. Recuperamos el argumento del [camino de pesos dos](169.md#2-un-recuento-para-los-pesos-dos), ahora con centros separados.

**Dos centros fuera.** Los dos centros distan tres y aportan 16. Cada unidad tiene como máximo un centro vecino. Llamamos $C$ a las unidades de contribución favorable junto a un centro y $R'$ a las demás, $s=|R'|$. Entre vecinos favorables del mismo centro no hay aristas. Entre los de distintos centros las aristas posibles están en el ciclo de seis formado por los caminos mínimos. Las contribuciones tienen signos alternos, pues son los productos de signos por esos caminos. En cualquier subconjunto inducido del ciclo, la suma es al menos $-1$. Elegir dos aristas negativas exige la positiva intermedia y elegir tres exige el ciclo entero.

Cada unidad de $R'$ aporta al menos uno tras contar sus interacciones con $C$. Solo puede tener vecinos en $C$ procedentes de un centro, por paridad. Si hay dos vecinos posibles, los signos por ambos caminos se oponen. Con $W_{R'}$ definido como en el argumento del camino obtenemos

$$f\ge15+s-W_{R'}.$$

Para $s\le10$ las [cotas bipartitas](169.md#2-un-recuento-para-los-pesos-dos) dan $W_{R'}\le s+2$. Para $s=11$ no queda ninguna unidad en $C$ y $f\ge16+22-14$. En ambos casos $f>12$.

**Un centro fuera.** Por simetría es $1$. El otro grado cuatro, $6$, aporta al menos dos en $R'$ por estar a distancia tres. Así $f\ge8+s-W_{R'}+1$. Además $f\ge8+2s-13$, pues en once unidades la suma de las aristas negativas menos las positivas es a lo sumo trece por la [exclusión de catorce sin positivas](dos-mitades-impares.md#3-restricciones-sobre-los-soportes). En consecuencia $s\le7$ si $f\le10$ y $f\ge10$ al ser $W_{R'}\le s-1$. Hace falta el descuento en la primera fila.

Entonces $0,2\in I$, de modo que $u_0=0$ y $u_2=-1$. El punto $2$ está a distancia dos del centro y también aporta al menos dos. En efecto, el intermedio $0$ no contribuye. En $3$, si pertenece a $C$, se tiene $u_3=-1$ pues está elegida $13$. También está elegida $23$ por el cuadrado de la adición $01$ con la retirada $02$. Así la interacción no baja el coste. Resulta $f\ge11$, imposible.

**Ambos centros dentro.** Aquí $g(X)\ge f$. El soporte incluye $1,6$ con valor uno y al menos uno de $2,5$ con valor menos uno. Como $\sum u=3$, su tamaño es al menos cinco. Con $f\le8$ solo cabe tamaño cinco o siete por la [cuenta de pesos](dos-mitades-impares.md#3-restricciones-sobre-los-soportes). Por tanto $g(X)\ge6$ en todos los casos, incluido si el coste inicial era superior a ocho.

Al sumar los costes podemos tomar $g(X)\le8$, pues las otras caras cuestan al menos cuatro. Frente a $X$ el coste es a lo sumo seis. Por los [casos de doce y catorce](169.md#3-excluir-las-caras-con-catorce-cuadrados-pares), queda por justificar qué pasa si la otra cara tiene doce y descuento. En ese caso su coste es seis, así que $X$ cuesta seis y su referencia tiene cinco unidades. La del otro lado tiene $f=8$, un centro de peso dos, ninguna otra unidad fuera de sus vecinos por la igualdad del [apartado 2](169.md#2-un-recuento-para-los-pesos-dos) y todas las posiciones impares en una sola paridad. Esto contradice el lema módulo dos en la otra paridad, donde $X$ tiene de una a cuatro posiciones. Para ver la igualdad, hay a lo sumo $2f-5-4=7$ unidades y $s-W_{R'}$ es positivo para $1\le s\le7$.

Así la otra cara tiene soporte unitario de tamaño tres o cinco y coste sin descuento. Con cinco y cinco ambos costes son seis. Con siete y tres son ocho y cuatro. En este último caso el [lema módulo dos y la cuenta de aristas](dos-mitades-impares.md#4-reducción-a-dos-estrellas-iguales) exigen dos estrellas con centro común, imposible pues $1,6$ distan tres. Tampoco caben cinco y tres, ya que los soportes ocupan ambas paridades y no pueden diferir en ocho posiciones de una sola.

Con cinco y cinco cada soporte induce un árbol con todas las contribuciones negativas. En $X$ hay un único peso negativo. Podemos tomar $02$ dentro de $I$, luego ese peso está en $2$ y $u_0=0$. El camino del árbol de $1$ a $6$ tiene tres pasos, pues distan tres y el árbol tiene cinco vértices. Desde $1$ solo puede ir a $3$ o $5$, ambos enlaces elegidos en $H$. Necesitaría otro peso negativo. Esto completa la exclusión de 169 puentes.

## 3. La cara de 681 con quince cuadrados pares

La [cota de corrección](treinta-y-dos.md#1-de-pocos-cuadrados-pares-a-pocos-cambios-de-arista) da tres cambios. Los tres están emparejados dos a dos en cuadrados distintos, de modo que tienen un extremo común $x$ por la [regla de los triángulos](treinta-y-dos.md#2-cómo-tienen-que-tocarse-seis-cambios). La referencia impar $H$ tiene 682, 680 o 678 aristas.

Con 682 basta volver a $H$ perdiendo como máximo el puente de $x$. Con 680 y grado tres en $x$, o con 678 y grado dos en $x$, invertir en $x$ da igualmente una cara impar de 682, compatible al retirar como mucho ese puente. Los grados aún menores violarían la cota impar de 682.

Con 678 se añaden tres aristas y cada una tiene $L=0$. Si $d_x\ge3$, los tres grados vecinos suman a lo sumo $3(7-d_x)-3\le9$ al contar las tres parejas de adiciones. Invertir en esos tres vecinos a la vez ganaría al menos seis aristas.

Con 680 se añaden dos aristas $xy,xz$ y se retira una. Los vecinos suman a lo sumo $2(8-d_x)-1$ y al menos siete, pues no puede haber dos grados tres de la misma paridad. Queda $d_x=4,d_y=3,d_z=4$, intercambiando las hojas si hace falta. Se tiene $c_{xy}=1,c_{xz}=0$, por lo que ambos vecinos eligen las otras dos direcciones $j$ ausentes en $x$. En cada $x_j$ faltan los enlaces hacia $x,y_j,z_j$. Al invertir en $y$ se obtiene una referencia impar de 682 sin modificar esas ausencias. El grado cuatro $z$ ya ocupa la excepción en esa paridad. Los dos $x_j$ han gastado las tres ausencias y formarían un cuadrado de dos lados en la referencia.

Ahora se aplica la [reducción del corte mínimo](169.md#6-el-corte-mínimo-y-el-caso-de-170-puentes). Con 170 puentes y una cara de 681 con hasta quince cuadrados pares se puede volver a dos caras de 682 con al menos 169 puentes, una de ellas impar. Con dos caras de 682 se aplica directamente el apartado 2. La paridad del número de cuadrados pares en cada cara coincide con la de su número de aristas. Se siguen los umbrales de 22 y 17.

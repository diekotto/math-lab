# Las direcciones que no participan en cuadrados pares

**Teorema.** Sean $G\subseteq Q_9$ sin cuadrados completos, $m=1534$ y $V=\sum_x(6-d_x)^2$. Si $V\le14$, al menos ocho direcciones participan en cuadrados pares. Si $V\le12$, la única dirección que puede faltar debe tener 172 aristas y unir por parejas las posiciones de grado impar en el cubo. No se exige que las aristas de esas parejas estén elegidas.

Por la [identidad de grados](grados.md), las hipótesis sobre $V$ equivalen a $Z\le O+1$ y $Z\le O$, respectivamente. $Z$ cuenta cuadrados vacíos y $O$ los de dos lados opuestos elegidos. Se permite cualquier número de cuadrados de dos lados contiguos. El teorema es condicional. No excluye 1534 en general.

## 1. Proyectar los grados sobre ocho bits

Una dirección $i$ es *inactiva* si todos los cuadrados que la usan son impares. Sean $p_i$ su número de aristas elegidas, $b_i$ el indicador de sus posiciones en $Q_8$, $y_x=6-d_x$ y $J_i$ el conjunto de posiciones donde la suma de los dos $y$ es impar. Con $K$ la adyacencia ordinaria de $Q_8$,

$$\mathbf1_{J_i}=Kb_i\pmod2.$$

En efecto, al sumar en una posición los ocho cuadrados que cruzan el corte, el puente de esa posición se cuenta ocho veces, los vecinos una vez y las aristas interiores incidentes en ambos extremos una vez. Los 128 cuadrados de cada pareja $i,j$ suman $p_i+p_j$ lados. Por tanto todos los $p_j$ tienen la misma paridad y esta es la de $m$.

Para $m=1534$ se tiene $\sum y=4$. Si $F$ es una cara de dimensión ocho perpendicular a $j$, por la [cota de 682](../literature.md#pregunta-y-cotas),

$$\sum_{x\in F}y_x=1536-2|E(F)|-p_j\ge172-p_j,\qquad
p_j\ge170,\qquad \sum_j(p_j-170)=4.\tag{1}$$

Otra identidad para una dirección inactiva es

$$\sum_{x:\ b_i(x)=0}y_x=514-3p_i,\tag{2}$$

donde $b_i(x)$ se lee olvidando el bit $i$. Para comprobarla, firmemos con $+1$ las aristas elegidas y con $-1$ las ausentes. Si los dos puentes de un cuadrado coinciden en signo, los otros dos lados se cancelan. Si difieren, los otros dos lados tienen el mismo signo. Por tanto las sumas de los signos interiores sobre los extremos de puentes elegidos y sobre los extremos de puentes ausentes son iguales. Cada vértice aporta $3-2y_x-(2b_i(x)-1)$ a la suma que le corresponde. Al igualarlas y usar $\sum y=4$ se obtiene (2).

## 2. Un cálculo binario

En $Q_8$, si $Kf=0$ módulo dos, el peso de $f$ en cada paridad es múltiplo de cuatro. En efecto $K^2=0$ módulo dos y todo vector del núcleo es imagen. Al cortar en una dirección, basta colocar en una cara una copia de la restricción de $f$ a la otra y poner cero en el resto. Su imagen coincide con $f$ en la segunda cara y la ecuación del núcleo determina la primera. Cada columna de $K$ tiene peso ocho y dos columnas distintas se cortan en cero o dos posiciones. Por tanto sus sumas binarias tienen peso divisible por cuatro, también al separar paridades.

**Lema.** Si un conjunto no vacío de una sola paridad está en el núcleo de $K$ y tiene a lo sumo catorce puntos, es el vecindario de un punto o la diferencia simétrica de los vecindarios de dos puntos a distancia dos.

Sea $t$ su tamaño y $b$ el mínimo de sus dieciséis recuentos en caras de siete bits. Es positivo por la ecuación del núcleo. Los $b$ puntos de la cara mínima determinan los de la opuesta por adyacencia módulo dos en $Q_7$. Por el [lema de vecinos únicos](compensacion.md#2-vecinos-únicos-de-un-conjunto-de-una-paridad), $t\ge b(8-b)$. Por la divisibilidad anterior $t\le12$, así que $b\le6$. Si $b=1$ obtenemos una columna. Si $b=2$ las columnas deben tener centros a distancia dos y $t=12$. La desigualdad excluye $3,4,5$.

Con $b=6$ se necesita igualdad en el lema de vecinos únicos. Una separación en dos grupos de al menos dos mejoraría la cota en al menos $2\cdot2\cdot4-12=4$. En el caso de soportes disjuntos tras una traslación, la igualdad exige seis vectores unidad. Al aplicar la adyacencia de $Q_7$ quedan las seis parejas con el séptimo bit. En el conjunto de doce puntos resultante, cualquiera de las primeras seis coordenadas aparece solo dos veces, en contra de $b=6$.

Volvamos a $J_i$. Por $K^2=0$ está en el núcleo y $|J_i|\le V\le14$. Queda vacía al menos una paridad, pues cada parte no vacía requiere ocho puntos. Por tanto $b_i$ tiene peso múltiplo de cuatro en la paridad que proyecta sobre la parte vacía. Como $p_i$ es par, también es par el peso restante. Una suma de un número par de columnas tiene suma vectorial de sus posiciones nula módulo dos. En una columna esa suma es el vector de ocho unos. Queda descartado el caso de ocho puntos.

Así $J_i$ es vacío, en cuyo caso $4\mid p_i$ y $p_i=172$, o tiene doce puntos. En este último caso elijamos el origen en uno de los dos centros. En las seis coordenadas que comparten los centros, cada punto de $J_i$ tiene exactamente un uno. Llamemos $r(x)$ al número de unos de $x$ en esas seis coordenadas. Por (1),

$$\sum_x r(x)y_x\ge 6\cdot2-4=8.\tag{3}$$

Si $V\le12$, los doce puntos consumen toda la norma. Solo hay pesos unitarios sobre ellos y el lado izquierdo es cuatro. Esto demuestra la segunda afirmación.

## 3. Dos direcciones inactivas

Supongamos que $i,j$ son inactivas. Si uno de los dos conjuntos $J$ es vacío, las posiciones de $y$ impar se conservan al cambiar ese bit. El otro conjunto también tiene que ser vacío, pues de lo contrario contendría puntos vecinos pese a estar en una sola paridad.

Si los dos tienen doce puntos, al fijar los siete bits restantes queda un cuadrado de cuatro posiciones. En él la proyección sobre cada eje muestra a lo sumo una pareja con suma impar. Se ve una en cada proyección cuando el número de pesos impares es impar. Hay así doce cuadrados con uno o tres pesos impares. En cualquier otro cuadrado los cuatro pesos tienen la misma paridad. Como $V\le14$, todos los pesos no nulos son unitarios y a lo sumo uno de los doce cuadrados tiene tres. En cada uno elegimos un punto de peso no nulo que se proyecta sobre $J_i$. En él $r=1$. En los dos puntos adicionales, si los hay, $|r-1|\le1$ porque solo puede variar el bit $j$ entre las seis coordenadas contadas. Se obtiene $\sum r y\le4+2$, en contra de (3).

Queda $J_i=J_j=\varnothing$, con $p_i=p_j=172$. Las otras siete direcciones tienen 170 aristas. En cada cuadrado de direcciones $i,j$ los cuatro pesos tienen la misma paridad. La suma de sus cuadrados es múltiplo de cuatro, así que $V\le12$ y como máximo tres cuadrados tienen pesos no nulos.

En cada uno anotemos la mitad de la suma de sus pesos. Son enteros que suman dos. En cada coordenada exterior los dos grupos de cuadrados suman uno cada uno por (1). Con dos cuadrados ocupados las anotaciones son $1,1$. Con tres, al separar en cada coordenada un cuadrado de los otros dos, el aislado tiene anotación uno. Hay que aislar al menos dos distintos porque las posiciones son distintas. Las anotaciones son $1,1,0$.

Por (2) la suma sobre extremos de aristas ausentes en cada una de las direcciones $i,j$ vale $-2$. Con solo dos cuadrados de anotación uno, para que uno dé un sumando negativo en una dirección, la suma en una de sus parejas debe ser a lo sumo $-2$ y en la otra al menos cuatro. Esto cuesta al menos $2+8=10$ de norma, sin espacio para el otro cuadrado. Con tres, cada cuadrado cuesta exactamente cuatro. Los dos de anotación uno tampoco pueden aportar un sumando negativo. El de anotación cero debe tener dos pesos $+1$ y dos $-1$, y los dos negativos han de formar una arista en cada una de las direcciones. Dos puntos distintos no pueden hacerlo. Esto termina la prueba.

[Controles y revisión](../review/2026-12-19-proyecciones.md).

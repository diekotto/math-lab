# Vértices fijos de una simetría del cubo

**Teorema.** Ningún subgrafo de $Q_9$ sin cuadrados completos y de al menos 1533 aristas es invariante bajo una involución del cubo con algún vértice fijo, una traslación de peso uno o dos, ni una permutación cíclica de siete coordenadas que fije las otras dos. También vale para sus conjugadas por automorfismos del cubo.

No hay hipótesis de paridad en los cuadrados. La prueba es directa, sin enumerar las órbitas de aristas ni resolver instancias de satisfacibilidad. Se suman estas simetrías al [giro de tres bits](giro-tres-coordenadas.md). Siguen abiertos, entre otros, el caso de un giro de cinco bits y el caso de dos giros simultáneos de tres.

## 1. Presupuesto de grados

Usamos la [cota de 682 por cara](../literature.md#pregunta-y-cotas), luego $m=1533$ o $1534$. Cada dirección tiene al menos $m-1364$ aristas. Con $y=6-d$, $\Delta=1536-m$, $V=\sum y^2$ y $P=\sum\max(y,0)$, la [cota de grados](grados.md) da

$$2P-2\Delta=\sum|y|\le V<22\Delta,\qquad P\le12\Delta-1\le35.$$

Solo con 1533 se puede superar 23.

## 2. Involuciones con punto fijo

Trasladando un punto fijo a cero, el automorfismo permuta los nueve vecinos y eso determina la imagen de cualquier punto por sus distancias a ellos y al origen. Al tener orden dos, intercambia $q$ pares disjuntos, $1\le q\le4$.

Fijemos una pareja. En una proporción $2^{1-q}$ de sus 128 cuadrados, los bits de todas las demás parejas son iguales dentro de cada pareja. El cuadrado queda invariante por reflexión en una diagonal. Sus lados se intercambian dos a dos, así que tiene a lo sumo dos elegidos. Para $q=1,2$ salen a lo sumo $384-128\cdot2^{1-q}\le320$ aristas entre las dos direcciones. Se necesitan al menos 338.

Para $q=3,4$ hay $2^{9-q}$ vértices fijos. En cada pareja un vértice fijo y el obtenido cambiando los dos bits son los extremos de una diagonal. Entre ambos usan como máximo dos aristas en esas direcciones, por el mismo argumento. La contribución media al grado en puntos fijos es a lo sumo $q$ por las direcciones emparejadas. Para $q=3$ las libres forman cubos de dimensión tres, con a lo sumo nueve aristas por cubo por el recuento de cuadrados. Por tanto

$$P\ge64(6-3-18/8)=48,$$

imposible. Con $q=4$ hay una dirección libre y $P\ge32(6-4-1)=32$, de modo que $m=1533$.

En el último caso las únicas aristas fijas son las dieciséis que unen los puntos fijos en la dirección libre. Una arista con extremos intercambiados sería imposible porque la permutación conserva la paridad. Por tanto hay un número impar de aristas elegidas entre esas dieciséis. Falta como mínimo una y los puntos fijos tienen suma de $y$ al menos 34. En ambos extremos de una de las ausencias el grado es par. Para un entero $y$ se tiene $y^2\ge2y-1$, con mejora de una unidad si es par. Así, escribiendo $S$ para la suma de $y$ en los puntos fijos,

$$V\ge(2S-32+2)+(S-6)\ge66,$$

en contra de $V<66$. En el segundo paréntesis se ha usado $y^2\ge-y$ fuera de los puntos fijos.

## 3. Traslaciones cortas

Una traslación de peso dos intercambia lados opuestos en cada cuadrado de esas dos direcciones. Da a lo sumo 256 aristas entre las dos.

Si cambia un solo bit, las dos caras son idénticas. Sean $p$ los puentes. Las $256-p$ posiciones sin puente cubren todas las aristas de una cara, pues dos puentes sobre una arista completarían un cuadrado. En los dos extremos de las posiciones sin puente la suma de $y$ es por tanto a lo sumo

$$12(256-p)-(m-p)=3072-m-11p\le-320.$$

Su valor absoluto supera incluso la cota para $V$.

## 4. Giro de siete direcciones

Las aristas fijas son las de dos cuadrados en las dos coordenadas libres, correspondientes a los siete bits iguales a cero o a uno. Como no puede haber más de seis elegidas entre ambos y las demás van en órbitas de siete, hay cero aristas fijas elegidas con 1533 y una con 1534.

Con 1534 las dos direcciones libres necesitan al menos 170 aristas cada una. Una cuenta es múltiplo de siete y la otra congruente con uno. Eso exige al menos $175+176$ aristas. Con las otras siete direcciones se necesitan al menos $351+7\cdot170>1534$. Queda $m=1533$.

Los ocho puntos fijos tienen grado cero o siete por la simetría. Dos ceros consumirían $72$ de norma, de modo que al menos uno de los dos cuadrados vacíos fijos tiene todas sus esquinas de grado siete. Llamemos $b$ al número de tales cuadrados, uno o dos.

**Los vecinos de un cuadrado de este tipo.** Cada esquina tiene siete vecinos en las direcciones del giro. En la copia de $Q_7$ con los dos bits libres fijados, estos siete vecinos tienen el mismo grado. Entre sus aristas solo hay siete hacia la esquina y a lo sumo una hacia cada una de las 21 parejas de bits. Su grado en $Q_7$ es a lo sumo cuatro. Los 28 vecinos de las cuatro esquinas forman además siete cuadrados disjuntos en las direcciones libres, con a lo sumo tres aristas por cuadrado. Aportan al menos

$$28(6-4)-2\cdot7\cdot3=14$$

a la suma de $y$. Los dos conjuntos de vecinos son disjuntos. Si $b=2$, se tiene $P\ge28$ y $V\ge50$. Si $b=1$, los ocho puntos fijos consumen $36+7=43$ de norma y suman $-1$ en $y$. Quedan siete unidades de suma fuera de ellos, con al menos catorce positivas, de modo que $V\ge43+28-7=64$.

**Excedente de cada cuadrado.** En el [reparto de grados](grados.md#1-qué-se-reparte) se dispone de $O+2U/3$ para cubrir los $Z$ cuadrados vacíos, con $D=Z-O=(V-18)/2$ y $U=12+D$. El margen es

$$O+2U/3-Z=8-D/3.$$

En cada uno de los $b$ cuadrados las cuatro esquinas solo tienen ausentes sus dos lados en el cuadrado. Por tanto cada lado tiene multiplicidad uno. Para cada dirección del giro están los cuatro enlaces hacia el cuadrado trasladado. Algún lado trasladado falta, y con el lado original produce un cuadrado de tipo $O$. Cada una de esas siete incidencias deja al menos $4/9$ íntegramente en el cuadrado vacío. Ninguno de sus lados es especial, por lo que [las transferencias](grados.md#3-sumar-sin-gastar-dos-veces-un-excedente) no usan su excedente. Se necesitan al menos $b(7\cdot4/9-1)=19b/9$ unidades de margen.

Con $b=2$ se tiene $D\ge16$, luego el margen es a lo sumo $8/3<38/9$. Con $b=1$ se tiene $D\ge23$, luego queda a lo sumo $1/3<19/9$. Las dos alternativas son imposibles.

[Revisión y control de las órbitas](../review/2026-12-19-simetrias-fijas.md).

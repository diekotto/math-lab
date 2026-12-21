# A5 · Realizar una ganadora sin exigir todas las tablas

[Escalas separadas](escalas.md) · [Obstrucción por subgrupos](subgrupos.md) · [Criterio de parada](decision.md)

Para A5 basta que **una** tabla ganadora tenga un representante. Aquí reducimos el problema de una tabla individual a consultas aritméticas sobre una sola diferencia cada vez, bajo la hipótesis de frecuencia de [escalas](escalas.md#1-resultado). Un rechazo con todas sus consultas justificadas descarta la tabla **sin** esa hipótesis.

Escribimos $d_p=\operatorname{ord}_{p^2}(2)$, $L(b)=\operatorname{mcm}\{d_p:d_p\mid b\}$ con valor 1 para el conjunto vacío, y

$$
G_m=\{\ell\ \text{primo}:L(m\ell)=L(m)\},\qquad
\theta=\inf_{m\ge1}\limsup_X |G_m\cap[1,X]|/\pi(X).
$$

$L(b)$ se calcula en tiempo finito examinando los primos con $p^2\mid 2^b-1$. Las etiquetas de una tabla $P$ de tamaño $k$ tienen datos $g_e$ por pareja $e$ de [A2](digitos.md#4-qué-módulos-pueden-juntar-etiquetas). Solo pedimos $L(|a_j-a_i|)=L(g_e)$. Así se admite un representante aunque no todas las diferencias sean múltiplos de sus $g_e$.

## 1. Qué información exterior se necesita

Sea $h$ un entero positivo y $H$ un subgrupo de las unidades módulo $h$. Escribimos $C=(\mathbb Z/h\mathbb Z)^\times/H$, $d=|C|$, $[u]$ para la clase en $C$. Para $h=1$ usamos el grupo trivial. Admitimos la siguiente consulta sobre $b\ge1$, una clase $c\in C$ y un conjunto finito $F$ de primos que incluye los divisores de $bh$.

> ¿Existe un entero positivo $n$ con a lo sumo $d-1$ factores primos contados con multiplicidad, todos fuera de $F$, tal que $[n]=c$ y $L(bn)=L(b)$?

En la clase neutra basta $n=1$. Si la respuesta es afirmativa se puede buscar un testigo por enumeración. Una respuesta negativa exige descartar **todos** los productos indicados, sin límite de tamaño para los primos. No se presupone que sepamos responder siempre.

**Teorema.** Si $\theta>0$ se puede elegir un mismo par $h,H$ con $d\le 1/\theta$ para todos los tamaños. Dada una tabla, su realización se decide con una cantidad de consultas de ese tipo acotada en función de $k,h,d$. Si $\theta>1/3$ solo se necesitan consultas sobre un primo. El resultado permite subgrupos propios y tablas que no se pueden realizar.

No es preciso conocer ese par para reconocer una imposibilidad, si se dispone de las respuestas. Se pueden probar todos los $h,H$ y buscar en paralelo un representante entero. Para cualquier par, el rechazo es concluyente. Para un par adecuado, la aceptación también lo es. Si $\theta>0$ alguno de los dos procesos concluye. En particular, si $\theta>1/3$ basta ensayar los pares de índice a lo sumo dos. La realización de una sola tabla no resuelve la [comparación entre máximos](decision.md).

## 2. Un grupo finito común

Para cada módulo $a$, sea $S_a$ el conjunto de clases reducidas que contienen infinitos primos de $G_m$ para **cada** $m$ fijo. Es la intersección decreciente de los conjuntos análogos para $m=n!$. En efecto, $G_{m'}\subseteq G_m$ salvo finitas excepciones si $m\mid m'$, por [escalas, sección 2](escalas.md#2-un-suministro-común-de-primos). La intersección se estabiliza por finitud. Si $a\mid a'$, la proyección de $S_{a'}$ es $S_a$, por la misma estabilización y el principio del palomar en las fibras.

Sea $H_a$ el grupo generado por $S_a$. Por el teorema de los números primos en progresiones, $|S_a|\ge\theta\varphi(a)$. Los índices de los $H_a$ crecen débilmente al pasar a múltiplos y están acotados por $1/\theta$ si $\theta>0$. Elegimos $h$ con índice máximo y $H=H_h$. Para todo múltiplo $a$ de $h$, $H_a$ es la preimagen completa de $H$. No se afirma que la elección de $h$ sea única ni efectiva.

## 3. Datos locales suficientes

Fijemos un orden de las etiquetas y orientemos cada pareja $e=ij$ de la primera a la última. Sea $Q=\max(k,h)$. Consideremos números $b_e$ tales que $L(b_e)=L(g_e)$ y enteros $s_i$ que cumplan

$$
v_q(s_j-s_i)=v_q(b_e)
\quad(q\le Q\text{ primo o } q\mid \textstyle\prod_f b_f),\qquad
[(s_j-s_i)/b_e]=1\quad\text{en } C.
\tag{1}
$$

Aquí y en adelante la condición de valuaciones se impone solo en primos. El cociente es entero y unidad módulo $h$. El orden se refiere a los exponentes finales. Los $s_i$ pueden trasladarse por múltiplos del módulo común.

**Necesidad para todo $h,H$.** Si ya hay lista, tomamos su orden, $s_i=a_i$ y $b_e=a_j-a_i$.

**Suficiencia si $\theta>0$ y el par es el de la sección 2.** Usamos la franja de convolución (4) de [escalas](escalas.md#3-obtener-una-franja-ancha-y-corregir-las-clases). Si allí aparece el módulo $h_0$, tomamos $a=\operatorname{mcm}(h,h_0)$. Extendemos las congruencias de los $s_i$ para que los cocientes sean unidades también módulo $a$. En las bases nuevas, mayores que $k$ y ajenas a todos los $b_e$, elegimos etiquetas distintas. En las anteriores basta mantener los residuos con la precisión adicional $v_q(a)$. Las clases de los cocientes módulo $a$ pertenecen a $H_a$ por (1).

Cada una de esas clases se escribe como producto finito de clases de $S_a$, pues en un grupo finito las inversas son potencias. Multiplicamos cada $b_e$ por primos nuevos de esas clases, uno a uno. En cada paso tomamos un primo de $G_m$ con $m$ múltiplo del producto acumulado de todos los $b_e$ y mayor que los primos reservados. Lo tomamos mayor que $m,a,k$ y que cualquier primo ya usado. Esto conserva $L(b_e)$ por la sección 2 de escalas. En la base de cada primo nuevo solo hacemos coincidir a los extremos de su arista en el primer dígito. Las clases normalizadas quedan en 1 módulo $a$, en particular módulo $h_0$.

Ya se tienen exactamente los datos de las [secciones 4 a 7 de escalas](escalas.md#4-las-cajas-y-los-pesos). La prueba da representantes, incluso $\gg_P X^k/(\log X)^{\binom{k}{2}}$ en cajas arbitrariamente grandes para los datos fijados. La hipótesis de que las clases generen todas las unidades se usaba solo en el paso de corrección que acabamos de reemplazar.

## 4. Cuánto hay que retener de los primos pequeños

Fijemos $k\ge2$ y $s=\binom k2$. En (1) las valuaciones de $b_e$ en cada $q\le Q$ pueden acotarse por

$$
v_q(M_k)+k\big( \max(1,v_q(h))+d\big),
\tag{2}
$$

donde $M_k$ es el entero de A2. Solo reduciremos $b_e$ a divisores que sigan siendo múltiplos de $L(g_e)$. Esto conserva $L(b_e)$, pues $L(g_e)\mid b'_e\mid b_e$ implica $L(g_e)\mid L(b'_e)\mid L(b_e)$.

En base $q$ las palabras de dígitos de los $s_i$ se leen desde las unidades. El primer índice de discrepancia de cada pareja es $t=v_q(b_e)$, empezando en 0. Hay como máximo $k-1$ índices distintos, pues en cada uno aumenta el número de grupos. Para cada $t$ marcamos desde $t$ hasta $t+\max(1,v_q(h))-1$, ambos incluidos. Si se supera (2), entre $v_q(M_k)$ incluido y el mayor índice de discrepancia excluido quedan $d$ posiciones consecutivas sin marcar. En efecto hay a lo sumo $k$ intervalos libres y a lo sumo $(k-1)\max(1,v_q(h))$ posiciones marcadas.

Borramos esas $d$ posiciones en todas las palabras. Las parejas que se separaban después reducen $t$ en $d$ y dividimos su $b_e$ por $q^d$. Nunca bajan de $v_q(M_k)$, que basta para la divisibilidad por $L(g_e)$. Las otras no cambian de profundidad. En la coordenada $q$ del módulo $h$ se conservan los primeros $v_q(h)$ dígitos de la diferencia dividida por $q^t$, porque se marcaron en ambos extremos. En las otras coordenadas se multiplica el cociente, cuando cambia, por $q^d$. El cambio combinado pertenece a $H$. Es la potencia $d$ de la unidad que vale 1 en la coordenada $q$ y $q$ en las demás. Repetimos y combinamos por el teorema chino.

## 5. Cuántos niveles grandes pueden ser necesarios

Para un primo $q>Q$ que figura en algún $b_e$, cada nivel $1\le t\le\max_e v_q(b_e)$ da el vector de $C^s$ con componente $[q]$ si $q^t\mid b_e$ y 1 si no. Si hay al menos $d^s$ niveles, sumando todos los primos grandes, existe una subsucesión no vacía de producto neutro por repetición entre los productos iniciales. Quitamos esos niveles y los correspondientes factores de los $b_e$.

Para un $q$ dado, las particiones de las etiquetas en los niveles conservados siguen anidadas. Se realizan de nuevo en esa base porque hay menos de $q$ etiquetas. En cada grupo se asigna un dígito distinto a cada hijo y se separan en el siguiente nivel las etiquetas aún juntas al final. Para $q$ sin niveles se usan dígitos distintos. No se necesita conservar residuos concretos en esas bases porque $q\nmid h$. Las clases normalizadas de (1) se conservan por el producto neutro. No se toca ningún factor de los $L(g_e)$, que dividen a $M_k$.

Queda una solución con a lo sumo $D=d^s-1$ niveles grandes. Para **una sola arista**, el mismo argumento en $C$ permite reducir cualquier corrector $n$ de clase dada a un divisor con a lo sumo $d-1$ factores y la misma clase. Si $L(bn)=L(b)$, la reducción conserva esta igualdad.

**Mejora cuando $d$ es primo.** Basta $D=s(d-1)$. Identificamos $C^s$ con el espacio vectorial sobre $\mathbb F_d$. En el anillo $\mathbb F_d[X_1,\ldots,X_s]/(X_1^d-1,\ldots,X_s^d-1)$, cada factor $1-X^v$ pertenece al ideal generado por los $X_i-1$. El producto de más de $s(d-1)$ factores es cero, pues $(X_i-1)^d=0$ para cada $i$. Si no hay subsucesión no vacía de suma cero, el coeficiente constante tras reducir los exponentes módulo $d$ es 1, contradicción. En particular para un carácter cuadrático hay que conservar como máximo un nivel por pareja **en total**, sin imponer que cada pareja solo participe en un nivel.

## 6. Búsqueda condicional de profundidad acotada

Enumeramos los órdenes de las etiquetas y los datos de las bases $q\le Q$ hasta (2), reteniendo además $v_q(h)+1$ dígitos para las unidades. Los $b_e$ iniciales son sus partes en esas bases. Exigimos $L(b_e)=L(g_e)$, condición que se mantiene al quitar todos los factores grandes de una solución. Para cada arista guardamos la clase todavía necesaria $c_e=[(s_j-s_i)/b_e]$, calculable en las coordenadas de $h$. Empezamos con presupuesto $D$ y $F$ el conjunto de primos hasta $Q$.

Cuando incorporamos un primo nuevo $q$ a $F$, elegimos una cadena de particiones para sus niveles, con alguna coincidencia en cada nivel y con coste igual al número de niveles. Multiplicamos cada $b_e$ por $q$ una vez por cada nivel en que coinciden sus extremos. Actualizamos $c_e$ dividiendo por las mismas clases de $q$. Rechazamos si cambia algún $L(b_e)$. El estado se realiza en las bases escogidas por el teorema chino. La compatibilidad entre aristas solo requiere atención si comparten un primo futuro.

- Si todo $c_e=1$, aceptamos. Si hace falta algún cambio y se agotó el presupuesto, cerramos esa rama.
- En otro caso, para cada arista con $c_e\ne1$ pedimos hasta $R=(s-1)(d-1)+1$ correctores de la sección 1 con soportes primos disjuntos **para esa arista**. Tras cada éxito se prohíben temporalmente sus factores para la siguiente consulta de esa arista, además de $F$.
- Si todas consiguen $R$, se puede elegir un corrector por arista sin compartir ningún primo entre aristas. Al elegir el siguiente hay a lo sumo $(s-1)(d-1)$ primos ya usados y cada uno toca a lo sumo una de sus opciones. En cada base nueva basta imponer la valuación elegida en esa única pareja y separar las demás etiquetas. Así se cumple (1). Aceptamos. Esta construcción directa no necesita el presupuesto, que se usa solo para acotar la recursión.
- Si alguna arista se detiene antes de $R$, el conjunto $J$ de factores de las respuestas obtenidas para ella tiene a lo sumo $(R-1)(d-1)$ primos. **Toda** continuación válida tiene que usar para esa arista al menos un primo de $J$. En efecto, su producto futuro se podría reducir a un divisor de la misma clase con a lo sumo $d-1$ factores. Si evitase $J$ habría contradicho la última respuesta negativa. Si $J$ está vacío cerramos la rama. En otro caso ramificamos sobre $q\in J$ y todas sus posibles cadenas de particiones hasta el presupuesto restante, exigiendo que la arista indicada aparezca. Restamos el coste y continuamos.

En cada ramificación la profundidad restante decrece. El número de hijos está acotado en función de $k,d$ porque las cadenas tienen longitud acotada y usan particiones de $k$ etiquetas. No hace falta acotar el tamaño de los primos devueltos. Toda aceptación produce datos de (1). Si había una solución, las secciones 4 y 5 permiten fijar una comprimida de antemano. Siempre hay una rama que sigue sus niveles o una aceptación anterior. Esto prueba el teorema.

**Balance.** Cuando $d=2$, la única pregunta exterior no trivial es si existe un primo de $G_b$ fuera de un conjunto finito, en la clase no neutra de un carácter cuadrático fijo. La reducción distingue las limitaciones de compatibilidad de las aristas de las afirmaciones sobre índices de Mersenne. Ni la frecuencia $\theta>0$ ni la respuesta efectiva a esas consultas se deducen de la reducción.

## 7. Control de los factores compartidos

El [experimento](../experiments/compatibilidad.py) toma un prefijo ya fijado y restringe las consultas a un conjunto finito de primos y periodos. Con $h=3$, $H=\{1\}$, las clases son los signos módulo 3. Fijemos las bases 2 y 3 y permitamos inicialmente solo el primo 5 fuera del prefijo. Ordenamos las parejas como $01,02,12$.

- Con $s=(0,5,17)$ las partes del prefijo son $(1,1,12)$ y faltan las clases $(-,-,+)$. El 5 tiene que dividir las dos primeras diferencias, luego también la tercera. Pero $20\mid 12\cdot5$ y $20\nmid12$. No hay extensión con ese único primo. Si admitimos también 11, los datos $(5,11,12)$ sí funcionan.
- Con $s=(0,5,35)$ las partes son $(1,1,6)$ y faltan $(-,-,-)$. Se puede usar 5 en las tres aristas y obtener $(5,5,30)$. Exigir correctores disjuntos sin ramificar perdería esta solución.

Se comprueban los periodos de los primos impares hasta 23. Los argumentos anteriores para los prefijos y las extensiones indicadas se mantienen al comprobar todos los periodos, porque los valores de $b_e$ no superan 60 y se dispone del [control hasta 109](../lean/Erdos11/Cola109.lean).

En [133 ensayos de tres etiquetas](../experiments/test_compatibilidad.py) con grupos cociente de orden 2 y 3 se compara con todas las valuaciones relevantes de cada primo admitido. En tres diferencias las valuaciones son una permutación de $(a,a,a+t)$. Se pueden reducir por separado $a,t$ módulo $d$ porque esto mantiene la clase y la compatibilidad y solo quita factores. El resultado del experimento se limita al prefijo y los primos indicados. Una respuesta negativa en ese dominio no demuestra que la tabla carezca de representante.

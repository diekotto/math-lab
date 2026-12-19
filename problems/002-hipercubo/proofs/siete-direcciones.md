# Siete direcciones si los cuadrados vacíos no predominan

**Teorema.** En un subgrafo de $Q_9$ sin cuadrados completos con 1533 aristas, si el número $Z$ de cuadrados vacíos no supera al número $O$ de cuadrados de dos lados opuestos, los cuadrados pares usan al menos siete direcciones. En particular se permiten todos los de dos lados contiguos. La [cota sin esta hipótesis](cinco.md) es seis.

Esta prueba asistida por ordenador usa el máximo de [682 en dimensión ocho](../literature.md#pregunta-y-cotas). La parte finita trabaja sobre columnas de ocho puntos y no recorre grafos de 512 vértices. Se puede reproducir con [wedge.py](../paper/wedge.py).

## 1. Tres direcciones inactivas

Supongamos que en tres direcciones todos los cuadrados que las usan son impares. Escribamos $Q_9=Q_6\times Q_3$, con esas tres direcciones en vertical. Sean $y=6-d$, $V=\sum y^2$. Por la [identidad de grados](grados.md), $V=18+2Z-2O\le18$ y la suma de $y$ en cada paridad es tres. Por tanto hay a lo sumo seis unidades negativas, pues $\sum|y|\le18$.

Para cada dirección vertical $i$ sean $b_i$ el indicador de puentes, $p_i$ su tamaño y $J_i$ el conjunto de parejas con suma impar en $y$. Por [proyecciones binarias](proyecciones.md#1-proyectar-los-grados-sobre-ocho-bits), $J_i=K_8 b_i$ módulo dos, con $K_n$ la adyacencia ordinaria de $Q_n$. Todos los recuentos por dirección son impares. Al sumar los signos sobre los extremos de puentes presentes y ausentes como en el argumento de (2) de esa prueba obtenemos

$$\sum_{b_i=0} y=515-3p_i,\qquad
\sum_{x\in F}y_x\ge172-p_i,\qquad p_i\in\{169,171,173\}.\tag{1}$$

Aquí $F$ es cualquiera de las caras perpendiculares a $i$. La cota inferior de $p_i$ usa las dos caras y la superior las seis unidades negativas.

Cada $J_i$ es no vacío y ocupa solo una paridad de $Q_8$. En efecto $p_i$ impar excluye que $b_i$ pertenezca al núcleo, de peso múltiplo de cuatro. Si las dos partes de $J_i$ fuesen no vacías, la suma de un número impar de columnas de $K_8$ necesitaría al menos ocho puntos y la de un número par al menos doce por el [lema binario](proyecciones.md#2-un-cálculo-binario). Solo hay dieciocho disponibles.

Trasladamos para que los tres $J_i$ estén en paridad impar. Se pueden invertir las paridades de las otras dos proyecciones cambiando un bit vertical, y las tres cambiando uno horizontal. Llamemos $B_i$ a las posiciones de paridad **par** tras olvidar $i$, incluyendo los dos extremos. Si $t$ cuenta los puentes elegidos en la parte impar de la proyección, $4\mid t$ porque su indicador está en el núcleo de $K_8$. Además

$$\sum_{B_i}y=2t-p_i+3\equiv3-p_i\pmod8.\tag{2}$$

Para verlo, en una posición de puente elegido la mitad de la suma de signos interiores sobre sus dos extremos vale $2-y_0-y_1$. En una de puente ausente vale $4-y_0-y_1$. La suma de la primera expresión sobre los puentes elegidos de paridad par coincide con la de la segunda sobre las ausencias de paridad impar. Solo sobreviven los enlaces entre ambos grupos. Esto da (2) al usar (1).

## 2. Dónde puede ser impar el grado

En cada columna, señalemos los vértices con $y$ impar. Se numeran de 0 a 7 por sus tres bits y se agrupan en niveles por peso. En toda pareja que proyecta en paridad par, o se señalan ambos o ninguno. En una columna de paridad horizontal par esto iguala las marcas de los niveles 0 y 1, y las de 2 y 3. En una impar iguala todos los vértices de niveles 1 y 2, que forman un ciclo de seis. Sean

- $U$ las columnas pares donde difieren las dos marcas de grupo.
- $A,C$ las columnas impares donde la marca del extremo 0, respectivamente 7, difiere de la común en los seis vértices centrales.

En una proyección $J_i$ las posiciones de los dos bits verticales restantes son $01,10$ sobre $U$, $00$ sobre $A$ y $11$ sobre $C$. La ecuación $K_8 J_i=0$ da

$$K_6 A=K_6 C=0,\qquad A\triangle C=K_6 U$$

sobre indicadores binarios. Cada conjunto del núcleo de $K_6$ tiene tamaño par, sumando sobre una cara de cinco bits. Por (1) y la identidad $\sum_F y=1536-2|E(F)|-p_i$, en una cara de bit vertical uno el número de marcas es impar. Módulo dos vale $|U|+|C|$. Así $|U|$ es impar.

Tenemos $4|U|+|A|+|C|\le18$. Si $|U|=3$, la suma binaria de tres vecindarios de $Q_6$ tiene al menos diez puntos. En efecto su peso es $18-4P+4T$, donde $P$ cuenta las parejas a distancia dos y $T$ los vecinos comunes a los tres. Si $P=3$ hay un vecino común. Por tanto $|U|=1$. Trasladamos esa columna al origen y, si hace falta, complementamos los tres bits verticales para marcar allí exactamente $0,1,2,4$. Esta última operación no cambia la paridad de ninguna de las tres proyecciones.

La diferencia simétrica de $A,C$ son las seis columnas vecinas del origen. Si ambos conjuntos son no vacíos cada uno tiene al menos seis puntos por el mismo argumento de [vecinos únicos](compensacion.md#2-vecinos-únicos-de-un-conjunto-de-una-paridad) en dimensión seis. La igualdad exige un vecindario. En efecto una separación en dos grupos de al menos dos mejoraría la cota de cero vecinos únicos en al menos cuatro, y con soportes disjuntos se necesitan seis vectores unidad. Dos vecindarios distintos no se cortan en tres sitios, por lo que $|A|+|C|$ no puede ser doce. Como la suma es par y hay además cuatro marcas en el origen, solo cabe catorce. Esto consume las dieciocho unidades de norma. Fuera del origen solo hay pesos en los extremos 0 y 7 de columnas impares.

Si uno de $A,C$ está vacío, el otro son las seis columnas vecinas. En todas ellas la configuración mínima es marcar un solo extremo común $e=0$ o $7$. Hay diez marcas contando el origen. Las únicas variaciones posibles son

1. Una columna adicional completa de ocho marcas.
2. En una de las seis columnas vecinas, marcar los otros siete puntos en lugar del extremo.
3. Mantener las diez marcas. Se parte de valores $\pm1$ en ellas y se permiten hasta dos correcciones de $\pm2$ en cualquier sitio.

La última opción cubre todos los valores enteros de norma admisible, incluido el caso de magnitud tres. En las otras opciones solo caben pesos unitarios en los puntos marcados.

## 3. Una identidad entre columnas

Sea $H$ la matriz simétrica de $Q_3$ con signo $(-1)^{\sum_{j<i}v_j}$ en la arista de dirección $i$ por $v$, y sea $T_{vv}=(-1)^{|v|}$ diagonal. Tenemos $H^2=3I$ y $HT=-TH$. Fijamos en cada columna $x$ signos $s_x\in\{\pm1\}^8$ que al multiplicar los extremos lleven los signos reales de las aristas verticales a $H$. Existen porque los cuadrados son impares y dos caminos se relacionan por intercambios de pasos y cancelaciones. Todos los cuadrados mixtos son también impares. Tras el mismo cambio de signos, el bloque entre dos columnas vecinas es entonces $R_{xz}T$ con $R_{xz}=\pm1$.

Sean $S,Y$ las matrices de columnas $s_x$ e $y_x\odot s_x$, donde $y_x$ es el vector de los ocho valores en la columna y el producto es componente a componente. Si $D=T(3I-H)$, la suma de signos $3-2y$ da

$$S R=D S-2T Y,\qquad D^2=6I,\qquad DT=3I+H=L.$$

Usamos subíndices $0,1$ para las paridades horizontales. Con $R_{01}$ el bloque de $R$ de pares a impares, multiplicar dos veces da

$$S_0(R_{01}R_{01}^{\mathsf T}-6I)S_0^{\mathsf T}
=-2LY_0 S_0^{\mathsf T}-2T Y_1 S_1^{\mathsf T}D^{\mathsf T}+4T Y_1Y_1^{\mathsf T}T.$$

El primer miembro y el último sumando son simétricos. Para $a\wedge b=ab^{\mathsf T}-ba^{\mathsf T}$ obtenemos

$$\sum_{x\ \mathrm{par}} L Y_x\wedge s_x+
\sum_{x\ \mathrm{impar}} T Y_x\wedge LT s_x=0.\tag{3}$$

No hay ninguna hipótesis de paridad en los cuadrados horizontales. En una columna impar un peso en $e$ solo afecta a la fila y la columna $e$ del segundo sumando.

## 4. La comprobación de ocho posiciones

Borramos de (3) las filas y columnas de los extremos libres en columnas impares. Si son ambos, solo queda la columna del origen. Si solo se borra $e$, se conservan el origen y las contribuciones adicionales del apartado 2. El [verificador](../paper/wedge.py) enumera los 16 signos posibles de los cuatro pesos del origen y los 128 vectores de signos verticales salvo inversión global. Para una columna adicional, prueba de igual manera todos sus pesos y signos. Para las correcciones de dos unidades permite signos verticales independientes incluso cuando caen en la misma columna. Si $e=0$ exige además que la suma de $y$ sobre la paridad global par sea tres. Los seis pesos básicos del extremo 0 en columnas impares no influyen en esa suma. Si $e=7$ se hace la prueba sin imponer dicha condición.

Se comprueban las entradas estrictamente superiores. Se empaquetan como enteros en base 128. Cada entrada de la suma tiene valor absoluto a lo sumo 36, por lo que una cancelación entre posiciones distintas es imposible. Para dos correcciones se comprueba si la suma de sus valores coincide con el opuesto de alguno de los valores del origen.

| Caso | Posibilidades tras (3) |
|---|---:|
| Ambos extremos libres | 0 |
| Ocho marcas en una columna adicional, de cualquier paridad | 0 |
| Siete marcas en una de las seis columnas | 0 |
| Correcciones, extremo 7 | 0 |
| Correcciones, extremo 0 | 11 parejas sin ordenar |

En la última fila las once parejas de correcciones, permitiendo una ausente, son las siguientes. Escribimos $(p,v,a)$ para sumar $a$ en la posición vertical $v$ de una columna de paridad $p$.

- $(0,0,+2)$ junto con una opción entre ninguna, la misma, $(1,0,\pm2)$ o $(0,j,\pm2)$ para $j\in\{1,2,4\}$.
- $(0,7,+2)$ junto con $(1,7,+2)$.

## 5. Descartar las once parejas

En el primer grupo elegimos una dirección vertical $i$ distinta de la dirección de $j$ si aparece ese término. Sea $a_i=\pm1$ el peso básico del vecino vertical del origen en dirección $i$. La suma sobre la paridad global par es tres, contando el origen y las correcciones en esa paridad. Aquí todas ellas se proyectan en paridad par al olvidar $i$. Además entra en $B_i$ el peso $a_i$ y ningún otro peso. Por (2) se tiene $3+a_i\equiv3-p_i\pmod8$. Entre las posibilidades de (1) solo sirven $a_i=-1$ y $p_i=169$. Pero la cara con bit $i$ igual a uno suma solo $-1$ y necesita al menos tres.

En la última pareja, el peso básico del origen vale uno. Para cada $i$ la suma en $B_i$ es de nuevo $3+a_i$ porque solo entra una de las correcciones. Luego los tres $a_i$ son negativos y los tres $p_i$ valen 169. De los seis vecinos horizontales del origen, cinco tienen peso uno y uno tiene peso menos uno por la suma en la paridad impar.

En cada proyección $J_i$ queda el vecindario del origen. Por tanto $b_i$ más el indicador del origen está en el núcleo de $K_8$ y su peso es múltiplo de cuatro. Como $p_i=169$, el puente del origen está elegido. Esto ocurre en las tres direcciones.

Hay diez unidades positivas. Según (1) las ausencias de cada dirección recogen una suma de ocho. El origen ya gasta una unidad positiva en un puente elegido. Por tanto se admite a lo sumo una unidad negativa en ausencias de cada dirección. En los tres cuadrados verticales por el origen, cada uno tiene exactamente un lado ausente entre los niveles uno y dos. Estos tres lados distintos parten de los tres vecinos negativos. Se agota así el margen de las tres direcciones y todos los vecinos horizontales de peso positivo deben carecer de los tres enlaces verticales.

El origen tiene grado cinco y usa dos direcciones horizontales. En cualquiera de los cinco enlaces horizontales hacia vecinos de peso positivo, los cuadrados mixtos tienen exactamente un lado vertical elegido. Los dos lados horizontales coinciden. En consecuencia cada vecino vertical del origen usa a lo sumo tres direcciones horizontales, contando la posible variación hacia el vecino de peso negativo. Su grado es a lo sumo seis. Debería ser siete. Esto termina la prueba.

[Revisión y prueba independiente del cálculo](../review/2026-12-19-siete-direcciones.md).

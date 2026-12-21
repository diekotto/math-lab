# A5 · Un algoritmo que certifica los óptimos del 1 al 37

[Casos 38 a 43](convexidad7.md) · [Objetivo](../rutas/optimos.md) · [Prueba de los cruces](cruces.md) · [Generador](../experiments/construye7.py) · [Certificado](../experiments/finalistas.py) · [Segundo cálculo y listas](../experiments/contraste37.py)

**Resultado asistido por ordenador.** Para cada $1\le k\le37$ el procedimiento de esta página produce, recibiendo solo $k$, una lista de $k$ exponentes positivos y distintos que maximiza la densidad relativa de éxito entre impares. Para los rivales **no hay cota de tamaño**. En cada uno de esos 37 casos, empatar equivale a tener el mismo histograma de eliminaciones por 9, 25 y 49 y no tener colisiones en ningún $p\ge11$.

Las listas consecutivas son óptimas en $1,\ldots,24$, en **30** y en **36**. En los demás tamaños de este intervalo se puede mejorar. El resultado hasta 24 ya figura en [Rakhmanov](https://erdosproblemaday.com/submission/xrfmpb). Los tamaños 25 y 26 tienen además [pruebas por casos y un verificador previo](../paper/fixed-exponents.md). La pauta observada después de 24 no se extrapola.

El algoritmo de esta página certifica un caso cuando se cumplen ciertas desigualdades enteras y se encuentra una realización. Puede fallar en cualquiera de las dos fases. Además, el corte en 7 tiene capacidad limitada. Por tanto **no prueba A5 para todo $k$**.

## 1. Qué se minimiza

Partimos de la [reducción a tres primos](../paper/fixed-exponents.md#1-sieve-and-direction-of-comparison). Se reemplazan los primos desde 11 por bloques individuales, lo que favorece a cualquier rival. La implementación usa $k<121$, para que sobre un residuo vacío incluso en 11. Sean $h_j$ los recuentos de los 11025 resultados que eliminan $j$ etiquetas y $F_i$ la probabilidad de que esos primos individuales eliminen $i$ etiquetas prefijadas. El coste que se quiere minimizar es

$$
L(h)=\sum_{j=0}^k h_j F_{k-j}.
$$

El fallo del modelo es $L(h)/11025$. Los $F_i$ son positivos. Usamos las [cotas racionales](comparador.md) $F_i/F_{i-1}\le u_i$ calculadas hasta 4000, con resto $1/4000$. Son decrecientes en sentido amplio por la [misma razón que en los cruces](cruces.md#1-separación-de-las-ganancias-marginales).

Las seis celdas del primo 3 son una matriz de dos filas por tres columnas con tamaños $d_s$. La fila la fija la paridad y la columna el residuo módulo 3. Cada bloque P de clases módulo 20 pertenece a una fila, con diez clases por fila. Cada bloque Q módulo 21 pertenece a una columna, con siete clases por columna. Se puede exigir que una línea de $n$ etiquetas use $\min(n,\text{capacidad})$ bloques no vacíos, separando etiquetas si es necesario. Cualquier reparto de estos bloques y de sus intersecciones compatible con las celdas se realiza **en el corte**, porque los residuos módulo 20 y 21 se combinan módulo 420 y fijan el residuo módulo 6.

Una división genuina mejora estrictamente el modelo, por el [argumento de las dos etiquetas](digitos.md#6-cuándo-se-alcanza-el-supremo). Se dispone de infinitos primos individuales y en cada uno sobra una salida. Esto sirve para los modelos abstractos y para las listas enteras. Una lista que alcance el mejor éxito relajado no puede necesitar ninguna división.

## 2. Tres límites para descartar rivales

Usamos como referencia $h^0$ la tabla de los $k$ consecutivos **en el modelo relajado**. Siempre es realizable en el corte, aunque pudiera necesitar divisiones. Basta conservar todos los óptimos de ese modelo. Ninguno cuesta más que $h^0$.

Sea $J$ el mayor índice no nulo de $h^0$ y $m=k-J$. Con los cocientes de A3 obtenemos una cota $C$ para $L(h^0)/F_m$. Mientras $m>0$ y $C u_m\ge1$, reemplazamos $C$ por $C u_m$, $m$ por $m-1$ y $J$ por $J+1$. Al terminar,

- no se pueden eliminar más de $J$ etiquetas en un solo resultado ganador, pues si $m>0$ una sola contribución de $F_{m-1}$ ya excede $L(h^0)$,
- hay a lo sumo $H=\lfloor C\rfloor$ resultados con $J$ eliminaciones.

Supongamos $m>0$. La unión de una celda y un bloque de cualquiera de las dos familias tiene tamaño a lo sumo $J-1$, pues si cubriera $J$ bastaría añadir una etiqueta exterior eligiendo el bloque de la otra familia que la contiene. Si ya cubriera más de $J$ la exclusión sería directa. Con tamaño $J-1$ quedan $m+1$ etiquetas. Si dos quedan en un mismo bloque de la otra familia se supera $J$. En otro caso se deben al menos $m+1$ resultados de tamaño $J$. Esto excluye la igualdad si $m+1>H$ o si $m+1>21$, el número máximo de bloques disponibles en cualquiera de las familias. Por tanto podemos imponer

$$
U=J-1-\mathbf 1_{\{m\ge21\ \text{o}\ C<m+1\}},\qquad
|C_s\cup b|\le U,\qquad d_s\le U-1 .
$$

La última cota resulta eligiendo un bloque que añada una etiqueta a la celda. Una celda que ya cubriera todo también violaría la cota. Para $m=0$ tomamos $U=k$ y permitimos celdas de tamaño $k$.

### Cuántos resultados debe pagar una línea

Fijamos una salida del 3 (celda $s$ o vacía) y un bloque $b$ de una línea de una familia. Hay tres salidas vacías adicionales en 3, además de las seis celdas con sus posibles ceros. Sea $a=J-|C_s\cup b|$. Para cada línea de la familia contraria, sea $z$ el número de etiquetas de esa línea fuera de la unión y $b_0$ su capacidad, 7 o 10.

- Si $z>a b_0$, algún bloque de esa línea excede el máximo permitido.
- De lo contrario hay al menos $\max(0,z-(a-1)b_0)$ salidas que alcanzan $J$. En efecto, en $b_0$ casillas cada una admite $a-1$ sin alcanzar $J$ y solo una más al alcanzarlo. Si $a=0$ se necesita $z=0$ y las $b_0$ salidas ya cuentan.

Se suman las cotas sobre líneas contrarias, bloques y salidas del 3. Para una familia fijada se cuentan ternas distintas. Para las demás líneas de esa misma familia se suma el coste mínimo posible. Si el total excede $H$, la opción elegida se descarta. Se repite en sentido inverso sin sumar las cotas de ambas familias entre sí. Las salidas vacías se reparten como en [A4](../paper/fixed-exponents.md#4-exhaustive-certificate), con 15 y 10 casillas para las filas y 35, 7 y 7 para las columnas. Cada línea dispone al menos de su capacidad, lo que basta para la cota inferior.

## 3. De las celdas a los costes de fila

Las funciones **layouts** y **profiles** de [A4](../experiments/global_check.py) reciben ahora las cotas de celda y unión. Se ordenan columnas y se identifica el intercambio de filas. En cada línea se eligen en orden con repeticiones los vectores de bloques no individuales, con coste de exceso $|b|-1$, hasta agotar $n-\min(n,\text{capacidad})$. Se completan las etiquetas restantes con bloques individuales y las salidas sobrantes con ceros. Todo perfil factible aparece al ordenar sus bloques. Las cotas de la sección 2 se aplican antes de emparejar.

Para cada elección de perfiles basta conservar el mínimo lexicográfico del histograma de eliminaciones, leyendo primero las mayores eliminaciones. El [teorema de los ciclos](cruces.md) justifica esto **solo con los perfiles fijados**. Si varios emparejamientos son óptimos, dan el mismo histograma. Escribimos $B=11026$ y codificamos $h$ por $\sum_jh_j B^j$. La suma de todos los recuentos es $11025$, luego no hay acarreos ni al sumar partes de un histograma.

Para un perfil de línea P sean $A_*=\sum_{p\in P} B^{|p|}$ y $A_s=\sum_{p\in P} B^{|p|-p_s}$. Usamos $Q_*,Q_s$ para las sumas análogas en una línea Q. Ignorando provisionalmente la intersección, el código de los pares de bloques de esas dos líneas es

$$
3A_* Q_*+\sum_s B^{d_s}A_sQ_s .
$$

Si el par de bloques se cruza en $t$ etiquetas de la celda común $c$, el término de $s=c$ ya es correcto. Para los otros ocho resultados se divide la contribución de ese par por $B^t$. Se hace la corrección con el transporte de coste mínimo. Es una división exacta. Los códigos parciales de celdas distintas se suman porque cada par de bloques pertenece a una sola pareja de líneas.

Fijadas **las mismas tres columnas** Q en ambas filas, los posibles códigos de la primera fila forman un conjunto $X$ y los de la segunda otro $Y$. Cada alternativa de fila usa un mismo perfil P en sus tres celdas. Todas las combinaciones $x+y$ con $x\in X$, $y\in Y$ son compatibles. El programa guarda un representante por código de fila.

## 4. Certificar sin recorrer el producto de las filas

El umbral entero es $V=\min(B,H+1) B^J$. Para cubrir los óptimos basta conservar los $x$ con $x+\min Y<V$ y los $y$ con $y+\min X<V$. Si $\min X+\min Y\ge V$ se descarta la elección de columnas. Cada código que queda tiene grado a lo sumo $J$. Algunas sumas de dos códigos conservados podrían exceder el umbral, lo que solo debilita las cotas. En todas, el grado sigue siendo a lo sumo $J$ por ausencia de acarreos.

Tomamos el mayor entero $t$ con $t u_{m+1}<1$. El denominador y el numerador se usan directamente para que la desigualdad sea estricta. Definimos

$$
T_i(h)=\sum_{j=i}^J t^{j-i}h_j,\qquad 0\le i\le J.
$$

Como $h_i=T_i-tT_{i+1}$, con $T_{J+1}=0$, queda

$$
L(h)= F_k T_0+\sum_{i=1}^{J}(F_{k-i}-tF_{k-i+1})T_i.
$$

Todos los coeficientes son positivos por la elección de $t$ y la monotonía de las cotas. Para cada $i$ y cada elección de columnas la menor suma de puntos es

$$
\min_{x\in X}T_i(x)+\min_{y\in Y}T_i(y),
$$

donde $T_i(x)$ se calcula con las cifras del código de fila. Se minimiza sobre columnas y disposiciones. Pueden elegirse perfiles diferentes para cada $i$.

Se propone como candidato el menor código completo $\min X+\min Y$ entre todas las elecciones. **Solo se acepta si alcanza todos los mínimos de puntos simultáneamente.** En ese caso es óptimo en el modelo relajado, porque se han conservado todos sus ganadores. La positividad obliga a que en todo empate coincidan los puntos y por inversión coincida el histograma. Una sola coordenada sin alcanzar deja este método sin conclusión.

## 5. Realización y control de la cola

Si las consecutivas tienen el histograma certificado se eligen directamente. En otro caso los bloques P y Q son vértices de un grafo bipartito, y cada etiqueta da una arista entre los bloques que la contienen. Se buscan valores en $[1,89]$.

1. Probar las permutaciones de las dos filas y tres columnas. En cada componente conexa asignar valores a las aristas, de modo que dos aristas usen el mismo residuo módulo 20 o 21 exactamente cuando comparten el vértice correspondiente. Dos aristas con los mismos extremos necesitarían una diferencia múltiplo de 420.
2. Registrar los residuos usados con un bit por clase y otro por componente. Para casar componentes solo importan esos bits. Elegir una opción por componente sin repetir residuos entre componentes. Si se usan todos los vértices de una familia, se exige también cubrir todas sus clases.
3. Volver a calcular las eliminaciones sobre los enteros producidos. Comprobar cada diferencia mediante la [división de prueba](comparador.md#cómo-se-acredita-una-cola-individual) y exigir igualdad de histograma.

La caja, el tope de 240000 nodos (30000 bastaban hasta 37) y la elección de un solo grafo afectan a la búsqueda. Ninguno limita los rivales ni puede justificar una respuesta negativa.

**Control independiente de la cola.** Para $1\le d\le109$, [Lean](../lean/Erdos11/Cola109.lean) verifica que $2^d-1$ divide a $105^4$ multiplicado por el producto de una lista de primos distintos. Puede haber factores auxiliares. Para cada uno de los 304 números $n$ se dan una base $b$ y la factorización completa de $n-1$ en números ya certificados. Se exige $b^{n-1}\equiv1\bmod n$ y, para cada factor primo $q$ de $n-1$, que $b^{(n-1)/q}-1$ sea coprimo con $n$. Así para cada divisor de $n$ mayor que uno el periodo es $n-1$, luego el divisor es al menos $n-1$ y necesariamente $n$. [La prueba general](../lean/Erdos11/Lucas.lean) hace esta deducción por aritmética de residuos. El producto no admite $p^2$ para $p\ge11$. El intervalo es máximo desde 1 porque $11^2\mid 2^{110}-1$.

## 6. Resultados y segunda verificación

El [segundo programa](../experiments/contraste37.py) toma listas fijas, calcula los residuos de $n$ y vuelve a resolver la comparación para $27\le k\le37$ con el método de [A4](../paper/fixed-exponents.md#4-exhaustive-certificate). Comparte la generación de disposiciones y perfiles con el primero. Para los cruces recorre las permutaciones de las casillas de cada celda. Usa $t=140$, una poda que omite las salidas vacías adicionales del 3 y los casos $a>2$, y agrupa todas las eliminaciones mayores que $J$ en $J+1$. Agruparlas solo abarata al rival.

Para justificar la poda de este contraste, $J$ es 9 en 27–29, 10 en 30–33 y 11 en 34–37. Cada testigo tiene grado a lo sumo $J$ y $k-J\ge17$. Así $L(h)/F_{k-J}\le T_0(h)/140^J<140$, pues $140u_i<1$ para $17\le i\le37$. Basta la parte entera de ese cociente como límite de resultados de grado $J$. Para los rivales agrupados en $J+1$ la comparación por puntos sigue teniendo pesos estrictamente positivos. El contraste verifica todas las coordenadas del mínimo, incluso la de $J+1$.

La tabla siguiente usa los límites **del primer programa** calculados a partir de las consecutivas. Se omiten ceros finales del histograma ganador. La última columna es la reducción relativa del fallo respecto de las consecutivas, redondeada a cuatro decimales a partir de los intervalos de A3. No se usa para la optimalidad.

| $k$ | $U$ | $J$ | $H$ | $t$ | $h_0,h_1,\ldots$ | Reducción |
|---:|---:|---:|---:|---:|---|---:|
| 27 | 8 | 9 | 36 | 158 | 420, 1356, 1230, 579, 843, 1932, 2810, 1464, 369, 22 | 33,5056 % |
| 28 | 8 | 9 | 67 | 167 | 420, 1254, 1251, 624, 702, 1440, 2998, 1710, 576, 50 | 20,8160 % |
| 29 | 8 | 9 | 116 | 176 | 420, 1152, 1278, 657, 456, 1278, 2898, 2012, 770, 104 | 6,8595 % |
| 30 | 8 | 10 | 1 | 176 | 420, 1050, 1311, 678, 216, 1200, 2672, 2342, 950, 186 | 0 % |
| 31 | 8 | 10 | 33 | 185 | 420, 936, 1386, 651, 282, 1038, 2140, 2567, 1174, 411, 20 | 34,9978 % |
| 32 | 8 | 10 | 92 | 194 | 420, 846, 1395, 684, 330, 840, 1704, 2670, 1518, 558, 60 | 32,3817 % |
| 33 | 8 | 10 | 167 | 204 | 420, 744, 1446, 669, 396, 676, 1315, 2716, 1726, 790, 127 | 21,9740 % |
| 34 | 9 | 11 | 1 | 204 | 420, 636, 1521, 624, 474, 480, 1030, 2632, 2036, 952, 220 | 13,7899 % |
| 35 | 9 | 11 | 1 | 213 | 420, 540, 1566, 603, 546, 248, 962, 2329, 2330, 1115, 366 | 4,0952 % |
| 36 | 9 | 11 | 2 | 222 | 420, 438, 1635, 552, 630, 0, 986, 1870, 2762, 1182, 550 | 0 % |
| 37 | 9 | 11 | 97 | 232 | 420, 330, 1728, 471, 726, 0, 816, 1536, 2746, 1390, 778, 84 | 10,1800 % |

Para reproducir el resultado sin introducir los testigos, desde el directorio de esta partida ejecutar

~~~bash
cd experiments
python3 -B - <<'PY'
from construye7 import buscar

for k in range(1, 38):
    print(k, buscar(k))
PY
~~~

El [guion de revisión](../review/verifica-a5.sh) incluye ambos recorridos, los controles de los perfiles, los histogramas de las once listas en Lean y los certificados de la cola. [Alcance de la verificación](../review/2026-12-21-a5.md).

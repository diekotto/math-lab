# Intervalos certificados para k = 3

Para cada $N$ en los dieciocho intervalos cerrados siguientes, $F(N+3)\le F(N)+1$. Son **569 valores** en total. No se supone optimalidad de ninguna de las reglas conocidas. [Lean](../lean/Erdos155.lean) comprueba el enunciado `ventanas` desde la definición por diferencias.

| $N$ | Marcas que caben en $N$ | Marcas que no caben en $N+3$ |
|---|---|---|
| 586 a 623 | 28 | 30 |
| 624 a 674 | 29 | 31 |
| 681 a 723 | 30 | 32 |
| 748 a 773 | 31 | 33 |
| 785 a 825 | 32 | 34 |
| 860 a 878 | 33 | 35 |
| 988 a 991 | 35 | 37 |
| 1006 a 1050 | 36 | 38 |
| 1100 a 1111 | 37 | 39 |
| 1147 a 1173 | 38 | 40 |
| 1283 a 1304 | 40 | 42 |
| 1306 a 1372 | 41 | 43 |
| 1398 a 1441 | 42 | 44 |
| 1508 a 1513 | 43 | 45 |
| 1704 a 1738 | 46 | 48 |
| 1805 a 1817 | 47 | 49 |
| 1888 a 1897 | 48 | 50 |
| 1959 a 1979 | 49 | 51 |
| 2374 a 2418 | 54 | 56 |

Las dos primeras filas forman un único intervalo. En general bastan $G(m-2)+1\le N$ y $N+3\le G(m)$, donde $G(i)=J_i-1$ es el diámetro óptimo. Para las cotas superiores de $G$ usamos [diecinueve reglas de la tabla de Rokicki y Dogon](../experiments/reglas.txt). Sus diámetros son los inicios de las filas menos uno. Las cotas inferiores salen de la siguiente combinación de desigualdades clásicas de sumas de distancias. [Atribución y otros resultados](../literature.md#longitudes-de-28-a-35-marcas).

## Cómo verificar los pesos

Fijemos $m$ posiciones distintas $a_0<\cdots<a_{m-1}$ de una regla. Una fila de [pesos.txt](../experiments/pesos.txt) consta de un peso positivo $w$ en decimal y $m$ cifras hexadecimales $c_i$ de izquierda a derecha. Indica los pares $(i,j)$ con $i<j\le i+c_i$. Si hay $s$ pares, sus diferencias son enteros positivos distintos. Por ello
$$
\sum_{(i,j)}(a_j-a_i)\ge s(s+1)/2.
$$
Para cada $m$ se multiplican las desigualdades por sus pesos y se suman. El coeficiente de cada marca interior se anula y los extremos dan $-D$ y $D$. Queda $D(a_{m-1}-a_0)\ge T$, con $T$ la suma ponderada de los números triangulares. Redondear hacia arriba es lícito porque la longitud es entera.

| $m$ | $T$ | $D$ | $G(m)\ge$ |
|---|---|---|---|
| 30 | 6841482 | 10864 | 630 |
| 31 | 434337 | 642 | 677 |
| 32 | 935271 | 1290 | 726 |
| 33 | 21020502 | 27116 | 776 |
| 34 | 15849646 | 19162 | 828 |
| 35 | 6333027 | 7190 | 881 |
| 37 | 7830427 | 7882 | 994 |
| 38 | 317837 | 302 | 1053 |
| 39 | 37792829 | 33950 | 1114 |
| 40 | 85380076 | 72620 | 1176 |
| 42 | 6220185 | 4762 | 1307 |
| 43 | 194969433 | 141882 | 1375 |
| 44 | 149851961 | 103786 | 1444 |
| 45 | 71776549 | 47368 | 1516 |
| 48 | 232399155 | 133530 | 1741 |
| 49 | 152577075 | 83878 | 1820 |
| 50 | 142628393 | 75090 | 1900 |
| 51 | 1404536733 | 708782 | 1982 |
| 56 | 3572963610 | 1476502 | 2420 |

El certificado de 30 es más débil que el 631 de Ada Folio. Se incluye para tener una única prueba local. Para encontrar las filas, [dual.py](../experiments/dual.py) minimiza la suma de huecos no negativos con simetría por reflexión. En cada iteración ordena las distancias fraccionarias y añade restricciones violadas para grupos de las menores distancias. Obtiene pesos del dual por aproximación racional. Cada grupo asimétrico encontrado se sustituye por él y su reflejo con la mitad de peso cada uno. En las reglas simétricas la contribución permanece igual. Al volver a todos los huecos, las cargas reflejadas son iguales y se comprueban directamente. La prueba vale para reglas asimétricas y es independiente de la búsqueda numérica.

## Las catorce distancias de los extremos

La última fila de la tabla de pesos se mejora en una unidad hasta $G(56)\ge2421$. En diámetro 2420 quedan $1476502\cdot2420-3572963610=171230$ unidades sobre los mínimos triangulares. Los pesos de las filas de 2, 6 y 14 pares son respectivamente 488251, 100960 y 92338. Escribamos $a_i,b_i$ para la posición de índice $i$ desde cada extremo, medida hacia dentro y empezando en cero.

La fila de dos pares suma $a_1+b_1$, por lo que debe valer 3. Por reflexión $a_1=1$, $b_1=2$. La de seis suma $2(a_2+b_2)$, al sumar las distancias de cada triángulo inicial. Al ser par y valer al menos 21 tiene que valer 22. Esto consume 100960 unidades. La fila de catorce debe sumar exactamente 105 y sus miembros deben ser $1,\ldots,14$. Entre ellos están las doce distancias de las primeras cuatro marcas de cada extremo.

Seis enteros positivos distintos que suman 22 son $1,2,3,4,5,7$. De ahí $a_2=4$ y $b_2=7$, pues hay que partir $3,4,5,7$ en una pareja de diferencia 1 y otra de diferencia 2. Entre los números de 1 a 7 solo queda el 6. Como $b_3\le14$, la diferencia $b_3-7$ es ese 6. Así $b_3=13$ y se usan el 11 y el 13. Ahora $a_3-4$ tiene que ser al menos 8. Para $a_3=12,13,14$ se repite el 11 o el 13 entre $a_3,a_3-1$. Contradicción.

La [prueba formal](../lean/Erdos155/Catorce.lean) vuelve a comprobar ambas orientaciones con las sumas de las tres filas. Para ver que toda distancia es como máximo 14, quita esa distancia y aplica la desigualdad triangular a las otras trece. El teorema `inf56` se combina con la regla de 54 marcas y diámetro 2373 para prolongar el intervalo hasta 2418. [El verificador entero](../experiments/intervalos.py) comprueba por separado la forma de las filas y las dos listas de cuatro marcas.

## La frontera de 585

El [teorema formal](../lean/Erdos155.lean) `frontera` dice que hay fallo en 585 si y solo si $G(28)=585$ y $G(29)=587$. En efecto, el índice final debe superar 28 porque $J_{28}\le586$, y no puede llegar a 30 porque $J_{30}\ge631$. Por tanto debe ser 29 y se aplica la caracterización del fallo. Si se acepta el resultado de distributed.net sobre 28, queda por decidir si cabe una regla de 29 marcas en diámetro 587. La de 28 publicada no admite el hueco requerido en el extremo opuesto, pero su sola optimalidad no descarta otras reglas óptimas.

## Reproducción

Desde la carpeta 005, con Python 3.15.3 y Lean 4.37.1,

```bash
python3 experiments/intervalos.py
cd lean
LEAN_NUM_THREADS=1 lake build
```

[El contraste exacto](../experiments/intervalos.py) comprueba las sumas no ordenadas con repetición de cada testigo y los coeficientes por marca. [Lean](../lean/Erdos155/Pesos.lean) descompone cada distancia en huecos y comprueba la carga máxima de cada corte, además de [comprobar las diferencias de las construcciones](../lean/Erdos155/Construccion.lean). La cota triangular se prueba por inducción quitando el máximo. El núcleo vuelve a evaluar los [números literales](../lean/Erdos155/Datos.lean). `python3 experiments/datos_lean.py` regenera este último archivo. El generador no puede introducir una premisa en el teorema por elegir mal un dato.

Opcionalmente, para reproducir la búsqueda con Python 3.13.18, NumPy 2.5.5 y SciPy 1.18.1 del entorno local, desde la carpeta 005,

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 ../../.venv/bin/python experiments/dual.py
```

Se probaron los diecinueve tamaños, con tope de 200 iteraciones por tamaño. La selección de restricciones y los pesos pueden depender de la versión del optimizador. Solo se aceptan las desigualdades verificadas exactamente.

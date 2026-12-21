# Intervalos certificados para k = 3

Para cada $N$ en los cinco intervalos cerrados siguientes, $F(N+3)\le F(N)+1$. Son **218 valores** en total. No se supone optimalidad de ninguna de las reglas conocidas. [Lean](../lean/Erdos155.lean) comprueba el enunciado `ventanas` desde la definición por diferencias.

| $N$ | Marcas que caben en $N$ | Marcas que no caben en $N+3$ |
|---|---|---|
| 586 a 623 | 28 | 30 |
| 624 a 674 | 29 | 31 |
| 681 a 723 | 30 | 32 |
| 748 a 773 | 31 | 33 |
| 785 a 825 | 32 | 34 |
| 860 a 878 | 33 | 35 |

Las dos primeras filas forman un único intervalo. En general bastan $G(m-2)+1\le N$ y $N+3\le G(m)$, donde $G(i)=J_i-1$ es el diámetro óptimo. Para las cotas superiores de $G$ usamos [seis reglas de la tabla de Rokicki y Dogon](../experiments/reglas.txt) de diámetros 585, 623, 680, 747, 784 y 859. Las cotas inferiores salen de la siguiente combinación de desigualdades clásicas de sumas de distancias. [Atribución y otros resultados](../literature.md#longitudes-de-28-a-35-marcas).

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

El certificado de 30 es más débil que el 631 de Ada Folio. Se incluye para tener una única prueba local. Para encontrar las filas, [dual.py](../experiments/dual.py) minimiza la suma de huecos positivos. En cada iteración ordena las distancias fraccionarias y añade restricciones violadas para grupos de las menores distancias. Obtiene pesos del dual por aproximación racional. La búsqueda numérica no forma parte de la prueba.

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

Se probaron los seis tamaños, con tope de 200 iteraciones por tamaño. La selección de restricciones y los pesos pueden depender de la versión del optimizador. Solo se aceptan las desigualdades verificadas exactamente.

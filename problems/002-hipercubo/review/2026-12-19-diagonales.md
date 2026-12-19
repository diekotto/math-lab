# Revisión de la partición en dos y siete direcciones

**Hipótesis.** En la [prueba de las diagonales](../proofs/diagonales.md) los cuadrados verticales y horizontales son impares. Uno mixto puede ser par si tiene dos lados contiguos. Permitir vacíos o lados opuestos conservaría la primera ecuación binaria y la cuenta por filas de (3), pero invalidaría la cancelación por columnas y el cálculo de las incidencias elegidas de la sección 4.

**Paridad.** Las dos verticales pueden tener recuentos impares. Solo se usan su suma par y la paridad común de las siete horizontales. Una pareja diagonal está en una única clase de paridad de nueve bits, aunque sus dos vértices estén en filas distintas.

**Separación.** En la ecuación (2) es necesario sumar también en los vecinos de cada grupo. La hipótesis de distancia tres garantiza que ninguno de estos vecinos esté junto a otro grupo. La prueba obtiene esa distancia antes de usar (2), a partir de las dos columnas de peso uno.

**Normalización.** Al expandir $(f-2y)^2$, para $f=5-2d_v$, se obtiene $f^2-8(fy-y^2)/2$. Por eso el sumando que se añade a $-48$ en (3) es $(f^2-1)/8$, sin factor dos. La conclusión es que la suma por diagonal es uno módulo tres. No se restringe la paridad de cada $q_{P,z}$.

## Control reproducible

Desde la carpeta del problema ejecutar `python3 -B paper/diagonals.py`. Se comprueba lo siguiente.

- Las diferencias de bolas de peso doce. Hay 448 parejas de centros a distancia uno y 1344 a distancia dos. El [control de proyecciones](../paper/projection.py) comprueba por separado la clasificación de los soportes pequeños en ocho dimensiones.
- Las distribuciones de una a tres parejas diagonales en grupos conexos. Se prueban 726 combinaciones antes de las desigualdades. No se exige siquiera que dos parejas de una misma columna compartan la elección de uno o tres lados.
- Las identidades de las columnas, las proyecciones binarias y las cuentas por fila y por diagonal en un ejemplo con 640 cuadrados pares. Los signos horizontales se alternan entre filas vecinas y el cuadrado vertical se varía invirtiendo en un vértice por columna.

El control es independiente del argumento que separa los dos grupos de peso uno. La exclusión de 1534 se demuestra a mano.

## La bola y el caso de 1533

Al revisar la cuenta por fila se corrigió un factor dos en la fórmula anterior a (3). La suma por diagonal y la comprobación de las filas ya usaban la normalización correcta. El ejemplo de 640 cuadrados pares comprueba también la igualdad exacta anterior a la reducción módulo seis.

Para reproducir el descarte de la bola desde la carpeta del problema basta un compilador C++20 y Python 3.10 o posterior.

```sh
set -eu
directorio=$(mktemp -d)
c++ -O3 -std=c++20 -Wall -Wextra -pedantic paper/ball.cpp -o "$directorio/ball"
"$directorio/ball"
python3 -B paper/ball.py
python3 -B paper/diagonals.py
```

**Dos órdenes de enumeración.** En C++ se ordenan a la vez las cinco filas y las siete columnas. Se obtienen 1 019 224 matrices, 9522 con dominios locales no vacíos y 77 745 perfiles con los balances. En Python se ordenan las cinco posiciones primero por peso y luego por su valor entero. Se toma el menor vector ordenado entre las permutaciones de bits. Para cada posición, en cada bloque de coordenadas idénticas en las anteriores, sus unos pueden ocupar los lugares de menor índice. Si no fuera así, el intercambio reduciría ese vector incluso tras volver a ordenar las posiciones. Las repeticiones son válidas.

El programa en Python descarta desde el principio las posiciones de norma dos sin vecino marcado. Sus dos valores no nulos serían $\pm1$ en una misma diagonal. Como sus grados verticales difieren en uno, la demanda de la última ecuación de (4) no se anula. Quedan 5377 distribuciones de norma y 54 131 perfiles con los balances. Se calcula $2q$ en lugar de $R$, se usan las ecuaciones de paridad y se comprueba (7) por recorrido directo de los enteros del intervalo. Ambos programas dan **cero**. Los órdenes de enumeración cuentan distintas repeticiones, por lo que las cifras intermedias no tienen por qué coincidir.

**Riesgo de descartar por exceso.** Los intervalos admiten todos los enteros entre sus extremos, incluidos algunos que nunca serían sumas de signos. Solo se comprueba la pertenencia de las sumas a los intervalos y el residuo exigido. Esto amplía el conjunto de candidatos. Los dos cálculos usan la misma reducción matemática, que sigue requiriendo revisión. No son verificaciones de Lean.

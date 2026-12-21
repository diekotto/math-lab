# Auditoría de los cinco tamaños de paleta

21 de diciembre de 2026 · H125 a H128 · [Resultado](../proofs/escalones.md) · [Reproducción](../experiments/README.md#los-cinco-escalones) · [Antecedentes](../literature.md#primeras-longitudes-que-obligan-a-ampliar-la-paleta).

## Encontrar el primer fallo

Con la marca `0102113032201321030` en los puntos 17 a 35 de 52, el enumerador por desigualdades con prioridad de grado terminó en 63 llamadas sin solución con siete colores. Se probó a reducir el intervalo y se buscaron otras palabras. El primer fallo acabó en 37 con 18 marcas. Una vez localizado el ejemplo, la [demostración a mano](../proofs/escalones.md#el-salto-a-ocho-en-37) solo necesita comparar seis sitios. Una revisión directa de las tablas comprobó las diferencias iguales, las posiciones, las cifras y la exclusión de los cuatro nombres en cada punto.

**Posible error de monotonía.** La búsqueda de las fronteras se organizó por la afirmación de que se puede completar hasta $N$ inclusive. Esta afirmación es monótona en $N$ por la propia cuantificación. La posibilidad de completar una marca concreta en un intervalo mayor requiere comprobar que la marca sigue siendo compatible. En los cuatro ejemplos de la cota inferior y en las 23 excepciones no hay ninguna terna monocroma.

**Cota inferior formal.** En [Escalones](../lean/Erdos160/Escalones.lean), la prueba de `inferior` asigna a cada hueco un color nuevo y distinto. En cada sitio del ensayo se prueban todos los nombres de la paleta. Una fila con menos de tres colores no se puede reparar al sustituir los nombres de huecos por colores definitivos. [Seis.fila](../lean/Erdos160/Seis.lean) demuestra este paso para cualquier cambio de nombres, incluso cuando identifica colores. Para el último ejemplo el orden de los lugares es 1, 8, 6, 3, 4 y 2. Lean verifica las filas citadas, la validez interna de la marca y la ausencia de ternas. La prueba es independiente de los dos enumeradores.

## Cota superior por dos verificadores

Se usan los cinco límites en [prescripciones.py](../experiments/prescripciones.py) y [contrastar-prescripciones.cpp](../experiments/contrastar-prescripciones.cpp). La construcción de los testigos se ejecutó en Python 3.13.18 y C++20. Las comprobaciones de las cinco paletas dieron estas sumas sobre los tamaños de intervalo de 1 a $N$.

| $N$ | $k$ | Internas | Compatibles | Casos finales | Testigos | Python en segundos | C++ en segundos |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 9 | 4 | 4464 | 4368 | 936 | 490 | 0,69 | 0,36 |
| 12 | 5 | 42 738 | 40 418 | 5307 | 2706 | 0,70 | 0,15 |
| 15 | 6 | 229 166 | 200 929 | 14 768 | 7457 | 0,76 | 0,15 |
| 36 | 7 | 13 650 069 | 6 089 172 | 136 095 | 68 316 | 2,31 | 0,35 |
| 79 | 8 | 199 372 714 | 80 591 619 | 644 419 | 322 932 | 34,95 | 2,28 |

C++ revisa por los extremos todas las combinaciones de palabra, paso y márgenes, incluidas las que Python omite al pasar directamente a un intervalo mayor. Los [controles para ocho colores](2026-12-21-prescripciones.md) detallan la diferencia de construcción. En cuatro se probaron además cinco archivos alterados. Faltaba una lista, sobraba una, se cambiaron tres marcas, se alargó una lista o se introdujo la etiqueta 4. Los dos verificadores rechazaron los cinco. Tras añadir el modo de comprobación de las excepciones, C++ devolvió de nuevo las cinco tablas completas, idénticas byte por byte.

## Las 23 excepciones

[Umbrales](../experiments/umbrales.py) genera las prescripciones compatibles de cada una de las cuatro longitudes a partir de las ternas. Exige que [el buscador](../experiments/desigualdades.cpp) devuelva una lista o el signo menos. En el primer caso se comprueban por separado paleta, marcas y filas. En el segundo, C++ prueba todas las posibilidades en los primeros ocho huecos o hasta agotar los lugares libres. En una rama solo se puede descartar una lista si alguna fila tiene menos de tres colores incluso contando cada hueco como nuevo. Que queden ramas al llegar al límite de ocho huecos es un fallo de la prueba. Se rechazó el signo menos para la primera prescripción de 10, que sí tenía solución.

El contraste de C++ recorre todas las prescripciones compatibles a ese tamaño calculando la prohibición por los extremos, sin ampliar las marcas. Al leer una negativa vuelve a construir la plantilla y la imprime solo tras demostrar la contradicción. La lista de negativas de ambos códigos coincide por contenido y orden con las [23 plantillas](../experiments/umbrales.txt). Se recorrieron 2739, 16 959, 44 523 y 297 234 clases en 19,22 s, incluidos compilación y contraste. El recuento y la unicidad son resultados asistidos por ordenador. El teorema `inferior` en Lean solo usa un ejemplo de cada tamaño.

SHA-256 de `umbrales.txt` · `ddbea5271b8ee42d2d69855669e9e386c0df021b04e166625c657802a2a1e1cf`.

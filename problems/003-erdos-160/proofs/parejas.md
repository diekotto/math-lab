# Dos colores prescritos en 79 posiciones

**Pregunta.** ¿Cuántas posiciones pueden compartir dos colores distintos entre 1 y 79 si cada progresión aritmética ordinaria de cuatro términos tiene al menos tres colores?

**Resultado asistido por ordenador.** Sin restringir la paleta el máximo es 32. Salvo inversión del intervalo e intercambio de los dos nombres, hay cuatro patrones de 32. En tres se necesitan y bastan ocho colores. En el restante se necesitan y bastan nueve. Con siete colores, el cálculo de esta página limita la suma a 30, como también se deduce del [resultado previo en 78](../literature.md#parejas-de-colores-y-prescripciones) borrando un extremo. La [exclusión posterior de la igualdad en 30](treinta.md) deja una suma entre 8 y 29. Los cálculos de 79 se hacen directamente.

## Compatibilidad y cobertura

Una prescripción es un par de conjuntos disjuntos $A,B$ de posiciones donde se ha fijado un color distinto para cada conjunto. Una posición libre puede usar cualquiera de los dos nombres. Para una fila $F$ de cuatro lugares son necesarias las tres condiciones

$$ |A\cap F|\le2,\qquad |B\cap F|\le2,\qquad F\not\subseteq A\cup B. $$

Son suficientes si se admiten tantos colores como se quiera. Damos un color nuevo y distinto a cada posición libre. Si hay una sola en la fila, las otras tres deben usar los dos nombres. Con dos libres aparece al menos un nombre prescrito, y con tres o cuatro ya hay tres colores nuevos.

La [clasificación de un color](clases.md) establece un máximo de 17 apariciones y excluye 17 con siete colores. En lo sucesivo $|A|\ge |B|$. El [recuento de parejas](../experiments/parejas.py) da los siguientes números de prescripciones compatibles. La inversión afecta a ambos conjuntos simultáneamente. Solo intercambiamos los conjuntos en la comparación cuando tienen el mismo tamaño.

| Longitud | Tamaño de $A$ | Tamaño de $B$ | Representantes | Admiten siete |
|---:|---:|---:|---:|---:|
| 78 | 17 | 14 | 8 | Control de recuento |
| 78 | 16 | 15 | 467 | Control de recuento |
| 79 | 17 | 15 | 0 | 0 |
| 79 | 16 | 16 | 4 | 0 |
| 79 | 17 | 14 | 242 | 0 |
| 79 | 16 | 15 | 4252 | 0 |

Para llegar a 32 con un color de tamaño 17 debería poder fijarse, como mínimo, una pareja de tamaños 17 y 15. La fila vacía lo impide, también para todo total mayor. Queda solo el caso 16 y 16. Para llegar a 31 con siete colores sería necesario poder fijar 16 y 15. Se ha descartado incluso dejando reutilizar los nombres.

## Los dos recuentos

1. [Búsqueda del segundo conjunto](../experiments/parejas.cpp). Para cada $A$ admisible, únicamente en la orientación menor o igual a su inversa, numeramos los puntos libres desde el centro. Con ese orden caben en una palabra de 64 bits. Cada fila con dos puntos de $A$ prohíbe la pareja restante. Cada fila con tres o cuatro puntos libres prohíbe todas las ternas de libres que contiene. Al añadir un punto retiramos los anteriores, sus parejas prohibidas y los terceros puntos de toda terna que forme con un elegido. Son exactamente las restricciones de la fórmula. Podamos solo si el número de puntos disponibles es insuficiente. Todo conjunto compatible tiene un único orden creciente.
2. [Cruce de conjuntos](../experiments/contrastar-parejas.cpp). Se generan por separado todos los conjuntos de cada tamaño mediante el [recorrido por paridades](../experiments/contrastar-soportes.cpp). Se indexan los primeros, orientados como antes, en bloques de 64. Para cada segundo conjunto en ambas orientaciones se excluyen todos los primeros que compartan al menos una posición. Si $X$ es la máscara de la unión de un par disjunto, $P=X\mathbin{\&}(X\gg d)$ marca comienzos de parejas de distancia $d$. Una fila completa de paso $d$ existe exactamente cuando $P\mathbin{\&}(P\gg 2d)$ no es cero. Se prueban todos los pasos positivos posibles.

En ambos cálculos se elimina la posible duplicación de la segunda orientación cuando $A$ es simétrico. Si los tamaños coinciden también se identifica el intercambio. Se comprueba cada lista ordenada mediante su huella. Los controles pequeños comparan los conjuntos completos con la definición directa.

## Cuatro patrones

El punto deja la posición libre. Los números son nombres de color, sin significado aritmético.

```text
5.66.566...5.5..6.655.......6..66..655...55...............66.55..665.5....566.5
5.66.566...5.5..6.655.......6..66..655...55...............66.556..65.5....566.5
565.6..556...5.56.6..6...........55..556..66.....6...6......556.55..6.6...5.665
565.6..556...5.56.6..6..........55...5.65.66.....66..6....5..55..5....66..5.665
```

Al pasar del primero al segundo solo se mueve la marca 6 del lugar 66 al 64. En [Lean](../lean/Erdos160/Marcas.lean) se conserva un ejemplo de ocho para cada una de las líneas primera, tercera y cuarta. La segunda tiene un ejemplo de nueve. Las exclusiones proceden de [dos recorridos](../review/2026-12-20-parejas.md). En particular, 32 es alcanzable con ocho, y el mayor de los cuatro mínimos es nueve.

## Los 19 conjuntos de borrados que siguen exigiendo nueve

Partimos de la segunda línea. Un borrado libera un punto, sin exigir que su color final cambie. Sea $D$ el conjunto de marcas borradas. Si una lista sirve para $D$, sirve para cualquier superconjunto de $D$. Si ocho son imposibles para $D$, lo son para todo subconjunto de $D$.

Los ocho conjuntos máximos de borrados para los que se siguen necesitando nueve son

$$
\{6,12\},\ \{6,14\},\ \{6,37\},\ \{12,38\},\ \{14,21,59\},\ \{14,38\},\ \{21,37\},\ \{37,38\}.
$$

Ambos programas descartan ocho para cada uno de esos conjuntos. Basta la misma lista de nueve para todos. Para los casos positivos se conservan 36 testigos. Cubren 25 borrados de un punto y once de dos puntos. Si se ha borrado alguno de los 25 primeros, la conclusión ya se sigue. Para los demás solo quedan las $2^7$ selecciones de $\{6,12,14,21,37,38,59\}$. En esos 128 casos se comprueba que exactamente una de las dos alternativas se cumple. O el conjunto está contenido en uno de los ocho máximos, o contiene alguno de los pares con testigo de ocho.

Así, entre $2^{32}$ elecciones hay $1+7+10+1=19$ para las que se requieren nueve colores, contando también la elección de no borrar nada. Solo una borra tres posiciones. El patrón que conserva las otras 29 marcas es mínimo por inclusión dentro de la segunda línea. Esta cifra no da un mínimo sobre todas las prescripciones.

[Lean](../lean/Erdos160/Marcas.lean) verifica las construcciones, la cobertura por monotonía, el recuento de 19 y la minimalidad condicional. La hipótesis `Exclusiones` solo se refiere a los ocho conjuntos máximos. La enumeración de parejas y las búsquedas negativas quedan fuera del núcleo. [Reproducción](../experiments/README.md#prescribir-dos-colores).

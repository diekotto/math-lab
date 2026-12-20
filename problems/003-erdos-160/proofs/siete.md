# Nueve colores con una prueba de 21 progresiones

**Teorema.** En el intervalo entero $[1,n]$ pedimos al menos tres colores en toda progresión aritmética de cuatro términos y paso positivo. Prescribir un color obliga a usarlo en un punto y permite repetirlo en cualquier otro. Existen dos prescripciones de los colores 5 y 6 con los siguientes mínimos.

| Prescripción | Intervalos | Con todas sus marcas | Si se libera una o más |
|---|---|---:|---:|
| 20 marcas | $71\le n\le79$ | 9 | a lo sumo 8 |
| 22 marcas | $63\le n\le79$ | 9 | a lo sumo 8 |

**La idea.** Si dos puntos de una progresión tienen el mismo color, los otros dos tienen que ser distintos entre sí y evitar ese color. En cada ejemplo elegimos siete puntos libres. Cada una de sus 21 parejas forma una progresión con dos marcas del mismo color. Además, cada punto aparece en al menos una pareja de cada uno de los dos colores. Por tanto, en los siete puntos se necesitan **siete colores diferentes de los dos fijados**. La cota inferior solo requiere comprobar las parejas indicadas.

En las tablas, la casilla de la fila $i$ y la columna $j$ indica dos puntos marcados y su color como subíndice. Basta ordenar los cuatro números y verificar que las tres diferencias son iguales. Para ver los dos colores de un punto hay que mirar tanto su fila como su columna. El triángulo inferior queda vacío por simetría.

## Veinte marcas desde 71

- Color 5 en 3, 8, 16, 17, 22, 33, 38, 39, 47, 58, 66, 71.
- Color 6 en 1, 11, 25, 26, 29, 30, 62, 67.
- Puntos libres escogidos en 23, 24, 27, 28, 31, 32, 45.

| $i$ | 24 | 27 | 28 | 31 | 32 | 45 |
|---:|---:|---:|---:|---:|---:|---:|
| 23 | $(25,26)_{6}$ | $(25,29)_{6}$ | $(33,38)_{5}$ | $(39,47)_{5}$ | $(26,29)_{6}$ | $(1,67)_{6}$ |
| 24 | · | $(25,26)_{6}$ | $(26,30)_{6}$ | $(17,38)_{5}$ | $(8,16)_{5}$ | $(3,66)_{5}$ |
| 27 | · | · | $(25,26)_{6}$ | $(25,29)_{6}$ | $(17,22)_{5}$ | $(33,39)_{5}$ |
| 28 | · | · | · | $(29,30)_{6}$ | $(26,30)_{6}$ | $(11,62)_{6}$ |
| 31 | · | · | · | · | $(29,30)_{6}$ | $(3,17)_{5}$ |
| 32 | · | · | · | · | · | $(58,71)_{5}$ |

Por ejemplo, 23 y 24 forman con 25 y 26 una progresión de paso uno. Los dos últimos son del color 6. Además, 23 y 28 forman con 33 y 38 una progresión de paso cinco con dos marcas del color 5. Por eso el 23 debe evitar ambos colores.

Para la cota superior en 79 sirve la lista

```text
6857371531682235514005486610663254120553142471532300216845080686756747503118221
```

## Veintidós marcas desde 63

- Color 5 en 3, 9, 10, 25, 30, 32, 37, 38, 45, 56.
- Color 6 en 1, 5, 14, 15, 18, 19, 41, 42, 51, 53, 62, 63.
- Puntos libres escogidos en 17, 21, 24, 29, 31, 33, 43.

| $i$ | 21 | 24 | 29 | 31 | 33 | 43 |
|---:|---:|---:|---:|---:|---:|---:|
| 17 | $(15,19)_{6}$ | $(3,10)_{5}$ | $(5,41)_{6}$ | $(3,45)_{5}$ | $(9,25)_{5}$ | $(30,56)_{5}$ |
| 21 | · | $(15,18)_{6}$ | $(37,45)_{5}$ | $(41,51)_{6}$ | $(9,45)_{5}$ | $(10,32)_{5}$ |
| 24 | · | · | $(14,19)_{6}$ | $(38,45)_{5}$ | $(15,42)_{6}$ | $(5,62)_{6}$ |
| 29 | · | · | · | $(30,32)_{5}$ | $(25,37)_{5}$ | $(1,15)_{6}$ |
| 31 | · | · | · | · | $(30,32)_{5}$ | $(25,37)_{5}$ |
| 33 | · | · | · | · | · | $(53,63)_{6}$ |

La casilla de 33 con 43 utiliza 53 y 63. Los cuatro puntos están separados por diez.

Para la cota superior en 79 sirve la lista

```text
6751638055313662766088145224051530315571662450224862630543783667101807215841520
```

## Comprobación y alcance

Tomar los primeros $n$ términos de la lista correspondiente conserva todas las marcas y todas las progresiones del intervalo más corto. Para una marca liberada, [Siete.lean](../lean/Erdos160/Siete.lean) proporciona las 42 listas correspondientes de 79 con ocho colores. Cada una cambia la única marca que puede cambiar. Si se liberan más, basta tomar la lista de una de las que se liberan. En ningún caso se borra una posición ni una progresión.

Ambos patrones son mínimos por inclusión. **Se desconoce aquí el menor número de marcas entre todos los patrones**. La [clasificación posterior](complementos.md) establece la optimalidad de 63 para el método de las 21 parejas y el [ejemplo de 18](dieciocho.md) mejora el número de marcas en 69 a 75. En [el ejemplo anterior de veinte](veinte.md) se probaban además mínimos exactos tras borrar una sola marca, con certificados LRAT. Las marcas son distintas. El [antecedente de 27](../literature.md#parejas-de-colores-y-prescripciones) se refiere a 78 posiciones.

La prueba de los dos ejemplos de esta página está completa en Lean sin premisas de búsqueda. El [control independiente](../experiments/siete.mjs) reconstruye las filas y comprueba las 44 listas por extremos. La pregunta sobre siete colores en 79 **sin marcas** sigue pendiente.

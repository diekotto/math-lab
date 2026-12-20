# Dieciocho marcas entre 69 y 75

Fijamos los dos colores siguientes en 18 posiciones de $[1,69]$. Una marca exige usar el color en su punto y permite usarlo en los demás. En toda progresión aritmética de cuatro términos se piden tres colores distintos como mínimo.

- Color 5 en 1, 9, 15, 26, 28, 35, 55, 61, 63, 69.
- Color 6 en 13, 17, 33, 37, 38, 53, 57, 60.

**Teorema.** Añadimos $l$ posiciones a la izquierda y $r$ a la derecha, con $l,r$ enteros no negativos. La prescripción se desplaza junto con las posiciones originales. Se puede completar con una paleta de $k$ colores si y solo si

$$l\le3,\qquad r\le3,\qquad k\ge9.$$

En todos los intervalos admitidos, liberar cualquier marca permite completar con ocho. También se pueden liberar varias. No se afirma que tras el borrado ocho sea el mínimo.

## La obstrucción en 21 filas

Usamos los siete puntos $21,25,27,29,41,45,49$. Cada casilla muestra los otros dos puntos de una progresión que contiene la pareja de la cabecera. Los otros dos llevan el color del subíndice.

| Punto | 25 | 27 | 29 | 41 | 45 | 49 |
|---:|---:|---:|---:|---:|---:|---:|
| 21 | $(13,17)_6$ | $(9,15)_5$ | $(13,37)_6$ | $(1,61)_5$ | $(33,57)_6$ | $(35,63)_5$ |
| 25 | · | $(26,28)_5$ | $(33,37)_6$ | $(17,33)_6$ | $(15,35)_5$ | $(13,37)_6$ |
| 27 | · | · | $(26,28)_5$ | $(55,69)_5$ | $(9,63)_5$ | $(38,60)_6$ |
| 29 | · | · | · | $(17,53)_6$ | $(37,53)_6$ | $(9,69)_5$ |
| 41 | · | · | · | · | $(33,37)_6$ | $(33,57)_6$ |
| 45 | · | · | · | · | · | $(53,57)_6$ |

Cada pareja necesita dos colores distintos y distintos al de sus dos marcas. Cada punto participa en casillas de ambos colores. Por ejemplo, 21 y 25 completan 13, 17, 21, 25. El punto 21 evita así el 6. La progresión 9, 15, 21, 27 obliga además a que evite el 5. Por tanto hacen falta siete colores adicionales.

## Por qué se detiene en 75

Las posiciones $17,37,57$ tienen el color 6. Con cuatro o más posiciones nuevas por la izquierda aparece la progresión $-3,17,37,57$ en las coordenadas originales. En el otro extremo aparecen $13,33,53,73$ al añadir cuatro posiciones por la derecha. Las dos progresiones contienen tres marcas de color 6. Ninguna elección para el cuarto punto permite tres colores.

Para tres lugares a cada lado sirve esta lista de longitud 75. La primera marca original ocupa ahora el lugar 4.

```text
605563430105774605161431224752533706851660242178310043762516016545824435120
```

Se recortan $3-l$ cifras a la izquierda y $3-r$ a la derecha para cubrir cualquier otro par permitido. Todas las filas que quedan ya estaban en la lista de 75.

## Borrados y verificación

[Dieciocho.lean](../lean/Erdos160/Dieciocho.lean) contiene la tabla, la lista de nueve y otras 18 listas, una por marca liberada. Estas últimas usan ocho colores en longitud 75 y cambian la única marca que pueden cambiar. El mismo recorte prueba el resultado en cada intervalo menor admitido. Si se liberan varias marcas, se elige una de las listas que libera una de ellas.

Lean verifica el teorema para **todos** $l,r,k$ y los borrados sin premisas externas de búsqueda. El [control independiente](../experiments/complementos.py) comprueba además los datos por extremos. La [clasificación de las 21 parejas](complementos.md) demuestra por cálculo aparte que en longitud 69 a 75 no se puede bajar de 18 con ese método. Una prueba por otro camino podría utilizar menos marcas.

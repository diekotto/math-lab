# Revisión de los mínimos para una omisión individual

20 de diciembre de 2026 · [Prueba y tabla](../proofs/fronteras.md) · [Lean](../lean/Erdos160/Fronteras.lean) · [Cálculo](../experiments/fronteras.py) · [Reconstrucción independiente](../experiments/fronteras.mjs)

## ¿Qué hay que excluir?

Si se pudiese colorear un par descartado, también se podría colorear alguno de los pares del borde inferior del descarte. En cada pareja de la tabla el lado corto limita la siguiente posición posible. `cubrir` lo demuestra en Lean por inducción en la lista. El único caso vacío es $n=t=1$. No se asigna un color real al punto quitado. El borde para uno y dos colores se decide con las filas de paso uno y dos. `cantidad` comprueba que quedan 4, 9, 16 y 19 pares para 3, 4, 5 y 6 colores.

### Tres, cuatro y cinco colores

El primer cálculo empezó en longitudes 13, 23 y 36. Se fijó un hueco en cada posición de la mitad derecha, incluida la central en longitud impar, y se extendió hasta que no quedaron casos. La suma de los recuentos iniciales por posición, identificando también inversas en el hueco central, fue 46, 2898 y 170 124 clases. Esas colecciones, sus ampliaciones y las restricciones a tamaños menores dieron las filas de la tabla. Comparar ambos programas en esas longitudes llevó 35,18 y 36,88 s.

El controlador definitivo prescinde de ese descubrimiento inicial. Comprueba directamente los 29 pares prohibidos, con un control positivo por tamaño antes de probar los negativos. Para el primer par máximo de cada fila encuentra 26, 6 y 2 particiones orientadas. En todas las exclusiones la respuesta es vacía. Con controles y compilaciones fueron 6 913 926 nodos en 20,28 s por desigualdades y 7 603 561 nodos en 21,06 s por extremos.

### Seis colores

Ocho exclusiones se obtienen del [catálogo de 59 y sus ampliaciones](2026-12-20-ausencias.md). Otras seis se cubren con tres de los recortes de ese mismo cálculo. Para cubrir las cinco restantes se utilizaron dos recortes adicionales. Se indican los dos recortes usados, la cantidad de filas supervivientes y los nodos de los dos métodos.

| Longitud | Hueco | Filas | Desigualdades | Por extremos | Particiones |
|---:|---:|---:|---:|---:|---:|
| 54 | 46 | 430 | 601 370 364 | 1 616 101 390 | 622 |
| 51 | 50 | 391 | 619 238 412 | 1 670 008 830 | 31 419 |

Se prefijó un bloque de once cifras desde la posición 19 y 20 respectivamente para el primer método. El segundo fijó solo el hueco. Los dos resultados completos coincidieron byte por byte en cada recorte, en orden lexicográfico con salto LF tras cada entrada. Se comprobaron todas las filas y se compararon las dos formas de ampliar. Los dos recortes consecutivos tardaron en total 383,57 y 667,99 s según el método. El controlador de reproducción puede ejecutar los dos recortes simultáneamente.

## Objeciones

- **¿Se puede escoger el tramo adecuado en cada cuadrante?** Si cada lado tiene al menos la longitud del recorte, basta cortar el exceso por su propio extremo. Nunca se traslada solo una parte de la lista. Para longitudes desde 59 basta conservar cualquier subintervalo de longitud 59 que incluya el hueco.
- **¿La inversión durante el crecimiento puede omitir casos?** Se vuelve a intentar añadir por ambos extremos. La segunda comprobación parte siempre de las palabras orientadas y añade primero a izquierda y luego a derecha. Coinciden los conjuntos de clases, aunque haya varios caminos hacia una misma palabra.
- **¿Un par máximo cubre cualquier otro con menos puntos?** Se exigen las dos comparaciones simultáneas. Python contrastó toda pareja con $0\le y\le x\le79$ contra los dos criterios. No quedó ningún solapamiento ni ninguna pareja sin decidir.
- **¿Qué garantiza la comprobación por JavaScript?** Reconstruyó una palabra para cada una de las 3160 posibilidades y comprobó por extremos que todos los fallos contienen el punto quitado. De las 1 581 229 filas antes de las omisiones sobreviven 1 475 825. También se comprobó que la paleta efectiva de cada palabra coincide con el mínimo tabulado, descartando la cifra del hueco.

## Alcance formal

`testigos`, `construir` y `suficiente` prueban la parte positiva sin hipótesis de cómputo. El criterio `criterio` decide cualquier longitud para una paleta de hasta seis y `clasificar` da la equivalencia para todo tamaño de paleta si la longitud es a lo sumo 79. Ambos requieren `Exclusiones`, formulada sobre las 48 parejas. Lean comprueba que los ejemplos y la reducción cumplen el enunciado matemático. La ausencia de soluciones en esas 48 parejas se justifica fuera de Lean. Los axiomas impresos pertenecen a la lista de `propext`, `Classical.choice` y `Quot.sound`.

**Nivel 1.** Resultado asistido por ordenador. El [cotejo bibliográfico](../literature.md#mínimos-con-un-punto-omitido) es parcial. El baremo de éxito editorial y la pregunta en 79 sin huecos siguen pendientes.

## Reproducción del paquete

La [nota de cuatro páginas](../paper/holes.tex) se compiló con Tectonic 0.17.0 y se revisó visualmente. El texto extraído del PDF reproduce las 49 entradas de la tabla, el testigo con hueco en 30 y las cinco listas con un color solitario. En el ejemplo de 60 se comprobaron todas las filas que evitan el hueco y el fallo $(26,28,30,32)$ al rellenarlo con 6.

Archivo local `paper/output/holes.zip`, 31 entradas, SHA-256 `f9218081aa5d5e1c90b145abadcb780c407217c262c2838ef060950143c8c7a7`. Las entradas extraídas coincidieron byte por byte con los originales. Con la carpeta de compilación vacía, el [script](../paper/verify-holes.sh) tardó 145,55 s. Pasaron los controles en Python y JavaScript, las 20 tareas de Lean y la verificación de la exportación con el núcleo predeterminado y con `con-ron --verified` para 2411 declaraciones. Este comando parte de los catálogos. La [guía](../paper/holes.md) indica las cuatro ejecuciones que reconstruyen los cálculos externos.

**Recálculo completo del 20 de diciembre.** Se ejecutaron además los cuatro comandos desde la extracción de ese mismo ZIP, conservando la versión de `desigualdades.cpp` incluida en el archivo de `eefd78b`. La prueba más larga tardó 21 min 32 s de reloj. En los cuatro casos terminó el proceso completo antes de su límite.

| Programa | Recorrido | Trabajadores como máximo | Segundos | Comprobación |
|---|---|---:|---:|---|
| `fronteras.py` | Desigualdades | 2 | 215,62 | 29 exclusiones y recortes 46 y 50 |
| `fronteras.py` | Extremos | 2 | 367,18 | Mismos 29 resultados y catálogos |
| `ausencias.py` | Desigualdades | 3 | 973,40 | Recortes 30, 36, 42, 48 y 54 |
| `ausencias.py` | Extremos | 3 | 1292,02 | Mismos cinco catálogos |

Los dos recorridos de los siete recortes de seis colores coinciden en los recuentos, las huellas exigidas y las ampliaciones. Se verificaron también desde cero los dos casos que, durante el descubrimiento, se habían deducido de cálculos previos. En el hueco 36 se visitaron 1 100 689 107 y 2 642 288 150 nodos respectivamente. En el hueco 54 fueron 547 364 384 y 1 487 474 173. Así se han vuelto a comprobar las 48 exclusiones que presupone el teorema formal. El certificado de omisiones no depende del estado de las búsquedas posteriores de 79 sin huecos.

# Revisión de la reducción en subconjuntos

20 de diciembre de 2026 · [Argumento](../proofs/complejidad.md) · [Antecedentes](../literature.md#complejidad-en-subconjuntos) · [Contraste en Python](../experiments/realizar.py).

## Por dónde podría fallar

**¿Toda fila tiene una privada?** Una coordenada variable necesita un tres. Si otra coordenada es siempre tres, todas las palabras son privadas. La cifra variable necesitaría escribir un cero antes de un tres o un dos después de un tres. Las dos alternativas se excluyen al exigir el orden de las cifras distintas de uno. Sin ese orden las palabras 30, 31, 32, 33 dan un contraejemplo en la notación de izquierda a derecha.

**¿Hace falta una familia mínima por inclusión?** Hay un número finito de privadas. Los dos teoremas de Ramsey garantizan que la familia completa basta. Basta ordenar las privadas y considerar el primer prefijo que no se pueda colorear. La minimalidad por inclusión de toda la familia es innecesaria. No se presupone que una fila cualquiera sea esencial.

**¿Se conservan los colores al cambiar de base?** Se conserva la relación de progresión sobre las mismas palabras, en uno u otro sentido. La primera idea de insertar tercios directamente en base siete tiene un defecto. Para tres coordenadas variables, $1+7+49=57$ es divisible por tres. Al repetir una posición variable en las unidades en base nueve, la diferencia es uno módulo tres para la pareja seleccionada. No hace falta que lo sea para todas las parejas. Una vez insertados los tercios solo se usan las congruencias de los nuevos enteros.

**¿Qué ocurre con puntos exteriores al segmento?** Los coeficientes pueden ser negativos, pero dos coordenadas bastan y su suma siempre es $D$. Una coordenada que no es idénticamente nula no puede anularse en dos índices de una progresión. La cuenta de ocho entradas no necesita positividad.

**¿Se pierden restricciones en la proyección?** Se agrupan las formas lineales por el último coeficiente no nulo de la forma completa, después de cancelar. Cualquier pareja de puntos diferente da una forma no nula y cada relación de cuatro términos se decide con dos formas de tres puntos. Preservarlas en ambos sentidos excluye tanto colisiones como filas accidentales. Se traslada todo el conjunto una sola vez.

**¿Hace falta resolver la instancia para dar el testigo de la cota superior?** Se usa una única coloración de la pieza con iguales en los puntos de contacto, repetida en cada arista. La única parte que puede ser muy costosa y depende de $k$ es construir la pieza una vez. No afirmamos una cota uniforme polinómica en $k$.

## Contrastes pequeños

Desde la carpeta de la partida, `python3 experiments/realizar.py` requiere Python 3.10 o posterior con aserciones. Se enumeran por extremos las progresiones de los conjuntos de palabras en base siete. Para longitudes de 1 a 6 aparecen 1, 5, 18, 56, 160 y 432 filas, exactamente las previstas.

Para tres colores y doce posiciones, el programa prueba los $3^{12}$ casos y obtiene seis listas, una por cada pareja ordenada de extremos diferentes. La lista `001200312230` permite extremos iguales con cuatro colores. Se proyectaron cuatro vértices y seis copias de ese intervalo a 64 posiciones entre 1 y 2806. De las 108 filas, todas estaban en alguna copia. Se comprobaron los 63 grafos con esos cuatro vértices y al menos una arista, los 63 testigos de cuatro y las 1554 coloraciones de tres resultantes. La ejecución tardó 0,33 s.

La prueba para todo $k$ se apoya en el argumento matemático. Estos cálculos son controles. Pendiente la revisión por terceros. No se ha estimado la dificultad asintótica de colorear un intervalo completo.

## La pieza en Lean

[Ramsey.lean](../lean/Erdos160/Ramsey.lean) demuestra una versión simultánea del teorema finito de Ramsey por inducción en el número de puntos seleccionados y después en el número de coloraciones. En lugar de codificar toda la tabla como un solo color, se restringe la lista una vez por casilla. Para la esquina de Gallai y Witt se demuestra el caso necesario. Si no hubiera una esquina monocromática, se construirían sucesivamente parejas de colores distintos con un mismo vértice recto. Al repetir un cuadrado trasladado a lo largo de una diagonal se gana una pareja con un color adicional. Más parejas que colores dan la contradicción.

[Privadas.lean](../lean/Erdos160/Privadas.lean) representa las palabras mediante funciones sobre los naturales prolongadas con unos. Se demuestran la existencia de la terna igual, la fila de cada privada y la clasificación de todas las filas, incluido el sentido contrario. [Iguales.lean](../lean/Erdos160/Iguales.lean) ordena las privadas por el código en base nueve. Usa el primer prefijo que ya no se puede colorear. Repite una cifra en las unidades para separar residuos. `Valida` acepta las dos orientaciones, define la paleta en todos los naturales y prohíbe cubrir los cuatro colores con dos valores. `contar` y `positiva` permiten recuperar el predicado de tres colores de las otras notas.

[Pieza.lean](../lean/Erdos160/Pieza.lean) demuestra la inserción de los tercios, la necesidad de $k$ colores, la desigualdad exigida, la disponibilidad de todo par ordenado distinto y una coloración con $k+1$ que asigna cero a ambos puntos. Se comprobaron los axiomas de los nueve enunciados exportados. Solo aparecen `propext`, `Classical.choice` y `Quot.sound`. Con Lean 4.37.1 los dos verificadores `leanchecker` y `con-ron --verified` aceptaron la exportación de 4130 declaraciones. La NP-completitud y las cotas de coste no se deducen de este teorema por sí solo.

## Unión y proyección

Se revisaron las representaciones con puntos de la pieza por fuera de los dos contactos y las intersecciones de copias en un mismo vértice. [Copias.lean](../lean/Erdos160/Copias.lean) usa enteros con signo. Para cualquier progresión de cuatro vectores se comprueba que las cuatro posiciones pertenecen a una misma arista. La propiedad inversa para cada copia se verifica en la identidad de puntos medios. [Proyeccion.lean](../lean/Erdos160/Proyeccion.lean) permite coeficientes negativos y controla el tamaño mediante la suma de valores absolutos. Para que la cota sea cuadrática, además de la incidencia acotada se usa que la pieza es fija, de modo que esa suma también lo es.

El teorema `Erdos160.Geometria.intervalos` de [Union.lean](../lean/Erdos160/Union.lean) tiene cuantificados al principio el tamaño y la cota de la pieza en función de la paleta. Después toma un grafo, una lista que cubre exactamente sus aristas orientadas, al menos una arista y una cota de incidencias. Concluye que existe un conjunto de enteros positivos en el intervalo indicado, la equivalencia con la coloración propia, la existencia con un color más y la imposibilidad con menos. La paleta solo se restringe en ese conjunto. `representar` construye además una lista de aristas suficiente para la versión sin cota explícita. Los vértices aislados se pueden colorear sin incluir sus posiciones. [Grafo.lean](../lean/Erdos160/Grafo.lean) sí los incluye en el resultado independiente con marcas.

La compilación del proyecto completo y la exportación de 27 enunciados, incluidas las ocho comprobaciones del ejemplo con marcas, pasaron con Lean 4.37.1. Solo aparecen los tres axiomas estándar antes indicados. Los dos verificadores aceptaron 4527 declaraciones. La formalización acredita las propiedades matemáticas. La selección de pesos usa elección clásica. El cálculo efectivo de pesos, la sustitución por copias de grado acotado, el recuento en tiempo polinómico, la pertenencia a NP y la comparación con la coloración propia de grafos se justifican en el texto. No se formalizan las clases de complejidad ni se ejecuta una búsqueda de piezas grandes.

## Reproducción del paquete

La [nota de seis páginas](../paper/graphs.tex) y sus [instrucciones](../paper/graphs.md) se reunieron con las ocho fuentes Lean, el proyecto mínimo, el programa de control y el guion en `graphs.zip`. Las 16 entradas extraídas en un directorio nuevo pasaron en 9,44 s con Python 3.13 y Lean 4.37.1. Se contaron 27 inspecciones de axiomas sin avisos y se verificó la exportación de 4527 declaraciones con ambos núcleos. El guion pasó ShellCheck. SHA-256 del archivo `2cd87a6a0799299e81695f8764a3002795bb792d40085bd90d027267b70b8ea1`.

Se revisaron las seis páginas renderizadas con Tectonic 0.17.0. Tras extraer el texto del PDF se verificaron las dos listas de doce, los pasos entre $12,23,265,2806$, el conjunto de 64 posiciones y sus 108 filas, las cuatro palabras del ejemplo de la esquina y los seis interiores del triángulo. Las pruebas sobre grafos pequeños y los ejemplos impresos se ejecutan sin acceder a una red. La comprobación de los antecedentes, la autoría, la licencia y cualquier entrega externa quedan sujetas a revisión humana.

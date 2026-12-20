# Revisión de la reducción en subconjuntos

20 de diciembre de 2026 · [Argumento](../proofs/complejidad.md) · [Antecedentes](../literature.md#complejidad-en-subconjuntos) · [Contraste en Python](../experiments/realizar.py).

## Por dónde podría fallar

**¿Toda fila tiene una privada?** Una coordenada variable necesita un tres. Si otra coordenada es siempre tres, todas las palabras son privadas. La cifra variable necesitaría escribir un cero antes de un tres o un dos después de un tres. Las dos alternativas se excluyen al exigir el orden de las cifras distintas de uno. Sin ese orden las palabras 30, 31, 32, 33 dan un contraejemplo en la notación de izquierda a derecha.

**¿Elegir una familia mínima requiere saber que un programa acaba?** Hay un número finito de privadas. Los dos teoremas de Ramsey garantizan que la familia completa basta. Por monotonía se puede retirar una a una mientras sigan siendo imposibles los $k$ colores. No se presupone que una fila cualquiera sea esencial.

**¿Se conservan los colores al cambiar de base?** Se conserva la relación de progresión sobre las mismas palabras, en uno u otro sentido. La primera idea de insertar tercios directamente en base siete tiene un defecto. Para tres coordenadas variables, $1+7+49=57$ es divisible por tres. Al llevar una posición variable a las unidades en base nueve, la diferencia es uno módulo tres para la pareja seleccionada. No hace falta que lo sea para todas las parejas. Una vez insertados los tercios solo se usan las congruencias de los nuevos enteros.

**¿Qué ocurre con puntos exteriores al segmento?** Los coeficientes pueden ser negativos, pero dos coordenadas bastan y su suma siempre es $D$. Una coordenada que no es idénticamente nula no puede anularse en dos índices de una progresión. La cuenta de ocho entradas no necesita positividad.

**¿Se pierden restricciones en la proyección?** Se agrupan las formas lineales por el último coeficiente no nulo de la forma completa, después de cancelar. Cualquier pareja de puntos diferente da una forma no nula y cada relación de cuatro términos se decide con dos formas de tres puntos. Preservarlas en ambos sentidos excluye tanto colisiones como filas accidentales. Se traslada todo el conjunto una sola vez.

**¿Hace falta resolver la instancia para dar el testigo de la cota superior?** Se usa una única coloración de la pieza con iguales en los puntos de contacto, repetida en cada arista. La única parte que puede ser muy costosa y depende de $k$ es construir la pieza una vez. No afirmamos una cota uniforme polinómica en $k$.

## Contrastes pequeños

Desde la carpeta de la partida, `python3 experiments/realizar.py` requiere Python 3.10 o posterior con aserciones. Se enumeran por extremos las progresiones de los conjuntos de palabras en base siete. Para longitudes de 1 a 6 aparecen 1, 5, 18, 56, 160 y 432 filas, exactamente las previstas.

Para tres colores y doce posiciones, el programa prueba los $3^{12}$ casos y obtiene seis listas, una por cada pareja ordenada de extremos diferentes. La lista `001200312230` permite extremos iguales con cuatro colores. Se proyectaron cuatro vértices y seis copias de ese intervalo a 64 posiciones entre 1 y 2806. De las 108 filas, todas estaban en alguna copia. Se comprobaron los 63 grafos con esos cuatro vértices y al menos una arista, los 63 testigos de cuatro y las 1554 coloraciones de tres resultantes. La ejecución tardó 0,33 s.

La prueba para todo $k$ se apoya en el argumento matemático. Estos cálculos son controles. Pendientes el contraste formal y la revisión por terceros. No se ha estimado la dificultad asintótica de colorear un intervalo completo.

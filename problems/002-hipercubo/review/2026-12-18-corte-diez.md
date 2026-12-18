# Revisión interna del cambio de diez vértices · 18 de diciembre de 2026

¿Pueden faltar soluciones en los [dos repartos](../proofs/mitades.md#cambios-de-diez-vértices)? La conclusión depende de la lista de Bil812 y del máximo de 680 aristas para nueve cambios. Repetimos los ensayos de ocho, nueve y diez en una copia temporal.

**4 + 6 sin filtrar por grados exteriores.** Quitar uno de los seis vértices del lado grande de una configuración de grado mínimo dos deja cinco parejas del lado pequeño. Los [controles](../experiments/controles_corte_diez.py) recorren los 17 045 conjuntos de nueve de ese tipo y buscan otro vecino común de los extremos de la pareja que falta. No lo hay.

También se puede ver geométricamente. Los cuatro vértices del lado pequeño están a distancia dos entre sí. Tras trasladar uno al origen, los otros tres son pares de bits que se cortan dos a dos. Si forman un triángulo, todos los vértices y sus vecinos comunes caben en un cubo de ocho vértices, insuficiente para diez. Si comparten un bit, trasladar por ese bit deja cuatro vectores unitarios. Cada pareja tiene como vecinos comunes el origen y la suma de los dos vectores. A lo sumo una pareja usa el origen. Elegimos tres vectores que eviten esa pareja. Con sus tres sumas forman un ciclo de seis sin cuerda en el cubo, imposible por la paridad de los cuadrados.

**5 + 5 y cobertura.** La enumeración por formas usa grados y cuerdas. La extensión de ciclos comparte las hipótesis de grado mínimo y la cota de exceso, pero admite todas las formas compatibles con ellas. La comparación ordenada exige cada certificado exactamente una vez. En dos copias alteradas se rechazaron la omisión de la segunda fila y la duplicación de la primera.

**Controles positivos y negativos.** Dos grafos sintéticos prueban los caminos de longitudes 3, 3, 5 y 3, 3, 3, 3 que no aparecieron en los datos. Solo ejercitan el enumerador. Para cada certificado real se rechazaron un vértice adicional, una máscara negativa, un par repetido y un puente desplazado que conserva el recuento y cierra un cuadrado. Se exigió la causa de cada rechazo.

**Puentes.** El verificador contrasta los pares por flujo y examina las 130816 parejas de vértices de cada construcción. Corroboramos además que invertir los puentes originales en las diez posiciones elegidas da exactamente las máscaras certificadas. Sin los emparejamientos, esa observación solo daría una cota inferior.

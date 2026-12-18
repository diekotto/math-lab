# Revisión interna del cambio de nueve vértices · 18 de diciembre de 2026

¿Puede quedar fuera del [recuento](../journal.md#18-de-diciembre-de-2026--nueve-vértices) un conjunto de nueve que conserve 682 aristas? La [prueba](../proofs/mitades.md#cambios-de-nueve-vértices) distingue dos casos.

- **Dependencia de la búsqueda anterior.** Si hay un vértice con grado interno cero o uno en la mitad alta, al retirarlo del cambio quedarían ocho con al menos 682 aristas. Usamos tanto la cota superior para ocho como la unicidad del conjunto que la alcanza. Los dos scripts nuevos leen ese conjunto del mismo certificado. Repetimos su comprobación por separado.
- **Un vecino que representa varias parejas.** Con grado interno mínimo dos, un vecino de grado tres consumiría tres de las seis parejas disponibles. Solo quedarían tres para los otros cuatro vecinos. La enumeración exige cinco vecinos distintos. Probamos también una estrella con cuatro hojas, que da cero candidatos, y un cuadrado completo, que provoca el rechazo de la entrada.
- **Dos cuerdas o una.** Los dos ciclos de seis tienen en común únicamente un camino de longitud dos. Sus extremos tienen la misma paridad y no son adyacentes. Ninguna cuerda ausente pertenece a los dos ciclos.
- **Solapamiento de caras.** El barrido deduplica las tuplas de nueve vértices y las compara con la lista ordenada de la enumeración por parejas. Así detecta también repeticiones en esa enumeración. La cobertura mediante caras solo se necesita para el caso de grado mínimo dos.
- **Qué se ha maximizado.** El testigo de 680 acredita el tamaño interior en la mitad alta. Para descartar 1533 haría falta controlar también la posible ganancia de puentes y las otras familias de mitades.

# Nueva partida

Selección del 17 de diciembre de 2026 · [Partida 001 en curso · F](active.md)

Elegimos **F** para empezar con una definición precisa y diez resultados de referencia. Los niveles son estimaciones nuestras y las preguntas A y B son objetivos parciales que hemos elegido nosotros.

## A · Reinas sin fronteras · 36/100

**¿Bastan 12 reinas o menos para dominar un tablero de 23 × 23 sin que se ataquen entre sí?** Al salir por un borde se entra por el opuesto, también en diagonal. Toda casilla vacía debe estar bajo ataque.

- **Estado incierto.** La versión consultada de [OEIS A279404](https://oeis.org/A279404) llega a 21. No he encontrado una respuesta para 23. Antes de invertir en la búsqueda, revisar las [cotas de Mynhardt](https://doi.org/10.7151/dmgt.1193) y las actualizaciones de la secuencia. [A279402](https://oeis.org/A279402) permite ataques entre reinas y sirve de cota inferior.
- **Primera jugada.** Probar un verificador con las 11 posiciones `(2i, 4i) mod n` para `i = 0,…,10`. En 22 cubren 484 de 484 casillas y en 23 cubren 491 de 529, sin ataques mutuos en ambos casos. Comprobado comparando fila, columna, suma y diferencia de coordenadas módulo `n`. Dibujar las 38 casillas libres y probar qué cambia al mover una reina.
- **Victoria.** Entregar coordenadas válidas y comprobar las 529 casillas, o certificar que se han excluido todas las configuraciones de hasta 12 reinas. Una construcción por sí sola deja pendiente el mínimo exacto.

## B · La red de 24 puntos · 56/100

**¿Existe un grafo simple de 24 vértices con al menos tres vecinos por vértice y sin ciclos simples de 4, 8 ni 16 aristas?**

- **Estado incierto para 24.** Es un caso de [Erdős 64](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/64.lean). El [teorema 2.1 de este preprint](https://arxiv.org/html/2609.04686v1) excluye hasta 23 vértices y recoge que con 24 se pueden evitar 4 y 8. Queda por contrastar el caso de 16 con trabajos posteriores. Importa incluir grados superiores a tres.
- **Primera jugada.** Recuperar una construcción de 24 vértices que evite 4 y 8, localizar sus ciclos de 16 e intentar romperlos cambiando aristas sin crear ciclos prohibidos. El nivel refleja lo difícil que sería certificar que ninguna red sirve.
- **Victoria.** Exhibir y verificar la red o excluir todas las redes admisibles de 24 vértices con una prueba reproducible. Una red válida refutaría la conjetura general. Una exclusión solo resolvería esta partida.

## C · El recortable imposible · 72/100

**¿Existe una figura de cubos iguales pegados cara con cara, con superficie equivalente a una esfera, que no pueda desplegarse en una sola pieza plana sin solapamientos cortando solo por aristas de los cubos?**

- **Abierto según [TOPP 64](https://topp.openproblem.net/p64)**, ficha revisada el 16 de diciembre de 2026. Hay [familias con solución conocida](https://arxiv.org/abs/2407.01326).
- **Primera jugada.** Elegir una figura que [no admita un corte en un solo camino](https://arxiv.org/abs/1907.08433) e intentar abrirla con cortes ramificados. La dificultad está en demostrar que no se escapa ningún patrón de cortes.
- **Victoria.** Certificar que una figura admisible resiste cualquier despliegue permitido o demostrar que todas se pueden desplegar.

## Tres retos de nivel bajo

Añadidos el 17 de diciembre de 2026. «Estado verificado» significa que he leído la ficha de la fuente ese día y la pregunta sigue sin respuesta allí. De los tres recomiendo **D**: definición limpia, cota que batir y respuesta exacta certificable.

## D · La serpiente en el dónut · 26/100

**¿Cuál es la serpiente más larga en un tablero de 10 × 10 con los bordes opuestos pegados?** Una serpiente es una fila de casillas en la que cada una toca por un lado a la siguiente y ninguna otra pareja de casillas de la serpiente se toca por un lado.

- **Abierto en la fuente.** [OEIS A357359](https://oeis.org/A357359) da 5, 8, 14, 21, 28, 39, 50 para n = 3…9 y no cambia desde el 1 de octubre de 2022. Sus fórmulas dejan a(10) entre 57 y 66: la cota inferior sale del ciclo de 58 casillas de [A357358](https://oeis.org/A357358), que sí llega hasta n = 14. Una búsqueda web no encontró trabajos posteriores sobre el toro. Laguna: una sola consulta.
- **Primera jugada.** Escribir el verificador y reproducir a(3)…a(7) por fuerza bruta. Después codificar el problema para un SAT solver y reproducir a(8) y a(9) antes de atacar 10.
- **Victoria.** Entregar una serpiente de longitud L comprobada casilla a casilla y un certificado de que L + 1 es imposible, revisado con un verificador independiente. Una serpiente de más de 57 casillas ya mejora la cota que se deduce de la ficha y sería un objetivo parcial.

## E · Siete estrellas con catorce rectas · 22/100

**¿Se pueden trazar 14 rectas en el plano de modo que formen 7 estrellas de cinco puntas que no se solapen?**

- **Estado incierto.** [OEIS A356252](https://oeis.org/A356252) da 5, 8, 9, 11, 12, 13 para 1…6 estrellas. Un comentario de septiembre de 2022 dice que a(7) es 14 o 15 y enlaza un dibujo con 15 rectas. La ficha no cambia desde entonces y no enlaza demostraciones de las cotas inferiores. El [problema original de Avilov](https://elementy.ru/problems/1986/Sozvezdiya_iz_pryamykh) admite estrellas no regulares. Falta fijar qué cuenta exactamente como estrella y como solapamiento.
- **Primera jugada.** Fijar la definición a partir del texto de Avilov y de sus dibujos. Programar un contador de estrellas con coordenadas racionales exactas y reproducir 6 estrellas con 13 rectas y 7 con 15.
- **Victoria.** Entregar 14 rectas con coordenadas exactas y las 7 estrellas comprobadas. Demostrar que 14 no bastan es otra partida, en torno a 45.

## 🚧 F · Calentamiento con octógonos · 14/100

**¿Cuántos vértices hacen falta como mínimo para que todo vértice de la red de octógonos y cuadrados de tamaño 11 × 11 tenga un vecino elegido?** Los vértices elegidos también necesitan un vecino elegido.

- **Pendiente en la ficha consultada.** [OEIS A394109](https://oeis.org/A394109) da 2, 8, 12, 24, 35, 48, 68, 92, 108, 138 para n = 1…10. [MathWorld](https://mathworld.wolfram.com/TruncatedSquareLatticeGraph.html) confirma que los bordes opuestos están conectados. La [ficha de la partida](../problems/001-octogonos/README.md) precisa el modelo y las condiciones de victoria.
- **Primera jugada.** Construir el grafo y reproducir los diez términos con programación entera. Si alguno no coincide, la definición es otra.
- **Victoria.** Entregar un conjunto de tamaño mínimo para n = 11 y una prueba de optimalidad reproducible con dos solvers distintos. Sirve sobre todo para rodar el flujo completo de verificador, certificado y diario en una sesión.

**Fuera de la lista.** Bajar un bloque en una celda del [Covering Repository](https://coveringrepository.com/): le daría 32. Hay mejoras de un bloque registradas a diario, alguna ya asistida por IA, y parte de las descargas de partida no son libres.

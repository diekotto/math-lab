**Objetivo científico.** Exhibir al menos 1533 aristas distintas del hipercubo de dimensión nueve sin completar ningún cuadrado. Una sola construcción válida mejoraría en una arista la cota inferior de Bil812 y respondería afirmativamente a la pregunta de la partida.

# A · Construir 1533

## Conseguir un puente más

- [x] 2026-12-18 · [Comprobar los nueve cortes de Bil812](../journal.md). En el corte 0 hay 682 aristas en cada mitad. Las 88 aristas comunes disjuntas limitan los puentes a 168 y el ejemplo ya los usa todos.
- [x] 2026-12-18 · [Probar y certificar los 256 desplazamientos por XOR](../journal.md#18-de-diciembre-de-2026--los-256-desplazamientos). La máscara cero reproduce los 88 pares y 168 puentes. Las otras 255 dan al menos 118 pares.
- [x] 2026-12-18 · [Probar los 28 intercambios de dos bits](../journal.md#18-de-diciembre-de-2026--los-28-intercambios) con 256 desplazamientos cada uno. Máximo de 144 puentes entre las 7168 posiciones.
- [ ] [Cambiar la mitad alta](../hypotheses.md#4-cambiar-la-mitad-alta--pendiente) por las ocho caras de 682 aristas de los otros cortes. Comparar máximos y tiempos con los intercambios. Estimación local para 8 × 256 posiciones al ritmo del último ensayo, unos 2 s de generación y verificación más 2 s de contraste. Parar al hallar 169 puentes o agotar las 2048 posiciones.
- [ ] Si el emparejamiento **máximo** tiene tamaño 87 o menos, obtener una cubierta mínima de vértices. Usar su complemento para elegir 169 puentes y reconstruir las aristas de las dos mitades y los puentes en nueve bits. [Por qué funciona](../proofs/mitades.md).
- [ ] Si falla la muestra, valorar las permutaciones restantes y las parejas de 682 y 681 con 170 puentes antes de ampliar la búsqueda.

## Cuándo hemos terminado

- [ ] Entregar la lista y verificar extremos, distancia de un bit, ausencia de duplicados y los 4608 cuadrados. Contrastar por separado que ninguna pareja de vértices tiene dos vecinos comunes.
- [ ] [Publicar](../roadmap.md#3-publicar-la-aportación) la construcción, el método y ambas comprobaciones. Si llegamos a 1534, conservar todas las aristas y pasar a [D](construir-1534.md).

Agotar los desplazamientos de esta pareja deja abiertas las demás. Solo una exclusión general permitiría responder que no caben 1533.

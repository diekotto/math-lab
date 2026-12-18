**Objetivo científico.** Exhibir al menos 1533 aristas distintas del hipercubo de dimensión nueve sin completar ningún cuadrado. Una sola construcción válida mejoraría en una arista la cota inferior de Bil812 y respondería afirmativamente a la pregunta de la partida.

# A · Construir 1533

## Conseguir un puente más

- [x] 2026-12-18 · [Comprobar los nueve cortes de Bil812](../journal.md). En el corte 0 hay 682 aristas en cada mitad. Las 88 aristas comunes disjuntas limitan los puentes a 168 y el ejemplo ya los usa todos.
- [x] 2026-12-18 · [Probar y certificar los 256 desplazamientos por XOR](../journal.md#18-de-diciembre-de-2026--los-256-desplazamientos). La máscara cero reproduce los 88 pares y 168 puentes. Las otras 255 dan al menos 118 pares.
- [ ] Probar los [28 intercambios de dos bits](../hypotheses.md) con 256 desplazamientos cada uno. Son 7168 posiciones. Al [ritmo medido](../review/2026-12-18-desplazamientos.md) estimamos 3,6 s para generar los certificados y 4,2 s para verificarlos en un proceso local, sin incluir el contraste por flujo. Parar al hallar 169 puentes o agotar esas posiciones y registrar el dominio cubierto.
- [ ] Si el emparejamiento **máximo** tiene tamaño 87 o menos, obtener una cubierta mínima de vértices. Usar su complemento para elegir 169 puentes y reconstruir las aristas de las dos mitades y los puentes en nueve bits. [Por qué funciona](../proofs/mitades.md).
- [ ] Si fallan los intercambios, comparar su coste y resultados con una muestra de otras mitades antes de ampliar la búsqueda. También sirven 682 y 681 aristas con 170 puentes.

## Cuándo hemos terminado

- [ ] Entregar la lista y verificar extremos, distancia de un bit, ausencia de duplicados y los 4608 cuadrados. Contrastar por separado que ninguna pareja de vértices tiene dos vecinos comunes.
- [ ] [Publicar](../roadmap.md#3-publicar-la-aportación) la construcción, el método y ambas comprobaciones. Si llegamos a 1534, conservar todas las aristas y pasar a [D](construir-1534.md).

Agotar los desplazamientos de esta pareja deja abiertas las demás. Solo una exclusión general permitiría responder que no caben 1533.

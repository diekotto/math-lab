**Objetivo científico.** Exhibir al menos 1533 aristas distintas del hipercubo de dimensión nueve sin completar ningún cuadrado. Una sola construcción válida mejoraría en una arista la cota inferior de Bil812 y respondería afirmativamente a la pregunta de la partida.

# A · Construir 1533

## Conseguir un puente más

- [x] 2026-12-18 · [Comprobar los nueve cortes de Bil812](../journal.md). En el corte 0 hay 682 aristas en cada mitad. Las 88 aristas comunes disjuntas limitan los puentes a 168 y el ejemplo ya los usa todos.
- [ ] Aplicar a la mitad alta los [256 desplazamientos por XOR](../hypotheses.md). Con la máscara cero deben reaparecer los 88 pares. Para descartar otra máscara basta exhibir 88 aristas comunes sin extremos compartidos.
- [ ] Si el emparejamiento **máximo** tiene tamaño 87 o menos, obtener una cubierta mínima de vértices. Usar su complemento para elegir 169 puentes y reconstruir las aristas de las dos mitades y los puentes en nueve bits. [Por qué funciona](../proofs/mitades.md).
- [ ] Si fallan las 256 posiciones, guardar los certificados y cerrar ese ensayo. Comparar en pequeño el coste de permutar direcciones con el de cambiar de mitades. También sirven 682 y 681 aristas con 170 puentes.

## Cuándo hemos terminado

- [ ] Entregar la lista y verificar extremos, distancia de un bit, ausencia de duplicados y los 4608 cuadrados. Contrastar por separado que ninguna pareja de vértices tiene dos vecinos comunes.
- [ ] [Publicar](../roadmap.md#3-publicar-la-aportación) la construcción, el método y ambas comprobaciones. Si llegamos a 1534, conservar todas las aristas y pasar a [D](construir-1534.md).

Agotar los desplazamientos de esta pareja deja abiertas las demás. Solo una exclusión general permitiría responder que no caben 1533.

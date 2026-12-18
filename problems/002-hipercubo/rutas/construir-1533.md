**Objetivo científico.** Exhibir al menos 1533 aristas distintas del hipercubo de dimensión nueve sin completar ningún cuadrado. Una sola construcción válida mejoraría en una arista la cota inferior de Bil812 y respondería afirmativamente a la pregunta de la partida.

# A · Construir 1533

## Conseguir un puente más

- [x] 2026-12-18 · [Comprobar los nueve cortes de Bil812](../journal.md). En el corte 0 hay 682 aristas en cada mitad. Las 88 aristas comunes disjuntas limitan los puentes a 168 y el ejemplo ya los usa todos.
- [x] 2026-12-18 · [Probar y certificar los 256 desplazamientos por XOR](../journal.md#18-de-diciembre-de-2026--los-256-desplazamientos). La máscara cero reproduce los 88 pares y 168 puentes. Las otras 255 dan al menos 118 pares.
- [x] 2026-12-18 · [Probar los 28 intercambios de dos bits](../journal.md#18-de-diciembre-de-2026--los-28-intercambios) con 256 desplazamientos cada uno. Máximo de 144 puentes entre las 7168 posiciones.
- [x] 2026-12-18 · [Cambiar la mitad alta por otras ocho caras](../journal.md#18-de-diciembre-de-2026--otras-ocho-mitades). Máximo de 141 puentes entre las 2048 posiciones.
- [x] 2026-12-18 · [Representar la mitad alta mediante un corte](../proofs/mitades.md#el-corte-entre-las-dos-mitades). Los cambios de uno a siete vértices pierden al menos dos aristas.
- [x] 2026-12-18 · [Comprobar los cambios de ocho vértices](../journal.md#18-de-diciembre-de-2026--ocho-vértices). El único que conserva 682 deja 96 pares disjuntos y 160 puentes.
- [x] 2026-12-18 · [Comprobar los cambios de nueve vértices](../journal.md#18-de-diciembre-de-2026--nueve-vértices). Todos pierden al menos dos aristas interiores.
- [x] 2026-12-18 · [Comprobar los cambios de diez vértices](../journal.md#18-de-diciembre-de-2026--diez-vértices). Reparto 4 + 6 descartado. Dos ciclos de 5 + 5 conservan 682, con un máximo de 160 puentes entre ambos casos.
- [x] 2026-12-18 · [Comprobar los cambios de once vértices](../journal.md#18-de-diciembre-de-2026--once-vértices). Solo tres extensiones conservan 682. En cada una hay 97 pares disjuntos y 159 puentes compatibles.
- [x] 2026-12-18 · [Comprobar los cambios de doce vértices](../journal.md#18-de-diciembre-de-2026--doce-vértices). Tres conjuntos de reparto 6 + 6 conservan 682 y admiten 160, 158 y 158 puentes.
- [x] 2026-12-18 · [Comprobar los cambios de trece vértices](../journal.md#18-de-diciembre-de-2026--trece-vértices). Cuatro admiten 159 puentes y dos admiten 157.
- [x] 2026-12-18 · [Comprobar los cambios de catorce vértices](../journal.md#18-de-diciembre-de-2026--catorce-vértices). Cinco admiten 158 puentes y dos admiten 156.
- [x] 2026-12-18 · [Comprobar los cambios de quince vértices](../journal.md#18-de-diciembre-de-2026--quince-vértices). Los cuatro que conservan 682 admiten 157 puentes.
- [x] 2026-12-18 · [Comprobar los cambios de dieciséis vértices](../journal.md#18-de-diciembre-de-2026--dieciséis-vértices). Tres admiten 156 puentes y otro admite 168. Este último da un [segundo testigo de 1532](../experiments/testigo_dieciseis.txt) con todos sus cortes saturados de puentes.
- [x] 2026-12-18 · [Revisar la cota de 1532 con cuadrados impares](../review/2026-12-18-cuadrados-impares.md) y [comprobar los dos empates](../review/2026-12-18-contraste-cuadrados-impares.md) en las 62 filas disponibles.
- [ ] Para dos mitades de 682 con cuadrados impares, estudiar si algún subconjunto del color menor puede [ganar suficientes puentes](../proofs/cuadrados-impares.md#4-consecuencia-para-los-puentes) al sustituir a sus vecinos del otro color.
- [ ] Barrido en pausa al iniciar 20. Validar el [ejecutor por bloques](../experiments/ruta_a.md), su reanudación y la cobertura de 17 a 19 antes de usar esos recuentos en una exclusión.
- [ ] Como alternativa, [intercambiar dos direcciones de la cara con el bit 2 fijo en cero](../hypotheses.md#5-permutar-la-mejor-de-las-ocho-caras--pendiente) y probar las 256 traslaciones por intercambio. Comparar el grupo de color mayor con el óptimo. Estimación local de 7 s de generación y verificación más 8 s de contraste. Parar al hallar 169 puentes o agotar las 7168 posiciones.
- [ ] Si el emparejamiento **máximo** tiene tamaño 87 o menos, obtener una cubierta mínima de vértices. Usar su complemento para elegir 169 puentes y reconstruir las aristas de las dos mitades y los puentes en nueve bits. [Por qué funciona](../proofs/mitades.md).
- [ ] Si falla el ensayo, comparar el coste de más permutaciones con el de buscar parejas de 682 y 681 con 170 puentes. Quitar una arista de una pareja ya descartada no basta, por el [argumento de los pares disjuntos](../proofs/mitades.md#alcance-del-primer-ensayo).

## Cuándo hemos terminado

- [ ] Entregar la lista y verificar extremos, distancia de un bit, ausencia de duplicados y los 4608 cuadrados. Contrastar por separado que ninguna pareja de vértices tiene dos vecinos comunes.
- [ ] [Publicar](../roadmap.md#3-publicar-la-aportación) la construcción, el método y ambas comprobaciones. Si llegamos a 1534, conservar todas las aristas y pasar a [D](construir-1534.md).

Agotar los desplazamientos de esta pareja deja abiertas las demás. Solo una exclusión general permitiría responder que no caben 1533.

**Objetivo científico.** Construir un subgrafo del hipercubo de dimensión nueve con 1534 aristas y sin cuadrados. Alcanzaría la cota superior publicada y determinaría el máximo exacto, siempre que se sostenga la cota de 682 en dimensión ocho.

# D · Construir 1534

## Encontrar 170 puentes

- [x] 2026-12-18 · [Identificar el corte necesario](../proofs/mitades.md). Podemos buscar dos mitades de 682 aristas cada una y 170 puentes. Toda solución tendría al menos cinco cortes así.
- [ ] Buscar dos mitades sin cuadrados cuyas aristas comunes se puedan cubrir con 86 vértices o menos. El [corte 0 conocido](../journal.md) exige 88. Si al estudiar otra posición encontramos 87 aristas comunes disjuntas, descartarla para esta ruta.
- [ ] Elegir 170 vértices fuera de la cubierta y unir sus dos copias. Si el máximo de puentes es 169, conservar la pareja para [A](construir-1533.md).

## Cuándo hemos terminado

- [ ] Comprobar las 1534 aristas distintas en nueve bits, los 4608 cuadrados y el criterio de vecinos comunes. Recontar los nueve cortes como control de la condición de los cinco cortes completos.
- [ ] [Publicar](../roadmap.md#3-publicar-la-aportación) la lista y los verificadores. Distinguir la construcción de la prueba de optimalidad, que usa la [cota de Zhou y colaboradores](../literature.md). Si se demuestra [B](descartar-1534.md), cerrar esta búsqueda.

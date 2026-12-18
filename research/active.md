# Partida activa · 002 · Romper todos los cuadrados

18 de diciembre de 2026 · [Objetivo G](../problems/002-hipercubo/README.md) · [Hoja de ruta](../problems/002-hipercubo/roadmap.md) · [Diario](../problems/002-hipercubo/journal.md) · [Otros candidatos](candidates.md) · [Fuentes y formas de verificación](sources.md)

**¿Caben 1533 aristas sin cuadrados en el hipercubo de dimensión nueve?** Comprobadas 1532. En los nueve cortes del ejemplo, cambiar solo los puentes no basta. En el corte 0 las dos mitades tienen 682 aristas y admiten 168 puentes. Falta uno.

**Ruta A en curso** · Al variar [el corte entre las mitades originales](../problems/002-hipercubo/proofs/mitades.md#el-corte-entre-las-dos-mitades) en uno a dieciséis vértices, treinta conjuntos conservan 682 aristas. Uno de los [cuatro cambios de dieciséis](../problems/002-hipercubo/journal.md#18-de-diciembre-de-2026--dieciséis-vértices) alcanza 168 puentes y da un [segundo testigo de 1532 no isomorfo al de Bil812](../problems/002-hipercubo/proofs/mitades.md#un-segundo-testigo-de-1532). Quedan abiertas la novedad y la compensación de pérdidas interiores con más puentes. [Siguiente jugada](../problems/002-hipercubo/roadmap.md#2-recolocar-una-mitad) · Validar el [ejecutor desatendido](../problems/002-hipercubo/experiments/ruta_a.md) y contrastar el resultado preliminar de diecisiete.

## En pausa · 001 · Calentamiento con octógonos

[Objetivo F](../problems/001-octogonos/README.md) · [Hoja de ruta](../problems/001-octogonos/roadmap.md) · [Diario](../problems/001-octogonos/journal.md)

**11 × 11 resuelto localmente.** [165 marcas bastan y 164 son imposibles](../problems/001-octogonos/proofs/once.md). Prueba asistida por ordenador con [contraste independiente del modelo reducido](../problems/001-octogonos/review/2026-12-17-tercera-revision.md). Pendientes la revisión externa y la novedad.

**Familia.** Para n = 6k + 5 tenemos una construcción de n(4n + 1)/3 marcas. Falta la cota inferior general. Al retomar, estudiar si se pueden descartar 390 marcas en 17 × 17. El [cuaderno](../problems/001-octogonos/review/2026-12-18-octogonos-a-mano.md) explica por qué los excesos no tienen que cerrar una vuelta. Una [segunda exclusión de 164 con pesos](../problems/001-octogonos/proofs/invariante.md) convierte la cota general en una conjetura algebraica, pendiente de revisión humana.

**OEIS en pausa por decisión del jugador.** Conservamos la [propuesta para 11 y 12](../problems/001-octogonos/review/oeis.md) sin enviar. El bronce sigue pendiente.

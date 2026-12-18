# Partida activa · 002 · Romper todos los cuadrados

18 de diciembre de 2026 · [Objetivo G](../problems/002-hipercubo/README.md) · [Hoja de ruta](../problems/002-hipercubo/roadmap.md) · [Diario](../problems/002-hipercubo/journal.md) · [Otros candidatos](candidates.md) · [Fuentes y formas de verificación](sources.md)

**¿Caben 1533 aristas sin cuadrados en el hipercubo de dimensión nueve?** Comprobadas 1532. En los nueve cortes del ejemplo, cambiar solo los puentes no basta. En el corte 0 las dos mitades tienen 682 aristas y admiten 168 puentes. Falta uno.

**Ruta A en curso** · En las [2048 posiciones de otras ocho mitades altas](../problems/002-hipercubo/journal.md#18-de-diciembre-de-2026--otras-ocho-mitades), el máximo es 141 puentes. En todas, el grupo de color mayor alcanza el óptimo certificado. Volvemos a las dos mitades originales. [Variar el corte](../problems/002-hipercubo/proofs/mitades.md#el-corte-entre-las-dos-mitades) en un conjunto de uno a siete vértices cuesta al menos dos aristas. Con [ocho cambios](../problems/002-hipercubo/journal.md#18-de-diciembre-de-2026--ocho-vértices) solo una elección conserva 682 y deja 160 puentes. [Siguiente jugada](../problems/002-hipercubo/roadmap.md#2-recolocar-una-mitad) · Acotar los cambios de nueve vértices que podrían conservar 682 y admitir 169 puentes.

## En pausa · 001 · Calentamiento con octógonos

[Objetivo F](../problems/001-octogonos/README.md) · [Hoja de ruta](../problems/001-octogonos/roadmap.md) · [Diario](../problems/001-octogonos/journal.md)

**11 × 11 resuelto localmente.** [165 marcas bastan y 164 son imposibles](../problems/001-octogonos/proofs/once.md). Prueba asistida por ordenador con [contraste independiente del modelo reducido](../problems/001-octogonos/review/2026-12-17-tercera-revision.md). Pendientes la revisión externa y la novedad.

**Familia.** Para n = 6k + 5 tenemos una construcción de n(4n + 1)/3 marcas. Falta la cota inferior general. Al retomar, estudiar si se pueden descartar 390 marcas en 17 × 17. El [cuaderno](../problems/001-octogonos/review/2026-12-18-octogonos-a-mano.md) explica por qué los excesos no tienen que cerrar una vuelta. Una [segunda exclusión de 164 con pesos](../problems/001-octogonos/proofs/invariante.md) convierte la cota general en una conjetura algebraica, pendiente de revisión humana.

**OEIS en pausa por decisión del jugador.** Conservamos la [propuesta para 11 y 12](../problems/001-octogonos/review/oeis.md) sin enviar. El bronce sigue pendiente.

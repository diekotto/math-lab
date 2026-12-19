# Sin partida activa

## En pausa · 002 · Romper todos los cuadrados

19 de diciembre de 2026 · [Objetivo G](../problems/002-hipercubo/README.md) · [Hoja de ruta](../problems/002-hipercubo/roadmap.md) · [Diario](../problems/002-hipercubo/journal.md) · [Otros candidatos](candidates.md) · [Fuentes y formas de verificación](sources.md)

**¿Caben 1533 aristas sin cuadrados en el hipercubo de dimensión nueve?** La [definición y el verificador en Lean](../problems/002-hipercubo/review/2026-12-19-solucion.md) ya están conectados. Comprobadas 1532. En el [testigo con 320 cuadrados pares](../problems/002-hipercubo/proofs/testigo-320.md) hay dos caras de 682 y 168 puentes en el corte 2. Falta una arista.

**[Ruta A · Construir 1533](../problems/002-hipercubo/rutas/construir-1533.md)** · El [barrido por cortes](../problems/002-hipercubo/proofs/dos-mitades-impares.md) queda cerrado para esta búsqueda. [Siguiente jugada](../problems/002-hipercubo/roadmap.md#2-construir-1533-aristas) · En las 240 posiciones del ciclo, [fijar 400 decisiones](../problems/002-hipercubo/journal.md#cuatrocientas-decisiones) impide pasar de 1532 incluso cambiando las 1904 restantes. Para conservar los 80 enlaces centrales necesitamos otro patrón entre los niveles 3 y 4. [Variar el nivel 4 y los enlaces](../problems/002-hipercubo/journal.md#cambiar-los-enlaces-y-el-nivel-4) vuelve a dar 1532. El bloqueo es construir a la vez los niveles 3 y 4 sin completar cuadrados entre capas.

## En pausa · 001 · Calentamiento con octógonos

[Objetivo F](../problems/001-octogonos/README.md) · [Hoja de ruta](../problems/001-octogonos/roadmap.md) · [Diario](../problems/001-octogonos/journal.md)

**11 × 11 resuelto localmente.** [165 marcas bastan y 164 son imposibles](../problems/001-octogonos/proofs/once.md). Prueba asistida por ordenador con [contraste independiente del modelo reducido](../problems/001-octogonos/review/2026-12-17-tercera-revision.md). Pendientes la revisión externa y la novedad.

**Familia.** Para n = 6k + 5 tenemos una construcción de n(4n + 1)/3 marcas. Falta la cota inferior general. Al retomar, estudiar si se pueden descartar 390 marcas en 17 × 17. El [cuaderno](../problems/001-octogonos/review/2026-12-18-octogonos-a-mano.md) explica por qué los excesos no tienen que cerrar una vuelta. Una [segunda exclusión de 164 con pesos](../problems/001-octogonos/proofs/invariante.md) convierte la cota general en una conjetura algebraica, pendiente de revisión humana.

**OEIS en pausa por decisión del jugador.** Conservamos la [propuesta para 11 y 12](../problems/001-octogonos/review/oeis.md) sin enviar. El bronce sigue pendiente.

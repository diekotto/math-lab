# Partida activa · 002 · Romper todos los cuadrados

19 de diciembre de 2026 · [Objetivo G](../problems/002-hipercubo/README.md) · [Hoja de ruta](../problems/002-hipercubo/roadmap.md) · [Diario](../problems/002-hipercubo/journal.md) · [Otros candidatos](candidates.md) · [Fuentes y formas de verificación](sources.md)

**¿Caben 1533 aristas sin cuadrados en el hipercubo de dimensión nueve?** Comprobadas 1532. En los nueve cortes del ejemplo, cambiar solo los puentes no basta. En el corte 0 las dos mitades tienen 682 aristas y admiten 168 puentes. Falta uno.

**Ruta A en curso** · La [exclusión de dos mitades con cuadrados impares](../problems/002-hipercubo/proofs/dos-mitades-impares.md) cubre los cambios de corte de cualquier tamaño y los puentes mixtos. Barrido en pausa al iniciar 21. [Siguiente jugada](../problems/002-hipercubo/roadmap.md#2-recolocar-una-mitad) · En cada corte mínimo hace falta [una cara de 682 con al menos 22 cuadrados pares o una de 681 con al menos 17](../problems/002-hipercubo/proofs/veinte.md). A lo sumo [seis direcciones pueden tener una cara impar](../problems/002-hipercubo/proofs/siete-caras.md). En general hacen falta [40 cuadrados pares](../problems/002-hipercubo/proofs/cuarenta.md) como mínimo, en [seis direcciones o más](../problems/002-hipercubo/proofs/cinco.md). Los cuadrados pares deben dejar [desequilibrio en cada paridad](../problems/002-hipercubo/proofs/compensacion.md). [Cada grado siete restringe las tres capas próximas](../problems/002-hipercubo/proofs/grados-altos.md). [Con 1533 y $Z\le O$ hacen falta siete direcciones activas](../problems/002-hipercubo/proofs/siete-direcciones.md). [Con 1534 y $Z-O\le1$ hacen falta ocho direcciones activas](../problems/002-hipercubo/proofs/proyecciones.md). Si los cuadrados pares son de dos lados contiguos y cruzan una partición de dos y siete direcciones, [el máximo es 1532](../problems/002-hipercubo/proofs/diagonales.md). Desde los niveles impares 1530 y 1531 hacen falta [cuatro retiradas como mínimo](../problems/002-hipercubo/proofs/tres-retiradas.md). Para ganar hay que [retirar aristas en al menos ocho direcciones](../problems/002-hipercubo/proofs/dos-direcciones.md) de cada uno de seis ejemplos de 1532.

## En pausa · 001 · Calentamiento con octógonos

[Objetivo F](../problems/001-octogonos/README.md) · [Hoja de ruta](../problems/001-octogonos/roadmap.md) · [Diario](../problems/001-octogonos/journal.md)

**11 × 11 resuelto localmente.** [165 marcas bastan y 164 son imposibles](../problems/001-octogonos/proofs/once.md). Prueba asistida por ordenador con [contraste independiente del modelo reducido](../problems/001-octogonos/review/2026-12-17-tercera-revision.md). Pendientes la revisión externa y la novedad.

**Familia.** Para n = 6k + 5 tenemos una construcción de n(4n + 1)/3 marcas. Falta la cota inferior general. Al retomar, estudiar si se pueden descartar 390 marcas en 17 × 17. El [cuaderno](../problems/001-octogonos/review/2026-12-18-octogonos-a-mano.md) explica por qué los excesos no tienen que cerrar una vuelta. Una [segunda exclusión de 164 con pesos](../problems/001-octogonos/proofs/invariante.md) convierte la cota general en una conjetura algebraica, pendiente de revisión humana.

**OEIS en pausa por decisión del jugador.** Conservamos la [propuesta para 11 y 12](../problems/001-octogonos/review/oeis.md) sin enviar. El bronce sigue pendiente.

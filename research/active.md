# Partida activa · 003 · Siete colores para 79

20 de diciembre de 2026 · [Erdős 160](../problems/003-erdos-160/README.md) · [Hoja de ruta](../problems/003-erdos-160/roadmap.md) · [Diario](../problems/003-erdos-160/journal.md) · [Antecedentes](../problems/003-erdos-160/literature.md) · [Otros candidatos](candidates.md)

**¿Bastan siete colores para que cada progresión aritmética de cuatro términos entre 1 y 79 tenga al menos tres colores?** Ganamos con una lista válida o con una prueba de imposibilidad. El problema general queda fuera de esta partida.

**[Caso libre en curso](../problems/003-erdos-160/roadmap.md#3-si-la-construcción-se-atasca).** Las [ocho mejores listas](../problems/003-erdos-160/proofs/un-fallo.md) dejan un fallo entre 1001. Cualquier obstrucción necesitaría [al menos 507 filas](../problems/003-erdos-160/proofs/ternas.md), incluidas [dieciséis concretas](../problems/003-erdos-160/lean/Erdos160/Restricciones.lean). La [clasificación bajo reflexión](../problems/003-erdos-160/proofs/reflexion.md) da máximo 74 y máximo impar 71. [Nota y verificación](../problems/003-erdos-160/review/2026-12-20-reflexion.md) pendientes de revisión humana. Una solución de 79 tendría que [carecer de simetrías afines no triviales módulo 79](../problems/003-erdos-160/proofs/afines.md).

**Subconjuntos.** [Todo subconjunto propio](../problems/003-erdos-160/proofs/omisiones.md) admite siete colores. Los [grupos impares](../problems/003-erdos-160/review/2026-12-20-506.md) garantizan 506 progresiones. El [enunciado conjunto en Lean](../problems/003-erdos-160/lean/Erdos160/Obstruccion.lean) pasó las [dos comprobaciones en limpio](../problems/003-erdos-160/review/2026-12-20-506.md#reproducción-del-paquete). Falta una lista común para todo el intervalo o su exclusión. [Hasta 30 minutos por ejecución local](../problems/003-erdos-160/journal.md#20-de-diciembre-de-2026--recorridos-exteriores), sin cuota acumulada ni AWS.

**Interiores.** Las [17 particiones de 77 estudiadas](../problems/003-erdos-160/proofs/interiores77.md) no se pueden ampliar a 79 ni compartir con una solución un bloque de 21. Los [cruces de dos listas](../problems/003-erdos-160/proofs/un-fallo.md#cruzar-dos-listas) con un color común también quedan excluidos. Las [145 listas de 76](../problems/003-erdos-160/proofs/paridad76.md) permiten descartar 736 patrones de 28 puntos alternos. Los [reinicios y las proyecciones](../problems/003-erdos-160/journal.md#20-de-diciembre-de-2026--de-79-a-80-y-vuelta) dieron nuevos conjuntos de fallos.

**Cota inferior.** Se ha reproducido el máximo de 53 para seis colores y se han [clasificado sus 99 formas](../problems/003-erdos-160/proofs/seis.md). Con siete colores, un tramo de 53 que use seis solo cabe hasta longitud 58. [Alcance de la prueba](../problems/003-erdos-160/review/2026-12-20-seis.md). Las 198 particiones se identifican con [ocho preguntas adaptativas o 22 fijas](../problems/003-erdos-160/proofs/preguntas.md). La [nota conjunta pasó la reproducción limpia](../problems/003-erdos-160/review/2026-12-20-seis.md#reproducción-del-paquete). La [medición de cobertura](../problems/003-erdos-160/journal.md#20-de-diciembre-de-2026--aprender-de-las-99-clases) condujo a [33 clases adicionales en 76](../problems/003-erdos-160/proofs/paridad76.md#otro-centro-de-76). [Otras dos por desplazamiento](../problems/003-erdos-160/proofs/paridad76.md#dos-clases-más-al-desplazar-la-lista) elevan el total a 180. [Cada tramo de 59 de una lista de 79 necesita dos apariciones de cada color](../problems/003-erdos-160/proofs/ausencias.md). El mínimo es siete al quitar cualquier punto de 61 a 79. Se conocen [los 3160 mínimos hasta 79](../problems/003-erdos-160/proofs/fronteras.md). Los [59 386 centros de 29](../problems/003-erdos-160/journal.md#20-de-diciembre-de-2026--centros-de-29-con-dos-cambios) no se han podido completar ni con dos cambios. Los [pesos adaptativos](../problems/003-erdos-160/journal.md#20-de-diciembre-de-2026--fallos-persistentes) dieron una clase adicional en 76. Se estudia [cuánto suman los dos colores más frecuentes](../problems/003-erdos-160/hypotheses.md#cuánto-pueden-ocupar-dos-colores-juntos).

**Omisiones en 80.** Se ha probado la garantía de [77 puntos cualesquiera, 3147 pares de huecos y 54 huecos individuales](../problems/003-erdos-160/proofs/ochenta.md). Las dos ventanas de 79 consecutivos siguen pendientes. [Revisión](../problems/003-erdos-160/review/2026-12-20-ochenta.md).

**Repeticiones.** Una solución tendría [20 ventanas distintas de longitud 60](../problems/003-erdos-160/proofs/ventanas60.md). El [máximo con dos bloques idénticos contiguos de al menos ocho cifras cada uno](../problems/003-erdos-160/proofs/ciclos.md) es 72. [Revisión de los cálculos externos y de la parte formal](../problems/003-erdos-160/review/2026-12-20-ciclos.md).

## En pausa · 002 · Romper todos los cuadrados

[Objetivo G](../problems/002-hipercubo/README.md) · [Hoja de ruta](../problems/002-hipercubo/roadmap.md) · [Diario y pausa](../problems/002-hipercubo/journal.md#19-de-diciembre-de-2026--pausa-de-la-partida-002)

**¿Caben 1533 aristas sin cuadrados en el hipercubo de dimensión nueve?** Comprobadas 1532. La [definición y el verificador en Lean](../problems/002-hipercubo/review/2026-12-19-solucion.md) ya están conectados.

**[Ruta C · Descartar 1533](../problems/002-hipercubo/rutas/descartar-1533.md)** · [Al retomar](../problems/002-hipercubo/roadmap.md#al-retomar--descartar-1533), leer los dos scripts de verificación de Zhou y colaboradores antes de reproducir los certificados de 682, de los que dependen la cota de 1534 y el manuscrito. **Bloqueo.** No sabemos cubrir todas las parejas de caras de 682 ni si el reparto de ocho dimensiones deja margen en nueve.

**[Ruta A · Construir 1533](../problems/002-hipercubo/rutas/construir-1533.md)** · En pausa, sin descartar. Las búsquedas ancladas al ciclo de 240 posiciones devuelven siempre 1532 y la [búsqueda sin ancla](../problems/002-hipercubo/journal.md#19-de-diciembre-de-2026--recocido-con-giros-por-bloques) vuelve a la familia impar. Queda sin decidir la elección conjunta de los niveles 3 y 4.

## En pausa · 001 · Calentamiento con octógonos

[Objetivo F](../problems/001-octogonos/README.md) · [Hoja de ruta](../problems/001-octogonos/roadmap.md) · [Diario](../problems/001-octogonos/journal.md)

**11 × 11 resuelto localmente.** [165 marcas bastan y 164 son imposibles](../problems/001-octogonos/proofs/once.md). Prueba asistida por ordenador con [contraste independiente del modelo reducido](../problems/001-octogonos/review/2026-12-17-tercera-revision.md). Pendientes la revisión externa y la novedad.

**Familia.** Para n = 6k + 5 tenemos una construcción de n(4n + 1)/3 marcas. Falta la cota inferior general. Al retomar, estudiar si se pueden descartar 390 marcas en 17 × 17. El [cuaderno](../problems/001-octogonos/review/2026-12-18-octogonos-a-mano.md) explica por qué los excesos no tienen que cerrar una vuelta. Una [segunda exclusión de 164 con pesos](../problems/001-octogonos/proofs/invariante.md) convierte la cota general en una conjetura algebraica, pendiente de revisión humana.

**OEIS en pausa por decisión del jugador.** Conservamos la [propuesta para 11 y 12](../problems/001-octogonos/review/oeis.md) sin enviar. El bronce sigue pendiente.

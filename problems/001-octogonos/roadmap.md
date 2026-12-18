# Partida 001 · Hoja de ruta

**En pausa desde el 18 de diciembre de 2026.** [Último resultado y punto de retorno](journal.md#18-de-diciembre-de-2026--pausa-de-la-partida).

**Bronce** · Conseguir que una revisión aprobada de [A394109](https://oeis.org/A394109) incorpore a(11) = 165. [Nota de reproducción](review/oeis.md). Sin envío.

## 1. Resolver el tablero de 11 × 11

- [x] 2026-12-17 · Reproducir los diez valores conocidos con [dos modelos](journal.md).
- [x] 2026-12-17 · Construir una [banda de 165 marcas](proofs/once.md) y comprobar la cobertura de los 484 vértices.
- [x] 2026-12-17 · Excluir 164 marcas o menos por [enumeración de 247 perfiles](experiments/once.py).
- [x] 2026-12-17 · Confirmar el óptimo con [CP-SAT sobre el grafo original](review/2026-12-17-auditoria.md), sin la reducción a parejas.
- [x] 2026-12-17 · [Repetir la auditoría interna](review/2026-12-17-contraste-auditoria.md) y contrastar el cierre de filas.
- [x] 2026-12-17 · Confirmar el óptimo con [SCIP y HiGHS](review/2026-12-17-tercera-revision.md) sobre el modelo directo.

## 2. Determinar qué aportamos

- [x] 2026-12-17 · Comprobar el [historial público de A394109](literature.md). La revisión 5 termina en 138 para n = 10.
- [x] 2026-12-17 · [Buscar el valor 165 y cotas que lo impliquen](literature.md) bajo otros nombres del grafo. Comprobada la [equivalencia con el nanotoro romboidal](experiments/contraste_nanotoro.py).
- [x] 2026-12-17 · [Distinguir los antecedentes del valor, la construcción y el método de exclusión](literature.md#construcción-y-exclusión). La prioridad sigue abierta.
- [x] 2026-12-17 · [Revisar paso a paso](review/2026-12-17-paso-a-paso.md) el modelo directo, la eliminación de parejas dobles y la exhaustividad del cierre. Revisión interna del asistente.
- [x] 2026-12-17 · Revisar la [fila 0](review/2026-12-17-paso-a-paso.md), el [lema de intercambio y el relleno](proofs/once.md#por-qué-basta-excluir-164-sin-parejas-dobles). Registrar el alcance de las [comprobaciones](journal.md).
- [x] 2026-12-17 · Justificar el cierre de las once filas y comprobar un [recorrido que recupera B₀ pero cambia B₁₀](review/2026-12-17-paso-a-paso.md).

## 3. Explorar la familia de tableros

Al retomar, distinguir las parejas libres de los vértices que reciben exceso.

- [x] 2026-12-18 · [Construir y comprobar la banda](review/2026-12-18-octogonos-a-mano.md#8-qué-aporta-esto-al-11--11) para $n=6k+5$, con $k\geq 0$. Da la cota superior $n(4n+1)/3$.
- [x] 2026-12-18 · Contrastar la [prueba del 5 × 5 por filas](proofs/cinco.md) con el [cierre por tres casos](review/2026-12-18-octogonos-a-mano.md#donde-lo-dejamos).
- [x] 2026-12-18 · [Enumerar los óptimos de fichas de 5 y 7](experiments/fichas.py). El [contraejemplo de una marca](review/2026-12-18-octogonos-a-mano.md#contraejemplo-con-una-sola-marca) abre la diagonal de excesos también en 11.
- [x] 2026-12-18 · Calcular con el [modelo directo](journal.md) los tableros de 12 a 17, con 10 minutos por tamaño y solver. Cierran 12 y 15, con 192 y 300.
- [x] 2026-12-18 · Cerrar los tableros pares con el [modelo de media clase](experiments/mitad.py). 16 da 350 con tres solvers. 14 da 272 con HiGHS, pendiente de un segundo solver.
- [x] 2026-12-18 · Excluir 164 en 11 × 11 por una [segunda vía con pesos módulo 23 y 43](proofs/invariante.md), con [dos implementaciones](journal.md#18-de-diciembre-de-2026--basta-el-álgebra-para-excluir-164). Pendiente de revisión humana.
- [ ] Demostrar o refutar que, para $n=6k+5$, menos de $n$ huecos no suman cero en todos los pesos. Comprobado para 5 y 11.
- [ ] **Siguiente jugada** · Al retomar, intentar refutar la optimalidad en 17 × 17 buscando una configuración de 390 marcas o menos. Primer intento interrumpido a los 10 minutos por solver: mejor solución 391, cota inferior 388.
- [ ] Comparar el resultado con la literatura y decidir si merece la pena buscar una prueba general.

## 4. Formalizar en Lean

- [x] 2026-12-17 · Estimar el trabajo de cierre. De las [61 clases](review/2026-12-17-lean-publicacion.md), seis necesitaron comprobar el regreso al origen.
- [x] 2026-12-17 · Comprobar que la exclusión [no necesita el giro ni la traslación](experiments/sin_simetria.py). Quedan 1815 perfiles sin cierre.
- [ ] Fijar versiones, formalizar el tablero y verificar la construcción de 165.
- [ ] Demostrar que cualquier solución menor conduce a uno de los perfiles examinados.
- [ ] Certificar la exclusión, compilar el teorema completo y auditar sus axiomas.

## 5. Proponer el término a OEIS si sigue pendiente

- [x] 2026-12-18 · Preparar y ejecutar la [nota reproducible de 11 y 12](review/oeis.md).
- [x] 2026-12-18 · Revisar la [ficha, las ediciones pendientes y las normas de contribución y uso de IA](literature.md#comprobación-editorial-del-18-de-diciembre-de-2026).
- [ ] Completar la revisión humana de la [nota](review/oeis.md) para proponer juntos a(11) = 165 y a(12) = 192.
- [ ] Volver a comprobar la ficha y los borradores desde la cuenta de colaborador antes de editar.
- [ ] Con autorización, proponer la ampliación y registrar el envío.
- [ ] Atender las observaciones y enlazar la revisión pública que incorpore el término, si se acepta.

## 6. Publicar un artículo si hay una aportación suficiente

- [ ] Justificar el interés del resultado, elegir revista y revisar su política antes de difundir materiales.
- [ ] Redactar el manuscrito y reproducir los cálculos desde un entorno limpio.
- [ ] Con autorización, enviar el artículo y registrar los dictámenes y las respuestas.
- [ ] Registrar la aceptación cuando llegue la confirmación editorial.
- [ ] Comprobar la publicación y enlazar la referencia definitiva y los materiales reproducibles.

# Siete colores para 79 · Hoja de ruta

19 de diciembre de 2026 · [Enunciado y victoria](README.md) · [Diario](journal.md) · [Fuentes](literature.md)

**Objetivo.** Decidir si bastan siete colores para 79 posiciones. Buscamos primero una lista porque bastaría una sola para responder y cualquiera podría verificarla. [Hipótesis y controles](hypotheses.md).

## 1. Comprobar el punto de partida

- [x] 2026-12-19 · [Contrastar el enunciado y localizar el antecedente de 78](literature.md). Queda abierta la cuestión de la prioridad.
- [x] 2026-12-19 · [Controles de la selección](journal.md#controles-previos). Con la definición local de Lean se verificaron 78 con siete colores y 79 con ocho.
- [x] 2026-12-19 · [Reproducir la extensión publicada de 77 a 78](journal.md#19-de-diciembre-de-2026--los-dos-extremos). A la derecha sirven exactamente 0 y 6.

## 2. Dejar libres los dos extremos

Proponemos elegir los colores de las posiciones 2 a 78 y mirar qué se puede poner en 1 y 79. Toda solución tiene uno de estos interiores de 77 posiciones. Así evitamos quedarnos atados a la lista conocida de 78.

| Progresiones | Cuántas | Cómo comprobarlas |
|---|---:|---|
| Dentro de 2 a 78 | 950 | Contar las que tienen menos de tres colores. |
| Empiezan en 1 y terminan antes de 79 | 25 | Para cada salto de 1 a 25, mirar los otros tres puntos. |
| Terminan en 79 y empiezan después de 1 | 25 | Aplicar la misma regla desde la derecha. |
| Tocan ambos extremos | 1 | Comprobar $(1,27,53,79)$ con los dos colores elegidos. |

**Regla de los tres puntos.** Si los tres tienen el mismo color, es imposible llegar a tres colores añadiendo un punto. Si usan dos, hay que elegir uno distinto de ambos. Si usan tres, cualquiera vale. Es el criterio del [artículo de 78](literature.md#qué-aprendemos-de-la-construcción-de-78). Aquí lo aplicamos a los dos lados y reservamos la progresión común para el final.

- [x] 2026-12-19 · [Contrastar los fallos para cada pareja](experiments/extremos.mjs) con el recuento directo, incluidos un control de ocho colores y listas dañadas.
- [x] 2026-12-19 · [Ensayar otros interiores](journal.md#19-de-diciembre-de-2026--un-fallo). Queda un solo fallo en la mejor lista encontrada.
- [ ] **Siguiente jugada** · Comparar la búsqueda de 79 con un control a ciegas sobre 78, tratando de escapar de los ejemplos bloqueados.
- [ ] Registrar listas, semillas, tiempo y conflictos. Si reaparecen los mismos bloqueos, revisar qué cambios los provocan antes de ampliar la búsqueda. Estimar recursos y acordar un límite de parada antes de cualquier cálculo intensivo.

## 3. Si la construcción se atasca

- [x] 2026-12-19 · [Modelo SAT por parejas de colores](experiments/modelo.py) y contraste con enumeración directa en cuatro casos pequeños.
- [x] 2026-12-19 · [Reparaciones conservando clases de color](proofs/plantillas.md). Los casos excluidos son restringidos.

Una búsqueda interrumpida, un mínimo de un fallo o el agotamiento de una familia dejan la pregunta abierta. Para concluir que siete son imposibles necesitamos una prueba completa, por ejemplo una traducción justificada a SAT y un certificado de imposibilidad verificable de forma independiente.

## 4. Verificar y preparar la entrega

- [x] 2026-12-19 · [Equivalencia en Lean para todo tamaño y toda paleta](lean/Erdos160/Problema.lean) y [control de la lista con un fallo](lean/Erdos160/Controles.lean).

- [ ] **Si encontramos una lista**, guardar las 79 cifras, verificar longitud, paleta y las 1001 progresiones sin depender del buscador. Demostrar en Lean que el verificador con índices desde cero refleja el enunciado desde uno, compilar el teorema y revisar sus axiomas. Justificar por separado la cota de seis si afirmamos el mínimo exacto.
- [ ] **Si hay una exclusión**, auditar la cobertura completa y repetir la comprobación del certificado con un verificador independiente. Conservar también el ejemplo de ocho colores.
- [ ] Para la vía que prospere, repetir la búsqueda de antecedentes y reproducir el resultado desde un entorno limpio. Preparar una nota, datos, versiones y prueba con atribuciones. Revisar el [canal de entrega](literature.md#entrega) y solicitar autorización expresa antes de publicar o contactar con terceros.

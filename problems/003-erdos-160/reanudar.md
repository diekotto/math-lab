# Retomar la partida 003

**En pausa desde el 21 de diciembre de 2026, a la espera de respuesta de Erdős Problem a Day.** Al recibirla, registrar el dictamen junto a la [entrega parcial](review/2026-12-21-problemaday.md). La decisión sobre el equipo de cálculo queda aplazada. Retomar la búsqueda solo cuando se solicite.

## Pregunta y bloqueo

¿Se pueden pintar los enteros del 1 al 79 con siete colores de modo que cada progresión aritmética de cuatro términos use tres colores o más? [Bastan ocho y seis son insuficientes](README.md#qué-sabemos). Ganamos con una lista válida de siete o una demostración que las excluya todas.

- Tenemos [84 listas distintas salvo nombres e inversión](proofs/un-fallo.md#un-único-fallo-monocromo) que pasan 1000 de las 1001 progresiones. Cada una requiere cambiar al menos 18 posiciones para llegar a una solución. Un único fallo puede estar muy lejos de una solución.
- [Quitar cualquier posición](proofs/omisiones.md) permite siete colores y en las 78 restantes hacen falta los siete. Las 79 elecciones pueden requerir listas distintas. No sabemos si hay una que funcione en todas a la vez.
- El obstáculo es la búsqueda libre. Con el mejor orden ensayado, [el cálculo exhaustivo se estima en meses a un núcleo](review/2026-12-21-coste.md#estimación-para-79). Es una extrapolación. No hay un bloqueo de cuenta ni hace falta contratar recursos para la comprobación pendiente.

## El hilo que estábamos siguiendo

En vez de volver a reparar una de las 84 listas, medimos cuántos colores debe usar una solución en cada progresión larga. Una solución de 79 tendría que usar **al menos cinco** en cada una de las [156 progresiones de 17 términos](proofs/escalas17.md) y **al menos seis** en las [87 de 26](proofs/escalas26.md). Las dos condiciones son necesarias. Satisfacerlas no garantiza las 1001 filas.

Queda una frontera concreta. Con siete colores globales y solo cuatro en 17 términos, los tamaños máximos del intervalo son 73, 70 y 72 para pasos 1, 2 y 3. **Para paso 4 sabemos que el máximo está entre 72 y 78.** La idea es tomar las 65 posiciones de la primera a la última marca, enumerar sus coloraciones posibles y probar qué se puede añadir a ambos lados. Así se cubren todos los comienzos.

## Al volver

El participante confirmó la [entrega del parcial de 564 progresiones](review/2026-12-21-problemaday.md). Pendiente de dictamen. La [medición de paralelismo](review/2026-12-21-paralelismo.md) cubre el M4 local y permite comparar el MacBook Pro de 14 núcleos.

El [reparto por ramas y Terraform para Irlanda](terraform/README.md) pasó los controles locales de 33, 34 y 53, incluida la reanudación. AWS solo se ha simulado. Faltan medir el rendimiento real de las Hpc7g y comprobar los apagados en la nube si se autoriza el ensayo.

**Empezar por el [registro del paso cuatro](review/2026-12-21-paso4.md).** A terminó las 970 plantillas y produjo 9 671 545 listas de 65. Ejecutar B y comparar las [970 huellas de A](experiments/paso4-65.txt) antes de ampliar. Se conserva la salida de A en el Mac. En 72 se deben recuperar al menos las 47 clases conocidas. El resultado solo cerraría este caso con marcas.

Tras ese contraste, la prioridad de la partida sigue siendo decidir 79. Si aparece una candidata, conservar los ceros iniciales y ejecutar `node experiments/verificar.mjs "$lista"` desde esta carpeta con Node 24. Exigir cero fallos, luego comprobarla en [Lean](lean/Erdos160/Problema.lean) y revisar la [condición de victoria](README.md#cómo-ganamos). Para una respuesta negativa exigir cobertura total independiente.

## Qué evitar repetir

- [Elegir las puntas en cada movimiento](review/2026-12-21-extremos.md) costó 4,4 veces más en 79 y devolvió clases conocidas. Las entradas distintas están guardadas. Antes de estudiar un candidato de un fallo, compararlo con `saltos.catalogo()` tras aplicar `seis.canon`.
- El [prototipo que separaba las marcas fijas](review/2026-12-21-paso4.md#control-previo) tampoco ganó tiempo en la muestra. Los recorridos de referencia son `desigualdades` y `opuestos`.
- [Hasta 30 minutos de reloj por ejecución local](journal.md#20-de-diciembre-de-2026--recorridos-exteriores). Sin límite acumulado. Sin AWS, gastos, publicación, contacto externo ni envío automático. Se han pedido commits firmados al alcanzar hitos. Revisar la vigencia del problema y los antecedentes antes de comunicar cualquier resultado.

## Dónde está la evidencia

El [diario](journal.md) conserva el orden de los intentos. La [hoja de ruta](roadmap.md) marca el único siguiente paso. Para las líneas con borrador, estas guías enlazan la fuente, los datos y la forma de reproducirlos.

| Pregunta | Guías y resultados |
|:---|:---|
| Qué parte de 79 ya sabemos colorear | [Subconjuntos y 564 filas](paper/subsets.md) · [2678 condiciones](paper/conditions.md) · [Un hueco](paper/holes.md) · [Subconjuntos de 80](paper/eighty.md) |
| Cómo son las listas extremas | [Seis colores](paper/six.md) · [Un color solitario](paper/singletons.md) · [Reflexión](paper/README.md) · [Repeticiones](paper/periods.md) |
| Qué obligan a hacer los puntos ya pintados | [Siete sitios libres](paper/seven.md) · [Veinte marcas](paper/twenty.md) · [Clasificación de las parejas](paper/cliques.md) |
| Cómo extender una progresión | [19 posiciones](paper/scales.md) · [Cuatro etiquetas y cinco umbrales](paper/prescriptions.md) · [Límites 32, 30 y 28 con cinco etiquetas](proofs/traslados.md) |
| Qué cambia al permitir conjuntos arbitrarios | [Complejidad y grafos](paper/graphs.md) |

Las fuentes están en Git. Los PDF y ZIP generados quedan en `paper/output/` en el Mac, excluidos de Git. Se revisó la integridad de los 14 ZIP vigentes y se cotejaron los PDF y las fuentes LaTeX de su interior con las copias locales. Son borradores para revisión. La [comprobación local](review/2026-12-21-escalones.md#cobertura-en-lean), la prioridad, la publicación y la aceptación por especialistas son etapas distintas. El [canal de entrega](literature.md#entrega) se revisará si decidimos presentar una aportación.

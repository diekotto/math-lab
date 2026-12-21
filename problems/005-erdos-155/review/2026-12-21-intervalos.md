# Revisión de los intervalos · 21 de diciembre de 2026

**Versión 008d61c.** Un revisor con contexto nuevo examinó [la prueba](../proofs/intervalos.md), el verificador entero y los módulos de Lean. No encontró objeciones matemáticas a `ventanas` ni a `frontera`.

- Recalculó las construcciones por sumas y por diferencias, los 75 grupos de pares y todos los cortes. Los márgenes por encima de la última longitud excluida son 8026, 345, 21, 5602, 2672 y 5827. Los primeros intervalos admisibles llegan de 586 a 627 y de 624 a 674. Los cuatro puntos comunes se cuentan una sola vez.
- La regla de 28 publicada tiene huecos 32 y 3. Ya contiene la distancia 2 entre 488 y 490. El argumento en 585 no presupone unicidad. El revisor dedujo también en Lean que, dado el óptimo de 28, un fallo en 585 equivale a que quepan 29 marcas en 588 posiciones.
- La segunda compilación limpia tardó 40 segundos, con 21 trabajos y 15 consultas de axiomas. Con copias alteradas, el núcleo rechazó una marca duplicada y una carga por encima de la escala. Aceptó una modificación en que todas las cargas siguen acotadas por la nueva escala y la desigualdad sigue siendo suficiente, como permite el teorema.

## Objeciones de reproducción

1. Si se modificaba un peso o se usaba el Python 3.9.6 del sistema, el generador truncaba `Datos.lean` antes de fallar. Se cambió a validación en memoria antes de escribir. Probamos en temporal con 3.9.6 y con datos inválidos en 3.15.3. Ambos fallaron conservando el destino. Con los datos correctos, 3.15.3 produjo el mismo fichero byte a byte.
2. Con `python3 -O` desaparecían las aserciones. El verificador ahora interrumpe esa ejecución con un error explícito. Se reprodujo el rechazo y la ejecución normal sigue dando 218.

La correspondencia de sumas y diferencias se justifica a mano y se contrastó en los 8191 subconjuntos de intervalos de tamaño 0 a 12. No se auditó el cálculo de distributed.net ni se estableció prioridad. Es revisión interna.

# Revisión de las preguntas de igualdad en 53

20 de diciembre de 2026 · [Prueba](../proofs/preguntas.md) · [Control](../experiments/preguntas.py) · [Módulo](../lean/Erdos160/Preguntas.lean)

## Alcance de las dos cotas

El problema compara pares de posiciones de una partición válida, conservando el sentido de lectura, con respuesta sí o no y sin error. Se minimiza la longitud máxima del interrogatorio. Ni las preguntas sobre el nombre de un color ni la estimación del coste medio están incluidas. La equivalencia `Misma` exige exactamente las mismas igualdades en los pares de índices ordenados de 1 a 53.

`alMenos198` da 198 listas válidas distintas incluso después de renombrar. `alMenos99` distingue 99 incluso si se permite la lectura inversa. Para el segundo se retienen solo las listas cuyo índice leído es menor que el de su inversa. Si dos fueran inversas, las dos desigualdades estrictas se contradirían. El recuento en el núcleo da 99. Esta prueba de separación no presupone que todo elemento válido esté en el catálogo.

`adaptativas` y `prefijadas` demuestran los mínimos sobre las 198 listas. Sus cotas inferiores se aplican también a cualquier método que funcione en todas las particiones válidas. Las cotas superiores para el conjunto completo se transfieren mediante `minimos`. La hipótesis `Exhaustiva datos` se respalda con [dos enumeraciones](2026-12-20-seis.md). La función que renombra los seis colores es sobreyectiva sobre ellos y por tanto inyectiva en ellos. El lema `permutaSeis` prueba ese paso.

## Intentos de refutación

| Objeción | Resultado |
|---|---|
| El índice de una hoja podría depender de una comparación ilegal o de un valor por defecto fuera de rango. | Se siguieron las 198 rutas con Python y se comprobó el índice exacto de cada entrada. Lean verifica la legalidad y la recuperación de cada palabra. Cambiar la hoja 45 por 44 o la raíz a (0,46) fue detectado. |
| Se podría estar identificando también cada inversión. | Se comparan las 198 palabras en su orientación original. El código de 22 bits es distinto en cada una. Repetir (1,47) en lugar de (1,5) invalida la prueba. |
| Una pregunta podría contar tres veces, o una multiplicidad pesar solo en la demanda. | Las 1378 preguntas se cruzan con las 30 apariciones de grupos, incluidas las tres repeticiones. Son 56 parejas con multiplicidad, 47 diferentes y 63 índices distintos. Sustituir el primer grupo por una copia del segundo o usar el índice 198 fue detectado. |
| La memoria podría perder cortes útiles o el optimizador redondear una cota. | Se comparó el árbol completo con una reconstrucción independiente de su lectura en Lean. Las 22 preguntas y los 30 grupos se auditan con enteros sin llamar a un optimizador. Las cotas inferiores cubren todos los árboles y todas las listas de preguntas legales, con repeticiones. |

## Comprobación local

Python 3.9.6 reconstruyó el árbol con 654 estados y 147 aciertos de caché. Los histogramas coinciden con la [prueba](../proofs/preguntas.md). La orden `LEAN_NUM_THREADS=1 lake build Erdos160` terminó en 15,19 s con las dependencias en caché, 35 tareas, sin advertencias. `ocho` y `distintas` no usan axiomas. Los demás teoremas inspeccionados usan a lo sumo `propext`, `Classical.choice` y `Quot.sound`. No se usó `native_decide`.

**Nivel 1.** La comprobación de los certificados no prueba la prioridad de las cifras ni constituye revisión por especialistas.

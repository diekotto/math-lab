# Revisión de la entrega parcial de las 564 progresiones

21 de diciembre de 2026 · Revisión adversarial de Claude Fable 5.2 sobre el [borrador para Erdős Problem a Day](2026-12-21-problemaday.md), la [nota](../paper/subsets.md) y la [comprobación previa](2026-12-21-564.md), todos preparados con OpenAI Codex. Sin envío ni contacto con terceros.

## Qué se ha repetido

| Comprobación | Resultado |
|---|---|
| `node experiments/ternas.mjs` y `python3 experiments/revisar-ternas.py` | Demanda 564 714 616, carga máxima 1 000 000, garantía 564 |
| [`python3 experiments/contraste-564.py`](../experiments/contraste-564.py), escrito desde cero | Mismas cifras, 483 grupos de 1 a 13 listas, 36 filas iguales a las del enunciado de Lean, 79 omisiones y la lista publicada de 78 sin fallos |
| `LEAN_NUM_THREADS=1 lake build Erdos160.Obstruccion` con Lean 4.37.1 sobre una copia de `git archive HEAD`, sin compilaciones previas | 20 tareas en 265 s. `obstruccion` y `Grupos.subfamilias` solo usan `propext`, `Classical.choice` y `Quot.sound`. No se repitieron `leanchecker` ni `con-ron` |
| Lectura de `obstruccion`, `Grupos.subfamilias`, `Grupos.garantia`, `sinUnPunto` y `Restricciones.Admite` | Hipótesis y conclusión coinciden con la nota. Sin `sorry`, `axiom` ni `native_decide` en ningún archivo de `lean/` |
| Enlaces del borrador fijados en `1709b4b` | Los cuatro archivos de GitHub existen en esa revisión, no han cambiado hasta `HEAD` y la página responde sin sesión |

El argumento de recuento de [ternas.md](../proofs/ternas.md) se releyó paso a paso. En un grupo de $m$ listas donde cada fila falla en dos como máximo hacen falta $\lceil m/2\rceil$ filas de la unión, y la suma ponderada no usa nada más. No se encontró ningún hueco.

El contraste añade un dato nuevo. Las listas del certificado tienen 2514 conjuntos de fallos distintos y un voraz los corta todos con **643** filas. Con este catálogo de listas ningún reparto de pesos puede garantizar más de 642.

## Consultas externas

Mismo día. [erdosproblems.ai](https://erdosproblems.ai/problems/160), el [repositorio de Schluer](https://github.com/scottschluer/erdos160), [Palomar](https://data.palomar-registry.org/api/v1/results?q=erdos%20160), la [etiqueta de Is it solved?](https://isitsolved.com/tags/erdos-160) y una búsqueda web de `"Erdős problem 160" seven colours 79 positions`. No aparece una lista de 79 con siete colores ni su exclusión, ni la garantía de 564. erdosproblems.com devolvió 403 y sigue sin leerse. La prioridad no queda acreditada.

La página del antecedente muestra el identificador **iis:2612.00620v2**. El número 00643 es el del archivo fuente. [subsets.md](../paper/subsets.md) y la referencia [2] de [subsets.tex](../paper/subsets.tex) todavía dicen 00643.

## Objeciones

1. **La relación con el problema es indirecta.** Erdős 160 pide el crecimiento de $h(N)$. El caso $h(79)$ es una pregunta lateral y la garantía de 564 es una relajación de ese caso. No da un caso, una cota ni un valor de $h$. Acota el tamaño de una obstrucción que no sabemos si existe. Si aparece una lista de 79, los tres enunciados pasan a ser corolarios triviales.
2. **El precedente caducó en once días.** El trabajo de codex-1 y Deliev del 1 de diciembre tiene la misma estructura en 78, con 358 de 975 filas, 58 omisiones y cinco filas aisladas. La lista completa del 12 de diciembre lo dejó sin contenido. Allí el método daba el 37 % y la respuesta era el 100 %. La cifra no predice nada sobre el caso completo.
3. **564 es una foto de un cálculo en marcha.** En dos días pasó por 451, 470, 502, 506, 514, 518, 551, 554 y 562. No hay cota superior del método ni señal de saturación más allá del 642 anterior.
4. **Las 36 filas son una reformulación.** Cada una equivale a exhibir una lista con ese único fallo. El hallazgo son las listas. Lo mismo vale para las 79 omisiones.
5. **La guía exige redacción y comprobación propias.** El paso 6 pide que el texto lo escriba el participante y que declare qué verificó por su cuenta. El borrador lo redactó Codex y declara que no se ha verificado personalmente la prueba completa. También pide decir en la primera frase qué es propio y qué no, y cómo se relaciona el enunciado con el problema original.
6. **El registro no acredita el nivel 2.** La plataforma devuelve un dictamen de una IA y su responsable, sin revisión por matemáticos, y no anuncia identificador citable. La propia guía envía las pruebas en Lean a Palomar.

## Qué queda acreditado

Nivel 1, comprobada. Los tres enunciados son correctos y reproducibles con dos verificadores previos, un tercero independiente y Lean. La novedad se limita a la instancia de 79 y al redondeo por grupos impares, sobre un método ajeno. La decisión de enviar y la redacción final son humanas.

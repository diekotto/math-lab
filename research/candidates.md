# Nueva partida

## J · Las mejores 25 potencias de dos · Erdős 11 · 48/100

**Elegido el 21 de diciembre de 2026** · [Partida 004](../problems/004-erdos-11/README.md) · [Revisión del tablero](../problems/004-erdos-11/literature.md)

👤 **Defensa humana** · [Erdős Problem a Day](https://erdosproblemaday.com/submit) revisa la prueba con asistencia de IA y ofrece publicar el dictamen con consentimiento.

¿Qué 25 exponentes positivos distintos maximizan la proporción de impares que, al restar alguna potencia de dos elegida, dejan un entero positivo libre de cuadrados? El [envío de Rakhmanov](https://erdosproblemaday.com/submission/xrfmpb) deja abierto el óptimo en 25. Primero, reproducir los histogramas. Ganamos con una lista y una prueba de optimalidad sobre exponentes sin límite, que es lo que dificulta la búsqueda. [Resultado local](../problems/004-erdos-11/proofs/optimo.md).

## Selección del 18 de diciembre

Revisión del 18 de diciembre de 2026 · [Partida activa](active.md) · [Cómo se comprueba y registra cada resultado](sources.md)

Recomiendo **G** por la pregunta matemática. Para pasar directamente de un fichero a una clasificación automática, elegiría **H**. Para que el propio catálogo publique una mejora comprobada, **I**. En los tres casos se puede verificar el resultado localmente antes de decidir si lo compartimos.

### Cómo se valida el resultado

La etiqueta indica quién comprueba el resultado para incorporarlo a la fuente indicada. En todos los casos decidimos nosotros si se envía.

- 🤖 **Automática** · La plataforma comprueba los datos y registra la mejora.
- 🧩 **Automatizable con Lean** · Palomar puede comprobar y registrar una prueba formal si supera también su filtro de interés y documentación. La ficha de Erdős se actualiza por separado.
- 👤 **Defensa humana** · La vía indicada exige justificar el resultado ante personas, aunque podamos automatizar los cálculos. No implica una entrevista ni prohíbe usar IA.

## G · Romper todos los cuadrados · Erdős 86 · 54/100

**Elegido el 18 de diciembre de 2026** · [Partida 002](../problems/002-hipercubo/README.md) · [Hoja de ruta](../problems/002-hipercubo/roadmap.md)

🧩 **Automatizable con Lean** · Palomar. La vía alternativa de SqueezeBench combina verificación automática y revisión humana de la PR.

**¿Podemos conservar 1533 de las 2304 aristas del hipercubo de dimensión 9 sin dejar un solo cuadrado completo?** Los 512 vértices son las cadenas de nueve bits. Dos se unen si difieren en un bit.

- **Estado.** La [tabla 1 de Zhou y colaboradores, v3 del 15 de diciembre](https://arxiv.org/html/2611.27284v3) deja el máximo entre 1532 y 1534. Su cota superior usa el máximo de 682 en dimensión 8. No hemos reproducido sus certificados. La [pregunta de Erdős](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/86.lean) es asintótica. Aquí jugamos una sola dimensión.
- **Comprobación de partida.** Con Python 3.15.3 comprobamos la [lista de Bil812](https://github.com/Bil812/erdos86-q9-c4/blob/main/edges_q9_1532.txt) sin ejecutar su código. Son 1532 aristas válidas distintas. Para cada par de bits y cada asignación de los otros siete contamos los cuatro lados presentes. De los 4608 cuadrados, 784 tienen un lado y 3824 tienen tres. Ninguno tiene cuatro.
- **Primera jugada.** Fijar un bit da una cara de dimensión 8. Hay 18 caras y cada arista pertenece a ocho. Con 1533 aristas, la suma de lo que falta en cada cara para llegar a 682 es 18 × 682 − 8 × 1533 = 12. Al menos seis caras tendrían que alcanzar 682. Con 1534, al menos catorce. Estudiar cómo pueden encajar dos caras opuestas casi llenas. El reto es enlazarlas sin completar cuadrados transversales.
- **Victoria.** Dar 1533 aristas verificables o certificar que no caben. Una respuesta negativa fijaría el máximo en 1532. Una positiva dejaría por decidir 1534 salvo que ya alcancemos esa cifra.
- **Otra partida, de formalización.** La [cota inferior V008 de SqueezeBench](https://github.com/leansolving/SqueezeBench/tree/main/SqueezeBench/Problems/HypercubeC4/Records/Lower/V008) solo modifica n = 8. Para n = 9 la [fórmula de V007](https://github.com/leansolving/SqueezeBench/blob/main/SqueezeBench/Problems/HypercubeC4/Records/Lower/V007/Def.lean) da 1152 + 320 + 32 = 1504. Integrar 1532 mejoraría esa tabla. [Bil812 ya aporta un certificado en Lean](https://github.com/Bil812/erdos86-q9-c4), que no hemos compilado. Sería adaptar trabajo conocido y acreditarlo.

## H · Dos bits borrados · EinsteinArena two-deletion-code-16 · 41/100

🤖 **Automática** · EinsteinArena comprueba los borrados y puntúa el código enviado por API.

**¿Podemos elegir 227 palabras binarias de 16 bits de forma que, aunque se borren dos bits cualesquiera sin decirnos dónde, siempre sepamos cuál era la palabra?**

- **Estado.** [Weindel y Heckel, v2, tabla 2](https://arxiv.org/html/2504.00613v2) recogen 215. La [clasificación de EinsteinArena](https://einsteinarena.com/problems/two-deletion-code-16) muestra 226 de kgrey, también recogido por [House of Vibe](https://research.houseofvibe.ai/result/two-deletion-16/). El verificador de la plataforma figura en revisión. Falta reproducir el 226.
- **Primera jugada.** Comprobar el 226 y construir un índice que asocie a cada palabra de 14 bits su original. Buscar dos palabras del código que podamos cambiar por tres compatibles. El reto es que una candidata puede chocar con varias palabras a la vez.
- **Victoria.** Entregar 227 palabras distintas y comprobar los 120 pares de borrados de cada una. Se permiten resultados repetidos dentro de la misma palabra. Si dos originales distintos producen la misma salida, perdemos. Basta mejorar la marca, sin demostrar el máximo.

## I · Ni tres en línea · NTIL 75 · 58/100

🤖 **Automática** · El catálogo de Prellberg comprueba y publica las mejoras enviadas como patrón RLE en una incidencia de GitHub.

**¿Caben 149 puntos en una cuadrícula de 75 × 75 sin alinear tres en ninguna dirección?**

- **Estado.** El [catálogo de Prellberg](https://github.com/ThomasPrellberg/ntil/blob/main/data/records.json) y [EinsteinArena](https://einsteinarena.com/problems/no-three-in-line-75) permiten partir de 148. Comprobamos los 529 396 tríos del patrón de 74 × 74 y los cuatro recortes de esquina de los ejemplos mayores del catálogo. Ninguno de los recortes para 75 superó 148. La [tabla de Flammenkamp](https://wwwhomes.uni-bielefeld.de/achim/no3in/table.html) deja 75 sin construcción completa. No descartamos mejoras fuera de estas fuentes.
- **Primera jugada.** Partir del patrón de 76 de Heule. Tras recortarlo, marcar qué pares bloquean cada punto libre e intentar recolocar varios a la vez. A 149, todas las filas salvo una deben tener dos puntos y lo mismo vale para las columnas. Un giro de 90° tampoco permite llegar a 149, pues exigiría el centro y cada pareja de puntos opuestos quedaría alineada con él.
- **Victoria.** Dar 149 coordenadas enteras distintas en el rango 0…74 y comprobar que el determinante de cada trío es distinto de cero. Con 150 cerraríamos el caso por la cota de dos por fila. El [catálogo](https://github.com/ThomasPrellberg/ntil#contributing) procesa mejoras mediante una incidencia pública de GitHub.

### Alcance de la revisión

El 18 de diciembre se buscaron variantes de `Erdős 86 Q9 C4-free 1532 1533 1534`, `two-deletion code length 16 226 227` y `no three in line 75 149 150` en la web, arXiv y repositorios públicos. No encontramos soluciones verificadas a esos tres objetivos. Las tablas cambian. Antes de elegir hay que repetir la consulta, revisar los trabajos que citan el antecedente más próximo y comprobar posibles envíos recientes. No se ha establecido prioridad.

## Selección anterior · 17 de diciembre

Conservaría **B** si apetece otro Erdős. Entre los más fáciles elegiría **D** para jugar en local. **A** tiene un testigo fácil de comprobar si aparece. **C** exige justificar todos los cortes y **E** aún tiene una definición ambigua. Dejamos la tramitación de OEIS en pausa para todos ellos.

El 18 de diciembre contrastamos las fichas de [A](https://github.com/oeis/oeisdata/blob/main/seq/A279/A279404.seq), [D](https://github.com/oeis/oeisdata/blob/main/seq/A357/A357359.seq), [E](https://github.com/oeis/oeisdata/blob/main/seq/A356/A356252.seq) y [F](https://github.com/oeis/oeisdata/blob/main/seq/A394/A394109.seq) con las revisiones 45, 9, 26 y 5 de los datos de OEIS. Siguen en los mismos términos. En B, el teorema 2.1 sigue dejando fuera el caso de 24 y [los cuatro ejemplos cúbicos de Markström tienen ciclos de 16](https://mathworld.wolfram.com/Erdos-GyarfasConjecture.html). En C, TOPP mantiene el problema abierto.

## A · Reinas sin fronteras · 36/100

👤 **Defensa humana** · OEIS. Podemos verificar las coordenadas en local. La ampliación de la secuencia requiere justificar el mínimo ante los editores.

**¿Bastan 12 reinas o menos para dominar un tablero de 23 × 23 sin que se ataquen entre sí?** Al salir por un borde se entra por el opuesto, también en diagonal. Toda casilla vacía debe estar bajo ataque.

- **Estado incierto.** La versión consultada de [OEIS A279404](https://oeis.org/A279404) llega a 21. No he encontrado una respuesta para 23. Antes de invertir en la búsqueda, revisar las [cotas de Mynhardt](https://doi.org/10.7151/dmgt.1193) y las actualizaciones de la secuencia. [A279402](https://oeis.org/A279402) permite ataques entre reinas y sirve de cota inferior.
- **Primera jugada.** Probar un verificador con las 11 posiciones `(2i, 4i) mod n` para `i = 0,…,10`. En 22 cubren 484 de 484 casillas y en 23 cubren 491 de 529, sin ataques mutuos en ambos casos. Comprobado comparando fila, columna, suma y diferencia de coordenadas módulo `n`. Dibujar las 38 casillas libres y probar qué cambia al mover una reina.
- **Victoria.** Entregar coordenadas válidas y comprobar las 529 casillas, o certificar que se han excluido todas las configuraciones de hasta 12 reinas. Una construcción por sí sola deja pendiente el mínimo exacto.

## B · La red de 24 puntos · 56/100

🧩 **Automatizable con Lean** · Palomar. Habría que certificar el contraejemplo o la exclusión para 24 vértices.

**¿Existe un grafo simple de 24 vértices con al menos tres vecinos por vértice y sin ciclos simples de 4, 8 ni 16 aristas?**

- **Estado incierto para 24.** Es un caso de [Erdős 64](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/64.lean). El [teorema 2.1 de este preprint](https://arxiv.org/html/2609.04686v1) excluye hasta 23 vértices y recoge que con 24 se pueden evitar 4 y 8. Queda por contrastar el caso de 16 con trabajos posteriores. Importa incluir grados superiores a tres.
- **Primera jugada.** Recuperar una construcción de 24 vértices que evite 4 y 8, localizar sus ciclos de 16 e intentar romperlos cambiando aristas sin crear ciclos prohibidos. El nivel refleja lo difícil que sería certificar que ninguna red sirve.
- **Victoria.** Exhibir y verificar la red o excluir todas las redes admisibles de 24 vértices con una prueba reproducible. Una red válida refutaría la conjetura general. Una exclusión solo resolvería esta partida.

## C · El recortable imposible · 72/100

👤 **Defensa humana** · TOPP. La actualización se revisa por PR. Para un contraejemplo hay que justificar que se han cubierto todos los cortes posibles.

**¿Existe una figura de cubos iguales pegados cara con cara, con superficie equivalente a una esfera, que no pueda desplegarse en una sola pieza plana sin solapamientos cortando solo por aristas de los cubos?**

- **Abierto según [TOPP 64](https://topp.openproblem.net/p64)**, ficha revisada el 16 de diciembre de 2026. Hay [familias con solución conocida](https://arxiv.org/abs/2407.01326).
- **Primera jugada.** Elegir una figura que [no admita un corte en un solo camino](https://arxiv.org/abs/1907.08433) e intentar abrirla con cortes ramificados. La dificultad está en demostrar que no se escapa ningún patrón de cortes.
- **Victoria.** Certificar que una figura admisible resiste cualquier despliegue permitido o demostrar que todas se pueden desplegar.

## Tres retos de nivel bajo

Añadidos el 17 de diciembre de 2026. El estado de una ficha solo indica hasta dónde llega esa fuente.

## D · La serpiente en el dónut · 26/100

👤 **Defensa humana** · OEIS. Se pueden verificar por programa la serpiente y el certificado de optimalidad. La edición pasa por revisión humana.

**¿Cuál es la serpiente más larga en un tablero de 10 × 10 con los bordes opuestos pegados?** Una serpiente es una fila de casillas en la que cada una toca por un lado a la siguiente y ninguna otra pareja de casillas de la serpiente se toca por un lado.

- **Abierto en la fuente.** [OEIS A357359](https://oeis.org/A357359) da 5, 8, 14, 21, 28, 39, 50 para n = 3…9 y no cambia desde el 1 de octubre de 2022. Sus fórmulas dejan a(10) entre 57 y 66: la cota inferior sale del ciclo de 58 casillas de [A357358](https://oeis.org/A357358), que sí llega hasta n = 14. Una búsqueda web no encontró trabajos posteriores sobre el toro. Laguna: una sola consulta.
- **Primera jugada.** Escribir el verificador y reproducir a(3)…a(7) por fuerza bruta. Después codificar el problema para un SAT solver y reproducir a(8) y a(9) antes de atacar 10.
- **Victoria.** Entregar una serpiente de longitud L comprobada casilla a casilla y un certificado de que L + 1 es imposible, revisado con un verificador independiente. Una serpiente de más de 57 casillas ya mejora la cota que se deduce de la ficha y sería un objetivo parcial.

## E · Siete estrellas con catorce rectas · 22/100

👤 **Defensa humana** · OEIS. Antes de comprobar las coordenadas hay que justificar qué se considera una estrella y cuándo se solapan dos.

**¿Se pueden trazar 14 rectas en el plano de modo que formen 7 estrellas de cinco puntas que no se solapen?**

- **Estado incierto.** [OEIS A356252](https://oeis.org/A356252) da 5, 8, 9, 11, 12, 13 para 1…6 estrellas. Un comentario de septiembre de 2022 dice que a(7) es 14 o 15 y enlaza un dibujo con 15 rectas. La ficha no cambia desde entonces y no enlaza demostraciones de las cotas inferiores. El [problema original de Avilov](https://elementy.ru/problems/1986/Sozvezdiya_iz_pryamykh) admite estrellas no regulares. Falta fijar qué cuenta exactamente como estrella y como solapamiento.
- **Primera jugada.** Fijar la definición a partir del texto de Avilov y de sus dibujos. Programar un contador de estrellas con coordenadas racionales exactas y reproducir 6 estrellas con 13 rectas y 7 con 15.
- **Victoria.** Entregar 14 rectas con coordenadas exactas y las 7 estrellas comprobadas. Demostrar que 14 no bastan es otra partida, en torno a 45.

## F · Calentamiento con octógonos · 14/100 · En pausa

👤 **Defensa humana** · OEIS. Ya reprodujimos el cálculo. La ampliación requiere que el autor responda personalmente a las consultas editoriales.

**¿Cuántos vértices hacen falta como mínimo para que todo vértice de la red de octógonos y cuadrados de tamaño 11 × 11 tenga un vecino elegido?** Los vértices elegidos también necesitan un vecino elegido.

- **Resuelto localmente.** [El mínimo es 165](../problems/001-octogonos/proofs/once.md). [OEIS A394109](https://oeis.org/A394109) llega hasta n = 10. Quedan en pausa la extensión y la [investigación de la familia](../problems/001-octogonos/roadmap.md).
- **Primera jugada.** Construir el grafo y reproducir los diez términos con programación entera. Si alguno no coincide, la definición es otra.
- **Victoria.** Entregar un conjunto de tamaño mínimo para n = 11 y una prueba de optimalidad reproducible con dos solvers distintos. Sirve sobre todo para rodar el flujo completo de verificador, certificado y diario en una sesión.

**Fuera de la lista.** Bajar un bloque en una celda del [Covering Repository](https://coveringrepository.com/): le daría 32. Hay mejoras de un bloque registradas a diario, alguna ya asistida por IA, y parte de las descargas de partida no son libres.

**Objetivo científico.** Exhibir al menos 1533 aristas distintas del hipercubo de dimensión nueve sin completar ningún cuadrado. Una sola construcción válida mejoraría en una arista la cota inferior de Bil812 y respondería afirmativamente a la pregunta de la partida.

# A · Construir 1533

## En pausa · 19 de diciembre de 2026

<a id="por-qué-queda-parada"></a>

**Por qué queda parada.** La partida pasa a la [ruta C](descartar-1533.md#plan). La ruta no se descarta.

- Las búsquedas exactas parten del mismo ciclo de 240 posiciones. Cada una libera más decisiones que la anterior y devuelve 1532. No hay indicio de que la siguiente ampliación cambie el resultado.
- La jugada pendiente no se decide con las herramientas actuales. La relajación lineal deja unas 70 aristas de margen y una codificación SAT directa no recuperó el control de 1532.
- La [búsqueda sin ancla](../journal.md#19-de-diciembre-de-2026--recocido-con-giros-por-bloques) alcanza 1532 desde cero y termina en la familia impar aunque disponga de movimientos mixtos.

Son motivos experimentales. No excluyen 1533. Las [condiciones para volver](descartar-1533.md#plan) están en la hoja de C.

**[1532 con 320 cuadrados pares](../proofs/testigo-320.md). Falta una arista.** La ruta se gana entregando una lista que supere los controles de abajo. Cada intento se mide por el número de aristas del grafo que podemos reconstruir.

**[Definición formal](../lean/Hipercubo/Solucion.lean).** `RutaA` significa `∃ E, EsSolucion 1533 E`. El tamaño es un mínimo. Los pares representan aristas distintas del cubo y la relación de adyacencia no admite un ciclo simple de cuatro vértices. El teorema [`rutaA_iff`](../review/2026-12-19-solucion.md#de-cualquier-solución-al-certificado-exacto) demuestra en Lean que esto equivale a encontrar una lista creciente de **exactamente 1533** aristas aceptada por el verificador. Falta construir una.

Al [partir una solución por una dirección mínima](../proofs/mitades.md#qué-mitades-merece-la-pena-buscar) basta acertar una de estas dos filas. Escribimos $\nu$ para el emparejamiento máximo de las aristas que coinciden en ambas caras.

| Cara baja | Cara alta | Puentes necesarios | $\nu$ a lo sumo |
|---:|---:|---:|---:|
| 682 | 682 | 169 | 87 |
| 682 | 681 | 170 | 86 |

## Plan de construcción

**Intento actual.** En la [partición por niveles](../journal.md#la-parte-compartida) hemos conseguido 608 + 320 + 604. Hemos comprobado [qué hay que cambiar](../journal.md#cuatrocientas-decisiones) para superar 1532. Si conservamos los 80 enlaces entre los niveles 0 y 1, necesitamos un patrón distinto de los 240 conocidos entre los niveles 3 y 4. Al [cambiar el nivel 4 y los enlaces](../journal.md#cambiar-los-enlaces-y-el-nivel-4) se vuelve a 1532. Queda abierta la elección conjunta de los niveles 3 y 4. En la posición 3 necesitamos 903 de las 1360 aristas libres. El recuento solo vale después de ensamblar el grafo y comprobar todos los cuadrados. Esta partición guía la búsqueda y se puede abandonar.

1. **Generar caras que puedan servir.** Probar intercambios de aristas que cambien la paridad de cuadrados. Para entrar en la tabla hace falta [alguna cara de 682 con al menos 22 cuadrados pares o una de 681 con al menos 17](../proofs/veinte.md). El testigo de 320 ya da dos caras de 682 con 120 cuadrados pares cada una. El [intercambio de 169 puentes](../experiments/puentes_169.py) rompe la [compensación](../proofs/compensacion.md), a costa de dos aristas interiores. Probar reconstrucciones simultáneas de las dos caras con los puentes prefijados.
2. **Optimizar el grafo completo.** Variar las caras y recalcular los puentes. Para cada pareja, obtener una cubierta mínima de las aristas comunes y usar su complemento como puentes. El total alcanzable es $|A|+|B|+256-\nu$. Guardar las dos caras y los puentes junto con un emparejamiento que certifique el resultado de esa pareja.
3. **Comprobar la lista.** Verificar los 512 vértices, las aristas distintas y los 4608 cuadrados. Contrastar mediante vecinos comunes y reproducir en Lean. Una construcción directa en nueve bits también sirve.
4. **Preparar la entrega.** Comparar la construcción con los antecedentes, documentar su reproducción y dejar el manuscrito para revisión humana.

Usar ensayos locales breves. Si una idea exige horas de cómputo, detenerla y cambiar de método. Las exclusiones generales se siguen en [B](descartar-1534.md) y [C](descartar-1533.md). Una pregunta lateral se guarda para después salvo que resuelva un obstáculo concreto de una construcción.

## Intentos y resultados

- [x] 2026-12-18 · [Comprobar los nueve cortes de Bil812](../journal.md). En el corte 0 hay 682 aristas en cada mitad. Las 88 aristas comunes disjuntas limitan los puentes a 168 y el ejemplo ya los usa todos.
- [x] 2026-12-18 · [Probar y certificar los 256 desplazamientos por XOR](../journal.md#18-de-diciembre-de-2026--los-256-desplazamientos). La máscara cero reproduce los 88 pares y 168 puentes. Las otras 255 dan al menos 118 pares.
- [x] 2026-12-18 · [Probar los 28 intercambios de dos bits](../journal.md#18-de-diciembre-de-2026--los-28-intercambios) con 256 desplazamientos cada uno. Máximo de 144 puentes entre las 7168 posiciones.
- [x] 2026-12-18 · [Cambiar la mitad alta por otras ocho caras](../journal.md#18-de-diciembre-de-2026--otras-ocho-mitades). Máximo de 141 puentes entre las 2048 posiciones.
- [x] 2026-12-18 · [Representar la mitad alta mediante un corte](../proofs/mitades.md#el-corte-entre-las-dos-mitades). Los cambios de uno a siete vértices pierden al menos dos aristas.
- [x] 2026-12-18 · [Comprobar los cambios de ocho vértices](../journal.md#18-de-diciembre-de-2026--ocho-vértices). El único que conserva 682 deja 96 pares disjuntos y 160 puentes.
- [x] 2026-12-18 · [Comprobar los cambios de nueve vértices](../journal.md#18-de-diciembre-de-2026--nueve-vértices). Todos pierden al menos dos aristas interiores.
- [x] 2026-12-18 · [Comprobar los cambios de diez vértices](../journal.md#18-de-diciembre-de-2026--diez-vértices). Reparto 4 + 6 descartado. Dos ciclos de 5 + 5 conservan 682, con un máximo de 160 puentes entre ambos casos.
- [x] 2026-12-18 · [Comprobar los cambios de once vértices](../journal.md#18-de-diciembre-de-2026--once-vértices). Solo tres extensiones conservan 682. En cada una hay 97 pares disjuntos y 159 puentes compatibles.
- [x] 2026-12-18 · [Comprobar los cambios de doce vértices](../journal.md#18-de-diciembre-de-2026--doce-vértices). Tres conjuntos de reparto 6 + 6 conservan 682 y admiten 160, 158 y 158 puentes.
- [x] 2026-12-18 · [Comprobar los cambios de trece vértices](../journal.md#18-de-diciembre-de-2026--trece-vértices). Cuatro admiten 159 puentes y dos admiten 157.
- [x] 2026-12-18 · [Comprobar los cambios de catorce vértices](../journal.md#18-de-diciembre-de-2026--catorce-vértices). Cinco admiten 158 puentes y dos admiten 156.
- [x] 2026-12-18 · [Comprobar los cambios de quince vértices](../journal.md#18-de-diciembre-de-2026--quince-vértices). Los cuatro que conservan 682 admiten 157 puentes.
- [x] 2026-12-18 · [Comprobar los cambios de dieciséis vértices](../journal.md#18-de-diciembre-de-2026--dieciséis-vértices). Tres admiten 156 puentes y otro admite 168. Este último da un [segundo testigo de 1532](../experiments/testigo_dieciseis.txt) con todos sus cortes saturados de puentes.
- [x] 2026-12-18 · [Revisar la cota de 1532 con cuadrados impares](../review/2026-12-18-cuadrados-impares.md) y [comprobar los dos empates](../review/2026-12-18-contraste-cuadrados-impares.md) en las 62 filas disponibles.
- [x] 2026-12-18 · [Excluir dos mitades con cuadrados impares](../proofs/dos-mitades-impares.md) para cualquier mezcla de puentes. Incluye todos los tamaños del corte y las recolocaciones de caras impares.
- [x] 2026-12-18 · [Contrastar los trece certificados de veinte](../journal.md#18-de-diciembre-de-2026--veinte-vértices). Máximo de 156 puentes. El barrido quedó en pausa al iniciar 21.
- [x] 2026-12-19 · [Verificar seis ejemplos de 1532](../proofs/dos-direcciones.md) y [construir una cara de 682 con veinte cuadrados pares](../proofs/veinte.md).
- [x] 2026-12-19 · [Construir 77 caras maximales de 681 y probar 616 parejas](../journal.md#19-de-diciembre-de-2026--parejas-con-una-cara-de-681). Siete permiten 167 puentes, máximo del ensayo. Dan 1530 aristas.
- [x] 2026-12-19 · [Igualar 1532 con 320 cuadrados pares](../proofs/testigo-320.md). En el corte 2 hay dos caras de 682 y 168 puentes. Verificados los nueve cortes y la [lista](../experiments/testigo_320.txt).
- [x] 2026-12-19 · [Construir cuatro grafos con 169 puentes](../journal.md#19-de-diciembre-de-2026--169-puentes-y-dos-conflictos). Dos dan 681 + 681 + 169. En ambos, reponer las dos aristas interiores reduce el máximo a 168 puentes.
- [x] 2026-12-19 · [Formalizar la condición de victoria](../review/2026-12-19-solucion.md) y comprobar tres listas de 1532 en Lean. Las tres quedan por debajo del umbral.
- [x] 2026-12-19 · [Cruzar 525 caras de 682 con permutaciones y traslaciones](../journal.md#19-de-diciembre-de-2026--cruce-de-525-caras-de-682). Las 57 mejores colocaciones retenidas dan 168 puentes. Queda abierta la construcción con otras caras.
- [x] 2026-12-19 · [Construir y distinguir 1052 caras de 682](../journal.md#19-de-diciembre-de-2026--construir-caras-desde-siete-dimensiones). Las 57 extensiones guardadas del nuevo ensayo tienen 1532 aristas. Quedan posiciones y caras sin estudiar.
- [x] 2026-12-19 · [Variar los puentes de la cara de 206](../journal.md#19-de-diciembre-de-2026--la-cara-de-206-y-el-falso-1533). De 682 + 679 + 169 a 682 + 680 + 170. Máximo de 1532 si solo varían las 78 estrellas del ensayo.
- [x] 2026-12-19 · [Construir 1080 grafos de 1531](../journal.md#estrellas-compatibles) con al menos 169 aristas en cada eje. La mezcla de estrellas con los 240 grafos de partida no produjo 1533.
- [x] 2026-12-19 · [Construir exteriores de 605 y comprobar sus enlaces](../journal.md#construcciones-con-605-en-el-exterior). En los 540 intercambios que superan el filtro de cuatro ejes quedan como máximo 317 de los 320 enlaces necesarios.
- [x] 2026-12-19 · [Comprobar el máximo conjunto de 924 en las 240 zonas locales](../journal.md#19-de-diciembre-de-2026--elegir-a-la-vez-el-exterior-y-los-enlaces). En cada zona se liberaron los 480 enlaces y entre 362 y 493 aristas exteriores.
- [x] 2026-12-19 · [Mezclar trece ternas de exteriores distantes](../journal.md#combinar-exteriores-distantes) y [liberar 1904 decisiones en cada posición del ciclo](../journal.md#cuatrocientas-decisiones). Ambos ensayos llegan a 1532.
- [x] 2026-12-19 · [Reconstruir el nivel 4 y los enlaces](../journal.md#cambiar-los-enlaces-y-el-nivel-4) con 1040 decisiones libres. Máximo de 1532 en las 240 posiciones.
- [ ] Construir un grafo de al menos 1533 aristas y recuperar la lista completa.

El argumento de [dos caras impares](../proofs/dos-mitades-impares.md) cubre el antiguo barrido para cualquier tamaño de cambio, incluidas las permutaciones de bits y las traslaciones. Revisar la cobertura de 17 a 20 solo sería necesario si se quisieran publicar esos recuentos por separado.

## Cuándo hemos terminado

- [ ] Entregar la lista y verificar extremos, distancia de un bit, ausencia de duplicados y los 4608 cuadrados. Contrastar por separado que ninguna pareja de vértices tiene dos vecinos comunes.
- [ ] [Publicar](../roadmap.md#3-publicar-la-aportación) la construcción, el método y ambas comprobaciones. Si llegamos a 1534, conservar todas las aristas y pasar a [D](construir-1534.md).

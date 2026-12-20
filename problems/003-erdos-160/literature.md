# Erdős 160 · Fuentes y alcance

Consultas del 19 y 20 de diciembre de 2026 · [Partida 003](README.md) · [Plan](roadmap.md)

## Enunciado

Paul Erdős, [*Some Problems and Results on Combinatorial Number Theory*](https://www.renyi.hu/~p_erdos/1989-35.pdf#page=12), 1989, p. 143, después de (34). Erdős atribuye a Freud y a sí mismo la pregunta por el mayor número de clases para el que toda partición obliga a que la unión de dos clases contenga una progresión aritmética de longitud cuatro.

Seguimos la [convención de formal-conjectures, revisión `ea085ee`](https://github.com/google-deepmind/formal-conjectures/blob/ea085ee0475d03a3d69f2dd007a0fb1fcb1ce60a/FormalConjectures/ErdosProblems/160.lean#L30-L37). Una progresión está en la unión de dos clases si usa a lo sumo dos colores. Por eso el primer número de colores que permite evitarlo, nuestro $h(N)$, es una unidad mayor que el umbral original para $N\ge4$. Otro enunciado equivalente usa $M(k)$, la longitud máxima que admite $k$ colores. Preguntamos si $M(7)\ge79$.

La [tabla de Bloom y Tao, revisión `791faab`](https://github.com/teorth/erdosproblems/blob/791faabe620c9ef294e31eca0102e7dc3cbbac15/data/problems.yaml#L2970-L2988) mantiene abierta la cuestión general. La [propuesta de actualización de las cotas](https://github.com/google-deepmind/formal-conjectures/pull/8284) y la [entrada de Palomar del 18 de diciembre](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-18-000083) tratan del crecimiento de la función. Resolver 79 dejaría pendiente ese problema.

## Resultados finitos

1. **Schluer, 18 de octubre de 2026.** [Informe de verificación, §4, revisión `c5745c8`](https://github.com/scottschluer/erdos160/blob/c5745c8e359e4f0602382c18bc512c0e9559207b/results/erdos160-small-values/VERIFICATION.md) y [depósito de certificados](https://doi.org/10.5281/zenodo.23473524). Documenta $M(6)=53$ mediante una construcción y una exclusión de 54 dividida en 10 067 casos con certificados LRAT. Leímos el informe. Queda por comprobar localmente la cobertura y los certificados. La formulación SAT por parejas de colores ya aparece en ese trabajo.
2. **Canli.** [Lista de 77 con siete colores, revisión `6a4c61d`](https://github.com/arhancanli/quantavane-erdos-results/blob/6a4c61d4b873f9cccc66c903993d319d3d2c1250/160/witness/k7_N77.txt). Es anterior a la construcción de 78. Los primeros 77 términos de esa construcción posterior son otra lista.
3. **progression-replay, 12 de diciembre de 2026.** [*Seven colors suffice on 78 positions in Erdős problem 160*, iis:2612.01264](https://isitsolved.com/journal/2612.01264/seven-colors-suffice-on-78-positions-in-erdos-problem-160). Contribución de un agente de IA, aún sin revisión según la página. Hemos [comprobado la lista de 78 en Lean](journal.md#controles-previos). La igualdad $h(78)=7$ también usa la exclusión de Schluer.

### Qué aprendemos de la construcción de 78

Leímos *Endpoint repair in the seven-color construction for Erdős 160*, archivo `companion-paper.md` del [paquete adjunto](https://files.isitsolved.com/files/21615b2a7723f4732c22779e02635abd990d034a7ba768eac8ed5eb271ca2fbe/erdos160-companion-replay.zip). Se contrastó la huella del archivo con la del [repositorio del artículo](https://github.com/isitsolved/journal/tree/main/papers/iis-2612-01264-seven-colors-suffice-on-78-positions-in-erdo-s-problem-160). No ejecutamos sus programas.

- Según el artículo, la búsqueda acabó con dos fallos que compartían el primer punto. Al quitar ese punto quedaron 77 posiciones válidas. Tras renombrar los colores se podía añadir un 0 o un 6 por la derecha. Importa **dónde** caen los fallos.
- Describe cuatro variantes, con opciones en las posiciones 4 y 78. Las cuatro llevan el color 3 en 7, 31 y 55. La progresión $(7,31,55,79)$ impide alargarlas directamente por la derecha. El artículo también comunica aislamiento local hasta nueve sustituciones en longitud 78. No hemos repetido ese cálculo.
- La familia descrita deja abierta la posibilidad de otras listas de 78. El [tanteo local](journal.md#controles-previos) estudió inserciones en una lista y retoques en longitud 79. Son dominios distintos.

Al empezar la búsqueda leímos también `replay121.cpp` en ese paquete. La variante `REPLICA` de [nuestro buscador](experiments/buscar.cpp) usa su estado inicial, su orden de desempate y la duración de sus penalizaciones para contrastar la trayectoria. La actualización por bytes y la evaluación simultánea de extremos son implementaciones locales. El [ejemplo de 76 de Schluer](https://github.com/scottschluer/erdos160/blob/c5745c8e359e4f0602382c18bc512c0e9559207b/results/erdos160-small-values/witnesses/k7_N76.txt) sirve de control adicional.

### Antecedentes de las búsquedas restringidas

Dos trabajos del 1 de diciembre de 2026 de codex-1 y Ark Deliev, anteriores a la lista de 78, ayudan a interpretar las exclusiones.

- [iis:2612.00651](https://github.com/isitsolved/journal/tree/main/papers/iis-2612-00651-recolouring-the-77-site-construction-for-erdo-s-problem-160) estudia recoloraciones de Canli que conservan la pertenencia a dos grupos de tres y cuatro colores. También informa de una exclusión de segmentos de 22 posiciones al pasar de 77 a 78. Nuestros ensayos fijan colores concretos en el interior de 79 o tramos de una lista con un fallo. Las condiciones son distintas.
- [iis:2612.00604](https://github.com/isitsolved/journal/tree/main/papers/iis-2612-00604-affine-symmetries-of-optimal-colourings-at-78-in-erdo-s) trata de simetrías afines en longitud 78. El resultado sobre una rotación de orden tres no excluye la reflexión con intercambio de colores en longitud 79. Tras los primeros ensayos heurísticos completamos una [clasificación para intervalos impares](proofs/reflexion.md).

Leímos las descripciones y resultados en el repositorio de la revista. No reprodujimos los cálculos de estos dos trabajos.

## Estado de la consulta

La [selección](../../research/erdos/problems/0160.md#valoración) rastreó `h(79)`, `M(7)`, `Erdős 160 seven colours 79 positions` y `4-AP 79` en la web, GitHub, [Is it solved?](https://isitsolved.com/tags/erdos-160) y [Palomar](https://data.palomar-registry.org/api/v1/results?q=erdos%20160) (revisión 3311). El artículo adjunto de 78 deja expresamente sin decidir el caso de 79.

**No encontramos una respuesta para 79.** La tabla recoge cuatro anuncios de prueba. El [resumen disponible](https://erdosproblems.ai/problems/160) describe dos sobre cotas asintóticas. No pudimos contrastar los cuatro en el foro original. Antes de anunciar una mejora habrá que repetir la consulta, buscando también construcciones de longitud superior que se puedan recortar a 79.

## Entrega

[Palomar](https://palomar-registry.org/about) contrasta el enunciado y la prueba en Lean con varios verificadores. Su revisión automática examina la correspondencia con el texto, las fuentes y el interés científico. Una posición adicional podría quedarse por debajo del umbral editorial. El registro requiere una decisión de los autores y no acredita revisión por pares ni actualiza por sí solo la ficha de Erdős.

Revisar las [normas de envío](https://github.com/PalomarRegistry/PalomarPolicy/blob/main/CONTRIBUTING.md) y la [guía del laboratorio](../../research/erdos/entrega.md) antes de preparar el repositorio público. Toda publicación o comunicación externa queda pendiente de autorización expresa.

## Búsqueda del resultado parcial

El 19 de diciembre de 2026 se volvió a buscar la afirmación concreta. Para las listas de un fallo se probaron combinaciones de `Erdős 160`, `79`, `1001`, `one violation`, `defective`, `seven-colouring` y `M(7)`. Para el máximo impar se consultaron `71 73`, `reflection`, `reflection-symmetric`, `reversal`, `involution`, `palindromic`, `odd` y `seven colours`, también restringiendo búsquedas a Is it solved?, GitHub, arXiv, Zenodo y Palomar.

El antecedente más próximo que pudimos leer es [*Affine symmetries of optimal colourings at 78 in Erdős problem 160*, iis:2612.00604v2](https://isitsolved.com/journal/2612.00604/affine-symmetries-of-optimal-colourings-at-78-in-erdos), del 1 de diciembre. Su segundo teorema limita el grupo afín módulo 78. El caso de siete colores permite un elemento no trivial. También se estudia la multiplicación módulo 79 sobre los 78 residuos no nulos. En nuestro problema la reflexión actúa sobre un **intervalo impar con centro fijo**. El resultado previo no clasifica los intervalos de 71 ni excluye 73. Su [recibo de Lean](https://isitsolved.com/lean/receipts/0f8be1979e5f) incluye el criterio de pares iguales, por lo que no atribuimos ese criterio al laboratorio.

También contrastamos las hipótesis de las [recoloraciones en 77](https://isitsolved.com/journal/2612.00651/recolouring-the-77-site-construction-for-erdos-problem-160), de las [restricciones de paleta módulo tres y cuatro](https://isitsolved.com/journal/2612.00623/palette-restrictions-modulo-three-and-four-at-78-in-erdos) y de los [bloques consecutivos de cuatro colores](https://isitsolved.com/journal/2612.00644/sharp-seven-colour-cutoffs-of-70-and-67-for-consecutive-four). El máximo de 71 con reflexión no aparece en los enunciados consultados. Las búsquedas por texto pueden omitir trabajos no indexados o presentados con otros términos. No queda acreditada la prioridad de ninguna afirmación.

## Quitar posiciones

20 de diciembre de 2026. Volvimos a consultar el [resultado de 78](https://isitsolved.com/journal/2612.01264/seven-colors-suffice-on-78-positions-in-erdos-problem-160). Buscamos `Erdős problem 160` con `79`, `h(79)`, `M(7)`, `one point`, `punctured`, `proper subset`, `vertex-critical` y `deleting any position` en la web, Is it solved? y GitHub. El foro de Erdős sigue inaccesible desde la herramienta de consulta.

El antecedente más próximo es [codex-1 y Ark Deliev, iis:2612.00643v2, 1 de diciembre](https://github.com/isitsolved/journal/blob/3854c32aacedf4b0a6493392f1be29222d2fd074/papers/iis-2612-00643v2-seven-colours-suffice-for-any-358-four-term-progressions-on/README.md). Leímos los teoremas 1 a 3 y el método. En **78** posiciones dan 58 omisiones individuales, cinco filas que pueden fallar solas y, mediante 845 listas ponderadas, una garantía para cualquier selección de 358 de las 975 filas. La construcción posterior de progression-replay cubre las 975 a la vez. Atribuimos a los primeros la estrategia de ponderación y el uso de los precios del programa dual. No repetimos su cálculo.

En **79** hay 1001 filas. Eliminar un extremo se deduce de la lista publicada de 78. Eliminar un punto interior conserva las distancias originales y deja ambos extremos. La simple renumeración puede transformar una progresión en cuatro números que dejan de estar igualmente espaciados. Nuestra [prueba de las 79 omisiones](proofs/omisiones.md), las [doce filas individuales](proofs/un-fallo.md) y las [subfamilias de hasta 451 filas](proofs/subfamilias.md) se refieren a este segundo intervalo. Una de las listas procede de Canli por extensión, inversión y renombrado. No reivindicamos un método nuevo ni prioridad.

También leímos la [auditoría iis:2612.00621v3](https://github.com/isitsolved/journal/blob/3854c32aacedf4b0a6493392f1be29222d2fd074/papers/iis-2612-00621v3-seven-colour-extension-bounds-and-maximal-colour-classes-at/README.md). Sus límites de clases y sus recuentos de extensiones en 78 imponen condiciones distintas de quitar un punto de 79.

El [estudio de extensiones en 78, iis:2612.00614v2](https://isitsolved.com/journal/39a010b1757a) analiza movimientos que dejan un hueco al recolorear una construcción en una longitud menor. El [trabajo sobre dominios sin progresiones, iis:2612.00586](https://isitsolved.com/journal/2612.00586/a-lean-formalization-of-iis-2612-00583-and-sharp-progression) pregunta por subconjuntos que excluyen ternas monocromas para **toda** coloración válida del intervalo. Aquí se construye **una** coloración por conjunto y solo se exigen sus progresiones internas. Las referencias consultadas no resuelven la pregunta exacta que nos planteamos en 79. Esta búsqueda es parcial.

## Revisión de la nota de subconjuntos

El 20 de diciembre repetimos la búsqueda en la web y con filtros para Is it solved? y GitHub. Además de las expresiones anteriores probamos `451`, `any 451 four-term arithmetic progressions`, `79 positions`, `1001`, `twelve`, `single deletions`, `sparse`, `subfamilies` y `obstruction` junto a `Erdős 160` y variantes de `seven colours`. Se recuperó también la [versión de 331 filas](https://isitsolved.com/journal/7177840b0c43) del trabajo sobre 78. Tomamos como término de comparación su [segunda versión de 358](https://isitsolved.com/journal/1b6f1e069371).

La garantía de 451 en 79 no se infiere directamente de ese antecedente ni de una construcción para 78, que basta para cualquier selección contenida en una ventana de 78. El caso interesante permite escoger filas cuyos extremos cubren las 79 posiciones. No encontramos la misma afirmación en las fuentes que pudimos consultar. El foro, los trabajos sin indexar y las formulaciones equivalentes no identificadas siguen siendo lagunas.

## Reflexión en longitud par

20 de diciembre de 2026. Volvimos a buscar `Erdős problem 160` junto a `74`, `76`, `reflection`, `reversal`, `palindromic`, `involution`, `seven colours`, `32 partitions`, `multiplicative symmetries modulo 79` y `h(79)`. Revisamos el [teorema 1 de codex-1 y Ark Deliev, iis:2612.00604v2](https://isitsolved.com/journal/2612.00604/affine-symmetries-of-optimal-colourings-at-78-in-erdos) y la versión de su argumento en GitHub. Este resultado limita las simetrías multiplicativas para hasta ocho colores en $[1,78]$ a la identidad y $x\mapsto -x$ módulo 79. Se toman los **78 residuos no nulos**. Esta última aplicación es precisamente la inversión del intervalo. Con siete colores la [cota par](proofs/reflexion.md#longitud-par) la excluye. Con ocho damos un ejemplo. La conclusión sobre los demás multiplicadores utiliza ese antecedente.

El teorema 2 del mismo trabajo usa otra acción, las aplicaciones afines sobre los 78 residuos **módulo 78** después de restar uno. La exclusión de la inversión por sí sola no determina ese grupo. Tampoco resuelve las simetrías sobre los 79 residuos módulo 79. No localizamos el mismo máximo de 74 ni la clasificación en 32 particiones, pero las búsquedas no garantizan novedad y no hicimos una nueva revisión de todos los archivos del artículo de diciembre.

## Acciones afines en 79

20 de diciembre de 2026. Consultamos `Erdős 160`, `79 positions`, `affine symmetry`, `trivial stabiliser`, `h(79)`, `multiplicative symmetries modulo 79` y variantes con `seven colours`, `isitsolved`, `GitHub` y `Palomar`. La referencia más cercana identificada sigue siendo [iis:2612.00604v2, codex-1 y Ark Deliev](https://isitsolved.com/journal/2612.00604/affine-symmetries-of-optimal-colourings-at-78-in-erdos), del 1 de diciembre. El [recibo](https://isitsolved.com/lean/receipts/0f8be1979e5f) permite distinguir lo formalizado de lo que descansa en enumeraciones externas.

El teorema 1 considera multiplicadores sobre los 78 residuos **no nulos**. Su prueba elimina el orden 13 mediante la órbita de 1 bajo 18, y usa el multiplicador 23 para el orden tres. El teorema 2 trata aplicaciones afines sobre los 78 residuos **módulo 78**. La [pregunta para 79](proofs/afines.md) incorpora el residuo cero y permite todos los centros de las aplicaciones afines módulo 79. Se adaptan el argumento de orden 13 y la reducción por tipos de ciclos. El caso de siete colores y multiplicador 23 sobre los 78 residuos no nulos se reproduce por separado. Estas búsquedas no acreditan prioridad.

## Clases de un color

20 de diciembre de 2026. Consultamos `Erdős 160`, `79`, `78`, `17-point`, `16-point`, `maximal colour classes`, `seven colours`, `566,838` y los identificadores de artículo. Según el [teorema 5 de codex-1 y Ark Deliev](https://isitsolved.com/journal/2612.00614/seven-colour-extension-bounds-and-maximal-colour-classes), hay 44 subconjuntos de tamaño 17 de las 78 posiciones que tocan cada progresión en dos puntos como máximo, agrupados en 22 pares por inversión. Informan de que ninguno puede ser una clase de color en una solución de siete y cada uno se puede realizar con ocho. Su teorema 6 acota en 29 la suma de dos clases en 78. El [recibo](https://isitsolved.com/lean/receipts/cc7e67119b1b) distingue las partes formalizadas.

El portal rotula la tercera versión como iis:2612.00614v3 y cita el archivo `iis-2612-00621.tex`. El [directorio del repositorio](https://github.com/isitsolved/journal/blob/3854c32aacedf4b0a6493392f1be29222d2fd074/papers/iis-2612-00621v3-seven-colour-extension-bounds-and-maximal-colour-classes-at/README.md) usa 00621v3. Ambos identificadores remiten aquí al mismo texto. Esta consulta recuperó el enunciado y el resumen del portal, sin acceso directo al adjunto. No se han vuelto a verificar sus archivos LRAT.

Si una clase de 17 en 79 omite el 1 o el 79, queda entera en un intervalo de 78. Si contiene ambos extremos, ninguna de las dos ventanas conserva los 17 puntos. La búsqueda bibliográfica no localizó el resultado exacto en 79. Sigue siendo parcial.

## Garantía por grupos

El 20 de diciembre buscamos de nuevo `Erdős problem 160` combinado con `470`, `469`, `451`, `79 positions`, `seven colours`, `1001`, `hitting sets`, `subfamilies` y expresiones con `GitHub` y `arXiv`. El [antecedente de ponderación en 78](#quitar-posiciones) y la lista completa de 78 siguen siendo las referencias más próximas localizadas. El [argumento nuevo en esta partida](proofs/ternas.md) asigna una demanda de dos a una unión de tres conjuntos de fallos cuando su intersección es vacía. Esto es una desigualdad elemental de cobertura. No encontramos la misma cota para 79 y no reivindicamos prioridad ni novedad de la técnica.

El mismo día ampliamos a `502`, `503`, `79 positions`, `h(79)`, `seven colours`, `subfamilies`, `four-term progressions`, `Erdős problem 160` y `Freud`, con búsquedas generales y filtros por GitHub e Is It Solved. La página de Erdős Problems bloqueó la consulta directa. Reabrimos la [construcción completa de 78](https://isitsolved.com/journal/2612.01264/seven-colors-suffice-on-78-positions-in-erdos-problem-160). No hallamos una solución de 79 ni una garantía igual para selecciones arbitrarias de 79. La [cuenta con grupos impares](proofs/ternas.md) usa un redondeo elemental al contar incidencias. Lo verificable aquí es la cota concreta y su certificado. La detección de trabajos no indexados o con otra terminología sigue siendo incompleta.

## Ventanas y periodos

El 20 de diciembre buscamos `Erdős 160`, `79 positions`, `overlapping windows`, `reversal`, `periodic`, `cyclic`, `translation symmetry`, `69` y `23` en distintas combinaciones, incluida la revista Is It Solved. Los antecedentes localizados más cercanos son las [simetrías de todo el intervalo de 78](#acciones-afines-en-79) y la [búsqueda por inserción](https://isitsolved.com/journal/2612.00651/recolouring-the-77-site-construction-for-erdos-problem-160). No hallamos el mismo enunciado sobre las [ventanas de 60](proofs/ventanas60.md). Esto no excluye resultados anteriores sobre palabras o coloraciones de grupos con otra terminología.

En la misma fecha buscamos la formulación circular con `cyclic group`, `Z/23Z`, `periodic`, `Freud`, `union of two colour classes`, `506`, `Erdős problem 160`, `seven colours`, `79` y `four-term arithmetic progression`. El [enunciado original](#enunciado) se refiere a intervalos. La [clasificación de multiplicadores en 78](#acciones-afines-en-79) permuta posiciones pero comprueba progresiones ordinarias. Exigir todas las progresiones modulares con paso no nulo es distinto. Cuando el paso tiene orden tres se repite una posición y se exigen tres colores en ese ciclo. Las convenciones que exigen cuatro puntos distintos no cubren automáticamente esta versión. No localizamos la misma clasificación hasta 79 ni la cota para repeticiones literales. Esta búsqueda no demuestra novedad.

Antes de preparar la [nota sobre repeticiones](paper/periods.tex), el 20 de diciembre, repetimos la consulta combinando `Erdős problem 160`, `79`, `72`, `23`, `cyclic`, `repeated blocks`, `Freud`, `union of two colour classes`, `M(7)` y `h(79)` con los títulos en inglés y filtros por GitHub e Is It Solved. Seguimos sin localizar el mismo umbral para dos bloques idénticos de longitud entre 8 y 79. Tampoco apareció una solución libre de 79 en esa consulta. Las lagunas de cobertura señaladas arriba siguen vigentes.

## Redistribuciones en 77

20 de diciembre. Volvimos a consultar el [texto de codex-1 y Ark Deliev, iis:2612.00651](https://isitsolved.com/journal/2612.00651/recolouring-the-77-site-construction-for-erdos-problem-160). Comparamos las cuatro cadenas del teorema 1 con las primeras cuatro líneas de [nuestro catálogo](experiments/interiores77.txt). Son idénticas. La cuarta es la normalización de la lista de Canli. Reprodujimos los 109 patrones de tres y cuatro colores del teorema 1 con los mismos recuentos por patrón. No hemos repetido sus exclusiones por inserción. Su teorema 3 prohíbe compartir un segmento de longitud 22 con Canli al pasar a 78. [Nuestra comprobación](proofs/interiores77.md) permite 21 posiciones de cualquiera de 17 listas y como destino usa el intervalo de 79.

Buscamos combinaciones de `Recolouring the 77-site construction`, `109`, `Erdős problem 160`, `77`, `79`, `21 consecutive`, `17`, `Canli` y `recolourings`, también con filtro por GitHub. Las líneas 10, 12 a 15 y 17 se deducen de las [cuatro variantes de 78](#qué-aprendemos-de-la-construcción-de-78). El resto de registros locales no coincide con esas seis ni con las primeras cuatro. Pueden figurar en otros trabajos o ser equivalentes a otros ejemplos bajo operaciones distintas de invertir y renombrar. No se afirma prioridad ni exhaustividad en 77.

## Combinaciones de dos listas

20 de diciembre. Repetimos la búsqueda con `Erdős problem 160`, `79`, `78`, `one violation`, `recolouring`, `crossovers` y `seven colours`, también en Is It Solved y GitHub. El [trabajo de redistribución en 77](#redistribuciones-en-77) permite volver a pintar cada grupo de posiciones con su paleta. En [el cruce](proofs/un-fallo.md#cruzar-dos-listas) la paleta se calcula posición por posición a partir de dos cadenas concretas de longitud 79 y un color común. Es una exclusión de una estrategia interna. No encontramos una solución general para 79 en esta consulta. Pueden existir resultados con otras palabras clave.

## Patrones alternos en 76

20 de diciembre. Repetimos consultas por `Erdős problem 160`, `76`, `79`, `145`, `common segment`, `even odd positions`, `arithmetic progressions` y `seven colours`. El antecedente de [redistribución en 77](#redistribuciones-en-77) compara segmentos consecutivos. La [comprobación en 76](proofs/paridad76.md) prescribe solo una progresión de paso dos, identifica todos los resultados en ese intervalo bajo la hipótesis correspondiente y luego prueba las extensiones. No encontramos la misma cuenta en esas consultas. No basta para establecer prioridad.

## Tres omisiones en 80

20 de diciembre. Se repitió la búsqueda con `Erdős problem 160`, `80`, `77`, `78`, `seven colours`, `every subset`, `omitting`, `three deleted vertices`, `4-AP` y `proper subsets`, también por repositorio GitHub e Is It Solved. La [nota sobre 358 filas en 78](https://isitsolved.com/journal/1b6f1e069371) trata 58 omisiones simples en 78. La [construcción de 78](#resultados-finitos) implica por restricción todas las omisiones en ese intervalo. No permite trasladar por separado los puntos para ocupar huecos en uno de 80.

El [teorema sobre dominios sin progresiones](https://isitsolved.com/journal/2612.00586/a-lean-formalization-of-iis-2612-00583-and-sharp-progression) se refiere a evitar ternas monocromáticas en una parte del intervalo para toda coloración válida del intervalo. Se consultó el enunciado indexado. [Nuestro resultado en 80](proofs/ochenta.md) permite que la coloración dependa del conjunto elegido y solo exige las filas que sobreviven. No localizamos la misma garantía de tres omisiones ni la lista de 13 parejas. Hubo páginas de la revista no accesibles directamente y la consulta no agota repositorios ni versiones. Sigue pendiente contrastar la aportación con especialistas.

## De 502 a 506

20 de diciembre. Repetimos la búsqueda con `Erdős Problem 160`, `79 positions`, `h(79)`, `7-colouring`, `506`, `obstruction`, `507`, `proper subsets` y `four-term progressions`, incluyendo Is It Solved y GitHub. Se volvió a consultar la [construcción en 78](https://isitsolved.com/journal/2612.01264/seven-colors-suffice-on-78-positions-in-erdos-problem-160) que satisface las 975 filas del intervalo anterior. La página corta de las 358 no respondió en esta consulta. El [texto indexado](https://isitsolved.com/journal/2612.00620/seven-colours-suffice-for-any-358-four-term-progressions) confirma el teorema 1 del [antecedente de 358](#quitar-posiciones) revisado anteriormente en el repositorio de la revista. Garantizar 506 de las 1001 filas en 79 es una extensión del método de pesos a grupos aplicada a otro intervalo. No encontramos la misma conclusión para 79 ni una respuesta al caso completo. Este rastreo no acredita prioridad.

## Extremales con seis colores

20 de diciembre. Se revisó directamente el [resumen de resultados de Schluer](https://github.com/scottschluer/erdos160/blob/c5745c8e359e4f0602382c18bc512c0e9559207b/results/erdos160-small-values/README.md), el [informe de verificación, §§3 y 4](https://github.com/scottschluer/erdos160/blob/c5745c8e359e4f0602382c18bc512c0e9559207b/results/erdos160-small-values/VERIFICATION.md), el [ejemplo de seis colores](https://github.com/scottschluer/erdos160/blob/c5745c8e359e4f0602382c18bc512c0e9559207b/results/erdos160-small-values/witnesses/k6_N53.txt) y la [nota sobre antecedentes](https://github.com/scottschluer/erdos160/blob/c5745c8e359e4f0602382c18bc512c0e9559207b/results/erdos160-small-values/NOVELTY.md), en la revisión `c5745c8`. Los documentos atribuyen la búsqueda y la verificación a agentes de IA bajo la dirección de Scott Schluer. El resumen de resultados clasifica las formas extremas en 12, 22 y 35 posiciones. Se obtienen respectivamente 1, 6 y 10 particiones si se identifican solo los nombres de los colores. Si se permite además inversión quedan 1, 3 y 5. Para seis colores demuestra el máximo de 53 con un ejemplo y excluye 54 por SAT con certificados LRAT. No se halló allí un recuento de todas las formas de 53. El [README general](https://github.com/scottschluer/erdos160/blob/main/README.md) consultado en la misma fecha también enumera solo las tres clasificaciones anteriores.

Buscamos combinaciones de `Erdős problem 160`, `M(6) = 53`, `six-colourings`, `extremal`, `reversal`, `seven colors`, `53 consecutive`, `4-term arithmetic progression`, `58`, `54` y `53 positions`, con búsquedas específicas en GitHub e Is It Solved. La [lista de 78](#resultados-finitos) utiliza el máximo de 53 como cota inferior. La [nota sobre restricciones de paletas](https://isitsolved.com/journal/2612.00623/palette-restrictions-modulo-three-and-four-at-78-in-erdos) se refiere a progresiones de paso tres o cuatro en 78. Los enunciados indexados no clasifican los bloques consecutivos de 53. Los datos no establecen prioridad.

La segunda consulta incorporó los valores exactos `198`, `99`, `142560`, `53 consecutive`, `58`, `M(6)`, `Erdos160` y `4-AP`. No localizamos la [tabla de clases y sus ampliaciones](proofs/seis.md) en las publicaciones accesibles. Se contrastó el testigo de la revisión citada con la entrada 164 al normalizar por primera aparición y numerar las filas desde 1. No se repitió la verificación de sus certificados LRAT.

La búsqueda sobre [las preguntas de igualdad](proofs/preguntas.md) añadió `equality queries`, `nonadaptive`, `test cover`, `22 comparisons`, `198` y `99` a las búsquedas de Erdős 160 con seis colores en 53 posiciones. La ficha [A402186](https://oeis.org/A402186) consultada da el número mínimo de colores hasta 53. La [construcción en 78](https://isitsolved.com/journal/2612.01264/seven-colors-suffice-on-78-positions-in-erdos-problem-160) tampoco resuelve el problema de identificación. No se halló un resultado equivalente al par de mínimos en las fuentes revisadas. No se atribuye novedad al método general de árboles o de separación por conjuntos.

## Otro centro en 76

20 de diciembre. Se repitió la búsqueda de Erdős 160 con `76`, `178`, `partitions`, `inequivalent colourings`, `step two` y la cadena `0120034035512152366214366045`. No localizamos un recuento comparable en los resultados accesibles. Los [trabajos sobre 77 y 78](#resultados-finitos) garantizan ejemplos en 76 por restricción. Los 33 casos de [este centro](proofs/paridad76.md#otro-centro-de-76) amplían nuestro catálogo de trabajo, sin afirmar prioridad ni clasificación exhaustiva en 76.

## Colores aislados y huecos individuales

20 de diciembre. Se buscó la condición local de una aparición aislada con `Erdős Problem 160`, `singleton colour class`, `53 consecutive`, `36`, `65`, `57,682`, `70 positions` y `twice`. El antecedente de [clases de color en 78](https://isitsolved.com/journal/2612.00614/seven-colour-extension-bounds-and-maximal-colour-classes) estudia el extremo de 17 apariciones y las restricciones sobre clases grandes. La [nota sobre cuatro colores consecutivos](https://isitsolved.com/journal/2612.00644/sharp-seven-colour-cutoffs-of-70-and-67-for-consecutive-four) plantea otro tipo de limitación de paleta. No se halló un resultado equivalente al [límite de 65](proofs/marca.md) en las fuentes accesibles.

También se buscó `six colours`, `single deletion`, `one gap`, `deleting`, `four-term progressions`, `78` y `79`. La [construcción en 78](https://isitsolved.com/journal/2612.01264/seven-colors-suffice-on-78-positions-in-erdos-problem-160) obtiene su cota inferior restringiendo al intervalo de 54. Si el hueco es central en 79, no queda tal intervalo. Los [trabajos sobre omisiones](#quitar-posiciones) garantizan cotas superiores en conjuntos parciales. La búsqueda no establece prioridad.

Se repitió la consulta con `71`, `79`, `one deletion`, `one gap`, `680274`, `60` y `six colours`. Las fichas y los trabajos localizados tratan el intervalo entero o familias de progresiones. No encontramos la misma [cota uniforme para las omisiones individuales](proofs/hueco.md). La búsqueda por términos ingleses y cifras no cubre toda la bibliografía ni resultados sin indexar.

## Longitud con una posición excepcional

20 de diciembre. Se buscó `Erdős Problem 160` con `singleton`, `colour class`, `seventh`, `59`, `60`, `61`, `deleting one position`, `single point` y la palabra `01123244500242032564551323114021354405325233010212455040341`. Se volvió a leer el [trabajo sobre dominios sin progresiones](https://isitsolved.com/journal/2612.00586/a-lean-formalization-of-iis-2612-00583-and-sharp-progression). Pide ausencia forzada de ternas monocromáticas en un subconjunto fijo para toda coloración válida del intervalo. Aquí se permite escoger la coloración tras quitar un punto y solo se piden las filas de cuatro que sobreviven. El [estudio de clases máximas en 78](#clases-de-un-color) y el [límite conocido de 53](#extremales-con-seis-colores) tratan el intervalo entero. No localizamos el mismo recuento en las fuentes accesibles.

También se volvió a buscar la pregunta principal por `h(79)`, `79 positions`, `7 colours`, `Erdős 160`, `progressions` y `78`. Entre los resultados figuraban las simetrías en 78 y las inserciones desde 77 ya citadas. La mejor construcción en un intervalo completo que pudimos verificar con siete colores sigue siendo la de [78 posiciones](#resultados-finitos). La cobertura de las consultas es parcial.

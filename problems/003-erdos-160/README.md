# 003 · Siete colores para 79 · Erdős 160

**¿Podemos pintar los números del 1 al 79 con siete colores de modo que cada grupo de cuatro números igualmente espaciados contenga al menos tres colores distintos?**

19 de diciembre de 2026 · [Hoja de ruta](roadmap.md) · [Diario](journal.md) · [Fuentes](literature.md) · [Ficha de Erdős 160](../../research/erdos/problems/0160.md#valoración)

**[En pausa desde el 21 de diciembre de 2026 · Resumen para retomar](reanudar.md)** · [Hipótesis y controles](hypotheses.md) · [Experimentos](experiments/README.md) · [Revisión de los certificados](review/2026-12-21-564.md)

**[Demostración parcial entregada a Erdős Problem a Day](review/2026-12-21-problemaday.md), pendiente de respuesta.** Para cada selección de hasta 564 de las 1001 progresiones existe una coloración con siete colores que la satisface. La coloración puede cambiar con la selección.

**El caso libre sigue abierto.** Tenemos **84 formas de acertar 1000 de 1001 progresiones**. A las [48 iniciales](proofs/variantes.md) se añaden [doce con fallos de paso 4 u 11](proofs/un-fallo.md#doce-variantes-adicionales), [una de paso 10](proofs/un-fallo.md#la-lista-de-paso-diez), [seis de pasos 15 y 7](proofs/un-fallo.md#dos-familias-al-reponer-una-marca), [seis de paso 13](proofs/un-fallo.md#la-familia-de-paso-trece), [ocho de pasos 6 y 20](proofs/un-fallo.md#de-80-a-79), [una de paso 12](proofs/un-fallo.md#el-paso-doce) y [dos con una fila monocroma de paso 19](proofs/un-fallo.md#un-único-fallo-monocromo). Entre todas hay dieciocho filas fallidas salvo inversión. Una solución tendría que cambiar al menos 18 posiciones de cada una de las 84. Si se parte de las cuatro variantes de 78 ya publicadas, cualquier inserción exige al menos 13 cambios de las cifras antiguas.

**Frecuencia mínima.** [Cada tramo de 71 tiene que usar cada color al menos tres veces](proofs/dos-marcas.md#de-73-a-71). [Dos programas](review/2026-12-20-dos-marcas.md#las-ocho-plantillas-para-71) comprueban 17 recortes que cubren las 595 parejas posibles tras aplicar la restricción de 53. [Lean](lean/Erdos160/DosMarcas.lean) deduce la conclusión con supuestos explícitos de cobertura.

**Color solitario en un tramo de 53.** La [longitud total máxima es 65 y hay cuatro listas máximas](proofs/solitarias.md). Por tanto, en una solución de 79 cada uno de los 27 tramos de 53 contendría al menos dos veces cada uno de los siete colores. [Dos enumeraciones y prueba condicional en Lean](review/2026-12-20-solitarias.md#auditoría-formal). [Nota y guía](paper/singletons.md) · [Reproducción desde cero](review/2026-12-20-solitarias.md#reproducción-del-paquete). Se pueden [identificar las ocho orientaciones en tres preguntas adaptativas o cuatro fijas](proofs/solitarias.md#tres-preguntas-adaptativas-o-cuatro-fijas).

**Colores que garantizan completar cualquier progresión compatible.** Si las marcas usan las etiquetas de 0 a 3, los [tamaños mínimos de paleta](proofs/escalones.md) son 4, 5, 6, 7 y 8 en los tramos que comienzan en 1, 10, 13, 16 y 37, hasta 79. En 37 hay [una única excepción para siete colores](review/2026-12-21-escalones.md#las-23-excepciones) salvo inversión y renombrado. [Prueba a mano del último salto](proofs/escalones.md#el-salto-a-ocho-en-37). [Prueba de los cinco tamaños de paleta y del máximo de 20 en Lean](review/2026-12-21-escalones.md#cobertura-en-lean). [Nota y verificación](paper/prescriptions.md).

**Progresiones prescritas.** En cualquier intervalo de hasta 79 posiciones, si una progresión pintada con cuatro colores se puede completar con alguna paleta, [se puede completar con ocho](proofs/prescripciones.md). En 79 la mayor progresión de cuatro colores tiene 20 términos. [Dos comprobaciones y 322 932 testigos](review/2026-12-21-prescripciones.md).

**Patrón de cinco colores.** En 79 con ocho colores globales, se alcanzan [32 términos si elegimos el sitio, 30 si nos lo dan y 28 si fijamos la palabra de antemano](proofs/traslados.md). [Controles, dependencias y límites](review/2026-12-21-traslados.md).

**Veintiséis posiciones.** Una solución en 79 necesitaría [al menos seis colores en cada una de las 87 progresiones de 26 términos](proofs/escalas26.md). El límite de 66 se alcanza de 26 formas. Con ocho se ha [comprobado en Lean](lean/Erdos160/Patrones.lean) que el mismo patrón sirve en cualquiera de las 87 ubicaciones. [Qué depende de la enumeración](review/2026-12-21-escalas26.md).

**Diecisiete posiciones.** Una solución en 79 tendría que usar [al menos cinco colores en cada una de las 156 progresiones de 17 términos](proofs/escalas17.md). Con cuatro, los máximos para pasos uno a tres son 73, 70 y 72. [Contraste del paso cuatro en 79 y alcance de Lean](review/2026-12-21-escalas17.md).

**Dieciocho posiciones.** Con siete colores, una progresión de 18 que use a lo sumo cuatro impone [máximos de 70, 68, 72 y 72 según el paso](proofs/escalas18.md). En 79 cada una de las 146 progresiones necesitaría al menos cinco colores. [Dos recorridos y alcance de Lean](review/2026-12-21-escalas18.md).

**Diecinueve posiciones.** En 79, [dos controles locales](proofs/escalas.md) deciden si se puede completar con ocho colores una progresión de 19 términos ya pintada con cuatro. [Lean](lean/Erdos160/Escalas.lean) comprueba el criterio sin hipótesis de búsqueda. Con siete, los máximos para pasos uno, dos y tres son 67, 58 y 70. Con paso cuatro es imposible desde 73. Por tanto, en 79 harían falta cinco colores en cada una de las 136 progresiones de 19 términos. [Cálculos y alcance](review/2026-12-21-escalas.md). [Nota y verificación](paper/scales.md).

**Condiciones elementales.** Cada progresión se puede descomponer en siete condiciones. [Cualquier selección de 2678 de las 6266 distintas](proofs/causas.md) admite siete colores. Una obstrucción necesitaría al menos 2679 e incluiría 56 condiciones concretas y una de cada fila de paso 19 que empieza en 11 o en 12. Si usamos filas completas, además de las 36 obligatorias hay que incluir al menos una fila de cada una de dieciocho parejas disjuntas. [Prueba en Lean](lean/Erdos160/Universo.lean) · [Verificadores](review/2026-12-21-564.md) · [Nota](paper/conditions.md).

[Cambios y desplazamientos](proofs/capas.md) también dieron 22 formas en que fallan dos progresiones por la misma terna de posiciones. [Controles de los recorridos](review/2026-12-20-capas.md).

Cada uno de los 27 tramos de 53 de una solución de 79 [tendría que diferir en al menos cinco posiciones de cualquiera de los 6619 tramos del catálogo](proofs/tramos.md#otras-426-clases-y-1270-tramos), incluso por inversión y renombrado. [Primer grupo](review/2026-12-20-tramos.md) · [Segundo grupo](review/2026-12-20-recortes.md#el-cierre-de-las-68) · [Tercer grupo y hueco en cuatro](review/2026-12-21-hueco75.md).

**Prueba a mano.** [Estas dos tablas de 21 progresiones](proofs/siete.md) fuerzan nueve colores entre 71 y 79 con veinte marcas y entre 63 y 79 con veintidós. Cada patrón admite ocho si se libera una sola marca. [Lean](lean/Erdos160/Siete.lean) comprueba todo el enunciado sin hipótesis de búsqueda. [Nota](paper/seven.tex) · [Guía](paper/seven.md) · [Revisión](review/2026-12-20-siete.md).

**Cuántas marcas hacen falta para las 21 parejas.** La [clasificación por ordenador](proofs/complementos.md) da 22 marcas en 63 a 68, 18 en 69 a 75 y 20 en 76 a 79. Antes de 63 el método no funciona. Para las 1 417 018 prescripciones compatibles de esta familia se necesitan y bastan nueve colores. El [ejemplo de 18](proofs/dieciocho.md) tiene [prueba completa en Lean](lean/Erdos160/Dieciocho.lean), incluida la imposibilidad de ampliar más de tres lugares por cada lado. [Nota](paper/cliques.tex) · [Guía](paper/cliques.md) · [Revisión y alcance](review/2026-12-20-complementos.md).

**Otra prescripción de veinte marcas.** [Al fijar dos colores en veinte posiciones](proofs/veinte.md), el mínimo es ocho en 75, 76 y 77 y sube a nueve en 78 y 79. Si se libera una marca cualquiera, el mínimo vuelve a ocho en las cinco longitudes. El [antecedente](literature.md#veinte-marcas-en-78) daba 27 marcas en 78. El mínimo global de marcas sigue pendiente. [Nota](paper/twenty.tex) · [Guía de verificación](paper/twenty.md) · [Alcance de la prueba de Lean y de los certificados LRAT](review/2026-12-20-veinte.md).

**Seis colores.** Hemos reproducido el máximo conocido de 53 por dos métodos y clasificado [las 99 formas de alcanzarlo](proofs/seis.md). Con un séptimo color, el máximo que contiene un tramo de 53 con seis es 58 y hay una sola forma. Esta clasificación trata el caso de cero usos del séptimo color en el tramo. El [resultado en 59](proofs/ausencias.md) asegura dos apariciones en cada tramo de 59 ya desde longitud 60. [Revisión y alcance de Lean](review/2026-12-20-seis.md) · [Nota](paper/six.tex) · [Reproducción](paper/six.md). Para distinguir las 198 particiones orientadas bastan y son necesarias [ocho preguntas adaptativas o 22 fijas](proofs/preguntas.md) sobre igualdades.

**Subconjuntos del intervalo.** [Siete colores bastan para todo subconjunto propio de las 79 posiciones](proofs/omisiones.md), sin cambiar las distancias. [Lean](lean/Erdos160/SinUnPunto.lean) comprueba las 79 omisiones y la deducción para conjuntos arbitrarios. Al retirar un único punto de cualquier intervalo de longitud 61 a 79, [hacen falta exactamente siete colores](proofs/ausencias.md). Con un hueco, el máximo de seis colores es 60. Con un séptimo color usado una sola vez, es 59. La [tabla de mínimos](proofs/fronteras.md) cubre las 3160 omisiones individuales de todas las longitudes hasta 79. [Comprobaciones y premisas externas a Lean](review/2026-12-20-fronteras.md) · [Nota](paper/holes.tex) · [Reproducción](paper/holes.md).

**Filas por posición.** Podemos exigir [todas las filas que evitan el 27 y cualesquiera 25 de las que lo contienen](proofs/incidencias.md#caso-de-27-y-53). Lo mismo vale en 53. En 77 de los 79 puntos se pueden mantener cuatro filas incidentes cualesquiera. [Tabla y dos verificaciones independientes](review/2026-12-21-grados.md).

**En un intervalo de 80.** [Siete colores bastan para cualquier subconjunto de hasta 77 posiciones](proofs/ochenta.md), para 3157 de las 3160 omisiones dobles y para 64 omisiones simples. Las parejas pendientes son $(2,3)$, $(3,78)$ y $(78,79)$. [Lean](lean/Erdos160/Ochenta.lean) · [Nota](paper/eighty.tex) · [Reproducción](paper/eighty.md).

**Selecciones de filas.** [Cualquier selección de 564 de las 1001 progresiones](proofs/ternas.md) admite siete colores. Una obstrucción necesitaría al menos 565 filas distintas, utilizar las 79 posiciones y contener [treinta y seis progresiones concretas](proofs/un-fallo.md). La lista puede depender de la selección. El [teorema conjunto en Lean](lean/Erdos160/Obstruccion.lean) recoge las tres condiciones.

Desde esta carpeta, `bash paper/verify-subsets.sh` reproduce la [nota de subconjuntos](paper/subsets.tex) y sus [comprobaciones](paper/subsets.md) sin búsqueda. [La revisión](review/2026-12-21-564.md#prueba-formal) cubre los dos certificados. Sigue pendiente la revisión externa.

**Resultado parcial exacto.** Si leer la lista al revés equivale a renombrar los colores, la mayor longitud con siete colores es **74**, con 32 formas. Para longitudes impares el máximo es **71**, con tres formas. Las 35 quedan bloqueadas por ambos extremos. En 78 y 79 con esa condición hacen falta **ocho**. [Prueba en español](proofs/reflexion.md) · [Nota en inglés](paper/reflection.tex) · [Cómo reproducirla](paper/README.md).

Desde esta carpeta, `bash paper/verify.sh` reproduce la clasificación mediante dos enumeradores y comprueba la parte formal con Lean y con-ron. La clasificación completa sigue fuera de Lean. Para repetir solo las comprobaciones de las listas simétricas basta `node experiments/reflexion.mjs`.

**Simetrías afines.** El mínimo en 79 sigue siendo ocho si se exige que **alguna** aplicación afín no trivial de las posiciones módulo 79 equivalga a renombrar los colores. La [prueba asistida por ordenador](proofs/afines.md) conserva las progresiones ordinarias. Se ha comprobado por separado, fuera de Lean y de las dos notas.

**Interiores.** [Cuatro marcas de un solo color](proofs/interiores77.md#un-solo-color) fuerzan 28 clases que se atascan en 77. Una solución no podría compartir con [ninguna de las 49 clases de 77 estudiadas](proofs/interiores77.md#décima-componente) un solo bloque de 21 cifras, incluso con inversión y cambio de nombres. Cualquier sucesión de redistribuciones en grupos de 2 y 5 o de 3 y 4 colores se queda en el catálogo. En 76 tenemos [al menos 178 clases](proofs/paridad76.md#otro-centro-de-76). Las 33 halladas en la [prueba de cobertura](experiments/README.md#cobertura-a-ciegas) comparten un centro y ninguna se prolonga a 77.

**Ventanas.** Las [20 ventanas consecutivas de 60](proofs/ventanas60.md) de cualquier solución de 79 serían todas distintas, incluso al invertir y renombrar. La misma conclusión vale para los intervalos de 75 a 78 con su número correspondiente de ventanas. En 74 ya puede fallar.

**Repeticiones.** Entre los órdenes de 1 a 79, [un círculo permite siete colores](proofs/ciclos.md) exactamente cuando su orden es impar y a lo sumo 23. En el intervalo de 79 una solución tendría que evitar dos copias contiguas idénticas de cualquier bloque de al menos seis cifras. [El máximo es 72 y el umbral seis es exacto](proofs/ciclos.md#el-umbral-exacto). Las 58 clases máximas se reparten entre periodos 7, 9 y 23. La [tabla de los nueve periodos posibles](proofs/ciclos.md#máximo-por-tamaño-de-bloque) contiene 179 clases, incluidas esas 58. [Lean](lean/Erdos160/Dobles.lean) verifica las 179 listas, la de 73 con dos copias de cinco y la reducción. La cobertura depende de [dos enumeraciones](review/2026-12-21-dobles.md) y de la [exclusión circular](review/2026-12-20-ciclos.md).

La [nota sobre periodos](paper/periods.tex) se acompaña de [instrucciones](paper/periods.md) y de los [dos contrastes del catálogo de 72](experiments/README.md#clasificación-de-bloques-dobles-en-72).

**Frecuencia.** Si hay una solución de siete colores, [el color más frecuente aparece entre 12 y 16 veces](proofs/clases.md). Las 118 distribuciones admisibles de 17 posiciones de un color requieren exactamente ocho colores. Dos programas comprueban la clasificación y otros dos la imposibilidad de completar con siete. [Dos colores juntos](proofs/treinta.md) reúnen **entre 8 y 29 posiciones** con siete colores. La [deducción en Lean](lean/Erdos160/Ocupacion.lean) parte de tres [exclusiones comprobadas externamente](review/2026-12-20-treinta.md). Sin límite de paleta se alcanzan [32 de cuatro maneras](proofs/parejas.md), tres con ocho colores y una que exige nueve.

**Si se permiten huecos.** Para cada $k\ge3$ fijo, [decidir si bastan $k$ colores es NP-completo en conjuntos de enteros dados como entrada](proofs/complejidad.md), incluso cuando se entrega una lista válida con $k+1$. [Revisión y controles](review/2026-12-20-complejidad.md). [Lean comprueba la equivalencia con grafos](lean/Erdos160/Union.lean). [Fijar un color](proofs/grafos.md) puede elevar sin límite el mínimo en un conjunto que admite tres colores. También hay una [reducción con entero mayor casi lineal en el número de aristas](proofs/rutas.md) y [ocho lemas de su codificación en Lean](review/2026-12-20-rutas.md). Estas reducciones no se aplican al intervalo completo. [Nota y verificación](paper/graphs.md).

## Cómo se juega

Por ejemplo, 3, 7, 11 y 15 forman una progresión porque el salto siempre es 4.

| Posición | 3 | 7 | 11 | 15 | ¿Vale esta progresión? |
|---|---|---|---|---|---|
| Ejemplo A | 🔴 | 🔵 | 🔴 | 🟢 | Sí, hay tres colores |
| Ejemplo B | 🔴 | 🔵 | 🔴 | 🔵 | No, solo hay dos |

Cada número tiene un único color para todas las progresiones en las que participa. Se puede repetir un color, usar cuatro distintos y repartir los colores de manera desigual. Hay que cumplir la regla para **todos** los saltos posibles, desde $(1,2,3,4)$ hasta $(1,27,53,79)$.

Buscamos una función $c\colon\{1,\ldots,79\}\to\{0,\ldots,6\}$ tal que para todos los enteros $1\le d\le26$ y $1\le a\le79-3d$ se cumpla

$$
\left|\{c(a),c(a+d),c(a+2d),c(a+3d)\}\right|\ge3.
$$

Son $\sum_{d=1}^{26}(79-3d)=1001$ progresiones. Una sola con uno o dos colores invalida la lista.

## Qué sabemos

Llamamos $h(N)$ al mínimo de colores que bastan para los números de 1 a $N$. El [problema general](literature.md#enunciado) pide estimar cómo crece $h(N)$. Aquí jugamos únicamente el caso de 79.

- **78 con siete colores.** Hemos reproducido en Lean la [lista publicada el 12 de diciembre](literature.md#resultados-finitos). Anteponiendo un octavo color también tenemos 79 con ocho.
- **79 con seis.** [Schluer](literature.md#resultados-finitos) excluye 54. Hemos [comprobado esa cota](proofs/seis.md) por una vía independiente y sin volver a ejecutar sus certificados LRAT.
- **79 con siete.** [No hemos encontrado una respuesta](literature.md#estado-de-la-consulta). Las únicas posibilidades son 7 y 8.

El obstáculo se ve en la lista de 78. Los números **7, 31 y 55** llevan el mismo color. Como el salto es 24, el siguiente es **79**. Pongamos el color que pongamos al final, esa progresión tendrá como mucho dos. Cambiar de lista es imprescindible si queremos extenderla por la derecha.

## Cómo ganamos

| Respuesta | Evidencia necesaria | Qué quedaría probado |
|---|---|---|
| Sí | Una lista de 79 cifras entre 0 y 6 que supere las 1001 comprobaciones independientes. | $h(79)\le7$. Para afirmar $h(79)=7$ hace falta además justificar la exclusión de seis. |
| No | Una demostración que cubra todas las coloraciones con hasta siete colores. Si depende de un cálculo, debe poder auditarse de forma independiente. | $h(79)=8$. Además, 78 sería la longitud máxima con siete, porque toda lista más larga contiene las primeras 79 posiciones. |

**Dificultad estimada de la construcción · 50/100.** Comprobar una lista es sencillo. Encontrarla exige coordinar cambios que afectan a muchas progresiones a la vez. Excluirlas todas parece bastante más difícil. El 80/100 de la ficha corresponde al problema general.

🧩 **Automatizable con Lean.** La [meta científica](../../README.md#qué-cuenta-como-victoria) es dejar una respuesta reproducible y, si aporta algo nuevo, publicarla en un registro fechado y citable. [Palomar](literature.md#entrega) es una vía posible. Obtener una verificación local, conseguir el registro y lograr que otros especialistas incorporen el resultado son tres hitos distintos.

# Revisión de la clasificación por parejas

20 de diciembre de 2026 · [Prueba del recuento](../proofs/complementos.md) · [Prueba de las 18 marcas](../proofs/dieciocho.md) · [Reproducción](../experiments/README.md#clasificar-las-veintiuna-parejas).

## Qué se cuenta

**¿Equivale forzar nueve a exhibir un grafo completo en siete puntos?** No se ha probado tal equivalencia. Esta clasificación exige testigos de las 21 parejas mediante dos pistas del mismo color en una progresión. Se comprobó además que los siete puntos no admiten ninguno de los dos colores fijados. No basta con afirmar que las 21 parejas son distintas en color entre sí. Incluso entre los 24 patrones recortados hay tres en que uno de los siete puntos no ve los dos nombres en las aristas del grupo. Para prohibir el otro nombre se probaron todas las filas del intervalo.

**¿Se puede alargar sin comprobar las filas nuevas?** Las cotas superiores de longitud se obtienen recortando una lista ya válida. Para colocar patrones en ventanas más grandes sí hace falta comprobar de nuevo la compatibilidad. Un recorrido preliminar con longitud fija 79 recuperó 54 mínimos, mientras que al permitir que el intervalo termine antes aparecieron también los de 18 y 19 marcas. En la prescripción de dieciocho el paso 20 impide extender cuatro posiciones por cualquiera de los lados con cualquier paleta.

**¿Es legítimo borrar una marca en la búsqueda de mínimos?** La compatibilidad se hereda. El conjunto de parejas que todavía tienen algún testigo solo puede disminuir. Cada marca imprescindible tiene alguna pareja que la necesita en todos sus testigos. Los recorridos no pretenden enumerar todos los superconjuntos en su primera fase.

## Dos construcciones y dos ampliaciones

Los programas [por complementos](../experiments/complementos.cpp) y [por igualdad](../experiments/componentes.cpp) usan representaciones de 128 bits para 79 posiciones. Los seis posibles pares de índices en una fila acotan los complementos y 21 es el número máximo de exigencias en la entrada admitida. En los dos métodos, el límite de longitud afecta al tratamiento de ternas. Descartar en el primero toda terna igual en la ventana de 79 habría dado una falsa cota inferior. El segundo genera las filas por extremos y deja para el final la comprobación de las ternas que podrían estar fuera del intervalo.

| Enumeración | Siete puntos tras el filtro geométrico | Nodos de asignación | Registros crudos | Recortes distintos | Mínimos | Segundos |
|---|---:|---:|---:|---:|---:|---:|
| Complementos | 10 397 160 | 1 140 610 175 | 98 | 31 | 24 | 185,17 |
| Componentes | 10 397 160 | 2 006 227 637 | 123 | 39 | 24 | 165,93 |

El filtro de minimalidad en Python es común. Durante la exploración se contrastó también por inclusión entre las salidas alineando los grupos de siete puntos. Se compararon las configuraciones completas con la enumeración ternaria directa de cada posición restante para $(n,k)=(7,2),(8,3),(9,3),(10,3),(11,4)$, donde $k$ es el número de puntos libres elegidos. Hay 16, 5, 8, 20 y 1 configuraciones salvo inversión y renombrado, respectivamente.

Se verificaron los 62 casos mínimos de marcas que además son maximales por extensión del intervalo dentro del límite de 79. Ocho alcanzan 75 y los otros 54 alcanzan 79. Las 62 listas de nueve pasan 61 254 progresiones. Cada colocación menor compatible se prolonga hasta alguna de las 62 conservando las marcas y el grupo elegido. Se identificaron los conjuntos de siete sin usar los colores fijados y ningún conjunto de ocho contiene más de dos de esos subconjuntos, frente a los ocho que serían necesarios. El argumento más fuerte de unicidad verifica las uniones de mínimos aun cuando los grupos de siete difieren en más de un punto.

Al añadir marcas, un primer cálculo orientado contó varias veces las ampliaciones de mínimos diferentes. Por ejemplo, en 79 se visitaron 7333 ampliaciones con repeticiones. [El cálculo definitivo](../experiments/ampliar-marcas.py) normaliza el grupo libre y los nombres en cada longitud. [El segundo](../experiments/contrastar-marcas.cpp) memoriza todo el estado salvo las cuatro simetrías. Ambos dan 7035 en 79 y 1 417 018 en total. Coinciden las 43 933 maximales, palabra por palabra. Un programa las completó con nueve colores y otro contrastó cada lista por comienzo y paso, comprobando también que los colores fijados apareciesen exactamente en los lugares indicados. Una aparición adicional daría otra marca admisible. El control integrado tardó 71,80 s.

## Parte formal y controles negativos

[Dieciocho.lean](../lean/Erdos160/Dieciocho.lean) importa la prueba por parejas de [Siete.lean](../lean/Erdos160/Siete.lean). La condición de coloración sigue usando índices desde uno. Se mantuvieron como variables el margen izquierdo, el derecho y la paleta. La equivalencia de `exacto` prevé también márgenes que harían la prescripción imposible para cualquier número de colores. El resultado de borrados es una cota superior para cada margen permitido. Se comprobó que las 18 cifras que se fijan en 69 se desplazan exactamente tres posiciones al usar la lista de 75.

Con Lean 4.37.1 se compiló el proyecto completo. Las inspecciones de axiomas de `cantidad`, `fuerza`, `margenes`, `exacto` y `propio` solo usan `propext`, `Quot.sound` y, salvo en la primera, `Classical.choice`. La exportación de 1885 declaraciones pasó `leanchecker` y `con-ron --verified`. El teorema concreto es independiente de la enumeración. La optimalidad dentro del método y la clasificación general dependen de los programas externos.

El lector de datos en Python rechazó cinco copias alteradas por separado. Se borró uno de los puntos libres, se introdujo un 9, se quitó la primera línea del catálogo, se cambió un paso de la tabla y se modificó la lista de nueve en Lean. Las cuatro páginas de la nota se revisaron visualmente tras compilarlas con Tectonic 0.17.0. Se recuperaron del PDF las 21 parejas, las 75 cifras y las 17 filas de recuentos. Se volvieron a verificar por diferencias, extremos y comparación con las salidas.

**Nivel 1.** Queda [revisión de novedad](../literature.md#forzar-un-grafo-completo-mediante-dos-colores) y validación por terceros. La pregunta de siete en 79 con todas las posiciones libres sigue pendiente.

## Reproducción del paquete

Se extrajeron en una carpeta nueva las 24 entradas de `cliques.zip`, SHA-256 `87346885763800a769a71480e62391a0914dcf01054d7f6c1d91ec09a7d94c53`. [El procedimiento completo](../paper/cliques.md) terminó en 511,04 s de pared. Pasaron las comprobaciones del ejemplo, los dos núcleos, las dos enumeraciones de recortes y las dos ampliaciones, incluida la verificación de las 43 933 listas maximales. No se publicaron los materiales.

Al cerrar el hito se quitó una línea vacía al final de `Dieciocho.lean`. Se cotejaron las 24 entradas de ambos archivos byte a byte, comprobando que ese salto de línea era la única diferencia. En otra extracción limpia se repitieron el control de las listas, la compilación, la exportación y ambos núcleos en 94,11 s. El ZIP de entrega tiene SHA-256 `6b519db61e97474065fc87fd6f6cb8b80eeb9cd51854777d0b84568f1a68bde1`.

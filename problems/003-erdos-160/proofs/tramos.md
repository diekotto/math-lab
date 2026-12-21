# Tres colores en un tramo de 53

Sea $C$ el [catálogo de 1141 particiones de 75 posiciones](../experiments/tramos75.txt.gz) con siete colores. Se toma una lista por clase salvo inversión y cambio de nombres. Un **tramo** es un intervalo de posiciones consecutivas, con paso uno.

**Resultado asistido por ordenador.** Una solución en 79 no puede conservar las posiciones de tres colores cualesquiera de un tramo de 53 de $C$ en ningún tramo de 53 de la solución. Puede cambiar el sentido del tramo, renombrar los colores y usar los tres colores en otros puntos además de los exigidos.

**Consecuencia.** Al comparar cualquier tramo de 53 de una solución con uno de los 4931 tramos de 53 del catálogo, hay al menos cinco diferencias, incluso después de invertir o renombrar. En efecto, cuatro diferencias afectan a lo sumo a cuatro de los siete colores del tramo original. Los otros tres se conservan. Se ha comprobado que todas las ventanas de 53 del catálogo usan los siete.

La cuantificación sobre los tramos del catálogo importa. No conocemos todas las listas válidas de 75. Un tramo de 53 ajeno al catálogo podría ser válido y admitir extensión.

## Cierre en 75

Fijamos $w\in C$, uno de sus 23 tramos de 53 y tres de sus siete colores. Marcamos las posiciones de esos colores en el tramo. En otra lista de 75 podemos colocar las marcas en cualquiera de los 23 tramos, permitiendo ambas orientaciones. Las posiciones restantes, incluidas las del tramo que no se hayan marcado, admiten cualquiera de los siete colores.

**Hecho calculado.** Al tomar todas las listas válidas de 75 que se consiguen así, incluso cambiando el orden de los nombres, se obtiene exactamente $C$ salvo las dos simetrías. La inclusión de $C$ es inmediata al repetir la lista de partida. Para la otra inclusión se han realizado dos enumeraciones.

1. [Tramos](../experiments/tramos.py) elige una orientación por tramo antes de seleccionar tres clases. La inversión de la lista de destino cambia la orientación y transforma un comienzo $i$ en el comienzo $24-i$, también visitado. Se renombran los colores de las marcas por orden de aparición. Los nombres no marcados se introducen de uno en uno. Al elegir el primer nombre aún libre se representa toda su órbita, pues solo los colores ya fijados pueden haber sufrido restricciones. [El primer enumerador](../experiments/desigualdades.cpp) deduce desigualdades entre los dos puntos complementarios de una pareja igual. Los dos deben ser distintos entre sí y de la pareja. Esta condición es necesaria y detecta cualquier fila completa con menos de tres colores.
2. [El contraste](../experiments/contrastar-tramos.py) empieza directamente con las 1141 particiones. Cada color del tramo se representa por un entero de 53 bits con un uno en cada posición que ocupa. Se identifican ternas de estos enteros por ordenación e inversión simultánea. Se asignan los nombres 4, 5 y 6 a las tres marcas, y se prueban los 23 desplazamientos. Se obtienen 139 828 ternas y 2 388 121 plantillas completas distintas. [El segundo enumerador](../experiments/auditar.cpp) forma las progresiones por sus extremos. Tras fijar una posición, el número de colores distintos ya presentes en cada fila más sus huecos debe ser al menos tres. Si es exactamente tres, en cada hueco se prohíben todos los colores ya presentes. El programa comprueba cada rama hasta contradicción o lista completa, eligiendo como primer nombre libre el mayor.

Ambos métodos verifican las 1141 listas contra las progresiones de 75 y comparan los conjuntos de particiones completas. Las cantidades de plantillas pueden diferir. El primero elige orientación antes de borrar cuatro colores y el segundo después. Si se completara una plantilla omitida por inversión o cambio de nombres, su imagen completaría la representante conservada.

## De 75 a 79

Al añadir una cifra solo hay que comprobar las progresiones que la tocan. En cada longitud probamos los siete colores por ambos lados. Si se identifica una lista intermedia con su inversa también se intercambian los lados. Las operaciones de normalización conservan todas las extensiones posibles.

| Longitud | 75 | 76 | 77 | 78 | 79 |
|---|---:|---:|---:|---:|---:|
| Clases alcanzadas | 1141 | 181 | 17 | 4 | 0 |

Las 17 clases y las cuatro de 78 coinciden con las del [estudio de interiores](interiores77.md). Las dos versiones del cálculo de extremos usan respectivamente el paso y la distancia entre extremos.

Si hubiera una solución de 79 con uno de los patrones marcados, el tramo de 53 empezaría en algún $i\in[1,27]$. Está contenido en el intervalo de 75 con comienzo $\min(i,5)$. Su restricción pertenecería a $C$ por el cierre. La solución entera se obtendría añadiendo por los extremos las cuatro cifras exteriores, en contradicción con la última columna.

## Cómo se obtuvo el catálogo

La historia de la búsqueda no es una premisa del resultado anterior.

- Se partió de [3175 centros de 22](../experiments/centros22.txt.gz), elegidos de listas válidas vistas en la búsqueda. Se completaron de todas las formas posibles, añadiendo 24 posiciones por cada lado. Las 732 937 salidas dieron 732 830 clases de 70.
- Para cada lectura de esas listas se conservaron tres clases completas en las últimas 70 posiciones de 75. De las $732830\cdot2\cdot35$ elecciones quedaron 18 696 272 plantillas. La [clave de memoria](../experiments/tres.h) tiene dos bits por posición. Cero representa una posición libre, y 1, 2 y 3 los nombres en orden de aparición. Se compara toda la clave, incluso si se repite el valor de la función de dispersión. Los 16 grupos se separan por la ocupación de los primeros cuatro lugares del tramo. Se obtuvieron 1137 clases de 75. El catálogo inicial del laboratorio contenía 952 de ellas.
- Las ventanas de 70 en 79 pueden empezar en 1 a 10. Tras una posible inversión, su comienzo está entre 6 y 10 y son las últimas 70 posiciones de una ventana de 75. Las 1137 clases no llegan a 79. Esto excluye también conservar tres colores de cualquiera de aquellas 732 830 clases de 70 a cualquier desplazamiento.
- A continuación se repitió la operación en 75, ahora con cualquier tramo de longitud $n$ del origen y del destino. Cada nueva clase se vuelve a explorar hasta no encontrar más tramos. En cada ensayo se parte de las mismas 1137 clases. La columna de plantillas suma las procesadas por ronda, sin eliminar coincidencias entre rondas.

| $n$ | Tramos distintos | Plantillas por ronda | Nuevas clases por ronda | Total |
|---|---:|---|---|---:|
| 65 | 3900 | 943 200 | 0 | 1137 |
| 59 | 4484 | 1 734 074, 8696, 5117 | 1, 3, 0 | 1141 |
| 53 | 4931 | 2 654 205, 21 069 | 4, 0 | 1141 |

Las cuatro adicionales son las líneas 296, 297, 509 y 510 del catálogo ordenado, contando desde uno. Que ambos últimos ensayos den las mismas clases no predice qué ocurriría con ventanas más cortas.

[Reproducción](../experiments/README.md#tres-colores-de-un-tramo) · [Controles y alcance](../review/2026-12-20-tramos.md)

## Partir de listas con errores

El [archivo de entrada](../experiments/casi79.txt.gz) contiene 32 856 listas de 79, sin equivalencias por renombrado o inversión. Hay ocho con un fallo, 870 con dos y 31 978 con tres. Es una muestra fija de los recorridos del laboratorio, seleccionada por conjuntos de filas fallidas y ampliada con las salidas de los ensayos de grupos y costes. Puede haber muchas listas distintas para las mismas filas. Ninguna conclusión presupone que el archivo sea exhaustivo.

**Resultado asistido por ordenador.** Sea $v$ una solución de 79 con siete colores. En las comparaciones se admite cualquier permutación de los nombres y cualquiera de los dos sentidos.

- Para cada una de las 878 listas con uno o dos fallos, $v$ debe cambiar **alguna posición de cada uno de al menos seis colores**. En particular hay al menos seis diferencias en 79.
- Para cada una de las 32 856 listas hay que cambiar, **entre las posiciones 14 y 66**, alguna posición de cada uno de al menos cinco colores de esa zona. En particular hay al menos cinco diferencias centrales.

Los colores se cuentan en la lista de partida. En el primer caso, conservar dos clases significaría que todos los puntos de un color se pintan de un mismo color y todos los del otro, de otro distinto. Los puntos libres pueden reutilizar esos dos nombres. Para el segundo caso se conservan tres clases en el tramo indicado y no se fija ninguna cifra fuera de él. Si una de las conclusiones fallara quedaría una de esas plantillas en la solución. Cada tramo considerado usa los siete colores.

De las 878 listas, 839 carecen de tramo válido de 75. En las 32 856 hay 16 077 centros inequivalentes de 53, de los que 4041 son válidos, 7225 tienen un fallo, 4048 dos y 763 tres. Así se comprueban también orígenes ajenos al cierre anterior. Aquí se fija el centro en el centro, sin trasladarlo.

| Posiciones y clases conservadas | Plantillas distintas | Nodos por desigualdades | Nodos por filas |
|---|---:|---:|---:|
| 1 a 79, dos | 15 053 | 472 783 009 | 866 449 277 |
| 14 a 66, tres | 490 559 | 239 261 511 | 553 282 600 |

[Primera generación](../experiments/clases.py) por orden de aparición y cifras libres, [segunda](../experiments/contrastar-clases.py) por conjuntos de posiciones codificados como enteros y ordenados antes de renombrar. La reversión preserva exactamente los dos intervalos elegidos. Las dos enumeraciones aplican las podas justificadas en el [cierre en 75](#cierre-en-75). No hay extensiones. En el control de 78 ambas encuentran extensiones para cada uno de los dos tipos de ensayo.

[Reproducción](../experiments/README.md#clases-de-listas-con-errores). El cálculo depende de estos programas y de la muestra indicada. No está certificado en Lean y no excluye que siete colores basten.

## Otras 68 clases y 418 tramos

A las primeras 1141 clases se añaden [68 disjuntas](../experiments/recortes75.txt), también cerradas en 75 al conservar tres colores de cualquier tramo de 53. Ninguna de las 68 se amplía a 76 por ninguno de sus extremos. Para la unión de los dos catálogos se obtiene el mismo resultado de cinco diferencias como mínimo al comparar con una solución de 79. Ahora se aplica a **5349 tramos de 53** procedentes de **1209 clases de 75**.

La justificación es que cualquier plantilla de la unión parte de una sola lista de uno de los dos grupos. Las enumeraciones de ese grupo ya probaron todas las posibilidades de completar la plantilla, incluso si una de ellas hubiera coincidido con una lista del otro. El paso de 75 a 79 por los extremos es el mismo de arriba.

Para reproducir el catálogo adicional, las semillas `4686866156755958981` y `3486998609965252829` dan listas con tres fallos en 79. Se toman sus 37 tramos válidos de 46 y se completan en 75 de todas las formas. Eso da 31 clases. La primera iteración por tres colores aporta 37 clases más. En la segunda no se añade ninguna. Se verifican por separado las 68 completas, su cierre, el uso de los siete colores en todos los tramos y la ausencia de prolongaciones. [Controles y recuentos](../review/2026-12-20-recortes.md#el-cierre-de-las-68) · [Comandos](../experiments/README.md#reconstruir-los-extremos).

## Otras 426 clases y 1270 tramos

Las [426 clases de 75](../experiments/hueco75.txt) obtenidas con el [experimento del hueco en cuatro](../review/2026-12-21-hueco75.md) forman una tercera familia cerrada por la operación anterior. Sus 1270 tramos de 53 son distintos de los 5349 anteriores. La unión de las tres familias contiene **1635 clases de 75 y 6619 tramos de 53**. Se representan hasta inversión y permutación de colores.

Al prolongar por cualquiera de los extremos y eliminar duplicados, las 426 clases dan sucesivamente 31, 3, 0 y 0 en longitudes de 76 a 79. Las tres de 77 ya se conocían. La unión de los tres catálogos da 212, 20, 4 y 0. Por la [misma prueba de cierre](#cierre-en-75), cada uno de los 27 tramos de 53 de una eventual solución de 79 tendría al menos cinco diferencias frente a **cada uno** de los 6619.

**Aplicación a la posición 4.** Consideremos una lista de siete colores que satisfaga las 971 filas ajenas al 4. Si un tramo de 53 entre los puntos 5 y 79 conserva las posiciones de tres colores de cualquiera de esos 6619 tramos, los 75 lugares de 5 a 79 pertenecen al catálogo. En ambas orientaciones probamos todas las asignaciones a 3, 2 y 1. Solo se recupera [la partición conocida](incidencias.md#rigidez-de-la-lista-sin-el-4) en los 78 lugares, salvo cambio de nombres. Los puntos 3, 5 y 6 tienen el mismo color.

Así, para conservar además la fila $(3,4,5,6)$ hay que evitar todas esas coincidencias en las últimas 75 posiciones. La conclusión vale también por inversión en el 76. Siguen sin decidirse la posibilidad de exigir esas 972 filas y la de exigir las 1001.

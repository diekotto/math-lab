# Treinta y seis restricciones necesarias y dieciocho listas con un fallo

Numeramos las posiciones del 1 al 79. Una fila es una progresión aritmética de cuatro términos con salto positivo. Falla si sus cuatro términos usan menos de tres colores.

## Treinta y seis maneras de acertar 1000 de 1001

Estas son las [ocho listas iniciales](../experiments/casos.json), más [las diez de saltos 4, 11, 10, 15, 7, 13, 6, 20, 12 y 19](../experiments/saltos.txt), leídas de izquierda a derecha.

```text
A  3402321521256604035614540113432240552023653561464011303224660252346361440552155
B  5562241042123304154506023361335251654425205400612620136316154401342640561530225
C  6324556321401553425231006210360644355145561223130664042063235155614212041053310
D  3302254354431016003202663121626454415530053420041626532564431301600242560341252
E  4216106440563503045432261225011524636114335040550323466022411654316132250655103
F  4205125153436625364301066421012550125532342144303664506516152243231640053203544
G  4625066421336205530366414514500256313213632660102445144025233151053662031241560
H  5526164223543650141663200341310445205521664262310335110252151464032026601456035
I  2054164023656314021526053230210446544131553260611200422363441525105406532365110
J  5461142551353200166242642010463413155326550206324321410034016554651326605032542
K  0102341225150146315540636406241223621015534406405663213002115052321164353446054
L  0102324401415660520122543356643660151440212015033542236206654431014256021103526
M  0102324543225114033465615606251350021043234456643316602102123551050446562341314
N  0121340056056512343054225636236540105113404362251102126635450401342661265052643
O  0012342151454611320266353054030446534521266013246310605241541232460502605135613
P  0121033453252661514064453010260205523315531434604642166322500121540335014642316
Q  0012301405465223134452563624616005113544024521652331603056546344161201405022162
R  0121344564030626322051503564423241645253130115600313446046265422015431362516503
```

**Procedencia de A.** A es la [lista de Canli de 77](../literature.md#resultados-finitos) seguida de `45`, leída al revés y con las etiquetas `0123456` sustituidas por `0526431`, en ese orden. El [control directo](../experiments/omisiones.mjs) comprueba que, de las 49 parejas que se pueden añadir a la derecha de Canli, solo `45` deja a lo sumo un fallo. Es distinto de añadir un extremo por cada lado. El buscador recuperó así una construcción anterior dentro de A.

| Lista | Única fila fallida | Colores | Filas con tres colores | Con cuatro |
|---|---|---|---:|---:|
| A | 2, 27, 52, 77 | 4, 1, 1, 1 | 683 | 317 |
| A invertida | 3, 28, 53, 78 | 1, 1, 1, 4 | 683 | 317 |
| B | 53, 55, 57, 59 | 1, 6, 1, 1 | 683 | 317 |
| B invertida | 21, 23, 25, 27 | 1, 1, 6, 1 | 683 | 317 |
| C | 61, 62, 63, 64 | 5, 1, 5, 5 | 666 | 334 |
| C invertida | 16, 17, 18, 19 | 5, 5, 1, 5 | 666 | 334 |
| D | 32, 33, 34, 35 | 4, 5, 4, 4 | 690 | 310 |
| D invertida | 45, 46, 47, 48 | 4, 4, 5, 4 | 690 | 310 |
| E | 46, 47, 48, 49 | 0, 5, 5, 0 | 682 | 318 |
| E invertida | 31, 32, 33, 34 | 0, 5, 5, 0 | 682 | 318 |
| F | 14, 32, 50, 68 | 6, 5, 6, 6 | 680 | 320 |
| F invertida | 12, 30, 48, 66 | 6, 6, 5, 6 | 680 | 320 |
| G | 14, 31, 48, 65 | 2, 0, 0, 0 | 657 | 343 |
| G invertida | 15, 32, 49, 66 | 0, 0, 0, 2 | 657 | 343 |
| H | 40, 47, 54, 61 | 1, 3, 1, 1 | 668 | 332 |
| H invertida | 19, 26, 33, 40 | 1, 1, 3, 1 | 668 | 332 |
| I | 12, 16, 20, 24 | 5, 4, 5, 5 | 656 | 344 |
| I invertida | 56, 60, 64, 68 | 5, 5, 4, 5 | 656 | 344 |
| J | 8, 19, 30, 41 | 5, 6, 6, 5 | 677 | 323 |
| J invertida | 39, 50, 61, 72 | 5, 6, 6, 5 | 677 | 323 |
| K | 10, 20, 30, 40 | 5, 5, 4, 5 | 679 | 321 |
| K invertida | 40, 50, 60, 70 | 5, 4, 5, 5 | 679 | 321 |
| L | 14, 29, 44, 59 | 6, 6, 0, 6 | 679 | 321 |
| L invertida | 21, 36, 51, 66 | 6, 0, 6, 6 | 679 | 321 |
| M | 17, 24, 31, 38 | 0, 1, 1, 0 | 676 | 324 |
| M invertida | 42, 49, 56, 63 | 0, 1, 1, 0 | 676 | 324 |
| N | 3, 16, 29, 42 | 2, 2, 2, 0 | 688 | 312 |
| N invertida | 38, 51, 64, 77 | 0, 2, 2, 2 | 688 | 312 |
| O | 5, 11, 17, 23 | 3, 4, 3, 3 | 668 | 332 |
| O invertida | 57, 63, 69, 75 | 3, 3, 4, 3 | 668 | 332 |
| P | 14, 34, 54, 74 | 6, 5, 6, 6 | 670 | 330 |
| P invertida | 6, 26, 46, 66 | 6, 6, 5, 6 | 670 | 330 |
| Q | 28, 40, 52, 64 | 4, 4, 1, 4 | 684 | 316 |
| Q invertida | 16, 28, 40, 52 | 4, 1, 4, 4 | 684 | 316 |
| R | 12, 31, 50, 69 | 3, 3, 3, 3 | 675 | 325 |
| R invertida | 11, 30, 49, 68 | 3, 3, 3, 3 | 675 | 325 |

**Proposición.** Toda colección de filas de este intervalo que impida una coloración válida con siete colores debe contener las treinta y seis filas de la tabla.

**Prueba.** Si falta alguna, su lista correspondiente sirve para toda la colección. Para verificar cada lista se recorren los comienzos $1\le a\le79-3d$ para $1\le d\le26$, contando los colores distintos en los cuatro términos. Invertir las posiciones mediante $i\mapsto80-i$ conserva el salto y cambia el comienzo a $80-a-3d$. El [control independiente](../experiments/extremos.mjs) comprueba las treinta y seis lecturas y el teorema [`treintaYSeisNecesarias`](../lean/Erdos160/Obstruccion.lean) verifica la proposición en Lean.

**Alcance.** El mínimo número de fallos es cero o uno. Si se quita cualquiera de esas treinta y seis filas, el mínimo baja o se mantiene en cero. Aún podría existir una lista que satisfaga todas las filas. Las dieciocho listas son inequivalentes incluso renombrando colores e invirtiendo el intervalo. Ninguna de sus filas fallidas coincide con la de otra lista en ninguno de los dos sentidos.

**Procedencia de C.** Se obtuvo al buscar listas que fallan en progresiones diferentes. Para reproducirla, ejecutar `buscar 9201227421644156211 1 700000 1 8191 sin 10` y cambiar las posiciones 2 y 10 por 3 y 1 respectivamente. La [lista guardada](../experiments/casos.json) se llama `consecutiva`.

**Procedencia de D y E.** Entre las 4389 salidas anteriores había una con cuatro fallos que se reproduce con `buscar 8062128813632352605 1 700000 1 4093`. Quitar sus cinco primeras cifras, añadir `42252` y escribir `2,5,3,2,1` en los índices $4,6,8,68,76$ da D. Para E basta invertir la novena línea de [finalistas.txt](../experiments/finalistas.txt), quitar su primera cifra y añadir `3`. La búsqueda desplazó ventanas en ambos sentidos, eligió el dígito que menos fallos añadía en el borde y ensayó cambios unitarios con pocos fallos. D y E se guardan como `desplazada` e `invertida`.

**Procedencia de F.** [Desplazar tres posiciones y volver a buscar](../experiments/README.md#desplazar-una-ventana) a partir de un intento con tres fallos produjo la primera lista con un único fallo de salto 18 que encontramos.

**Procedencia de G y H.** Las dos salieron al [desempatar por parejas iguales](../experiments/README.md#desempate-por-parejas). En G se empezó con todas las posiciones al azar. En H se desplazó una lista y se penalizaron más los fallos en filas de precio dual alto. Las comprobaciones solo necesitan las cifras finales.

**Procedencia de I y J.** En el [ensayo de desempates](../review/2026-12-20-saltos.md) el método de referencia encontró I y una lista con tres fallos. Quitar a esta última las dos cifras finales y anteponer `54` da J.

## La lista de paso diez

**Procedencia de K.** Al [preferir opciones de continuación](../review/2026-12-20-alternativas.md#de-tres-fallos-a-uno-nuevo) apareció una lista con tres fallos. Desplazar una posición y cambiar tres cifras permite alcanzar K. El [control de la trayectoria](../experiments/saltos.py) comprueba cada operación.

El [doble recuento](../review/2026-12-20-alternativas.md#cuánto-hay-que-cambiar-para-reparar-k) descarta tanto la corrección en 17 posiciones como los cambios unitarios sucesivos con hasta cinco fallos. No hay otra lista con un fallo en esta componente. El paso diez distingue a K de las 60 anteriores incluso salvo renombrado e inversión.

## Doce variantes adicionales

En I se pueden sustituir simultáneamente las cifras de los lugares 3 y 9 por cualquiera de `23`, `52` o `53`. En J se puede poner `10`, `15` o `65` en los lugares 5 y 12, y cualquiera de `0`, `3` o `4` en 72. Se incluye así cada una de las listas iniciales. En las tres primeras permanece solo el fallo de paso 4, y en las nueve siguientes solo el de paso 11.

El [control directo](../experiments/saltos.py) comprueba que las doce formas son distintas entre sí y de las [48 anteriores](variantes.md), incluso permitiendo invertir y cambiar nombres. Si solo se admite un fallo, las sustituciones de una cifra las mantienen en esos dos grupos, con dos y quince aristas respectivamente. No se puede desplazar ninguna de ellas una posición ni prolongarla hasta 80 con un solo fallo.

Con [dos enumeraciones](../review/2026-12-20-saltos.md#alcance-de-las-exclusiones) se comprueba que de cada una de estas doce a una solución habría que cambiar al menos 18 posiciones. Además, todo camino que cambie una cifra cada vez tendría que atravesar una lista con al menos seis fallos. Son las mismas dos comprobaciones que detallamos a continuación para las primeras listas. Se desconocen las distancias exactas y si existe una solución.

## Dos familias al reponer una marca

En L, elegir $0$ o $5$ para la posición 1 y, de forma independiente, $2$ o $4$ para la posición 4 da cuatro listas con el mismo fallo de paso 15. En M sirven tanto $1$ como $3$ en el lugar 78. El fallo tiene paso 7 como en H, pero empieza en 17 o en 42 al invertir. En H los dos comienzos son 40 y 19.

El [control](../experiments/saltos.py) comprueba los seis casos contra todas las filas y los distingue de las 61 particiones anteriores incluso cambiando los nombres y el sentido. Un cambio unitario que conserve un solo fallo mantiene la lista en su grupo. Ninguna permite desplazar un lugar o prolongar a 80 con un solo fallo.

[Dos recorridos independientes](../review/2026-12-21-reponer.md#correcciones) descartan cualquier solución a distancia como máximo 17 de las seis, y cualquier camino por cambios unitarios con hasta cinco fallos en todos sus pasos. El primer límite se conserva si se renombran o se invierten las listas, aplicando la operación inversa a la supuesta solución. Ambos límites dependen de cómputo externo. El resultado de las 26 filas necesarias sí tiene prueba formal sin hipótesis de búsqueda.

## La familia de paso trece

En N podemos escribir `05`, `40` o `45` en los puntos 7 y 73, y elegir 0 o 3 en el 63. Las seis posibilidades mantienen únicamente el fallo en $(3,16,29,42)$. Al invertirlas queda solo $(38,51,64,77)$. Las seis se conectan por siete cambios unitarios, y se distinguen de las 67 anteriores incluso salvo renombrado e inversión.

[Dos enumeraciones por cada restricción](../review/2026-12-21-reponer.md#el-hueco-sin-marca) prueban también para estas seis el mínimo de 18 correcciones simultáneas y la necesidad de pasar por al menos seis fallos si cada movimiento cambia una cifra. Ninguna prolongación a 80 ni desplazamiento de una posición mantiene un solo fallo.

## De 80 a 79

En O se puede poner 0 o 1 en la posición 2 y escribir `21`, `26` o `36` en la pareja de posiciones 7 y 34. En P se puede poner 1 o 4 en la posición 78. Las seis opciones de O tienen el mismo fallo de paso 6 y las dos de P tienen el mismo fallo de paso 20. Surgen de [dos tramos en intervalos de 80 con huecos](../review/2026-12-21-tramos.md). Ninguna coincide con una de las 73 anteriores, ni siquiera invirtiendo el intervalo y permutando los colores.

Cada grupo está conectado por cambios de una posición y es cerrado bajo esos cambios si se permite como máximo un fallo. Dos enumeraciones independientes por restricción comprueban que toda solución necesitaría cambiar al menos 18 posiciones de cualquiera de estas ocho listas y que todo camino de cambios unitarios a una solución sobrepasaría cinco fallos en algún paso. [Detalle y límites](../review/2026-12-21-tramos.md#exclusiones). El recuento formal de estas 32 filas necesarias no depende de la búsqueda.

## El paso doce

La lista Q se obtiene de una salida con tres fallos. Se renombra por primer uso, se toma la menor de las dos orientaciones renombradas, se elimina la primera cifra y se añade un 3 a la derecha. Se vuelve a normalizar. El [control por semilla](../experiments/saltos.py) comprueba la lista exacta.

La fila fallida es $(28,40,52,64)$. Su reflejo $(16,28,40,52)$ comparte tres puntos con ella. Los tres colores iguales de la primera infracción están en 28, 40 y 64, por lo que su terna no es la intersección. De hecho el reflejo es válido en Q y la fila original es válida en la inversa. [La verificación en Lean](../lean/Erdos160/Obstruccion.lean) llega así a 34 progresiones necesarias.

Q no tiene vecinos de un fallo por cambio de una cifra. [Dos recorridos](../review/2026-12-21-movimientos.md#la-lista-q) dan el mismo límite de al menos seis fallos intermedios que las listas anteriores, y dos búsquedas de correcciones exigen al menos 18 cambios para llegar a una solución. Estas últimas restricciones son asistidas por ordenador.

## Un único fallo monocromo

La lista R y la que se obtiene al sustituir la cifra 78 por un 3 son dos clases nuevas. Ambas fallan únicamente en $(12,31,50,69)$ y los cuatro términos tienen color 3. En cualquiera de las 82 clases anteriores la fila fallida usaba dos colores. Aquí cualquier arreglo debe tocar al menos dos de las cuatro posiciones. Las [comprobaciones de distancia](../review/2026-12-21-movimientos.md#la-lista-r) dan la cota más fuerte de al menos 18 cambios en la lista completa.

Una fila monocroma $(a,a+d,a+2d,a+3d)$ que sea el único fallo tiene que satisfacer $a\le d$ y $a+4d>79$. De lo contrario se podría añadir un término a un extremo y aparecería otra progresión con tres términos de ese mismo color. Por tanto $5d>79$ y $d\ge16$. Para R, $12\le19$ y $12+4\cdot19=88$.

La lista demuestra que se puede satisfacer toda la colección salvo esa fila. Al formular el problema por [condiciones elementales](causas.md) se incumplen las siete condiciones de la fila. El testigo obliga a incluir alguna de esas siete en una obstrucción y deja abierta cuál.

## Cambiar una posición cada vez

**Resultado asistido por ordenador.** Todo camino desde A o B hasta una solución que cambie una sola posición en cada paso debe pasar por una lista con al menos seis fallos. El camino puede ser arbitrariamente largo. Se permite volver a cambiar una posición cuantas veces se quiera.

Para comprobarlo, conectamos dos listas si difieren en una cifra y conservamos únicamente las que dejan como máximo cinco fallos. Desde cada lista inicial guardamos todos los vecinos permitidos y repetimos con cada lista nueva. Se usan cadenas completas para distinguir las listas, sin identificar simetrías. Por inducción sobre la longitud del camino, al agotarse la cola se han visitado todas las listas alcanzables.

| Inicio | 0 fallos | 1 | 2 | 3 | 4 | 5 | Total | Máximo de posiciones cambiadas respecto al inicio |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| A | 0 | 4 | 230 | 5370 | 88 054 | 1 152 666 | 1 246 324 | 39 |
| B | 0 | 10 | 234 | 3375 | 50 445 | 776 392 | 830 456 | 35 |

Dos enumeraciones independientes reproducen cada columna.

- [C++](../experiments/componente.cpp) genera las filas por sus extremos. Una fila falla exactamente cuando entre sus seis pares de posiciones hay al menos dos pares del mismo color. Con tres o cuatro colores hay a lo sumo un par igual. Con dos o menos, incluso el reparto más equilibrado da dos. Se tabula el fallo para cada posible sustitución. Los costes de los siete colores ocupan un byte cada uno. Ningún punto pertenece a más de $4\cdot26=104$ filas, así que las sumas no desbordan el byte.
- [JavaScript](../experiments/caminos.mjs) genera las filas por comienzo y salto. Solo cambia el estado de una fila si los otros tres puntos tienen exactamente dos colores. Se resta la contribución del color anterior y se suma la del nuevo. El primer recuento procede del [verificador directo](../experiments/verificar.mjs).

La suma de los recuentos por número de fallos y la máxima distancia coinciden. Ambos recorridos terminaron antes del límite de 1 500 000 listas por componente. Este cálculo carece de formalización en Lean. No descarta soluciones en otras componentes ni caminos que admitan seis fallos o más.

## Cuántas cifras habría que cambiar a la vez

**Resultado asistido por ordenador.** Cualquier lista válida de 79 con siete colores difiere de cada una de las ocho listas A a H en al menos 18 posiciones. El mismo límite se aplica a cada una de sus inversiones y permutaciones de colores, porque se puede aplicar la operación inversa a la presunta solución. Esta prueba admite cambios simultáneos sin limitar los fallos de ninguna lista intermedia.

Se parte de la palabra original. Las posiciones libres aún tienen su valor original. Las demás han recibido su valor definitivo. Un conflicto es una terna monocroma de una fila o dos parejas disjuntas de posiciones iguales en color dentro de una fila. Una fila falla si y solo si contiene un conflicto. En todo conflicto hay que cambiar al menos una posición libre.

1. Si un conflicto no tiene ninguna posición libre, la rama es imposible. Si se encuentran más conflictos con conjuntos libres disjuntos que cambios disponibles, también lo es.
2. En un conflicto elegido, separar los casos según la **primera** posición libre que se cambia, en el orden de la enumeración. Las anteriores en ese conflicto quedan fijadas en su color original. Para la primera que cambia, ensayar los otros seis colores, fijarla y restar un cambio.
3. Toda solución dentro del presupuesto sigue alguna rama por inducción. Un cambio solo afecta a las filas incidentes. Si desaparecen todos los conflictos, hay solución. La profundidad está limitada por el número de cambios.

[El primer programa](../experiments/distancia.cpp) conserva una causa por fila fallida, revisa las filas que tocan la cifra elegida y las demás que ya fallaban. [El segundo](../experiments/contrastar-distancia.cpp) conserva directamente los conjuntos de puntos en conflicto. Retira los que tocan la posición cambiada y reconstruye en ella todas las ternas y parejas. Si los cuatro colores son iguales, varias parejas pueden dar el mismo conjunto. Eliminar duplicados no elimina ninguna obligación. Usa el orden inverso para los puntos y los colores.

| Radio 17, sin soluciones | Nodos del primero | Nodos del segundo |
|---|---:|---:|
| A | 172 148 845 | 295 372 615 |
| B | 100 707 241 | 120 222 553 |
| C | 166 424 251 | 228 463 285 |
| D | 55 450 339 | 79 270 879 |
| E | 98 036 305 | 154 466 587 |
| F | 313 238 437 | 402 000 217 |
| G | 144 357 295 | 191 299 105 |
| H | 166 891 939 | 224 839 153 |

Los dos programas recuperan una lista válida al dañar una o dos posiciones del control de ocho colores. Las [instrucciones de reproducción](../experiments/README.md) separan los controles de los recorridos completos.

## Memoria entre puntos de partida

El recorrido de [C++](../experiments/componente.cpp) mantiene las capas anterior, actual y siguiente. Una arista cambia la distancia mínima en el grafo a lo sumo en uno, porque se puede recorrer en ambos sentidos. Tras acabar una capa, los vértices de la anterior ya no pueden reaparecer como vecinos de la siguiente. El límite de 1 500 000 en esta versión es de listas **retenidas a la vez**. La versión de JavaScript conserva la componente entera. La distancia de la tabla es el número de cifras diferentes respecto al inicio, no el número de pasos del camino.

Dentro de una misma ejecución y con el mismo límite de fallos, al agotar una componente sin solución se guardan las listas de hasta dos fallos alcanzadas. Se renombra cada color por orden de aparición y se elige el menor de los dos sentidos de lectura. La coincidencia se decide comparando cadenas completas. Estas transformaciones preservan los fallos y la adyacencia, de modo que desde una lista equivalente tampoco se llega a cero. Nunca se reutiliza una búsqueda interrumpida ni una distancia al origen. Al reiniciar el programa, la memoria empieza vacía.

Con los [113 inicios](../experiments/finalistas.txt) de uno o dos fallos, se agotaron 89 recorridos y se reutilizaron 24. Suman 17 148 430 visitas. Con el tope de cinco fallos ninguno llegó a cero. En los primeros 94 inicios de dos fallos y con tope cuatro, el contraste con y sin memoria pasó de 893 040 visitas a 639 286 y de 2,06 a 1,48 segundos de CPU. Los histogramas de las 78 búsquedas no omitidas coincidieron. Esto mide la repetición al explorar componentes, sin atribuir esa mejora al buscador aleatorio.

## Insertar en las cuatro variantes de 78

**Resultado asistido por ordenador.** Si se quita una posición cualquiera de una eventual solución de 79, la lista resultante difiere en al menos **13** cifras de cada una de las cuatro [variantes de 78 de progression-replay](../literature.md#qué-aprendemos-de-la-construcción-de-78), incluso permitiendo una inversión y un cambio de nombres.

En efecto, si la distancia fuese como mucho 12, se podría elegir el hueco eliminado, reponer en él su color definitivo y aplicar a las otras posiciones la prueba de distancia con radio 12. Hay 79 huecos y siete elecciones de color. En ambos programas se fija la posición insertada antes de la primera rama y se dejan libres las otras 78. Los cuatro ensayos de 553 casos se agotan sin solución. Invertir o renombrar conserva el enunciado al aplicar la operación inversa a la supuesta solución.

| Colores en 4 y 78 | Nodos del primero | Nodos del segundo |
|---|---:|---:|
| 0 y 0 | 22 675 975 | 18 359 353 |
| 0 y 6 | 25 219 723 | 16 791 139 |
| 3 y 0 | 26 094 949 | 17 751 535 |
| 3 y 6 | 28 869 337 | 17 272 435 |

El segundo programa recorre los huecos en sentido inverso. Ambos recuperan la construcción de ocho colores en el ensayo positivo. El valor 13 es una cota inferior. El [tanteo anterior](../journal.md#controles-previos) cubría una variante y radio seis.

## Cruzar dos listas

**Resultado asistido por ordenador.** Elegimos dos de las ocho listas A a H, permitiendo repetir. Podemos leer cada una en cualquier sentido y renombrar sus siete colores independientemente. Elegimos además un color $c$ de la misma paleta. En cada posición podemos copiar el color de la primera lista, copiar el de la segunda o poner $c$. Ninguna lista obtenida así sirve para las 1001 progresiones.

**Cobertura.** Intercambiar los papeles de las dos listas conserva las opciones. Podemos poner primero la de letra más temprana. Si se lee al revés, invertimos el resultado entero junto con ambas listas. Las filas se permutan entre sí. Por último, aplicamos a todas las opciones la inversa del cambio de nombres de la primera lista. Quedan dos sentidos para la segunda, una permutación arbitraria $\pi$ de sus siete nombres y siete opciones para $c$. Si $u$ y $v$ son las dos listas en los sentidos elegidos, el dominio de la posición $i$ es

$$D_i=\{u_i,\pi(v_i),c\}.$$

Hay $36\cdot2\cdot5040\cdot7=2\,540\,160$ elecciones. Pueden coincidir dominios. No necesitamos que las elecciones sean distintas. Las posibilidades de copiar una u otra cifra son independientes en cada posición, sin cota de distancia a ninguna lista.

**Poda.** Los [dos programas](../experiments/README.md#cruces-de-dos-listas) propagan las consecuencias de dos puntos del mismo color en una fila. Los otros dos deben evitar ese color y diferir. El [primero](../experiments/desigualdades.cpp) conserva las desigualdades pendientes y el [segundo](../experiments/independiente.cpp) vuelve a examinar las filas por sus extremos. Se prueban **todos** los colores que quedan en el dominio elegido. La simetría entre nombres aún sin usar de la [prueba con posiciones fijas](plantillas.md#comprobación-por-dominios) podría eliminar una respuesta aquí, porque un nombre puede estar disponible en otros dominios y el otro no.

| Recorrido | Elecciones sin solución | Nodos |
|---|---:|---:|
| Desigualdades | 2 540 160 | 1 265 984 528 |
| Por extremos | 2 540 160 | 1 221 675 940 |

**Límite.** El color común podría no emplearse nunca. También queda excluido el cruce simple. La prueba permite cambiar de lista en cada posición, pero $c$ es el mismo en todas. Elegir dos colores adicionales de la paleta o partir de otras listas queda fuera de esta comprobación.

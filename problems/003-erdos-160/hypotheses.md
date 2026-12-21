# Siete colores para 79 · Hipótesis

19 de diciembre de 2026 · [Enunciado](README.md) · [Plan](roadmap.md)

**H1.** Existe una lista de 77 colores para las posiciones 2 a 78 que admite los dos extremos simultáneamente. Una sola pareja válida en una lista sin defectos interiores basta. Para negarlo haría falta cubrir todos los interiores. Los extremos comparten la progresión $(1,27,53,79)$, que puede impedir combinaciones admisibles por separado.

**Control.** Reproducir primero el último paso de la [lista publicada de 78](literature.md#resultados-finitos). Comparar en varias listas, incluidas las dañadas, todos los fallos de cada pareja de extremos con una enumeración directa. Un solo desacuerdo invalida el método de recuento.

**H2.** Alguna de las listas conocidas de 77 o alguna de las ventanas de 77 de la familia publicada de 78 sirve como interior. Se decide enumerando las 49 parejas por lista. Si todas fallan, guardar los conflictos y cambiar también las posiciones interiores.

**H3.** Los puntos que concentran varias progresiones fallidas permiten reparar una lista mediante cambios coordinados. Como primer ensayo, comparar los fallos antes y después de recolorear una zona que los incluya. Recalcular siempre los 1001 casos antes de aceptar una solución. Si se repiten los mismos bloqueos, probar interiores distintos y la [formulación exacta por parejas](roadmap.md#3-si-la-construcción-se-atasca).

**Límites del primer ensayo.** Pruebas locales breves, en un solo núcleo y sin servicios externos de cálculo. Parar ante una discrepancia o una lista válida. Para ampliar la búsqueda, medir antes el coste y acordar un límite.

## Tras las primeras pruebas

- **H2 refutada para las siete listas ensayadas.** Los dos extremos por sí solos dejan al menos dos fallos. [Criterio exacto](proofs/extremos.md).
- **H3 puesta a prueba.** Si solo se cambian posiciones de algunas clases de color del interior, ¿cuántas clases originales hay que tocar? Una plantilla fija las posiciones de los colores que se conservan y da libertad total al resto, incluidos ambos extremos.
- **H4.** Una lista nueva podría aparecer al exigir que la inversión de un tramo intercambie parejas de colores. Es una restricción voluntaria para buscar candidatos. El fracaso de esta búsqueda dejaría abierta H1.
- **Objetivo parcial separado.** Construir una lista de 79 con a lo sumo un fallo, indicando el fallo exacto y dando una prueba formal. Una lista así acota el mínimo de fallos entre cero y uno. La partida exige decidir cuál de esos dos valores se alcanza.

**Cálculo local.** El 20 de diciembre se aclaró el límite de 30 minutos de reloj por ejecución. Se puede seguir con experimentos distintos en el Mac, sin cuota acumulada ni gasto externo. Parar al encontrar una solución.

**H5.** Desde una lista con un fallo, ¿cuántas progresiones hay que admitir que fallen temporalmente si se cambia una sola posición por paso? Fijado un tope, recorrer la componente completa del punto de partida. Si aparece una lista válida, conservarla. Si la componente se agota, ese tope es insuficiente para esa lista. Una interrupción deja la pregunta abierta.

**Objetivo parcial sobre las restricciones.** Identificar progresiones que toda demostración de imposibilidad basada en un subconjunto de las 1001 restricciones tendría que incluir. Bastará para cada una una coloración que solo falle en ella. Esto no presupone que las 1001 juntas sean imposibles.

## Resultados y objetivo de reflexión

- **H1 sigue abierta.** Las búsquedas sin restricciones llegaron a un fallo.
- **H3 y H5.** Las [exclusiones de plantillas](proofs/plantillas.md) y [de correcciones](proofs/un-fallo.md) acotan las reparaciones. Permitir cinco fallos en una trayectoria de cambios unitarios no basta desde ninguno de los 113 inicios analizados.
- **H4, objetivo parcial.** Para longitud impar, determinar el máximo con siete colores cuando invertir el intervalo equivale a renombrar colores. La [clasificación](proofs/reflexion.md) da 71 y tres formas. La simetría de todo el intervalo queda descartada en 79.
- **H4 para ambas paridades.** El máximo par, y por tanto absoluto bajo reflexión, es [74](proofs/reflexion.md#longitud-par). El bloque central ya no tiene una posición fija. Las dos enumeraciones encuentran 32 formas. Ninguna admite añadir un solo punto.
- **H6.** ¿Hay dos particiones válidas de 78 distintas, incluso al invertir y renombrar, cuyo sufijo y prefijo de 77 tengan el mismo patrón de igualdades y cuyos extremos satisfagan la fila común? El lema de las [dos ventanas](proofs/reflexion.md#consecuencia-para-el-caso-libre-de-79) prueba que la condición de ser distintas es necesaria. Si la unión usa como máximo siete etiquetas y pasa esa fila, las dos ventanas garantizan las otras mil progresiones. Una colección incompleta de ventanas solo sirve para buscar ejemplos.
- **H7.** Partiendo de los doce exteriores válidos, ¿se puede llegar a una solución cambiando una posición exterior por paso, sin romper sus 684 filas y con hasta cuatro huecos sin opciones en cada paso? La [enumeración](proofs/columna.md#caminos-en-las-72-posiciones) lo descarta. Queda abierta la construcción directa desde otros inicios, permitiendo fallos intermedios.

## Un punto libre

**H8, objetivo parcial.** Para cada entero $t$ entre 1 y 79, ¿hay una lista de siete colores que satisfaga todas las progresiones que evitan $t$? Se mantienen los índices originales, sin cerrar el hueco. Por inversión, bastan los 40 casos hasta el centro. Si funciona, todo subconjunto propio del intervalo admite siete colores. Se exige una lista comprobable para cada caso, con las 1001 filas examinadas directamente. Comprobar también las siete maneras de reponer el punto y parar si se obtiene una solución al objetivo original.

**H8 demostrada.** La lista publicada de 78 resuelve los extremos. Cuando varios fallos de una lista de 79 coinciden en un punto, quitarlo da otro caso. [Los 40 testigos y sus inversiones](proofs/omisiones.md) cubren todos los puntos. La búsqueda de una lista común continúa.

## Subfamilias de progresiones

**H9, objetivo parcial.** Para el intervalo de 79, ¿podemos garantizar una coloración de siete colores para cualquier selección de 400 filas? Buscamos un entero $q\ge400$ tal que **toda familia de a lo sumo $q$ filas** sea simultáneamente satisfacible. La coloración puede depender de las filas elegidas.

Adaptamos la [ponderación de codex-1 y Ark Deliev para 78 posiciones](literature.md#quitar-posiciones). Bastará una colección explícita de listas con pesos enteros positivos de suma $W$ tal que el peso de las listas que fallan una fila cualquiera sea como máximo $B$ y $qB<W$. Una búsqueda lineal puede orientar la elección de listas. El certificado se comprobará con enteros sin depender de la optimalidad del cálculo. Si una lista no falla en ninguna fila, comprobarla de inmediato para el objetivo principal.

**H9 demostrada.** [384 representantes ponderados y sus inversas](proofs/subfamilias.md) cubren cualquier selección de a lo sumo 451 progresiones. El máximo garantizable sigue sin determinarse.

**H10.** ¿Podemos exigir todas las filas que evitan un punto $t$ y además cualquier fila individual por él? Si se logra para cada $t$, cualquier obstrucción necesitará al menos dos filas incidentes en cada posición. Basta exhibir para cada $t$ listas cuyos fallos estén todos en $t$ y cuya intersección de fallos sea vacía. Otra pregunta es si para cada $t$ podemos concentrar en él a lo sumo dos fallos. Son propiedades distintas.

**H10 parcial.** Los [grupos con fallos disjuntos](proofs/incidencias.md) resuelven 73 de las 79 posiciones. [Marcando una posición con un octavo color](proofs/incidencias.md#conservar-tres-filas-incidentes), en esas 73 se pueden conservar incluso tres filas incidentes cualesquiera. En 4, 8, 9 y sus imágenes solo queda abierta la garantía para una fila concreta por punto.

## Simetrías afines

**H11.** ¿Se puede construir una solución del caso libre de 79 imponiendo que alguna transformación afín no trivial de las posiciones módulo 79 equivalga a renombrar colores? Las progresiones exigidas siguen siendo las del intervalo, sin vuelta modular. Una solución daría la victoria. Una exclusión tendría que cubrir los órdenes primos y las permutaciones de colores posibles. El [antecedente en 78](literature.md#acciones-afines-en-79) trata un conjunto de posiciones distinto.

**H11 refutada.** Los [dos recorridos](proofs/afines.md) descartan las 280 instancias restantes tras la reducción matemática. Si se exige cualquier simetría afín no trivial, el mínimo en 79 es ocho. Queda abierta H1.

## Reutilizar subprogresiones

**H12.** ¿Se puede reconstruir una solución si solo fijamos los colores de una progresión larga de salto dos o tres tomada de una lista con pocos fallos? Cada clase de residuos es a su vez un intervalo reindexado. Basta un fallo dentro de la parte fija para descartarla. Se ensayarán también los tramos reducidos que dejan libres algunos extremos de esa clase. Identificar los renombrados y las inversiones completas antes de reconstruir.

**H12, exclusión restringida.** Los [cinco conjuntos ensayados por lista](proofs/plantillas.md#conservar-un-residuo) no pueden mantenerse en ninguna de las 447 entradas, incluidas G y H.

**H10 reforzada.** Buscar una coloración de los 79 puntos con un octavo color que aparezca únicamente en el punto prescrito $t$. Así las otras tres posiciones de cada fila por $t$ contienen al menos dos colores. Cada una de esas filas prohíbe a lo sumo dos de los siete colores al reponer el punto. El objetivo parcial implica H10 y permite conservar hasta tres filas incidentes cualesquiera. Ensayar todas las reposiciones por si una resuelve H1.

## Colores frecuentes

**H13.** ¿Puede haber una solución en la que algún color ocupe al menos 17 posiciones? Una clase solo puede tocar cada fila en dos puntos. Hay que clasificar los conjuntos de 17 que cumplan esa condición e intentar completar los demás puntos. El [resultado previo para 78](literature.md#clases-de-un-color) deja en particular la posibilidad de una clase de 17 con ambos extremos del intervalo de 79. Se comprobará primero el recuento en 78. Si no existen soluciones, distinguir la cota puramente combinatoria sobre una clase de la cota al exigir siete colores.

**H13, clasificación.** Los [118 conjuntos](proofs/clases.md) se realizan todos con ocho colores. Ninguno admite un punto adicional del mismo color.

**H13 refutada.** Los [dos programas de extensión](proofs/clases.md#con-siete-colores) descartan las 118 clases con siete colores. En el caso libre sigue abierta H1.

## Cambios de varios colores

**H14.** ¿Se puede llegar a una solución partiendo de las 113 finalistas si en cada paso se eligen tres colores y se redistribuyen a la vez todas sus posiciones? Se permiten hasta dos fallos entre pasos. Identificar las listas repetidas por inversión y renombrado, y memorizar cada problema de redistribución resuelto. Probar también saltos de cuatro colores y contrastar el generador con fuerza bruta en casos pequeños.

**H14, prueba local.** La [cola de redistribuciones](journal.md#20-de-diciembre-de-2026--cambiar-una-paleta-a-la-vez) de tres colores desde las 113 finalistas se agotó sin solución. Otras entradas dieron nuevas parejas de fallos.

## Usar listas en grupos

**H15.** ¿Se puede mejorar la cota de 451 de H9 agrupando las listas en ternas? Si los tres conjuntos de fallos no tienen una fila común, toda obstrucción tiene que tomar al menos dos filas de su unión. Buscar pesos positivos para listas y ternas y volver a verificar cada fila con aritmética entera. La cota no depende de la optimalidad de los pesos.

**H15 demostrada, nivel 1.** El [certificado](proofs/ternas.md) garantiza cualquier selección de 470 filas en 79. [Lean](lean/Erdos160/Obstruccion.lean) comprueba además el enunciado conjunto.

## Ventanas solapadas

**H16.** Si se resolviera el intervalo de 79 con siete colores, ¿serían mutuamente inequivalentes las ocho ventanas consecutivas de longitud 72, incluso con inversión y cambio de nombres? La inversión relaciona este objetivo con [las clasificaciones bajo reflexión](proofs/reflexion.md). Para el mismo sentido, estudiar las órbitas de la permutación y contrastar el argumento con una enumeración de prefijos. Si funciona, rebajar la longitud sin presuponer simetría en los puntos de fuera.

**H16 demostrada y reforzada, nivel 1.** [Las 20 ventanas de 60](proofs/ventanas60.md) de una solución de 79 serían todas distintas en ese sentido. Las de 72 se deducen por recorte.

## Bloques consecutivos iguales

**H17.** ¿Puede una lista válida de 79 tener dos copias contiguas idénticas de un bloque de 24 o más cifras? Comprobar la equivalencia entre validar dos copias y exigir todas las progresiones de paso no nulo en el grupo cíclico del tamaño del bloque. Si hay un ejemplo de tamaño entre 27 y 79, tres copias darían directamente una lista válida de 79 por recorte. Para excluirlo, clasificar los posibles conjuntos del color más frecuente y contrastar las extensiones con otra codificación.

**H17 refutada, nivel 1.** El [resultado para órdenes hasta 79](proofs/ciclos.md) deja una sola órbita en el mayor orden, 23. Las repeticiones literales de bloques de longitud individual de 10 a 79 impiden superar 72 posiciones.

**H18.** ¿Permite una repetición literal de nueve cifras llegar a 79? Si no, comprobar cuánto se puede rebajar el umbral. Probar primero las 450 particiones del círculo de nueve y evitar reconstruir las restricciones que ya han impuesto dos puntos de igual color.

**H18 refutada, nivel 1.** Ninguna de las 12 600 plantillas hasta el centro se puede completar a 73. Por tanto el [máximo de 72](proofs/ciclos.md#prolongar-el-bloque-sin-mantener-el-periodo) sigue valiendo desde ocho cifras por bloque. Los pilotos de siete no permiten concluir.

## Desempatar las jugadas

**H19.** Si dos cambios dejan el mismo coste de fallos y penalizaciones, ¿ayuda elegir el que deje menos parejas de posiciones del mismo color en las progresiones? Cada fila válida tiene cero o una pareja igual. Acumular menos de ellas podría facilitar una reparación posterior. Probarlo desde las mismas semillas y verificar los fallos directamente. Examinar también si las nuevas listas imponen filas adicionales en cualquier obstrucción.

**H19, nivel 1 para los testigos.** La variante encontró [G y H](proofs/un-fallo.md) con dos fallos aislados nuevos y sus inversiones. Los dos [recorridos de distancia](proofs/un-fallo.md#cuántas-cifras-habría-que-cambiar-a-la-vez) descartan hasta 17 cambios en cada una. La muestra no permite estimar la probabilidad de resolver 79.

**H20.** ¿Se puede mejorar la cota de 470 a partir de las listas obtenidas con el desempate? Probar si los pesos de las filas que ya están bien representadas permiten dirigir la búsqueda a otras progresiones, si aparecen soluciones y cuánto mejora el certificado con grupos de una o tres listas. Verificar el resultado con enteros antes de formalizarlo.

**H20 demostrada, nivel 1.** Al permitir [grupos impares de hasta trece listas](proofs/ternas.md), la garantía alcanza 502. La multiplicidad por fila en cada grupo es a lo sumo dos. La selección de grupos es heurística. La cota entera es exacta para los pesos guardados. Sigue abierta la mejor cota posible.

## Cambiar de longitud

**H21.** ¿Se puede llegar a una solución de 79 desde alguna de las particiones de 77 encontradas si se redistribuyen cinco colores cuantas veces se quiera? Cada paso deja dos clases enteras exactamente como estaban y exige que el resultado de longitud 77 sea válido. Probar todos los pares fijos y verificar las ampliaciones de cada estado nuevo. Contrastar el cierre con un segundo enumerador.

**H22.** Si las ampliaciones se atascan, ¿puede una solución de 79 compartir siquiera 21 posiciones consecutivas con alguna de esas particiones de 77? Permitir renombrar, invertir, desplazar y cambiar todas las demás posiciones. Comprobar si la colección de bloques cortos sirve para identificar repeticiones de búsquedas sin excluir soluciones.

**H21 y H22 refutadas, nivel 1.** El [catálogo de 17](proofs/interiores77.md) se cierra incluso redistribuyendo simultáneamente los dos grupos de 2 y 5 o de 3 y 4. Las dos ampliaciones fallan siempre. En 79 se rechazan además las 668 plantillas con dos clases que pueden crecer y las 17 051 con un bloque de 21.

## Cruzar dos listas

**H23.** ¿Se puede elegir en cada posición de una solución de 79 el color de una de dos listas de [A a H](proofs/un-fallo.md)? Permitir invertirlas, renombrarlas independientemente y elegir además un tercer color común disponible en todas las posiciones. Las paletas de los puntos pueden variar, por lo que la simetría habitual entre nombres no usados deja de estar justificada. Comparar dos métodos sin esa poda.

**H23 refutada, nivel 1.** Los [dos recorridos](proofs/un-fallo.md#cruzar-dos-listas) descartan las 2 540 160 elecciones. La tercera opción tiene que ser una misma etiqueta en todos los puntos.

## Ampliar desde una sola paridad

**H24.** ¿Aparece una solución libre completando las posiciones pares o las impares de las listas que habían llegado hasta cuatro fallos? Descartar primero los patrones que ya incumplen una fila interior de su paridad. Comparar por inversión y renombrado para evitar repetir trabajo. Si no basta, probar solo un tramo central de esa paridad y comprobar las extensiones a 77 y 78 como controles. En paralelo, conservar tramos consecutivos válidos y ver si redistribuir colores antes de ampliarlos da nuevas listas largas.

**H25.** ¿Qué orden de magnitud tendría agotar el caso libre con el propagador de desigualdades? Muestrear ramas con pesos que compensen sus probabilidades de selección. Contrastar la cuenta con una enumeración pequeña y distinguirla de una demostración de imposibilidad o una predicción de cuándo saldría un ejemplo.

**H25, estimación.** En el [muestreo de centros](journal.md#20-de-diciembre-de-2026--coste-del-caso-libre) de 19 y 21 posiciones se estiman del orden de 35 a 38 billones de nodos con el propagador actual. Esta cifra no es una cota para el problema.

**H24, nivel 1 para el catálogo.** Las [145 clases de 76](proofs/paridad76.md) agotan las que contienen uno de los 736 patrones de 28 puntos alternos. Ninguna llega a 79. Los restantes tanteos de paridad no se usan como premisa.

## Evitar las repeticiones en el centro

**H26.** ¿Puede una búsqueda que se aparte de los centros ya descartados encontrar una solución o, en su defecto, nuevos conjuntos de uno o dos fallos? Comparar por inversión y renombrado, conservar los nuevos testigos y contrastar el certificado por dos métodos. La hipótesis de utilidad del cambio de estrategia se separa de la validez de las listas que se encuentren.

## Dejar dos huecos en 80

**H27.** ¿Se puede llegar a 79 consecutivos al elegir y mover dos huecos en 80 posiciones? Las distancias se miden antes de quitar puntos. Rellenar uno dejando el otro en un extremo resolvería la partida. Si el hueco restante es interior, los 79 puntos no son consecutivos y no habremos ganado. Verificar las dos ventanas por separado.

**Objetivo parcial.** Para cada par de posiciones distintas de $[80]$, intentar pintar las 78 restantes con siete colores. Un certificado debe permitir verificar las 3160 omisiones dobles en las 1027 progresiones originales y justificar por restricción el resultado para subconjuntos de menor tamaño. Separar las omisiones simples que funcionen. La comprobación de una lista con un hueco interior no permite desplazar ese hueco sin repetir el control.

**H27, nivel 1.** Se ha probado la garantía para [todos los subconjuntos de hasta 77 posiciones en 80](proofs/ochenta.md), para 3147 de tamaño 78 y para 54 de tamaño 79. Quedan 13 parejas y 26 puntos fuera de la garantía. Entre los puntos pendientes están los extremos. La partida sigue abierta.

**H26.** Los [reinicios y las proyecciones desde 80](journal.md#20-de-diciembre-de-2026--de-79-a-80-y-vuelta) dieron nuevos conjuntos de fallos. Las comparaciones no bastan para afirmar una ventaja de rendimiento general. La garantía para subfamilias sube a [506 filas](proofs/ternas.md) con grupos de hasta once listas. Los 16 fallos individuales siguen siendo los mismos.

## Comprobar la cota inferior sin depender de un cálculo ajeno

**H28.** ¿Podemos reproducir el máximo de 53 posiciones con seis colores mediante un recorrido completo local y determinar todas las formas de alcanzar el máximo? Esto comprobaría la cota inferior de siete que usamos en 79 y mediría los dos métodos de extensión en un umbral conocido. La meta parcial exige una lista de 53, agotar 54 y contrastar la enumeración con otro programa. Si se clasifican las de 53, comparar las listas completas salvo inversión y renombrado. Tratar por separado la novedad de esa cuenta. Medir primero el coste y mantener el límite de ejecución.

## Ampliar una coloración máxima con un color adicional

**H29.** ¿Puede una lista válida de 79 con siete colores contener 53 posiciones consecutivas que usen a lo sumo seis? Si H28 proporciona todas las particiones en 53, intentar extenderlas por ambos extremos permitiendo el séptimo color. Como objetivo parcial, determinar la longitud máxima de un intervalo que admite un tramo así y contar las particiones extremas. Para la cota superior hacen falta una enumeración completa y un control independiente de todas las ampliaciones de una cifra. Comprobar el método primero con las longitudes máximas para tres, cuatro y cinco colores.

**H28 y H29, nivel 1.** Dos recorridos independientes confirman [198 particiones, 99 clases y el máximo de 53 para seis colores](proofs/seis.md). Con un séptimo color se alcanza 58 y solo una clase llega al máximo con el tramo de 53. La [prueba formal](lean/Erdos160/Seis.lean) de las cotas superiores presupone la exhaustividad en 53.

## Distinguir las particiones sin usar los nombres

**H30.** ¿Se puede identificar una partición de 53 posiciones con seis colores mediante solo ocho preguntas adaptativas del tipo «¿son iguales los colores de estas dos posiciones?»? Es el mínimo posible para distinguir 198 opciones si se mantiene el sentido. Cada profundidad deja como mucho la mitad de capacidad de la anterior. Buscar un árbol descartando cortes repetidos y recordar los subproblemas ya resueltos. El objetivo es que Lean pueda distinguir las 198 particiones y al menos 99 clases incluso sin presuponer la exhaustividad de la búsqueda en C++. Estudiar por separado si la codificación ayuda a evitar reinicios redundantes en 79.

## Comparaciones fijadas antes de ver la lista

**H31.** Si las preguntas de igualdad en 53 se tienen que fijar todas de antemano, ¿cuántas se necesitan? Las primeras optimizaciones sugieren 22. Conservar una lista de preguntas que funcione, buscar un conjunto pequeño de pares de particiones que descarte cualquier selección de 21 y comprobar ambas direcciones sin confiar en el optimizador. Separar las afirmaciones sobre el catálogo verificado de la extensión a toda solución de 53.

**H30 y H31, nivel 1.** Los [mínimos 8 y 22](proofs/preguntas.md) están probados en Lean para el catálogo. Las 198 particiones y las 99 clases se distinguen sin suponer la cobertura de los enumeradores. La [extensión del resultado](review/2026-12-20-preguntas.md) a todas las listas de 53 depende de esa cobertura. Fuera del catálogo, antes de memorizar una equivalencia hay que cotejar la partición entera.

## Medir la diversidad antes de volver a 79

**H32.** ¿Qué estrategia de búsqueda desde cero recupera más clases válidas distintas a igualdad de tiempo o de cambios? En 53 con seis colores ya tenemos las 99 respuestas. Se puede medir la cobertura sin pasar las respuestas al buscador. Contrastar la búsqueda ordinaria con penalización por parejas repetidas y con memoria de estados equivalentes. Separar las semillas de ajuste de las de comprobación. Al pasar a siete colores, contrastar en 76 y 77 la recuperación de ejemplos conocidos y la aparición de otros, comprobar cada acierto y buscar en 79 con parada al encontrar cero fallos. El rendimiento en una longitud no garantiza el mismo orden en otra. La falta de aciertos no excluye ninguna clase.

## Un único uso del séptimo color

**H33.** ¿Puede una solución de 79 utilizar un color una sola vez? [H29](proofs/seis.md) da una reducción a una sola plantilla. Ningún extremo puede quedar a más de 52 posiciones de la marca solitaria. Los dos lados suman 78, así que el mayor mide al menos 39 y el menor al menos 26. Tras invertir si hace falta, se puede recortar a 39 posiciones con seis colores, la marca y otras 26 con esos seis colores. Hay que decidir la terminación de esa plantilla, permitiendo cualquier asignación de los seis colores en ambos lados. Si falla, buscar el mayor intervalo posible con un solo uso y comprobarlo de modo independiente. Si tiene solución, conservar el ejemplo y probar todos sus alargamientos hasta 79. Controlar el coste por muestreo de centros.

**H33, reducción más fuerte.** Dentro de 70 posiciones el mismo argumento obliga a tener 35 posiciones a un lado de la marca y 17 al otro. Basta estudiar los tramos de 53 en los que algún color solo ocupa la posición 36 y luego permitir el séptimo color en todas las ampliaciones. Si no alcanzan 70 se excluirá el uso único en cualquier tramo de 70 y, en particular, en 79. Se medirá la longitud máxima de esas ampliaciones y se comprobarán las dos enumeraciones completas.

**H32, nivel 1.** La [prueba a ciegas](experiments/README.md#cobertura-a-ciegas) recuperó 99, 99, 94 y 94 clases en 53 con cuatro semillas de control. El mismo procedimiento con desempate por parejas en 76 proporcionó [33 clases adicionales](proofs/paridad76.md#otro-centro-de-76). En 79 el mejor resultado de la muestra tuvo un fallo conocido. La memoria se mantiene para evitar terminaciones exactas repetidas. La muestra no permite recomendar obligar a cambiar de centro en todos los reinicios.

## Cuántos colores hacen falta si quitamos un punto

**H34.** Ya tenemos siete colores para los [79 posibles huecos individuales](proofs/omisiones.md). ¿Son necesarios los siete en todos ellos? Una palabra en seis colores con un hueco podría contener tres puntos del mismo color en una fila que pasa por el hueco, algo imposible con una marca solitaria. Por tanto hay que repetir la enumeración omitiendo por completo las filas que tocan el punto. Con un hueco en un intervalo de 79, cada lado mide a lo sumo 53 si se usa una paleta de seis colores. El mayor mide al menos 39 y el menor al menos 25. Probar primero el recorte de 35 puntos, hueco y 17 puntos. Si se agotan todas sus ampliaciones antes de 71 servirá para todos los intervalos de longitud 71 en adelante.

## Longitud máxima si algún color se usa una sola vez

**H35.** En el recorrido inicial de H33 quedaron cinco clases de longitud 59 con algún color solitario. ¿Cuál es la longitud máxima sin fijar el lugar de esa aparición? Para evitar repetir una búsqueda por posición, permitir a un séptimo color ocupar cualquiera de las posiciones de la mitad derecha, incluida la central. La primera vez que se use, prohibirlo en todas las demás. No intercambiar el nombre reservado con los seis ordinarios. Estimar con centros y con recorridos parciales si se puede completar la clasificación a longitud 59 dentro del límite por ejecución. Contrastar la reducción en intervalos pequeños. Si se cubre 59, ampliar por ambos lados sin repetir la marca.

**H33, nivel 1.** Dos recorridos coinciden en [57 682 particiones y tres clases máximas en 65](proofs/marca.md). El límite exacto se refiere al tramo con marca en 18 o 36. En toda solución de 79 cada color tendría que aparecer dos veces como mínimo en cada uno de los diez tramos de 70. [Qué queda fuera de Lean](review/2026-12-20-marca.md#parte-formal).

## Longitud máxima si quitamos una posición cualquiera

**H36.** ¿Admite seis colores algún intervalo de 61 posiciones con un solo hueco? Ya hay ejemplos de 60. Al igual que en H35, se puede reservar el último símbolo y permitirlo una sola vez en la segunda mitad, incluida la posición central si existe. En una fila con dos colores iguales, si el hueco sigue disponible para uno de los otros dos puntos, sería incorrecto impedir que el otro tome ese color. Verificar las implicaciones por enumeración directa antes de estimar el coste. Una clasificación en 59 con un hueco libre serviría también para H35, filtrando por las filas incidentes. Aumentar de longitud mientras quede algún caso, manteniendo el mismo hueco.

**H34, nivel 1.** El [mínimo es siete](proofs/hueco.md) para todas las omisiones individuales de un punto de 71 a 79. Se verificaron los dos conjuntos completos en 53 y todas las ampliaciones con el tramo exigido. Falta aún decidir el mínimo en 79 sin omitir puntos.

## Transportar una progresión al centro de 79

**H37.** ¿Se puede obtener una solución de 79 tomando como tramo consecutivo una progresión válida de salto dos o tres de una lista con pocos fallos? Extraer las palabras, descartar las que ya contienen una fila fallida, memorizar una sola vez cada partición hasta inversión y probar su terminación exacta dejando libres las demás posiciones. Comprobar también la dirección inversa, fijando un tramo consecutivo como progresión. La propiedad de las filas interiores se conserva en ambos sentidos. Esto no implica que se conserven las filas que salen del patrón. Cotejar con el catálogo de 76 a 78.

**H35 y H36, recorte compartido.** Para tratar un hueco libre en 59 posiciones se puede suponer que ocupa un lugar de 30 a 59 por inversión. Toda posición de ese intervalo se escribe de manera única como $p+s$ con $p\in\{30,36,42,48,54\}$ y $0\le s\le5$. Tomar 54 posiciones desde $s+1$ coloca el hueco en $p$. El caso 36 se deduce añadiendo por la derecha a las listas con hueco de H34. El 54 es la clasificación anterior de seis colores. Quedan tres recortes nuevos. Ampliar por ambos lados hasta 59, reunir todas las clases, seguir ampliando mientras queden casos y filtrar en cada longitud las listas donde el hueco se puede sustituir por un color exclusivo.

## Desplazar el intervalo durante la búsqueda

**H38.** ¿Qué ocurre si, al dejar de mejorar, se quitan algunas cifras en un extremo y se añaden otras por el opuesto antes de continuar los cambios individuales? Se preservan las progresiones interiores del tramo común con todas sus distancias. El [buscador](experiments/buscar.cpp) ya comprueba un desplazamiento de una posición cuando todos los fallos tocan un extremo. Aquí se permitirán desplazamientos con varios fallos y se seguirá jugando sobre la nueva lista. Comparar desde cero con el recorrido habitual, primero con las 99 clases conocidas en 53 y luego en 76 y 79. Verificar los recuentos por una segunda vía y memorizar los patrones distintos antes de completar. Parar ante una lista válida de 79.

## El mínimo al quitar un punto de cualquier intervalo hasta 79

**H39.** ¿Podemos determinar el mínimo de colores para las 3160 parejas de longitud y posición omitida con $1\le t\le n\le79$? Ordenamos los lados como $x\ge y$, con $x+y+1=n$. Un ejemplo para $x,y$ sirve por recorte para cualquier pareja menor en ambas coordenadas. Inversamente, si una pareja menor es imposible, lo sigue siendo cualquier pareja mayor.

Para seis colores, a partir de longitud 59 sirven las [listas con hueco libre](proofs/ausencias.md). La asignación con $x=y=29$ resuelve todas las parejas con $x\le29$. Los recortes de 42, 48 y 54 dan tramos de la frontera para $x\ge41$. Medir dos nuevos casos con 45 y 8 puntos, y con 49 y uno. Comprobar qué parejas quedan sin cubrir por las reducciones y verificar por separado todos los testigos máximos.

Para tres, cuatro y cinco colores partir respectivamente de los intervalos de 13, 23 y 36 con un hueco. Estudiar todas las posiciones de la mitad derecha, incluida la central. Los intervalos más cortos se obtienen por restricción de las [construcciones completas](proofs/seis.md). Cero colores basta para el conjunto vacío. Uno o dos colores sirven exactamente en ausencia de progresiones. Siete bastan en cualquier caso de hasta 79 por la [prueba de las omisiones](proofs/omisiones.md).

**H35 y H36, nivel 1.** [Con hueco se llega a 60 y con marca a 59](proofs/ausencias.md). Ninguna de las cinco listas solitarias de 59 se puede ampliar, incluso permitiendo repetir la marca. Se descarta así un único uso en cualquier tramo de 59 de una lista mayor. [Revisión y alcance de Lean](review/2026-12-20-ausencias.md).

## Permitir errores dentro de un centro

**H40.** ¿Se nos escapa una lista de 79 por haber exigido el patrón central exacto? En los recorridos con hasta cuatro fallos se repiten centros casi iguales. Medir a qué distancia central quedan los controles conocidos de 76 a 78 cuando se retiran los aciertos exactos. Reunir por inversión y renombrado los centros de longitud impar, permitir uno o dos cambios y resolver de nuevo todas las posiciones de fuera. Eliminar solo centros que ya incumplan una fila interna o que ya se hayan probado en esa posición con esa longitud y paleta. Probar primero en 53 con seis colores y con los 79 del caso libre. Detenerse ante una solución de 79.

**H39 comprobada, nivel 1.** Los [pares máximos](proofs/fronteras.md) dan todos los mínimos. [Lean](lean/Erdos160/Fronteras.lean) comprueba las construcciones y la reducción a 48 exclusiones [verificadas por dos métodos](review/2026-12-20-fronteras.md).

**H38, evidencia mixta.** En cuatro muestras de 53 el desplazamiento sin desempate por parejas recuperó más clases en conjunto. Con el desempate pasó lo contrario. En 79 se reprodujo el fallo de F invertida y se identificaron [dos clases más en 76](proofs/paridad76.md#dos-clases-más-al-desplazar-la-lista).

## Dar prioridad a los fallos que se resisten

**H41.** ¿Se recuperan más familias válidas si se incrementa el peso de las filas fallidas justo cuando deja de haber una mejora disponible? El método actual las repondera en instantes fijos. Medir también qué ocurre al elegir una fila pendiente al azar y permitir cambios solo en sus cuatro puntos. Comparar por tiempo y por número de cambios con el método anterior. Probar primero en 53 con seis colores, reconstruir los fallos directamente y reservar otras semillas para medir fuera del ensayo inicial. En 79 la señal que interesa es un testigo completo, o en su defecto nuevos centros válidos y nuevas filas aisladas.

## Cuánto pueden ocupar dos colores juntos

**H42.** ¿Se puede mejorar en 79 la cota trivial de 32 puntos entre dos de los siete colores? Por [la exclusión de 17](proofs/clases.md), para sumar al menos 31 basta poder fijar conjuntos disjuntos de tamaños 16 y 15 en dos colores. Cada conjunto debe tocar cada fila en dos puntos como máximo, y ninguna fila puede quedar cubierta por ambos. Comprobar primero qué parejas de suma 31 y 32 son posibles sin límite en la paleta. Reproducir el caso previo de 78 por dos recorridos, contar las parejas en 79 y tratar de completar con siete y ocho colores. Si se alcanza 32, comprobar aparte la posibilidad de 33.

**H43.** En 78 hay una [cota publicada de 29 para dos de los siete colores](literature.md#clases-de-un-color). En 79 se deduce 30 por restricción a un extremo. Para alcanzar 30, las clases deben contener entre ambas los puntos 1 y 79. ¿Se descarta también esta igualdad? Los tamaños a estudiar serían 16 y 14, o bien 15 y 15. Medir si se puede incluir directamente todo el dominio para eliminar la dependencia del cálculo de 78. Interrumpir cualquier intento que llegue a su límite individual y distinguir una cobertura parcial del teorema buscado.

**H41, evidencia experimental.** El [recorrido con recargos en los atascos](journal.md#20-de-diciembre-de-2026--fallos-persistentes) mejoró los aciertos y la recuperación de clases en el contraste con cuatro semillas de 53. En 76 permitió llegar a una clase que no aparecía en las 180 anteriores. En 79 la primera comparación se quedó a dos fallos.

## Reducir una prescripción que exige nueve

**H44.** La [prescripción de 27 puntos en 78](literature.md#clases-de-un-color) deja de exigir nueve colores al borrar cualquiera de sus marcas. Al pasar a 79, ¿hay algún borrado que siga necesitando nueve? Probar las dos maneras de elegir el extremo añadido, comprobar antes la compatibilidad con las filas nuevas y, si persiste una obstrucción, comprobar también la suficiencia de nueve y reducirla por inclusión. Un ejemplo menor solo acotaría el mínimo global por arriba.

## Permutar dos posiciones en una lista casi válida

**H45.** ¿Ayuda intercambiar dos colores cuando no se puede bajar el número ponderado de fallos con una sola cifra? Dos cambios sucesivos pueden pasar por una lista peor, incluso cuando el intercambio completo mejora. Comparar primero en 53 con seis colores, calculando la variación exacta de las filas compartidas. Probar en 79 con el mismo límite de tiempo que el control. Registrar tanto los aciertos como el coste por cambio.

**H42, nivel 1.** El [máximo de dos colores en 79 sin límite de paleta es 32](proofs/parejas.md). Con siete se descarta 31 por los dos recorridos. La igualdad en 30 se sigue estudiando en H43.

**H44, nivel 1.** Se ha reducido el número de marcas [hasta veinte](proofs/veinte.md) en el propio intervalo de 78. Las [dos exclusiones certificadas](review/2026-12-20-veinte.md) determinan además la tabla completa entre 75 y 79 para ese patrón y sus veinte borrados simples. Queda abierta la posibilidad de bajar de veinte mediante otros patrones.

## Forzar colores por parejas de lugares libres

**H46.** Si dos puntos de una progresión tienen el mismo color prescrito, los otros dos deben distinguirse entre sí y evitar ese color. En 78, ¿podemos obligar de este modo a siete puntos libres a distinguirse dos a dos y a evitar los dos nombres fijados? Buscar a la vez los puntos y las parejas que obligan. Comprobar cada implicación en la progresión original. Una obstrucción para ocho necesita también un ejemplo válido con nueve para establecer el mínimo exacto. Una búsqueda interrumpida no demuestra imposibilidad.

**H47, pregunta separada.** ¿Se puede representar cualquier grafo finito mediante las progresiones contenidas en un subconjunto de un intervalo, de forma que el conjunto solo necesite tres colores y que, al fijar un color en los dos puntos interiores de cada fila, los puntos libres deban colorear el grafo propiamente? Probar con un vértice en $3b^i$ y dos lugares interiores por arista. Hay que excluir todas las filas adicionales, tratar los vértices aislados y distinguir la coloración de un subconjunto de la de todo el intervalo. Una construcción así daría obstrucciones del tamaño que queramos para un color prescrito. El problema libre de 79 conserva su objetivo.

**H46, nivel 1.** En [dos tablas de 21 filas](proofs/siete.md) se fuerzan nueve colores a partir de longitud 71 con veinte marcas y de 63 con veintidós. Las dos cotas superiores valen hasta 79. Si se libera una sola marca bastan ocho. La [formalización](lean/Erdos160/Siete.lean) comprueba todas esas afirmaciones sin depender de un cálculo externo.

**H48, optimalidad dentro de un método.** En 79, fijados a lo sumo dos nombres, llamamos pareja forzada a dos puntos libres que forman una progresión con dos marcas de igual color. Solo se admiten patrones compatibles con alguna paleta. ¿Hacen falta veinte marcas para que siete puntos libres tengan forzadas todas sus parejas? ¿Podrían ser ocho los puntos libres? Enumerar todas las configuraciones mínimas para un conjunto de siete puntos dados. Contrastar dos métodos antes de concluir. Fuera de esta condición puede haber patrones más económicos.

**H48, longitudes menores.** Al acortar el intervalo pueden desaparecer progresiones que prohibían tres marcas iguales. Para $n\le79$ estudiaremos el mínimo de marcas que fuerza las 21 parejas en $[1,n]$ y la menor longitud donde es posible. Una configuración ocupa desde el primer hasta el último de sus puntos, contando tanto los libres elegidos como las marcas. Hay que volver a comprobar la compatibilidad con cada intervalo en que se inserte esa configuración.

**H43, nivel 1.** Se ha descartado la igualdad. [Dos colores reúnen entre 8 y 29 posiciones](proofs/treinta.md) en toda solución de siete en 79. Se incluyeron las parejas que no tocan uno o ambos extremos. La [prueba formal](lean/Erdos160/Ocupacion.lean) conserva como premisas las exclusiones en C++.

**H45, nivel 1.** [Intercambiar dos puntos recuperó A al revés](journal.md#20-de-diciembre-de-2026--intercambiar-dos-posiciones-a-la-vez) con el mismo fallo reflejado. Mejoró el resultado medio por inicio a costa de tiempo. No ha dado una clase nueva con un fallo.

## Mover grupos de dos colores

**H49.** Si elegimos dos colores $a,b$ para redistribuir, toda fila con dos posiciones de esos colores y otras dos del mismo color exterior obliga a distinguir las dos primeras. Cuando ya son distintas, cambiar una obliga a cambiar también la otra si se conserva esa fila. Al elegir un punto de un fallo, ¿compensa invertir su componente completa en este grafo de obligaciones? Hay que comprobar además las filas con tres posiciones en $a,b$, pues en ellas se necesitan ambos colores. Comparar primero en 53 y después en 79, verificando los cambios por recuento directo. Un atasco al mantener filas ya válidas no prueba que una solución sea imposible.

**H50, al añadir marcas.** A partir de una prescripción que ya fuerza las 21 parejas, ¿puede quedar otro grupo de siete puntos libres con la misma propiedad en el mismo intervalo? ¿Podrían hacer falta diez colores si se añaden marcas sin perder compatibilidad? Contrastar las uniones de configuraciones mínimas y contar por separado todas las prescripciones que las contienen. Para la cota superior bastaría un testigo en cada prescripción maximal. El mínimo por inclusión para un grupo dado no debe confundirse con el mínimo de marcas que exige nueve colores.

## Mantener una lista válida con huecos

**H51.** ¿Llega a cero el número de huecos si se permiten trasladar entre las 79 posiciones? Al rellenar un lugar se liberan puntos implicados en los conflictos que se crearían. Se mantienen dos invariantes. En ninguna progresión caben tres cifras iguales, incluso si la cuarta está en blanco, y las filas completas tienen al menos tres colores. Las filas con un único hueco reducen el conjunto de colores disponibles. Contrastar las cuentas incrementales con un recorrido directo. Medir primero el acierto en 53 con seis y después probar en 79 con siete. Un hueco deja una lista parcial y no resuelve el caso libre.

**H48 y H50, nivel 1.** La [clasificación](proofs/complementos.md) da 24 patrones recortados y 396 colocaciones mínimas. Ninguna prescripción compatible en los intervalos estudiados contiene dos conjuntos distintos de siete con todas las parejas forzadas. Los [dos recuentos de ampliaciones](review/2026-12-20-complementos.md) coinciden en 1 417 018 prescripciones en total. Las 43 933 maximales admiten nueve colores. El [patrón de 18](proofs/dieciocho.md) tiene una prueba formal de existencia, necesidad, márgenes y borrados independiente de la clasificación.

## Conservar tres clases de un tramo

**H52.** Si una solución contiene un tramo final que respeta todas las posiciones de tres colores de una palabra conocida, basta completar dejando las demás posiciones enteramente libres. Se permite reutilizar cualquiera de los siete nombres. Extraer tramos de 70 a 75 de los catálogos de la partida y ensayar ambas orientaciones. Memorizar las particiones parciales, con los nombres en orden de primera aparición. Probar también el caso de H10 con un punto de color exclusivo y conservando solo una progresión incidente concreta. En ese caso hay que comprobar por separado si la cifra se puede devolver a la paleta de siete.

## Tratar de forma distinta los dos tipos de fallo

**H53.** Un fallo de tipo $3+1$ sobrevive a cualquier cambio en el punto de color solitario. En uno de tipo $2+2$ hay cuatro oportunidades de introducir un tercer color. ¿Conviene encarecer las ternas o las parejas durante la búsqueda? Cambiar los pesos sin cambiar la condición de victoria. Comparar ambos sesgos en 53 y 79 desde las mismas semillas. Al evaluar los resultados se contarán siempre las filas fallidas sin pesos.

**H49, H51 y H53, ensayos.** Los [controles y las mediciones](journal.md#20-de-diciembre-de-2026--grupos-huecos-y-costes) dieron cinco aciertos distintos con huecos en 53. En 79 los mejores rellenos de dos huecos dejaron al menos seis fallos. Las inversiones de grupos y los recargos por tipo de fallo llegaron a dos. No se descarta ninguna familia por estos resultados.

## Colorear un conjunto de enteros sin prescribir nada

**H54, pregunta separada.** Para cada $k\ge3$ fijo, ¿es NP-completo decidir si un conjunto finito de enteros positivos admite $k$ colores con al menos tres colores en toda progresión de cuatro términos que contenga? Intentar que siempre basten $k+1$ y que nunca basten $k-1$, y que la entrada incluya un testigo de la cota superior. El problema es distinto del de un intervalo completo. La hipótesis de que las posiciones se pueden elegir es esencial para el método.

**Camino.** Construir un conjunto que obligue a que dos posiciones concretas tengan el mismo color. Insertar dos puntos entre ellas para obligar a que esos nuevos puntos difieran. Usar una copia por arista de un grafo y evitar toda progresión que cruce dos copias. Para el primer paso probar palabras sobre cuatro cifras en base siete, dejando entrar solo algunas de las que contienen un tres. Para la reducción efectiva comprobar el tamaño de los enteros, el número de progresiones por punto y cómo se obtienen los testigos. Contrastar el caso de tres colores con el intervalo de doce posiciones. La meta original en 79 sigue en pie.

**H47 y H54, nivel 1.** [Con un único color fijado](proofs/grafos.md) el mínimo puede pasar de tres a uno más que el número cromático de un grafo arbitrario. [Sin fijar colores](proofs/complejidad.md), para todo $k\ge3$ fijo se puede codificar la coloración propia con $k$ en un conjunto cuyo mínimo es $k$ o $k+1$. La [prueba formal](lean/Erdos160/Union.lean) certifica la equivalencia y una cota para el entero mayor. El análisis del algoritmo en tiempo polinómico queda en la prueba escrita.

## Cambios sucesivos de tres clases

**H55.** ¿Se puede escapar de las 1137 listas de 75 obtenidas desde los tramos de H52 si solo se conservan tres clases de un tramo más corto, repetidamente, desplazándolo a cualquier parte de la nueva lista? Un salto admite cambiar cada cifra fuera de las tres clases, incluso para volver a usar los tres colores. Volver a probar las extensiones a 79 tras cada ampliación del conjunto. Un cierre finito solo descarta esa familia de movimientos.

**H52 y H55, resultado restringido, nivel 1.** El [catálogo de 1141 clases](proofs/tramos.md) queda cerrado al conservar tres colores de cualquier tramo de 53, con ambos sentidos y todos los desplazamientos. Ninguna clase llega a 79. La [doble comprobación](review/2026-12-20-tramos.md) descarta así esos tramos y también los que difieran de ellos en cuatro o menos posiciones.

## Conservar colores de listas casi válidas

**H56.** Una lista de 79 con a lo sumo tres fallos no tiene por qué contener una lista válida de 75. ¿Puede servir de origen una de estas listas al conservar únicamente dos clases en los 79 puntos o tres clases de las posiciones 14 a 66? La plantilla conserva solo los colores elegidos en ese tramo, con reutilización permitida fuera de las posiciones fijadas. El resto de colores puede cambiar por completo. Eliminar coincidencias por inversión y renombrado, medir dos muestras y comprobar antes que el procedimiento reconstruye una lista válida de 78. Si una plantilla de 79 se completa hay que comprobar las 1001 progresiones originales. Agotar esas plantillas no excluye el resto.

**H56, nivel 1.** En el [archivo de 32 856 listas](proofs/tramos.md#partir-de-listas-con-errores) no se pudo conservar ninguna terna de colores en el centro de 53 ni ninguna pareja en toda la lista para las 878 de uno o dos fallos. Ambos métodos recuperan el control en 78.

## Representar grafos en intervalos mucho más cortos

**H57, pregunta separada.** ¿Se puede pasar de un grafo de $r$ aristas sin aislados a la instancia de [H54](proofs/complejidad.md) con $O_k(r\sqrt{\log(r+2)})$ posiciones activas y entero mayor a lo sumo $r\exp(O_k(\sqrt{\log(r+2)}))$? El objetivo mide el tamaño frente al grafo original para que no baste añadir posiciones de relleno.

**Estrategia.** Usar una red de Beneš para que cada arista de un grafo equivalente cambie una sola cifra de dirección. Etiquetar los vértices por nivel, función, cifras que pueden cambiar y suma de cuadrados. Representar el grafo pequeño de etiquetas por H54 y guardar las direcciones como cifras inferiores. Si cuatro posiciones forman una progresión, las cifras ajenas a las que cambian deben pertenecer a una esfera común. Comprobar el caso de cuatro etiquetas iguales, las repeticiones de una misma arista de etiquetas, la proyección sin llevadas y las coincidencias de contactos. Ensayar permutaciones pequeñas, un grafo que necesite cuatro colores y una pieza con parámetros exteriores al intervalo de los contactos. Esta pregunta no sustituye a H1.

**H57, nivel 1.** La [prueba por direcciones y etiquetas](proofs/rutas.md) obtiene las dos cotas. Con dimensión fija admite un número lineal de puntos y cualquier exponente fijo mayor que uno sobre las aristas. La consecuencia de tiempo depende de la hipótesis del tiempo exponencial. [Controles y verificación formal parcial](review/2026-12-20-rutas.md).

## Escoger primero una progresión fallida

**H58.** En lugar de comparar siempre todos los cambios que tocan algún fallo, ¿compensa escoger una fila fallida al azar y limitar algunos pasos a sus cuatro puntos? Se podría escapar de un mínimo donde varios conflictos compiten por la misma posición. Probar con y sin la exigencia de reparar la fila elegida en ese paso. Conservar los recargos adaptativos y comparar con la búsqueda sin foco usando las mismas semillas. Exigir un control en 53, ensayar en 79 y medir por separado tiempo, aciertos, mínimos y número de clases. Una mejora media no implica una solución.

**H58, ensayo.** [Con frecuencias de 2, 5 y 11 por ciento](journal.md#20-de-diciembre-de-2026--escoger-primero-una-fila) disminuyó la media de fallos en 79. Dos finales de un fallo pertenecen a la componente de A. Ninguna solución de 79.

## Variantes al cambiar una posición

**H59.** ¿Cuántas particiones con un solo fallo están en las componentes que ya tocamos? Partir de las [113 finalistas](experiments/finalistas.txt) con las 878 [con a lo sumo dos fallos](proofs/tramos.md#partir-de-listas-con-errores) y las ocho representantes A a H. Permitir a lo sumo cinco fallos en cada paso, comparar todos los histogramas y las clases halladas en dos recorridos, comprobar qué filas fallan y si las listas próximas exigen tantas correcciones como las ocho representantes. La equivalencia por renombrado e inversión y la igualdad de filas fallidas son condiciones distintas.

**H59, nivel 1.** En los [435 recorridos](proofs/variantes.md) se encontraron 48 particiones salvo inversión y renombrado, todas a distancia al menos 18 de una solución. No se infiere que el catálogo incluya toda partición con un fallo.

## Separar los fallos de cada progresión

**H60.** En una progresión que usa menos de tres colores hay una terna monocroma o dos parejas disjuntas, cada una de un color. Distinguimos las cuatro ternas y las tres particiones en dos parejas. Identificar las ternas idénticas que aparecen en dos progresiones. ¿Cuántas de esas restricciones distintas hacen falta como mínimo para que no baste una paleta de siete? Buscar listas con conjuntos disjuntos de infracciones, incluidos fallos distintos en una misma fila. Comprobar el certificado contra las posiciones originales. Probar si penalizar solo la causa de cada fallo mejora la búsqueda directa. Sigue pendiente decidir el intervalo completo.

**H60, nivel 1.** Hay [6266 condiciones distintas](proofs/causas.md) y cualquier selección de hasta 2468 se puede satisfacer. [Lean verifica la garantía y las 28 condiciones imprescindibles identificadas](review/2026-12-20-causas.md#alcance-formal). En la búsqueda local del caso libre, puntuar por separado las infracciones no mejoró el mejor resultado de la partida.

## Cerrar a la vez los cambios y los desplazamientos

**H61.** Probar las 32 856 listas de hasta tres fallos junto con las ocho representantes y las 113 finalistas. Conservar todas las listas alcanzables que no superen tres fallos, sea al cambiar una posición, sea al quitar una cifra por un extremo y añadir otra en el extremo opuesto. Visitar una sola vez cada clase por inversión y cambio de nombres. Comprobar si aparece una solución, un fallo en otra progresión o grupos de fallos que permitan reforzar la [garantía para 506](proofs/ternas.md). Si es pequeño, medir el efecto de admitir un cuarto fallo. Verificar los resultados usados en cualquier certificado sin confiar en el recorrido.

## Un color que aparece dos veces

**H62.** ¿Puede haber un color con solo dos apariciones en una solución de 79? Por [la clasificación de marcas aisladas](proofs/ausencias.md), todos los tramos de 59 tendrían ambas. Estarían en 21 a 59 y su distancia sería de 1 a 38. Fijada la distancia, tras invertir podemos poner el margen largo a la izquierda y recortar márgenes sobrantes. Medir con muestras de prefijos el coste de excluir las 38 distancias o hallar un recorte que sí se pueda prolongar. No contar como exclusión una distancia no agotada.

**H62, nivel 1.** [Dos recuentos](review/2026-12-20-dos-marcas.md) descartan las 38 distancias. Con [la deducción en Lean](lean/Erdos160/DosMarcas.lean), se obtiene el mínimo de tres apariciones de cada color en cualquier solución de 79, sujeto a las premisas externas indicadas. Los [dos recortes con listas](proofs/dos-marcas.md#si-permitimos-repetir-el-color-fuera-del-recorte) llegan a 66 y 63 si se permite usar cualquier color a ambos lados.

## Cambiar dos posiciones a la vez

**H63.** Al recorrer las componentes de H61, permitir también permutar dos posiciones o cambiar ambas por otros colores. Si una de las dos operaciones intermedias ya satisface el tope, basta la ruta de dos pasos. Comprobar si los saltos restantes permiten llegar a menos de dos fallos en una fila distinta o mejorar la cota para subfamilias.

## Contar una sola vez cada terna repetida

**H64.** Un fallo del tipo tres más uno puede arruinar dos progresiones por la misma terna de posiciones. Cambiar la función de coste de H61 por la cantidad de condiciones distintas incumplidas de H60, probar con topes de tres y cuatro y contrastar los cambios con un recuento directo. Si hay una sola infracción, identificar si ya era conocida. Comprobar los conjuntos de fallos de cualquier certificado con dos programas independientes del buscador.

**H61, H63 y H64, nivel 1 experimental.** [Los recorridos combinados](proofs/capas.md) incluyen uno de 16 802 435 clases por condiciones. Aparecen saltos de dos cifras imposibles por permutación. Se encuentran las mismas 48 particiones de una progresión fallida y otras 22 de dos progresiones fallidas por una misma terna. El mínimo observado sigue en un fallo.

**H61, H63 y H64, nivel 1.** Con los testigos de esas componentes, [cualquier selección de 514 progresiones de 79 se puede satisfacer](proofs/ternas.md). [Lean comprueba el certificado](review/2026-12-20-514.md#prueba-formal) sin necesidad de que las componentes reúnan todas las listas de pocos fallos.

## Tramos donde se alcanzan los siete colores

**H65.** ¿Se mantiene el mínimo de tres apariciones de cada color en 78? Aquí hay una lista válida conocida, así que la pregunta no depende de que exista una en 79. Si hay solo dos marcas, los tramos inicial y final de 59 vuelven a obligar a que estén en ambos. Al orientar el margen más largo a la izquierda, comprobar exactamente qué parejas no cubren los recortes de H62 y reunirlas en plantillas. Probar también en tramos menores si el mismo método admite una reducción corta.

**H65, ensayo en 73.** Al combinar los cuatro recortes anteriores con cinco nuevos se cubren las 990 parejas en las posiciones de 15 a 59 de una lista de 73. Se probarán las plantillas con distancia, primera marca y longitud $(1..14,45,60)$, $(4..8,33,60)$, $(14..24,28,61)$, $(22..32,24,65)$ y $(34..44,15,67)$. Los ensayos locales sugieren unos 4200 s de CPU para el primer recorrido y 6900 s para el control, con cuatro y cinco procesos respectivamente. Tope de 1700 s de reloj por ejecución. Se aceptará la restricción solo si coinciden los cálculos completos y se revisa el paso a 73.

## Desempatar por la historia de los cambios

**H66.** Al proponer cambiar una cifra, ¿conviene dar prioridad en los empates a una posición que lleva más tiempo quieta, a una cifra que se ha usado menos recientemente allí o a una que acaba de cambiar? Un empate puede ocultar un incremento de fallos ordinarios compensado por el precio de los fallos antiguos. Comparar también el número de fallos sin recargos y la posibilidad de saltarse el veto temporal cuando el cambio bate el mejor coste de la lista. Usar muestras emparejadas y reservar semillas distintas del ensayo de selección. Medir cobertura en 53, frecuencia de errores bajos en 79, tiempo y soluciones verificadas directamente. El mismo mínimo en dos ejecuciones puede corresponder a particiones distintas.

**H66, nivel 1 experimental.** [Con semillas reservadas](review/2026-12-20-saltos.md) el criterio de aspiración dio más aciertos en 53 con la misma cantidad de clases y redujo ligeramente la media en 79. Las dos familias nuevas de un fallo aparecieron gracias al método de referencia.

## De una lista con tres fallos a otra con uno

**H67.** La nueva lista I y la desplazada J tienen fallos de saltos distintos de los ocho casos anteriores. Comprobar si aparecen más variantes y si alguna está a distancia inferior a 18 de una solución.

**H67, nivel 1.** [Tres clases en I y nueve en J](proofs/un-fallo.md#doce-variantes-adicionales). Dos enumeradores descartan todas las correcciones de hasta 17 posiciones. [Lean](lean/Erdos160/Obstruccion.lean) verifica las 20 progresiones imprescindibles sin depender de las enumeraciones.

## Recuperar desplazamientos de varios lugares

**H68.** La lista que produjo J tenía dos de sus tres fallos en las dos últimas posiciones. Recortar varias posiciones de una vez y reconstruir los extremos puede cruzar una lista intermedia con más fallos de los que queremos conservar. Guardar una única copia de cada tramo salvo inversión y renombrado. Comparar primero con los controles de 53 y con la lista de J. Intentar corregir todas las filas en 79 y medir cuántas nuevas clases se rescatan permitiendo un único fallo. Aprovechar también los testigos para las garantías ponderadas.

## Guardar también los estados intermedios

**H69.** La lista que se conserva al final de cada arranque puede haber perdido un tramo útil de un paso anterior. En recorridos de 79, guardar también todas las listas que alcanzan cinco fallos o menos. Comparar qué se obtiene al completar sus tramos con lo que se obtiene al completar los de los récords de los mismos recorridos. Probar también en longitudes intermedias si el número de tramos distintos por segundo lo permite. Controlar la normalización por inversión y renombrado, parar ante una lista válida de 79 y verificar por separado cualquier lista de un fallo.

## Tramos de 75 rescatados desde 79

**H70.** En el control de 75 aparecieron 31 clases ajenas al catálogo de 1141. Ninguna permite añadir una cifra. ¿Se llega a otras listas de 75, quizá ampliables, al redistribuir los colores que quedan fuera de tres clases de cada tramo de 53? Comprobar si se trata de la misma componente y ampliar todos los resultados en ambos sentidos. Contrastar el cierre con las dos representaciones de H55.

## Prolongar las listas de un hueco con la marca repuesta

**H71.** ¿En qué longitud se vuelven imposibles las posiciones solitarias estudiadas en H36 y H39, aunque se permita repetir el color fuera del tramo? Volver a poner el séptimo color en los siete catálogos con un hueco ya enumerados, descartar las listas que rompen una fila al hacerlo y calcular el máximo prolongando en ambos sentidos con los siete colores. Ensayar una cobertura más corta de ventanas con dos apariciones. Distinguir las posiciones demostradas de las que quedan entre las plantillas.

**H65, nivel 1.** Se probaron las cinco exclusiones en [dos enumeraciones](review/2026-12-20-dos-marcas.md#los-cinco-recortes-adicionales-para-73). [Tres apariciones en cada tramo de 73](proofs/dos-marcas.md#de-79-a-73) es consecuencia de estas y de las cuatro iniciales. Falta saber la menor longitud que lo exige.

## El tramo crítico de seis colores dentro de una lista de siete

**H72.** ¿Cuál es la longitud máxima de una lista válida de siete colores que contenga en alguna parte un tramo de 53 donde algún color aparezca a lo sumo una vez? Con cero usos, H28 da máximo 58. Con un uso, H33 da 65 para una posición concreta. H71 trata varios recortes y deja algunas posiciones sin estudiar. Cubrir todas las posiciones de la marca eligiéndola durante la búsqueda y orientándola hacia la segunda mitad. Comparar dos programas sobre los 82 101 bloques iniciales y ampliar por ambos lados sin restringir más la paleta. Contrastar las listas máximas, el primer nivel vacío y la correspondencia con el enunciado original.

En la muestra de 128 bloques con comienzo en 13 se proyectan unos 4330 y 5660 segundos de CPU para las dos enumeraciones, sin extrapolar el resultado matemático. Se usarán seis procesos y un tope de 1700 segundos de reloj por ejecución. Se compararán las tablas tras normalizar los seis nombres ordinarios.

**H68 y H69, nivel 1 experimental.** [Al completar tramos conservados](review/2026-12-20-recortes.md) se recuperan las 99 clases válidas de 53 desde entradas que solo contienen 48. En 79 se pasa de cuatro clases de un fallo a 24, todas conocidas. Aprovechar los estados intermedios mejora la cobertura en el ensayo emparejado, sin resolver 79.

**H70, nivel 1.** Las 31 listas de 75 dan lugar a [68 clases adicionales y 418 tramos de 53](proofs/tramos.md#otras-68-clases-y-418-tramos). Se conserva la exclusión de las diferencias de hasta cuatro lugares para las 1209 clases en conjunto. La enumeración no pretende clasificar todas las listas válidas de 75.

## Contar las dos formas de romper una fila

**H73.** Al añadir los resultados de H66, ¿se superan las 2468 condiciones de H60? Si una infracción ocurre en dos filas a la vez, ¿puede obligar a elegir una de las dos sin solaparse con las veinte filas conocidas?

**Resultado, nivel 1.** Se alcanzan [2486 condiciones y 32 testigos de necesidad](proofs/causas.md). [Lean comprueba](lean/Erdos160/Universo.lean) que hay diez parejas disjuntas fuera de las veinte. [Controles y límites](review/2026-12-20-2486.md). Una obstrucción necesitaría al menos 2487 reglas distintas. Sigue sin conocerse ninguna familia incompatible de filas en 79.

## Tres apariciones en menos de 73

**H74.** Si H72 da dos apariciones en todo tramo de 53 desde longitud 66, ¿cuánto se puede acortar el tramo de 73 de H65 que obliga a una tercera aparición? Para un tramo de longitud $N$ entre 66 y 72, cualquier pareja de posiciones $p<q$ que contenga todas las apariciones del color estaría en $[N-52,53]$. Usar los recortes de H65 donde quepan e identificar los pares restantes salvo inversión. Medir distintas plantillas breves y elegir una cobertura que quepa en dos recorridos independientes de menos de 30 minutos cada uno. Si se encuentra una lista, comprobarla y conservarla. También puede servir para localizar el umbral exacto.

**H74, nivel 1.** [Tres apariciones en 71](proofs/dos-marcas.md#de-73-a-71). Ocho plantillas adicionales bastan para cubrir las 14 parejas pendientes. Se agotaron por dos métodos. [Premisas y controles](review/2026-12-20-dos-marcas.md#las-ocho-plantillas-para-71). Sigue abierta la longitud mínima.

## Elegir una posición que deje más alternativas

**H75.** Entre las sustituciones empatadas del buscador, ¿conviene preferir las que dejen más opciones de color en las posiciones vecinas? Probar el efecto en los dos sentidos, porque una solución aislada puede tener pocas alternativas. Medir la diversidad de clases en el control de seis colores y la proporción de llegadas a pocos fallos en 79 con semillas distintas de las de ajuste. Si la prueba es demasiado costosa, revisar la misma idea mediante una aproximación que solo mire las filas tocadas. Confirmar los candidatos fuera del buscador. Parar ante una solución de 79 y comprobar sus 1001 filas.

**Selección para H74.** Una plantilla con 39 opciones para la segunda marca no terminó ni los once bloques de muestra en 120 s. Dividir por la posición de la primera marca y medir el coste de cada recorte mejoró la estimación. Se encontró una cobertura geométrica para 66, pero el cálculo estimado supera el límite con estos programas. Para 70 la muestra de 75 bloques de once elegidos con la semilla 743619 de Python proyecta 24 949 y 59 607 millones de nodos. Para 71 proyecta 15 982 y 40 928 millones. Se elige 71, con siete y ocho procesos respectivamente, tope de 1700 s para cada programa y parada si aparece una lista que contradiga una exclusión. Las muestras solo estiman el trabajo. Las conclusiones requieren terminar la enumeración.

**H71 y H72, nivel 1.** Tras [siete posiciones de control](review/2026-12-20-solitarias.md#las-siete-posiciones-de-h71), los recorridos completos de 53 coinciden. El [máximo de 65](proofs/solitarias.md) se alcanza de cuatro maneras. Con una aparición de un color en 53 todas las demás frecuencias en ese tramo son al menos cuatro. Para el caso libre de 79 se deduce que en cada tramo de 53 todos los colores tendrían que aparecer al menos dos veces.

## Comprobar todas las filas de un paso a la vez

**H76.** ¿Podemos reducir el tiempo de revisión de los certificados de 2486 reglas y 518 filas sin fiarnos de un cálculo fuera del núcleo? Escribir los tres bits de cada color en tres enteros de 79 bits. Los desplazamientos y comparaciones indican qué ternas de una misma fila son de tres colores. Solo para los saltos con alguna fila pendiente se recurre al verificador original fila a fila. Hay que demostrar en Lean que un bit encendido basta, probar certificados alterados y volver a verificar los teoremas originales sin cambiar los datos. En el ensayo sobre las primeras 42 listas, el tiempo de Lean pasó de 6,08 a 2,14 s incluyendo la prueba del método. La ganancia en toda la revisión está por medir.

**H75, nivel 1.** Con los dos desempates aumentan los aciertos en 53 y las salidas de 79 con tres fallos o menos a igualdad de intentos. El tiempo por intento sube más. [La lista K](review/2026-12-20-alternativas.md) aporta las filas de paso 10. Ahora hay 61 clases y 22 filas imprescindibles.

## Volver a calcular los pesos

**H77.** ¿Pueden las 2 460 763 listas examinadas en H75 elevar las garantías de 518 filas y de 2486 condiciones elementales? Mantener por cada conjunto de fallos un testigo, eliminar los conjuntos que contengan a otro y ensayar las cargas con sus reflejos. El resultado tiene que poder verificarse mediante sumas enteras, sin acceder a los detalles de la optimización. Evaluar por separado las dos mejoras y los ejemplos que fuerzan una sola condición.

## Anticipar la jugada siguiente

**H78.** La cuenta de alternativas de H75 incluye muchas posiciones ajenas al mejor cambio inmediato. ¿Mejora el coste por acierto estimar el mejor segundo cambio solo en las posiciones de las filas que seguirían fallando? Evitar la vuelta inmediata y comprobar la estimación contra el recuento directo. Comparar trayectorias emparejadas, tiempo y diversidad, recuperar los mejores interiores de 77 a 79 y detenerse si se encuentra una solución de 79.

## Volver a las omisiones con las listas nuevas

**H79.** ¿Qué queda de las excepciones de H10 y H27 al usar las listas de H75 y las anteriores? Comprobar el octavo color en 4, 8 y 9. Extender las listas nuevas a 80 por los dos extremos y guardar una por cada punto o pareja pendiente que toque todos los fallos. Para buscar conjuntos que falten, aprovechar que las parejas pendientes dejan un intervalo largo sin huecos. Completar ambos extremos, incluida la parte aislada, a partir de tramos válidos. Conservar las posiciones originales. Si basta omitir 1 u 80 se habrá encontrado la lista buscada. Verificar los resultados directamente con las 1027 progresiones antes de sacar conclusiones.

## Eliminar la premisa de seis colores para las marcas

**H80, nivel 1.** Si un color se ausenta en 53 posiciones, basta deslizar el tramo hacia su primera aparición. Si no está en ninguna posición, se le puede asignar el primer punto. [Esta reducción](proofs/solitarias.md#por-qué-basta-estudiar-una-aparición) quita la premisa externa `Seis.Exhaustiva` para la clasificación de 65 y la doble aparición desde 66. Se conserva la hipótesis `Solitarias.Catalogo` para las listas de 65 con una copia.

## Identificar una lista máxima por comparaciones

**H81, nivel 1.** Para distinguir las ocho orientaciones de H72 sin usar nombres de colores, ¿bastan tres consultas de igualdad? [Sí si se permite que las posteriores dependan de la primera](proofs/solitarias.md#tres-preguntas-adaptativas-o-cuatro-fijas). Si se fijan al inicio el mínimo es cuatro. [Lean y control directo](review/2026-12-20-solitarias.md#consultas-de-igualdad). Para las ocho listas se prescinde de la exhaustividad externa.

## Otros interiores de 77

**H82.** La búsqueda de control de H78 produjo una clase de longitud 77 ajena a las 17 de H21. Comprobar el resultado, tratar de agotar su componente al redistribuir dos grupos de colores y ampliar por cualquier extremo. Si fallan las ampliaciones, probar si sus clases de color o sus bloques de 21 pueden estar en alguna solución de 79. Comparar por otra vía partiendo de todos los intentos con tres fallos o menos y usando cambios de una posición y desplazamientos.

**H78 y H82, nivel 1 para la componente.** El [ensayo](review/2026-12-20-alternativas.md#anticipar-un-segundo-cambio) no apoya el coste adicional por acierto de anticipar dos cambios. El control de 77 condujo a [dos listas más](proofs/interiores77.md#sexta-componente). Agotadas sus marcas y plantillas, ninguna lleva a una solución de 79 por estas vías.

## Desempatar según las frecuencias

**H83.** En la sexta componente de 77 los tamaños son 10, 11, 11, 11, 11, 11 y 12. ¿Conviene preferir en los empates los cambios que equilibran los tamaños? La suma de los cuadrados varía en el doble de la frecuencia del color de destino menos la del inicial más uno. Ensayar también la dirección contraria y los dos colores por separado. Contrastar las mejores variantes con semillas reservadas. Conservar los buenos interiores de 77 y las clases de 79 con cuatro fallos o menos para comprobar si se llega a cero o aparecen fallos aislados distintos.

## Las parejas más resistentes de 80

**H84.** Desde los intentos dirigidos a 80 y dos huecos, ¿se pueden completar más parejas cambiando cifras con un límite de tres fallos intermedios? Fijar exactamente las dos posiciones omitidas. En una segunda prueba eliminar un punto, comprimir los índices y completar las posiciones restantes en 79. La compresión requiere volver a comprobar todas las filas. Probar también desplazamientos del tramo entre los huecos. Guardar todo acierto para comprobarlo por separado.

## Muchas listas para una posición

**H85.** Para cada posición de 79, partir de todas las listas que funcionan al quitarla. Probar a mover el hueco, cambiar otra cifra o desplazar la lista. Reponer cada uno de los siete colores y guardar el conjunto exacto de filas que falla cada variante. ¿Cuántas filas por el punto necesitaría una obstrucción para tocar todos esos conjuntos? Comparar la cota de grupos disjuntos con la obtenida por ramificación exacta. La misma comprobación debe avisar si aparece una lista que no falla en ninguna fila.

## Desplazar uno de los dos huecos en 80

**H86.** Mantener un punto fijo y mover la segunda omisión a otro punto que toque todos los fallos al rellenarla, permitiendo también cambiar otra cifra. Probarlo en los cinco puntos que intervienen en parejas pendientes salvo inversión. Comparar la búsqueda de H79 con el desempate aleatorio en las parejas cercanas. Para el punto 4 de 79, ensayar ignorar por completo sus filas y después medir cuántas sobrevive al reponer una marca nueva.

## Buscar en 79 con una marca provisional

**H87.** Al estudiar las posiciones 4 y 9 aparecieron L y M. ¿Las marcas sirven para encontrar otras listas mejores, incluso lejos de los extremos? Usar la misma colección de semillas en varias posiciones, con una marca o sin ella. Conservar también los estados intermedios que tienen tres fallos o menos. Reponer los siete colores, probar cambios y desplazamientos y comparar por tiempo y por número de inicios los finales en siete colores. Separar las mejoras por tratar más candidatas de las debidas a la marca.

## Tres parejas al borde de 80

**H88.** Para las tres parejas restantes basta estudiar $(2,3)$ y $(3,78)$ por simetría. Dejan sin huecos, respectivamente, 77 y 74 posiciones seguidas. ¿Pueden las ventanas de las listas casi válidas de 79 completar esos tramos y después resolver el resto? Repetir el crecimiento por ambos extremos desde los testigos de 79, recoger cualquier interior de 77 desconocido y aprovechar las ventanas de 75 para la marca en 4. Como control, recuperar una pareja ya resuelta y las cuatro lecturas de 78 salvo reflexión y renombrado.

## Cambiar la marca al estancarse

**H89.** Introducir temporalmente un color nuevo al dejar de mejorar, devolver luego el mejor color habitual y repetir con otra posición. Comparar una marcha continua, reinicios desde el mejor estado sin marca y marcas móviles al azar o en las filas fallidas. Mantener las semillas y el máximo de cambios. Control en 53 con seis colores, prueba en 79 con siete y auditoría directa después de quitar la marca. Separar las listas nuevas de las recuperaciones por renombrado o inversión.

## Tramos comunes entre las búsquedas de 79 y 80

**H90.** Un intento para 80 con huecos en 2 y 3 deja un tramo de 77, y los huecos en 3 y 78 dejan uno de 74. Reunir sus ventanas de 48 con las de los nuevos intentos de 79. ¿Se alcanza una solución o alguna clase nueva de un fallo al completar cada ventana hasta 79 permitiendo como mucho una fila fallida? Comparar por inversión y renombrado con las 73 clases. El mismo programa debe recuperar todas las clases de control si sus palabras están en la entrada.

## Redistribuir varios colores sin tocar un hueco

**H91.** Fijar una posición omitida y elegir varias clases de color. Redistribuir simultáneamente sus puntos con los mismos nombres respetando todas las progresiones que evitan el hueco. Reponer los siete colores en cada lista así obtenida. Si ninguno da una solución, comprobar cuántos conjuntos mínimos de fallos nuevos se consiguen y si aparece una marca válida para el 4. Controlar el algoritmo quitando un extremo y recuperando las cuatro listas conocidas de 78. Comparar por separado con los 22 093 representantes de H85.

## Rigidez del hueco en 4

**H92.** En el único ejemplo de la muestra que sirve al retirar 4, los puntos 3, 5 y 6 tienen el mismo color. Por eso ni un color extra repone el 4. Fijadas dos clases cualesquiera, permitir a las restantes posiciones todos los colores, incluidos los dos fijados. Si aun así la palabra queda determinada salvo renombrado, soltar puntos prescritos. Probar cada caso por dos enumeraciones y exigir que ambas devuelvan el ejemplo de partida. Buscar en particular si una sola clase basta. La rigidez bajo condiciones parciales no prueba unicidad sin ellas.

## Transferir tramos largos desde 80

**H93.** Los dos inicios de H90 recuperan las seis clases incluso conservando 52 puntos. Probar otras semillas para esos mismos huecos y, como contraste, dos pares cercanos al borde que ya admiten siete colores. En cada caso tomar el intervalo intacto más largo y completar todos sus tramos de 52 en las 28 posiciones posibles dentro de 79. Separar las ventanas repetidas, las listas que resuelvan 79 u 80 con huecos y las clases de un fallo ajenas a las 81 de control. Si ningún resultado mejora la cota, comprobar si el método recupera al menos los ejemplos de H90.

## Probar ventanas de menor tamaño en los intentos sin filtrar

**H94.** H93 recuperó los controles en 52 pero no mejoró la muestra. Es posible que un tramo válido de 48 esté oculto en una lista con muchos fallos fuera de él. Conservar los intervalos sin huecos más largos de **todas** las salidas directas de las búsquedas de 80 disponibles, antes de filtrar por calidad de la lista completa. Comparar por longitud de ventana, memoizando cada tramo una vez por longitud. Medir el tiempo y comprobar cada lista de 79 contra el enunciado antes de clasificarla.

## Nuevos certificados a partir de O, P y las listas con dos fallos

**H95.** Dar peso a los nuevos ejemplos de un fallo y a las parejas que surgen al mover la marca. Una terna repetida en dos progresiones puede constituir una única condición necesaria aunque ninguna de las dos filas falle por separado. Volver a calcular las condiciones desde las 79 cifras en cada caso. Comprobar si la selección garantiza 554 progresiones y 2635 condiciones con pesos enteros. Comprobar por separado la disjunción de las parejas de filas y la diferencia entre listas e identificadores de filas o condiciones.

## Distancia al ejemplo del hueco 4

**H96.** La rigidez de H92 restringe una segunda partición de los 78 puntos incluso sin reponer el hueco. Para la extensión a 79 se puede obtener una distancia mayor. Elegir una de las siete reposiciones, contar sus fallos y buscar todas las correcciones de radio 18 con los dos algoritmos. Si ambas descartan ese radio, toda solución difiere de la lista parcial en al menos 18 puntos, descontando el único hueco. Medir primero el coste con radio 14. Una respuesta positiva se comprueba sobre las 1001 progresiones.

## Cambiar cifras que no están en conflicto

**H97.** El buscador suele elegir solo posiciones que participan en un fallo. Al empatar o empeorar la mejor jugada, permitir ocasionalmente cambios en posiciones sin conflicto, con el mismo coste o mejor. Probar también el caso límite de admitir cualquier posición. Comparar por semilla y número de movimientos, empezando por 53 con seis colores. Guardar la calidad de las salidas, el tiempo de reloj y el número de clases distintas. Reservar semillas para comprobar la variante seleccionada en 79, incluido el punto 4 como caso con hueco.

## Dos copias de siete

**H98.** Si una lista válida de 79 contiene dos copias contiguas idénticas de siete cifras, el bloque pertenece a una de las 78 particiones del círculo de orden 7. H18 solo probó una colocación central de cada partición. Medir los extremos y el centro con dos órdenes de variables. Comprobar si el coste permite completar la tabla en 79 y si se puede reforzar el umbral de ocho de H18. Probar como control positivo que el método recupera las copias de 23 de una lista de 72. Si una colocación es costosa, aprovechar que todas las filas que empiezan en ella se preservan al quitar extremos. Una exclusión parcial debe indicar exactamente los comienzos y los patrones cubiertos.

## El umbral para dos copias

**H99.** En H98 las once clases de longitud 72 de la primera enumeración no se prolongan a 73. Si se confirma el resultado, cualquier bloque doble de longitud individual entre 6 y 79 obligaría a quedarse en 72, por H18 y la exclusión de los periodos pares. Para demostrar que 6 es el menor umbral, buscar una lista válida de 73 con dos copias contiguas de cinco cifras. Probar primero los casos centrales. Contrastar el testigo por las progresiones originales y en Lean. Distinguir este ejemplo de la pregunta por la mayor longitud con cinco, aún independiente.

## Clasificación en el máximo

**H100.** El ejemplo de longitud 72 de H18 usa dos copias de 23 y H98 encuentra una con dos copias de siete. ¿Cuántas clases distintas alcanzan la cota, y con qué periodos? Probar todos los comienzos hasta el centro para cada periodo impar de 9 a 23, a longitud 72, por dos enumeraciones. Verificar los resultados al renombrar y reflejar, la posible intersección entre periodos y las prolongaciones por ambos extremos. Un mismo bloque puede tener varias apariciones en una sola palabra. Medir aparte los recuentos de colocaciones y de clases.

## Un movimiento de coste inmediatamente superior

**H101.** La búsqueda tabú elige al azar entre los movimientos de coste ponderado mínimo. Hay estados con pocos fallos donde el mejor camino exige empeorar. ¿Ayuda aceptar en una fracción pequeña de los pasos un incremento de una unidad respecto del mínimo, incluso si hay empates mejores? Comparar tres políticas. Permitirlo siempre que toque, solo cuando el mínimo no mejora o solo cuando lo mejora. No saltarse el veto tabú por una unidad ni pasar por alto una solución inmediata. Control por semilla y movimientos en 53 con seis colores, confirmación con semillas independientes y ensayo en 79 con siete colores. Separar rendimiento por intento y por segundo, y contrastar las clases recuperadas con los catálogos.

## Longitud máxima para cada bloque de once a veintiuno

**H102.** En el primer recorrido de H100 solo llegan a 72 las copias de 7, 9 y 23. Para cada $p$ impar de 11 a 21, determinar por separado la mayor longitud con dos copias contiguas de $p$. El lema circular garantiza $3p$. Un ejemplo explícito a longitud $m$ y la exclusión de todas las colocaciones a longitud $m+1$ bastan. Probar primero algunas particiones y longitudes, midiendo el tamaño de las salidas. En la prueba definitiva, contrastar todos los colores exteriores con dos propagadores.

## Actualizar los dos certificados

**H103.** Las pruebas de Q, la omisión de 4 y R pueden aumentar la garantía de 554 progresiones y 2635 condiciones. Volver a calcular las condiciones desde las 79 cifras antes de optimizar. La terna monocroma de Q no es compartida y la lista R deja fallar las siete condiciones de su fila. Comprobar si obligan a dos condiciones adicionales y a una selección entre siete para cada orientación de R. Mantener la cuenta de filas independiente de la de condiciones.

## Probar directamente 78

**H104.** Si hay una solución de 79, cada una de sus dos ventanas de 78 debe admitir la prolongación por un extremo. Ninguna de las cuatro variantes de la palabra publicada lo permite. Aplicar las variantes con apertura global o desvío de H97 y H101 directamente en 78. Recuperar primero la palabra publicada desde sus 77 cifras y contrastar el recuento de las 975 filas cuando los extremos no están en una misma progresión. Revisar también en 79 con cambios, desplazamientos y reconstrucción de extremos los tramos con pocos fallos. Distinguir las listas inéditas para el laboratorio de las nuevas aportaciones externas.

## Dejar fijo un único color en 77

**H105.** Hasta ahora se han fijado dos grupos de colores de tamaños 2 y 5 o 3 y 4. En la décima componente de 77 hay dos colores que no varían en cierta orientación común de las 24 listas. ¿Basta fijar solo uno y redistribuir los otros seis para escapar de esa componente? Para una clase $C$ de posiciones se exige que todos y solo los puntos de $C$ lleven el primer color. Reservar los otros seis para el complemento. Contrastar ambas enumeraciones sobre marcas de distinto tamaño, recuperar cada lista de control y medir antes de ampliar. Si aparecen clases adicionales, intentar alargar por los extremos y reconstruir desde sus tramos.

## Combinar dos listas y liberar el resultado

**H106.** H23 exigía que cada punto tomara una de dos cifras dadas o un mismo color adicional. Probar en su lugar un cruce de particiones como estado inicial del buscador tabú. En cada cruce alternar los progenitores, copiar una clase con el máximo número de puntos aún libres y quitarla de ambos. Comparar frente a reinicios independientes con el mismo límite de cambios, sin fijar después ninguna posición. Medir clases distintas de pocos fallos, recuperación de listas válidas de control y tiempo. Guardar la semilla y el estado inicial de cualquier mejora para poder reproducirla sin repetir la evolución.

## Conservar una paridad y permitir un fallo

**H107.** Al fijar las posiciones pares, toda progresión de paso impar tiene dos cifras fijas y dos libres. Se convierte en una condición sobre una pareja de posiciones impares. Lo mismo al intercambiar las dos paridades. ¿Se puede reconstruir el resto con cero o un fallo y obtener listas fuera del catálogo? Tomar mitades de los casos de control, de las clases de 77 y de las búsquedas en 77, 78 y 79. Verificar por fuerza bruta la cuenta de los fallos inevitables en longitudes pequeñas y contrastar el caso sin fallos con el propagador de desigualdades. Conservar una sola copia de cada mitad hasta renombrado y reflexión. Si solo se agota una muestra, especificar exactamente cuál.

## Permitir que gane puntos el color fijado

**H108.** La condición de H105 exige una clase exacta. Para las cuatro marcas ensayadas, sustituirla por la condición de que las posiciones marcadas tengan el mismo color. Su soporte completo nunca puede contener tres posiciones de una progresión. Enumerar los superconjuntos que respetan esa condición y completar los que se añaden al ensayo de H105. Si no hay soluciones nuevas, se puede formular la exclusión para el intervalo de 79 sin prohibir que el color gane puntos.

## Progresiones largas con pocos colores

**H109.** ¿Contendría toda progresión de 19 términos de una solución de 79 al menos cinco colores? El caso de posiciones consecutivas ya figura en la bibliografía y las restricciones para clases completas módulo cuatro no cubren todos los comienzos. Probar los pasos 1 a 4, que son los únicos posibles. Enumerar primero los patrones de cuatro colores, eliminar los que ya fuerzan una terna monocroma en una progresión de cuatro términos y medir el coste de completar los demás. Contrastar la cobertura con otro generador y una búsqueda por extremos. Si el mismo método funciona en una longitud menor o permite determinar un máximo exacto, comprobar también un ejemplo del otro lado.

## Cuánto cuesta resolver sin empezar por el centro

**H110.** El cálculo de H25 estima el trabajo de fijar un bloque central y después completar el resto por dominios. ¿Cuánto cambia si escogemos la posición más restringida desde el primer paso y alteramos el desempate? Muestrear ramas con pesos inversos a su probabilidad y terminar subárboles pequeños. Comprobar el estimador en una longitud que se pueda agotar. Estimar por separado el número de nodos y el coste por nodo. Medir sin presuponer la simetría por inversión, que no todos los órdenes de variables respetan. Una reducción de la estimación nunca equivale a una exclusión.

## El mínimo al exigir la progresión

**H111.** Hay 136 progresiones de longitud 19 en 79, con pasos de uno a cuatro. Para cada una por separado, ¿es ocho el mínimo de colores si se exige que no aparezcan más de cuatro en la progresión? La cota inferior dependería de H109. Para la superior bastan listas comprobables, una por ubicación hasta reflexión o menos si una lista cubre varias. Comprobarlas directamente y en Lean, distinguiendo la verificación de los ejemplos de la cobertura externa para siete.

## Prolongar todas las prescripciones de diecinueve

**H112.** Ya hay una sola palabra de 19 cifras que se prolonga en las 136 ubicaciones con ocho colores. ¿Qué ocurre si se prescribe una palabra cualquiera con cuatro colores? Comprobar si la validez interna y la ausencia de tres posiciones del mismo color en una progresión de cuatro términos de 79 son suficientes para prolongarla con ocho. Para cada plantilla sobreviviente hace falta un testigo o una exclusión contrastada. Verificar por separado que las 136 ubicaciones con sus dos sentidos quedan cubiertas por el catálogo de plantillas.

## Escoger el sentido antes de completar la palabra

**H113.** H110 mide todo el árbol, salvo permutaciones de etiquetas. ¿Podemos escoger una sola orientación aun cuando el orden de las posiciones dependa de las cifras? Leer desde el centro hacia fuera alternando izquierda y derecha y comparar con la lectura reflejada. Renombrar por separado según primera aparición. Parar al primer par sin asignar o en la primera diferencia definitiva. Una diferencia decidida no puede cambiar al completar. Contrastar el número de clases en longitudes pares e impares y recuperar las 99 de 53 con seis colores. Comparar después las estimaciones con la búsqueda sin orientación y la de H25.

## Salvar la fila que toca el hueco en cuatro

**H114.** La única lista conocida sin el punto 4 fuerza una terna monocroma en 3, 5 y 6. ¿Se puede conservar además la fila $(3,4,5,6)$? Bastaría una lista válida de 75 para los lugares de 5 a 79 que pueda prolongarse con 3, 2 y 1 evitando esa terna. Empezar por el catálogo de 75 en ambos sentidos, reconstruir todas las entradas compatibles y contar las que llegan a cada nivel de prolongación. Si las conocidas no bastan, orientar la búsqueda de nuevas listas hacia las condiciones que sobreviven en cada nivel. Aceptar solo palabras verificadas en todas las filas por extremos.

## Acelerar la elección de posición

**H115.** El recuento de H113 permite comparar dos implementaciones con el mismo árbol. Para el criterio de 16 por color disponible, penalización del doble de la distancia al centro y descuento de dos por desigualdad registrada, ¿se puede puntuar por grupos de dieciséis posiciones en el Mac? Trabajar con bytes y comprobar los límites antes de optimizar. Comparar la posición elegida con el cálculo escalar en cada nodo de controles pares e impares. Comprobar el total de nodos y las clases en 53 antes de extrapolar. Si no mejora el tiempo, conservar únicamente la referencia.

## Probar las tres cifras de la izquierda antes del extremo derecho

**H116.** Para la plantilla de H114, tomar un tramo válido dentro de 5 a 79 en cualquiera de los dos sentidos y prolongarlo hacia la izquierda hasta 5. Antes de completar el extremo derecho probar las posiciones 3, 2 y 1 con el 4 libre y descartar la terna de un color en 3, 5 y 6. ¿Cuánto se ahorra al anteponer esta prueba? Contrastar las listas obtenidas con la construcción de 75 más el añadido final de las tres cifras, en ejemplos plantados y con una longitud menor. Comprobar si permite partir de tramos más cortos. Al llegar a 79 probar las siete opciones del 4 en las 1001 filas.

## De las listas recuperadas en 75 al intervalo completo

**H117.** Las búsquedas de H114 dan clases de 75 fuera del catálogo de H70. Al completar por los dos extremos y al conservar tres colores cualesquiera de sus tramos, ¿hay nuevas listas de 77 a 79? Comprobar cada lista directamente, distinguir las que ya se conocían y repetir la prueba del hueco en cuatro sobre las clases adicionales. Determinar por separado si la familia obtenida se cierra al proyectar a tramos de 53.

## Contabilizar la poda a distancia

**H118.** El coste de elegir la posición parece pequeño frente al de propagar cada asignación. ¿Cuánto se pierde si se olvidan las desigualdades entre dos lugares todavía libres y se aplica la regla completa al fijar el tercero de la fila? Ensayar una representación por máscaras de colores y otro recorrido que extienda únicamente los dos extremos de un tramo central. Estimar por importancia el número de nodos y el trabajo por nodo antes de decidir si compensa. Comprobar la cuenta en longitudes pares e impares y detectar si un orden compartido por inversión pudiera perder alguna solución.

## Prolongar una progresión de longitud arbitraria

**H119.** Para 79 posiciones, ¿siguen bastando los dos controles de H112 si se prescribe una progresión de cualquier longitud con cuatro colores como máximo? La prueba para una longitud grande no garantiza el resultado para las menores, porque una palabra admisible puede no prolongarse ni un paso con cuatro colores. Contar primero todos los patrones máximos por inclusión sobre su propia recta de paso fijo. Si caben, construir prolongaciones de ocho colores solo para ellos y comprobar por separado la cobertura de todas las palabras menores. Buscar activamente casos donde hagan falta nueve.

**H120.** Para siete colores, ¿a partir de qué longitud todos los pasos caben solo si se usan al menos cinco colores? En una longitud menor que 79 puede haber ejemplos con 18 o 17 términos marcados. Medir por paso cuántas plantillas hay y el trabajo de extenderlas. Un solo ejemplo en un intervalo más corto no resuelve el caso de 79. Como control, recuperar el máximo publicado de 70 con 18 posiciones consecutivas.

## Intervalos más cortos que 79 con prescripción

**H121.** Para el criterio de ocho colores de H119, ¿se pueden cubrir de una vez todos los intervalos de longitud 1 a 79? Si una terna monocroma impide añadir posiciones al intervalo, no basta restringir desde 79. Para un patrón y un paso dados, calcular por separado cuánto se puede añadir a cada lado sin que falle la condición local. Cuando la suma de esos márgenes no permite llegar a 79, basta construir una lista para los dos márgenes máximos a la vez. Comprobar la reducción enumerando las colocaciones de forma independiente, incluidas las palabras que solo caben en intervalos más cortos.

## Prioridad de una paridad marcada

**H122.** En el paso cuatro, las 18 marcas de H120 tienen la misma paridad y solo ocupan parte de ella. ¿Conviene completar primero esa mitad? Muestrear con pesos inversos como en H110, ahora sin inversión porque las marcas ya tienen orientación. Comparar un incentivo a la paridad de la marca, el mismo incentivo a la mitad contraria y los órdenes de control. Usar la medición para escoger el orden y contrastar el conjunto exacto de soluciones en casos pequeños antes de ampliar.

## Escoger primero el color menos usado

**H123.** Los testigos de ocho colores de H119 se pueden verificar sin conocer el método que los encontró. Para los casos más lentos, ¿sirve probar primero el color que menos aparece entre los ya fijados? Las restricciones se activan al repetir una cifra, así que las opciones menos frecuentes podrían producir menos conflictos. Comparar bajo el mismo tope de nodos, guardar y comprobar las listas, y no interpretar un corte como prueba negativa.

## Comprobar muchas coloraciones con una sola operación

**H124.** ¿Se puede verificar H119 y H121 con el núcleo de Lean sin depender de un recuento externo? Representar varias listas con tres enteros, uno por dígito binario del color, reservando 80 bits por lista y enmascarando los extremos. Verificar de forma abstracta que cada bloque codifica una coloración válida y que conserva las cifras prescritas. Agrupar patrones de un mismo tamaño por los dos márgenes que permiten y por cuánto pueden crecer por cada extremo. Para cada grupo comprobar las ubicaciones que quedan. Probar primero el rendimiento en una parte representativa del catálogo y contrastar el recuento con los dos verificadores externos. Si la cobertura queda fuera del núcleo, declarar de forma explícita qué falta comprobar.

## Probar la necesidad de ocho sin una enumeración externa

**H125.** La cota uniforme de ocho para prolongar una progresión con cuatro colores se alcanza si basta una sola prescripción compatible que impida siete. Medir el número de nodos de distintos ejemplos de 19 o 20 marcas. Intentar verificar la exclusión más corta en Lean, junto con un testigo de ocho. Si una parte de sus marcas basta, registrar el intervalo y la prescripción reducida por separado. Comprobar el alcance de cada premisa y el etiquetado de los colores. Este objetivo no requiere clasificar todas las listas con siete.

## Primer intervalo que puede exigir ocho al prescribir una progresión

**H126.** Para la palabra `0102113032201321030` en los puntos 17 a 35 de 52 no se encontró extensión a siete. ¿Se puede forzar el octavo color en un intervalo aún menor con cualquier progresión de cuatro etiquetas que admita completarse? Buscar la primera longitud de fallo. Para cubrir todos los tamaños anteriores, conservar los casos de márgenes máximos de H121 y los casos sin marca adicional cuando se alcanza el tope. Repetir el contraste por extremos sin usar esa reducción para enumerar los casos iniciales. Exigir un testigo de siete para cada caso restante, una exclusión concreta y un ejemplo con ocho. Para el fallo, anotar si se conserva al agrandar el intervalo. Una terna monocroma que el intervalo mayor deje de admitir invalidaría ese paso.

## Escalones para las demás paletas

**H127.** Sea $F(n)$ la menor paleta de tamaño al menos cuatro que basta para prolongar cualquier prescripción compatible de una progresión con nombres en $\{0,1,2,3\}$ en el intervalo de longitud $n$. El barrido preliminar predice $4,5,6,7,8$ en los tramos que comienzan en $1,10,13,16,37$, respectivamente, hasta 79. Verificar los extremos superiores con el mismo método de H124 y los inferiores mediante ejemplos en 10, 13, 16 y 37 sin ternas monocromas. No asumir monotonía sin probar que el ejemplo sigue siendo compatible. En tamaños 1 a 3 se distingue el requisito de mantener la etiqueta 3 del de usar el menor número de nombres distintos.

## Clasificación en la primera longitud de fallo

**H128.** En la primera longitud donde una paleta no basta, ¿qué prescripciones compatibles son realmente imposibles? Probar todos los tamaños de progresión. Si una prescripción falla, cualquier ampliación compatible con más marcas también falla. En una ampliación maximal de paso fijo basta mostrar que al quitar cada extremo por separado ya hay testigo para descartar todo subtramo propio. Contar hasta inversión y nombres. Para el caso de 37 posiciones comprobar si es único. Si se afirma algo sobre las longitudes posteriores, distinguir entre prolongar el patrón y clasificar todas las obstrucciones en esos tamaños.

## Diecisiete posiciones marcadas

**H129.** ¿Siguen haciendo falta cinco colores en cada progresión de 17 términos de 79? Medir cada paso por separado y comparar el coste con el de 18. Empezar por los pasos uno a tres en 72 y 73, con la posibilidad de bajar a un máximo exacto o de encontrar ejemplos nuevos. En el paso cuatro, donde la longitud mínima es 65, estimar primero el coste en 79 y mejorar el orden si no cabe una comprobación completa. Exigir dos recorridos para los límites y conservar cualquier lista que solucione el caso libre.

## Progresiones con cinco colores

**H130.** ¿Qué longitud puede tener una progresión con cinco colores como máximo dentro de una lista de siete en 79? Se toma primero el máximo independiente de 35 y se intenta prolongar cada palabra normalizada tanto de paso uno como de paso dos. Por encima de 27 términos son los únicos pasos posibles. Si el coste lo permite se baja la longitud y se determina el primer intervalo que ya no las admite. Para evitar confundir una prueba de imposibilidad con un fallo del algoritmo, cotejar la generación de las palabras con un segundo enumerador y guardar las listas extremas.

## Actualizar el coste de los extremos libres

**H131.** En H1 se eligen de manera óptima los dos extremos para registrar candidatos. Durante los movimientos, el buscador todavía cobra por los colores que ocupan los extremos en ese instante. Al cambiar una posición interior, solo varían los costes de los extremos si esa posición comparte alguna fila con ellos. ¿Ayuda calcular la variación exacta del mínimo tras volver a elegir los extremos en cada movimiento? Mantener la fila común como una condición sobre la pareja. Comparar primero todos los costes con un barrido de las parejas en listas pequeñas y después contrastar el número de aciertos y clases en 53 al mismo tiempo de cálculo. El objetivo sigue siendo una lista válida de 79.

## Reducir el tiempo de verificación del paso cuatro

**H132.** En lugar de recorrer todas las filas por cada cifra nueva, formar las filas por los extremos, registrar como máscaras los miembros de cada color y las parejas cuya igualdad ya está prohibida. Quitar al volver de una rama solo las prohibiciones añadidas en ella. El orden de elección de sitio debe ser el del comprobador por extremos. Se exige igualdad de nodos y listas frente a esa referencia en los controles. Contrastar la búsqueda del paso cuatro de H129 con el programa por desigualdades, que usa otro orden de elección.

## Un patrón válido en cualquier ubicación

**H133.** Las exclusiones H129 y H130 dan condiciones necesarias con siete colores. En el sentido contrario, ¿basta un mismo patrón de cuatro colores en 17 marcas y otro de cinco en 26, independientemente de dónde se ponga la progresión en 79, si se admiten ocho colores? Los primeros ejemplos sugieren `00120132203013211` y `00120324233144311202441003`. Exigir todas las ubicaciones, incluidas las reflejadas con el patrón en el orden original. Probar en Lean la existencia y la cobertura sin depender del método de búsqueda.

## Longitud máxima con un quinto color y ocho disponibles

**H134.** Para el intervalo de 79, una progresión con cinco colores tiene a lo sumo 35 lugares por el problema interior. ¿Cuánto se puede alcanzar en cada paso si dejamos ocho colores en el intervalo? Separar que una palabra sea compatible con todas las filas interiores y todas las ternas incidentes, que tenga alguna extensión y que se extienda en todas las ubicaciones. Probar la exclusión en el primer tamaño que exceda cada máximo y guardar los testigos para el inferior. Examinar también qué cambia con nueve colores.

## Longitud del patrón común con cinco colores

**H135.** Para cada longitud $m$ entre 1 y 79 se pide una palabra fija de a lo sumo cinco colores que, en cualquier progresión de $m$ posiciones dentro de 79, admita una extensión válida con ocho colores. ¿Es 28 la mayor longitud? Un ejemplo preliminar es `0112032344013412401123203440`. Para 29 y 30, descartar primero las palabras que fallan en alguna ubicación consecutiva. Comprobar todas las restantes en paso dos. Tratar cada tamaño mayor por separado, pues el acortamiento de una palabra por un extremo puede perder ubicaciones. Comparar con el máximo cuando se permite cambiar la palabra en función de la ubicación.

## Extremo exacto para las marcas a distancia cuatro

**H136.** Para el hueco que dejó H129, ¿se puede enumerar el mínimo geométrico de 65 posiciones con 17 marcas de paso cuatro, y luego prolongar por los dos extremos? Medir primero muestras de coste y de tamaño de salida. Si el tramo de 65 no cabe en una ejecución local, probar a simplificar la propagación usando que las marcas son fijas y que quedan menos de 64 posiciones variables. Comparar por nodo y por lista con los dos programas de H129. Una alternativa es una búsqueda directa en el tamaño frontera si se consigue reducir suficientemente el coste. No tomar una estimación por un certificado.

## Separar las restricciones de los lugares fijos

**H137.** Para cualesquiera marcas iniciales ya fijadas y hasta 64 posiciones variables, ¿cuánto se ahorra al eliminar las posiciones fijas antes de la búsqueda? Cada pareja de cifras iguales obliga a los otros dos lugares de la fila a evitar ese color y a distinguirse entre sí. Registrar de antemano los efectos que se activarán al elegir un color en un lugar, y el resto al asignarlo en dos. Comprobar la coincidencia de las clases y medir el tiempo frente a los recorridos de referencia en las mismas plantillas. El objetivo es acelerar las exclusiones certificables de la partida.

## Todos los subtramos de la misma palabra

**H138.** Una palabra útil en todas las ubicaciones de su tamaño puede fallar en un extremo al cortarla. ¿Se puede elegir una única palabra de 28 que también funcione en todas las ubicaciones de cada subtramo consecutivo? Para un paso dado, desplazar las 28 marcas por la recta y tomar su intersección con el intervalo. Un testigo para la intersección respalda todos sus subtramos. Si la intersección utiliza como máximo cuatro colores, aplicar el criterio de H124 previa permutación de nombres o comprobar los testigos directamente.

## Trasladar cualquier progresión de la palabra

**H139.** En H138, ¿se pueden leer las marcas de la palabra de 28 con un paso cualquiera y trasladarlas a una progresión de la misma longitud pero de otro paso en 79? Si se cumple para todos los pasos positivos, por inversión se obtiene también para la lectura en sentido contrario. La misma obstrucción de H135 impediría hacerlo con una palabra más larga. Contrastar todas las combinaciones de ambas progresiones, eliminando subtramos solo después de comprobar su cobertura.

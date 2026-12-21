# ¿Qué aporta mover una cifra sin fallos?

21 de diciembre de 2026. H87, H89 y H97. Control conocido en 53 con seis colores, objetivo en 79 con siete. Todos los conteos de intentos son experimentales. El hallazgo que sobrevive a la comparación de clases es Q.

## Una marca fija o móvil

**H87.** Se tomó [buscar.cpp](../experiments/buscar.cpp) con `-O3 -std=c++20 -DIMPULSO -DFOCO=5 -DCOBERTURA=79 -DRESCATAR=3`. En el prototipo se suprimió la parada al acertar con un octavo color reservado, para medir el mismo número de intentos por posición. Semilla inicial 876421, 5700 intentos de hasta 17 450 movimientos, argumentos restantes `0 17 marca t 2 5`, o `0 17 0 0 2 5` para el control. Se probaron las siete reposiciones, tanto en el mejor estado de cada intento como en cada estado intermedio registrado con hasta tres fallos. La columna de finales cuenta intentos cuyo mejor resultado al reponer deja hasta cuatro fallos.

| Posición | Finales con hasta cuatro | De ellos, uno | De ellos, dos |
|---:|---:|---:|---:|
| Sin marca | 767 | 0 | 6 |
| 2 | 360 | 0 | 5 |
| 3 | 359 | 0 | 1 |
| 5 | 313 | 0 | 2 |
| 7 | 248 | 0 | 3 |
| 10 | 177 | 0 | 0 |
| 11 | 174 | 0 | 1 |
| 14 | 136 | 0 | 1 |
| 17 | 98 | 0 | 2 |
| 23 | 43 | 1 | 0 |
| 27 | 30 | 0 | 1 |
| 40 | 21 | 0 | 0 |

El único final con un fallo recuperó A. Las 95 apariciones intermedias de un fallo con la marca 23 admiten repeticiones. De las 463 283 salidas de hasta cuatro fallos quedaron 51 060 clases de inicio. El recorrido con [cambios y desplazamientos](../experiments/desplazar.cpp) en modo `uno 4 4` visitó 2 381 837 estados. Los recuentos de cero a cuatro fallos fueron 0, 5, 1730, 89 315 y 2 290 787. Las cinco clases de un fallo eran conocidas. La generación duró 218,85 s y el recorrido 15,66 s.

**H89.** En un segundo prototipo, una racha de movimientos sin mejorar corta un intento parcial. Se toma su mejor lista, se repone la eventual marca con un color de coste mínimo eligiendo al azar en empates, se compara con el mejor resultado de todos los tramos del intento y se reinicia desde la lista repuesta con el presupuesto restante de movimientos. Se alternan tramos sin y con marca. El control de reinicio nunca marca. En el modo por fallos se muestrea una incidencia de una posición interior en una fila fallida, con multiplicidad. El modo de bordes elige uniformemente entre 2 y 12 y refleja al azar.

| Variante | Aciertos en 53 | Un fallo en 79 | Dos fallos en 79 |
|---|---:|---:|---:|
| Marcha continua | 130 | 0 | 12 |
| Reinicio sin marca | 130 | 1 | 12 |
| Interior al azar | 113 | 0 | 7 |
| Por fallos | 99 | 0 | 7 |
| Cerca de los bordes | 126 | 1 | 7 |

- En 53, semilla 8954763, 2390 intentos, 12 100 movimientos, corte a los 930. Tiempo conjunto 19,56 s.
- En 79, semilla 8959193, 8730 intentos, 19 100 movimientos, corte a los 1710. Tiempo conjunto 180,71 s.

Se contrastaron 30 intentos sin reinicios con el programa de referencia. De 5545 clases iniciales se alcanzaron 1 918 325 estados con el mismo recorrido y solo cinco clases con un fallo, todas conocidas. No se conserva el prototipo móvil como dependencia de prueba alguna. Estas muestras no dan una estimación fiable de la probabilidad de resolver el caso de 79.

## Posiciones que cumplen todas sus filas

**H97.** Con `-DINTERVALO_GLOBAL=p`, en los múltiplos de $p$ se admiten también posiciones que no participan en ningún fallo, salvo cuando se ha restringido la jugada a una fila fallida. Cambiar una cifra de coste cero no puede disminuir el número de fallos. Sí cambia los empates y las salidas de un mínimo. Se compararon las mismas semillas y límites de movimientos. El periodo 0 de la tabla significa compilar sin la opción. Las demás opciones fueron `-O3 -std=c++20 -DIMPULSO -DFOCO=5 -DCOBERTURA=N` y los argumentos finales `0 17 0 0 2 5`.

La prueba inicial en 53 con semilla 973801, 2184 intentos y 11 360 movimientos dio 110, 104, 116, 107, 130, 119, 112, 96 y 115 aciertos para 0, 1, 2, 4, 8, 16, 32, 64 y 128. Duró 36,84 s. Se reservaron los siguientes resultados para una segunda comparación. Semilla 978842, 6491 intentos de 11 360 en 53 y 11 847 intentos de 19 500 en 79.

| Periodo | Aciertos en 53 | Clases de esos aciertos | Un fallo en 79 | Dos | Tres | Cuatro |
|---|---:|---:|---:|---:|---:|---:|
| 0 | 322 | 67 | 0 | 15 | 250 | 1621 |
| 8 | 364 | 66 | 0 | 14 | 255 | 1659 |
| 16 | 345 | 77 | 1 | 16 | 253 | 1659 |
| 128 | 340 | 65 | 1 | 16 | 199 | 1572 |

**Incidencia.** Los archivos temporales de las dos longitudes usaban los mismos identificadores. Se detectó la mezcla por una aserción. Se repitió 53 con nombres separados (73,33 s). En 79 se conservaron solo sufijos íntegros con semillas consecutivas y se regeneraron los 59, 60, 4843 y 4843 primeros intentos respectivamente (49,96 s para los prefijos). Se verificó el orden de las semillas, sumando `0x9E3779B97F4A7C15` módulo $2^{64}$, y se volvieron a calcular los fallos. Se compararon además arranques y muestras interiores y finales de las ocho variantes con la implementación definitiva. Los tiempos de recuperación no sirven para comparar velocidades.

## La lista Q

Las dos salidas directas de un fallo ya figuraban en el catálogo. Las 7531 salidas de hasta cuatro fallos dieron 7517 clases. Con `uno 4 4` se visitaron 2 355 105 estados en 20,57 s. De cero a cuatro fallos hubo 0, 7, 1708, 87 638 y 2 265 752. Una de las siete clases de un fallo era nueva en el laboratorio.

~~~text
0012301405465223134452563624616005113544024521652331603056546344161201405022162
~~~

Se reproduce directamente con [la semilla y el desplazamiento](../experiments/README.md#movimientos-sin-conflicto). La salida de tres fallos se orienta y renombra tomando la menor por primer uso, se quita la primera cifra y se añade un 3. Se normaliza de nuevo. El fallo $(28,40,52,64)$ tiene colores $4,4,1,4$. Hay 684 filas con tres colores y 316 con cuatro. La inversa falla en $(16,28,40,52)$. Ninguna de ambas pertenece a las [catorce parejas de filas](../proofs/causas.md) porque su paso es 12. Se verificó la identidad de las clases después de renombrar y reflejar, incluidas las 81 anteriores.

Ambos recorridos de cambios unitarios con hasta cinco fallos dan los recuentos 0, 1, 44, 588, 7397 y 84 298, distancia máxima alcanzada 26 respecto del origen y solo Q con un fallo. El contraste duró 4,70 s. Se probaron por separado todas las correcciones de hasta 17 cambios. [Distancia](../experiments/distancia.cpp) examinó 84 038 089 nodos en 16,28 s y [el control](../experiments/contrastar-distancia.cpp) 141 498 553 en 19,60 s. No hay solución en ese radio. La propiedad es invariante al cambiar la orientación o los nombres.

Con Lean 4.37.1 se ejecutó `LEAN_NUM_THREADS=1 lake build Erdos160` desde `lean/`. Las 95 tareas terminaron en 18,49 s con la parte de los pesos ya compilada. [treintaYCuatroNecesarias y obstruccion](../lean/Erdos160/Obstruccion.lean) solo emplean `propext`, `Classical.choice` y `Quot.sound` o subconjuntos de ellos. El argumento requiere que cada obstrucción contenga esas 34 filas, aunque siga abierta la existencia de una obstrucción.

## El hueco 4

Se repitió H97 con `0 17 sin 4 2 5`, semilla 979315, 15 310 intentos de 21 500 movimientos en 79. Duró 184,28 s. Se evaluaron solo las filas que evitan el 4 hasta reponerlo.

| Periodo | Cero fallos | Uno | Dos | Tres | Cuatro |
|---|---:|---:|---:|---:|---:|
| 0 | 0 | 8 | 185 | 1781 | 6391 |
| 8 | 0 | 6 | 211 | 1824 | 6493 |
| 128 | 0 | 6 | 176 | 1843 | 6336 |

Las 6027 clases parciales de hasta tres fallos condujeron a 643 117 estados por cambios de un color sin pasar de tres. Se contrastó que al reponer se vuelvan a evaluar las 30 filas omitidas independientemente del coste previo. Hubo 170 539 reposiciones con hasta cuatro fallos, 169 434 clases. El recorrido posterior dio 1 711 093 estados en 10,52 s. Los dos con un fallo ya eran conocidos. Sigue abierta la unicidad sin prescripciones de [la lista válida sin el 4](../proofs/incidencias.md#rigidez-de-la-lista-sin-el-4).

## La lista R

**H101.** Entre las sustituciones sin veto se eligió en algunos pasos una de coste exactamente una unidad superior al mínimo ponderado. Si ninguna existe se conserva la decisión anterior. Se muestrea sin sesgo entre las candidatas con la regla de sustituir la elegida con probabilidad $1/j$ al ver la candidata $j$. El sorteo se omite al enfocar una fila y si el mínimo alcanza 499, para que el recargo tabú de 500 no genere candidatas. La [variante conservada](../experiments/buscar.cpp) hace el sorteo solo cuando el mínimo es no negativo. Se conserva el impulso de pesos calculado sobre el mínimo original.

Se compararon también un prototipo que sortea independientemente del signo y otro que sortea si el mínimo es negativo. En los dos se conservó una jugada que resolvería el problema. Se usaron `-std=c++20 -O3 -DCOBERTURA=N -DIMPULSO -DFOCO=5` y los argumentos finales `0 17 0 0 2 5`. El valor del desvío se mide en oportunidades por mil. Con semilla 101985, 2980 arranques y hasta 11 050 pasos en 53 se obtuvieron 156 aciertos sin desvío. En 91,63 s se midieron las variantes siguientes.

| Cuándo se sortea | 4 | 14 | 48 | 125 |
|---|---:|---:|---:|---:|
| Ambos signos | 153 | 144 | 135 | 138 |
| Mínimo no negativo | 161 | 130 | 147 | 143 |
| Mínimo negativo | 162 | 146 | 147 | 142 |

Con semilla reservada 1017583 se mantuvo el 4 por mil. En 53 se usaron 9251 arranques de 11 900 cambios, tiempo conjunto de 39,06 s. En 79 fueron 14 780 arranques de 19 500 cambios, 135,30 s en total. Se contrastaron directamente las semillas, longitud, paleta y número de fallos de las salidas. En la versión conservada se repitieron también los primeros 37 intentos, 37 desde la mitad y los últimos 37, tanto con desvío como sin él en las dos longitudes. Las 444 líneas coincidieron exactamente.

| Cuándo se sortea | Aciertos en 53 | Clases de esos aciertos | Un fallo en 79 | Dos | Tres | Cuatro |
|---|---:|---:|---:|---:|---:|---:|
| Nunca | 469 | 75 | 0 | 20 | 297 | 2059 |
| Ambos signos | 459 | 64 | 0 | 22 | 286 | 1980 |
| Mínimo no negativo | 510 | 73 | 1 | 25 | 277 | 2024 |
| Mínimo negativo | 510 | 74 | 1 | 22 | 297 | 2035 |

Hay más aciertos de 53 en las dos últimas variantes y se recuperan menos clases distintas. Los tiempos a igualdad de presupuesto son muy similares. No se concluye una mejora estadística de la probabilidad de resolver 79.

El acierto de un fallo con mínimo no negativo es [R](../proofs/un-fallo.md#un-único-fallo-monocromo). El otro era conocido. La semilla directa es 13864877323147165950 con `-DDESVIO=4`. La cifra 78 se puede cambiar de 0 a 3. Se comprobaron las dos lecturas del fallo monocromo y las 1000 filas restantes con [el control por extremos](../experiments/extremos.mjs) y en [Lean](../lean/Erdos160/Obstruccion.lean). La tabla de 84 clases identifica una lista y su renombrado inverso. En la primera comprobación del par, la segunda palabra canónica había quedado invertida y falló la comparación de su comienzo. Se verificó la misma pareja en orientación común y también se compararon sus formas canónicas.

Se redujeron 9346 listas con hasta cuatro fallos a 9330 clases. Por cambios y desplazamientos `uno 4 4` se alcanzaron 3 105 132 estados, distribuidos en 0, 16, 2282, 113 993 y 2 988 841 en 16,73 s. Solo R y su variante eran nuevas. En la componente por cambios de una posición con hasta cinco fallos, los dos programas coinciden en 0, 2, 119, 2810, 42 139 y 459 467 estados y en la distancia máxima de 21 desde R. Los únicos dos de un fallo son las dos clases indicadas.

En el radio 17 sin límite de fallos intermedios los programas de distancia descartan toda solución. El primero recorrió 139 194 505 y 136 482 355 nodos. El segundo, 200 241 955 y 187 347 487. En conjunto tardaron 54,85 s. La afirmación de distancia es asistida por ordenador. Con Lean 4.37.1, `LEAN_NUM_THREADS=1 lake build Erdos160` terminó sus 97 tareas en 13,79 s aprovechando los módulos ya compilados. `monocroma19`, `treintaYSeisNecesarias` y `obstruccion` usan solo `propext`, `Classical.choice` y `Quot.sound` o subconjuntos de ellos. La deducción de las 36 progresiones utiliza los testigos independientemente de los algoritmos de búsqueda.

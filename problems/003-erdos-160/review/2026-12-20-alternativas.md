# Elegir el cambio que deje más alternativas

20 de diciembre de 2026 · [Buscador](../experiments/buscar.cpp) · [Reproducción](../experiments/README.md#contar-alternativas-al-desempatar)

## Qué cuenta el nuevo criterio

Después de una sustitución hipotética, para cada posición contamos qué colores distintos del actual causarían menos de $b$ fallos en las filas incidentes. Sumamos sobre todas las posiciones. Solo si hay varias sustituciones empatadas en el coste habitual del [buscador de referencia](2026-12-20-saltos.md), elegimos una que maximice esa suma. Los empates restantes se resuelven al azar.

Un color disponible para cambiar una cifra no garantiza que el resto de la lista sea válido. Tampoco tienen por qué poder hacerse dos de esos cambios simultáneamente. La medida sirve para elegir una jugada. Jamás interviene en la validación.

El cálculo rápido aplica las diferencias de coste a una copia de la tabla de opciones, sin modificar la lista. Cada campo tiene espacio para todas las filas que tocan una posición. Se resta $b$ en paralelo después de poner el bit alto de cada campo. No hay préstamo entre campos porque $b$ vale 1 o 2. Se cuentan los bits altos apagados salvo el correspondiente al color que se tendría en la posición.

## Controles

La opción de auditoría vuelve a contar las filas desde sus cuatro colores para cada sustitución hipotética y cada continuación. Se contrastaron dos trayectorias de 202 pasos por longitud y por valor de $b$ con AddressSanitizer y UndefinedBehaviorSanitizer. Coincidieron con el programa optimizado. Se verificaron todas las palabras resultantes por separado sin consultar los costes del buscador.

En el piloto se compararon ambos umbrales, ambos sentidos de la preferencia y la aplicación a todos los empates o solo a uno de cada cuatro en promedio. Se usaron 1080 arranques de 3200 pasos con semilla 750350 para 53 y 850 de 9900 con semilla 750376 para 79. En ambos controles el promedio de errores favoreció maximizar la cantidad de opciones con la preferencia activa en todos los empates. El ensayo definitivo solo mantiene esa dirección, evita las llamadas aleatorias superfluas del piloto y reserva otras semillas. Los recorridos parten de la misma lista por semilla. Al cambiar las decisiones divergen también las secuencias de números aleatorios consumidos.

## Comparación con semillas reservadas

En longitud 53 se utilizaron 8200 semillas con 3200 cambios cada una y en longitud 79, 12 400 semillas con 18 200 cambios cada una. Se paraba al encontrar una solución en 79.

| Longitud | Variante | Promedio de fallos | Cero | Uno | Dos | Tres | Cuatro | Tiempo en s |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 53 | Referencia | 2,47671 | 97 | 606 | 3332 | 3625 | 536 | 10,00 |
| 53 | $b=1$ | 2,29012 | 153 | 813 | 3962 | 3047 | 224 | 13,72 |
| 53 | $b=2$ | 2,29280 | 159 | 799 | 3967 | 3034 | 239 | 13,73 |
| 79 | Referencia | 5,37460 | 0 | 0 | 13 | 238 | 1599 | 100,19 |
| 79 | $b=1$ | 5,18016 | 0 | 1 | 18 | 311 | 2023 | 175,32 |
| 79 | $b=2$ | 5,11234 | 0 | 0 | 31 | 354 | 2292 | 242,85 |

Entre los aciertos de longitud 53 hay respectivamente 45, 50 y 47 clases por renombrado e inversión. Entre las tres series aparecen 72 de las [99 clases verificadas](../proofs/seis.md). En 79, frente a la referencia, la primera variante reduce el número de fallos en 4932 salidas, empata en 4050 y empeora en 3418. En la segunda son 5286, 3864 y 3250. El único acierto de 1000 filas en esta etapa pertenece a las clases conocidas.

**Coste por intento.** Los tiempos de reloj de la tabla incluyen trabajo concurrente, distinto para cada tanda. En una segunda prueba se intercalaron los tres métodos en los seis órdenes posibles. Para el orden de índice $j=0,\ldots,5$ se retomaron $m$ semillas desde el índice $\lfloor (N-m)j/5\rfloor$ (desde cero), con $N$ el tamaño del ensayo y $m=210$ en 53 o $m=90$ en 79. Se obtuvieron las mismas salidas byte a byte. Se midió tiempo de CPU de los procesos hijos, usuario más sistema.

| Longitud | Intentos por método | Referencia | $b=1$ | $b=2$ |
|---:|---:|---:|---:|---:|
| 53 | 1260 | 1,75 s | 2,97 s | 2,94 s |
| 79 | 540 | 6,20 s | 11,47 s | 11,80 s |

En 79 y a igualdad de intentos se llega más veces a tres fallos o menos (251, 330, 385). El coste por intento crece más en esta medición. La proporción de salidas cercanas por segundo no justifica sustituir la referencia. Sí interesa la diversidad de las trayectorias.

## De tres fallos a uno nuevo

La unión en 79 contiene 1, 61, 899 y 5913 clases de uno a cuatro fallos. A partir de esas 6874 clases se agotaron los [cambios unitarios y desplazamientos](../proofs/capas.md) que mantienen a lo sumo cuatro fallos. Se visitaron 2 460 763 clases en 18,96 s, con un máximo de 674 385 retenidas. Hubo 13 con un fallo, 1641 con dos, 88 975 con tres y 2 370 134 con cuatro. Solo una de las trece quedó fuera de las sesenta anteriores. La llamamos K.

Se repitió el recorrido partiendo de K. Aparecieron 14 081 clases y exactamente una de las 6874 iniciales. Procedía del buscador con $b=2$ y semilla `4056691803051417797`. La salida antes de cualquier transformación es

```text
1325133626310046425200455604611253153362205041644034153161534206130520241036452
```

La primera cifra pertenece al fallo de paso 15. Los otros dos tienen paso 16 y 17. El [control de reconstrucción](../experiments/saltos.py) invierte la lista, cambia los nombres de `0123456` a `1654203`, quita la cifra final y antepone un cero. Luego pone un 1 en la posición 2, un 5 en la 20 y un 2 en la 8. Los recuentos de fallos tras el desplazamiento y los tres cambios son 2, 2, 2 y 1.

## ¿Cuánto hay que cambiar para reparar K?

[JavaScript](../experiments/extremos.mjs) confirma la [fila 10, 20, 30, 40 y su reflejo](../proofs/un-fallo.md). Ningún cambio unitario, desplazamiento de un lugar o prolongación a 80 admite un solo fallo partiendo de K. El recorrido con cambios de una posición y hasta cinco fallos en cada paso produjo el mismo resultado en C++ (1,44 s con compilación) y JavaScript (5,00 s). Entre las 139 835 listas hubo una con un fallo, 49 con dos, 957 con tres, 11 834 con cuatro y 126 994 con cinco. La distancia máxima al inicio fue 21. Esta exploración conserva las etiquetas de los colores y no incluye desplazamientos.

Admitiendo cualquier número de fallos intermedios, las dos [búsquedas de correcciones](../proofs/un-fallo.md#cuántas-cifras-habría-que-cambiar-a-la-vez) descartan hasta 17 posiciones. Se visitaron 282 038 665 nodos en 60,66 s y 187 270 237 en 29,42 s, respectivamente. Ambos tiempos incluyen la compilación. El resultado vale también al invertir o cambiar los nombres de una solución.

Lean 4.37.1 verificó [`veintidosNecesarias` y `obstruccion`](../lean/Erdos160/Obstruccion.lean) en 6,86 s, con sus dependencias ya compiladas. Solo se usaron `propext`, `Classical.choice` y `Quot.sound`. La prueba de las 22 filas se refiere a cualquier selección de progresiones que impida siete colores. La existencia de una selección así sigue abierta. Los dos recorridos de correcciones se comprobaron fuera de Lean.

## Anticipar un segundo cambio

21 de diciembre de 2026. Si varios cambios empatan, el [buscador](../experiments/buscar.cpp) puede calcular cuántos fallos sin recargos quedarían tras el primer cambio y la mayor mejora adicional posible en una posición distinta en el instante siguiente. Solo considera mejoras permitidas por el plazo de espera. Se toma cero si no hay ninguna. Si persiste el empate, se cuentan las alternativas de las demás posiciones con menos de dos fallos locales. La segunda sustitución es hipotética. No se fuerza en el paso siguiente.

**Selección y controles.** En 870 inicios de 3200 pasos para 53 y 990 de 9600 para 79, con semillas 781354 y 781380, se probaron variantes que contaban las mejores continuaciones, exigían un segundo cambio, ignoraban la mejora del primero o contaban alternativas solo en las posiciones conflictivas. Se retuvo la combinación que obtenía 23 aciertos en 53 y 16 finales con tres fallos o menos en 79, usando los dos cambios y la cuenta de alternativas. El piloto solo orientó la selección. Los resultados del programa definitivo coincidieron byte por byte con esa variante del piloto. Se cotejaron dos trayectorias de 202 cambios en 53 y 79 con recuento directo, AddressSanitizer y UndefinedBehaviorSanitizer.

**Validación.** En cada tamaño se usó la misma sucesión de semillas en los tres métodos, distinta de la de selección. Se recalculó el número de fallos de cada salida en Python. En los tiempos de reloj del proceso de búsqueda no se incluye compilar ni volver a contar los fallos. [Comandos](../experiments/README.md#anticipación-y-sexta-componente-de-77).

| Longitud | Desempate | Media | 0 | 1 | 2 | 3 | 4 | s |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 53 | Aleatorio | 2,45145 | 80 | 485 | 2548 | 2734 | 349 | 9,01 |
| 53 | Alternativas | 2,28210 | 130 | 572 | 3089 | 2238 | 170 | 14,08 |
| 53 | Anticipación | 2,11210 | 142 | 839 | 3457 | 1706 | 56 | 17,47 |
| 77 | Aleatorio | 4,31367 | 1 | 6 | 182 | 1251 | 3681 | 49,47 |
| 77 | Alternativas | 4,08378 | 0 | 13 | 265 | 1716 | 4164 | 102,97 |
| 77 | Anticipación | 4,00600 | 0 | 13 | 257 | 1852 | 4543 | 104,86 |
| 79 | Aleatorio | 5,37228 | 0 | 0 | 16 | 305 | 2016 | 126,49 |
| 79 | Alternativas | 5,11639 | 0 | 2 | 36 | 453 | 2930 | 274,43 |
| 79 | Anticipación | 5,05025 | 0 | 0 | 29 | 447 | 2982 | 345,13 |

Las columnas 0 a 4 cuentan inicios que terminan con el número indicado de fallos. Para 53 se alcanzaron 35, 47 y 45 clases válidas, 66 en la unión. Para 77 solo hubo un acierto. La semilla `14926312300427425265` del método aleatorio conduce a la [sexta componente](../proofs/interiores77.md#sexta-componente). Para 79 la anticipación mejora el número de fallos frente al aleatorio en 6970 salidas, empata en 5106 y empeora en 3724. El método de alternativas alcanza tres fallos o menos 491 veces frente a 476 con anticipación y 321 sin ninguna de las dos. Por segundo la referencia da más salidas de esa calidad en esta medición. La ejecución que incluye todos los métodos y controles para 79 tardó 768,47 s.

**Reutilización de las listas.** Se cerraron los [cambios unitarios y desplazamientos](../proofs/capas.md) desde las salidas normalizadas con como máximo tres fallos en 77 y cuatro en 79. Se permite continuar desde un acierto en 77. Los recorridos se repitieron comparando los resultados byte por byte tras introducir la opción de 77 en el programa común.

| Longitud | Inicio | 0 | 1 | 2 | 3 | 4 | Total | Máximo en memoria |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 77 | 5553 | 2 | 1183 | 84 775 | 2 717 214 | | 2 803 174 | 586 808 |
| 79 | 9201 | 0 | 15 | 2461 | 118 136 | 3 005 482 | 3 126 094 | 886 884 |

En 77 aparecen exactamente los dos ejemplos de la sexta componente. Las quince clases de 79 con un solo fallo están entre las 61 anteriores. La segunda ejecución de cada cierre duró 20,87 y 22,88 s. También se reprodujeron las tres semillas de [I, J y K](../experiments/saltos.py).

## Desempatar por frecuencias

21 de diciembre de 2026. Si el color actual tiene tamaño $a$ y el nuevo tiene tamaño $b$, la suma de cuadrados cambia en $2(b-a+1)$. Se compararon el criterio aleatorio y seis maneras de desempatar. En el [piloto](../experiments/README.md#desempates-por-frecuencias) para 53, maximizar $b-a+1$ dio 38 aciertos y minimizar $a$ dio 31, frente a 24 del control. En 79 dieron 16 y 14 finales de hasta tres fallos, frente a nueve del control. Se conservaron ambas variantes y la dirección contraria en 53 y 79. Se usaron semillas distintas en la comparación posterior.

| Longitud | Preferencia | Media de fallos | 0 | 1 | 2 | 3 | 4 | Segundos de reloj |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 53 | Aleatoria | 2,46735 | 90 | 507 | 2785 | 2975 | 439 | 8,30 |
| 53 | Equilibrar | 2,51647 | 76 | 458 | 2669 | 3079 | 511 | 7,99 |
| 53 | Desequilibrar | 2,40721 | 84 | 540 | 3018 | 2839 | 319 | 7,92 |
| 53 | Origen pequeño | 2,41897 | 108 | 577 | 2850 | 2890 | 373 | 7,94 |
| 77 | Aleatoria | 4,29813 | 1 | 18 | 383 | 2745 | 8304 | 113,99 |
| 77 | Desequilibrar | 4,24576 | 0 | 20 | 389 | 2925 | 8696 | 149,03 |
| 77 | Origen pequeño | 4,25793 | 0 | 23 | 432 | 2899 | 8429 | 151,54 |
| 79 | Aleatoria | 5,37268 | 0 | 1 | 27 | 466 | 3092 | 230,40 |
| 79 | Equilibrar | 5,44049 | 0 | 0 | 25 | 418 | 2769 | 276,08 |
| 79 | Desequilibrar | 5,31443 | 0 | 1 | 25 | 481 | 3384 | 253,79 |
| 79 | Origen pequeño | 5,32581 | 0 | 0 | 27 | 471 | 3326 | 268,70 |

En 53 las clases válidas distintas fueron 42, 31, 33 y 33. Al usar 79, desequilibrar produjo 507 finales de hasta tres fallos y la referencia 494, unos 2,00 y 2,14 por segundo. Con estas semillas y tiempos no hay motivo para cambiar la preferencia predeterminada. Se recalculó cada resultado por comienzo y paso y se contrastaron los contadores por color durante los recorridos. Al integrar el código se compararon las primeras 23 salidas de cada método retenido con las del prototipo.

| Longitud | Inicio | 0 | 1 | 2 | 3 | 4 | Total | Máximo guardado |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 77 | 9828 | 10 | 2410 | 145 219 | 4 207 163 | | 4 354 802 | 985 601 |
| 79 | 14 482 | 0 | 8 | 2824 | 147 451 | 3 833 197 | 3 983 480 | 1 131 109 |

Se usaron los mismos movimientos y umbrales de la comparación anterior. Los dos cierres duraron 32,69 y 29,90 s. Las diez particiones de 77 ya se conocían. Sus ampliaciones válidas en ambos extremos dan las cuatro clases de 78 y ninguna de 79. Las ocho listas de 79 con un fallo ya figuraban entre las 61 anteriores.

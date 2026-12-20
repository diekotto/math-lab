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

# Cuarenta y ocho formas con un fallo

**Actualización.** Se encontraron después [doce clases más](un-fallo.md#doce-variantes-adicionales) con dos fallos posibles de pasos 4 y 11, salvo inversión. Aquí se conserva el cálculo de las primeras 48.

**Pregunta.** ¿Cuántas listas distintas hay detrás de las [ocho filas fallidas iniciales, salvo inversión](un-fallo.md)? La respuesta en todo el espacio es desconocida. Dentro de las componentes descritas aquí hay exactamente 48 particiones salvo inversión y cambio de nombres, o 96 si solo se permite renombrar. La siguiente tabla da una forma de contar sin confundir la progresión con la lista.

| Fila, en uno de los dos sentidos | Patrón | Formas |
|---|---|---:|
| 2, 27, 52, 77 | 0111 | 2 |
| 12, 30, 48, 66 | 0010 | 2 |
| 14, 31, 48, 65 | 0111 | 2 |
| 16, 17, 18, 19 | 0010 | 14 |
| 19, 26, 33, 40 | 0010 | 6 |
| 21, 23, 25, 27 | 0010 | 10 |
| 31, 32, 33, 34 | 0110 | 2 |
| 32, 33, 34, 35 | 0100 | 9 |
| 32, 33, 34, 35 | 0110 | 1 |

Los nombres 0 y 1 se asignan por orden de aparición **dentro de la fila**. La fila tiene siempre su primera posición más cerca del extremo izquierdo que su última del derecho. Por eso cada clase tiene dos lecturas distintas aunque permitamos renombrar. En particular, las últimas dos líneas comparten la misma fila. La última es la restricción a los primeros 79 puntos del [ejemplo de 80](ochenta.md#una-sola-fila-fallida). La penúltima incluye D.

## Qué se ha recorrido

Consideramos todas las listas de 79 con colores de 0 a 6 y como máximo cinco fallos. Dos listas se unen si difieren en una sola cifra. Podemos renombrar e invertir conjuntamente todo un recorrido. Tomamos como inicios las [113 finalistas](../experiments/finalistas.txt), las 878 [listas de uno o dos fallos](tramos.md#partir-de-listas-con-errores) y [A a H](un-fallo.md). Quedan 889 inicios salvo equivalencias. La selección por conjuntos de fallos había dejado fuera a C y D. La componente de C se había alcanzado desde otra lista. Añadir D aporta las nueve formas de la penúltima línea.

Los recorridos [por capas](../experiments/componente.cpp) y [por listas completas](../experiments/caminos.mjs) aplican el [argumento de caminos](un-fallo.md#cambiar-una-posición-cada-vez). La memoria se usa para saltar inicios en componentes ya agotadas. Durante cada recorrido se distinguen todas las listas, incluidas las equivalentes por simetrías. Una vez agotado, se guardan las clases canónicas de hasta dos fallos para reconocer los inicios cubiertos.

| Fallos | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| Visitas | 0 | 50 | 6016 | 174 840 | 3 409 589 | 52 404 889 |

Se agotaron 435 recorridos y se omitieron 454. La suma de visitas es 55 995 384. En nueve recorridos apareció una lista de un fallo. Al normalizar las 50 se obtienen las [48 formas](../experiments/variantes79.txt) de la tabla. El argumento sobre los ceros exige agotar las componentes. Para afirmar que existen al menos 48 formas basta verificar las 48 listas directamente.

## Mantener un solo fallo

La [comprobación directa](../experiments/vecinas.py) prueba, para cada una de las 48, las 474 sustituciones de una cifra y los 14 desplazamientos que quitan un extremo y añaden una cifra por el otro. Se consideran ambas lecturas en los desplazamientos. Se rechazan todas las salidas que tengan más de un fallo. Todas las demás vuelven a pertenecer a las 48. Por inducción vale lo mismo para cualquier sucesión de estas dos operaciones que nunca exceda un fallo.

En el grafo que solo usa las sustituciones hay 64 aristas y diez componentes de tamaños $1,1,1,2,2,2,6,9,10,14$. Si en lugar de quitar una cifra se conserva toda la lista, solo se puede llegar a una forma de 80 con un fallo. Sus dos recortes de 79 están en la tabla. Ninguna de sus 14 extensiones llega a 81 con un solo fallo.

## Reparaciones simultáneas

**Cualquier solución de siete colores difiere en al menos 18 posiciones de cada una de las 48 listas**, incluso permitiendo la inversión y el cambio de nombres. Se comprueba con las dos [ramificaciones por conflicto](un-fallo.md#cuántas-cifras-habría-que-cambiar-a-la-vez) de radio 17. Las ocho listas iniciales ya se habían excluido. Para las cuarenta restantes, en su escritura canónica, el primer programa agotó 5 533 897 180 nodos y el segundo 6 404 619 142. Los dos dieron cero soluciones. Los controles que recuperan listas tras dañarlas y la prueba de cobertura son los mismos que para las ocho iniciales. Esta conclusión no depende de que hayamos encontrado todas las formas de una componente.

[Reproducción](../experiments/README.md#variantes-de-un-fallo). Los resultados de enumeración dependen del código y de los inicios indicados. No hay una prueba de que estas 48 sean todas las formas de un fallo en 79 ni de que el intervalo necesite ocho colores.

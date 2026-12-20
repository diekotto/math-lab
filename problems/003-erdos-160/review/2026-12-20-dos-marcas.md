# Contraste de las dos marcas

20 de diciembre de 2026 · [Argumento](../proofs/dos-marcas.md) · [Reproducción](../experiments/README.md#un-color-con-dos-apariciones)

## Riesgos de la reducción

**¿Podría faltar el color o haber una sola copia?** Se usan [las dos apariciones en todos los tramos de 59](../proofs/ausencias.md) dentro de cualquier lista de longitud al menos 60. Fijada la longitud 79, se comprobaron las $\binom{39}{2}=741$ parejas de posiciones de la intersección, antes de identificar inversas. Cada pareja orientada con margen largo a la izquierda cabe en su recorte. En los empates también funciona.

**¿Y si elegir un bloque elimina la solución?** En cada recorte el bloque de once evita la marca fija y todas las posiciones de la segunda. El segundo programa genera las 82 101 particiones orientadas de once y comprueba la igualdad con la lista de entrada. Las dos orientaciones se mantienen durante la enumeración. El nombre 6 se distingue de los otros seis al reducir por renombrado.

**¿Puede una segunda marca quedar fuera de las ramas probadas?** En las posiciones indicadas con `?` se permiten inicialmente los siete colores. En cuanto se asigna la segunda marca se suprime de los demás dominios. Al llegar a una hoja se descarta la lista si falta la segunda. Se comparó cada buscador en cuatro plantillas de nueve cifras con las posibilidades obtenidas eligiendo primero dónde va la segunda marca y después las siete cifras en tres colores, sin poda. Cada control incluye el número y la igualdad de los conjuntos de particiones.

## Dos recorridos

El [primero](../experiments/desigualdades.cpp) genera las filas por comienzo y paso, y mantiene desigualdades forzadas. El [segundo](../experiments/auditar.cpp) las genera por extremos y usa la cantidad de colores distintos aún posible después de asignar una posición. El controlador y las plantillas son comunes. Las posiciones de inicio de los bloques se cuentan desde 1.

| Distancia | Bloque 1 | Nodos 1 | Bloque 2 | Nodos 2 | Listas |
|---|---:|---:|---:|---:|---:|
| 1 a 8 | 12 | 1 970 249 396 | 14 | 4 778 643 601 | 48 501 |
| 9 a 18 | 13 | 2 279 951 946 | 11 | 5 229 379 691 | 127 |
| 19 a 26 | 16 | 3 358 609 505 | 14 | 6 967 518 821 | 0 |
| 27 a 38 | 29 | 1 792 037 745 | 27 | 4 003 767 674 | 0 |

Los tiempos de reloj fueron 1134,34 s con tres procesos y 1453,71 s con cuatro, respectivamente. El segundo contraste vuelve a ejecutar el primero sobre los bloques originales de las listas obtenidas, compara todas las palabras tras normalizar y exige además la huella de la salida completa del primer cálculo. Esto protege frente a descartar por error un bloque que el segundo no hubiera encontrado. Cada lista pasa también una lectura directa de todas las progresiones.

Huellas SHA-256 de las listas ordenadas, renombrando por primer uso salvo el 6 y terminando cada línea en LF.

- 1 a 8 · `5908053a3cae63a3a0c8beb50b76c3412d330b2d711b970b889afde1da88bf32`
- 9 a 18 · `a6def2e854f1717186ff5a456f6d739eb7a5751929674a80f5bca16986e179b0`

Las ampliaciones sin reutilizar el 6 coinciden en cada recuento. Un procedimiento cuenta colores en las filas nuevas y el otro cuenta las parejas de posiciones iguales. Si se permite repetir el 6 se compararon los conjuntos completos desde el recorte hasta la última longitud alcanzable. Un procedimiento crece por capas y el otro coloca primero la parte izquierda y luego la derecha. La comparación adicional tardó 10,62 s y se comprobaron directamente las seis listas máximas.

## Dependencias formales

[DosMarcas](../lean/Erdos160/DosMarcas.lean) compila y las dos inspecciones de axiomas solo muestran `propext`, `Classical.choice` y `Quot.sound`. Los teoremas reciben explícitamente la cobertura de 60 con hueco, la de 59 con marca aislada y las cuatro exclusiones de recortes. Estas últimas incluyen las ampliaciones sin reutilizar el 6, incluso cuando hay cifras por ambos lados. No se suponen comprobadas en Lean. Las ampliaciones libres hasta 66 y 63 son independientes del argumento formal.

## Los cinco recortes adicionales para 73

Se repitieron los controles pequeños. Se comprobó que la unión de las nueve plantillas tras orientar el margen izquierdo alcanza las 990 parejas en las posiciones de 15 a 59. Los dos recortes de once usados para cada rango pueden diferir. El bloque inicial nunca contiene un lugar reservado a la marca.

| Distancia | Bloque 1 | Nodos 1 | Bloque 2 | Nodos 2 | Listas |
|---|---:|---:|---:|---:|---:|
| 1 a 14 | 19 a 29 | 693 710 368 | 22 a 32 | 1 876 299 690 | 0 |
| 4 a 8 | 14 a 24 | 2 356 452 218 | 12 a 22 | 5 019 644 059 | 164 |
| 14 a 24 | 11 a 21 | 3 491 104 988 | 13 a 23 | 7 618 257 249 | 2 |
| 22 a 32 | 27 a 37 | 3 902 317 992 | 25 a 35 | 8 853 869 200 | 0 |
| 34 a 44 | 23 a 33 | 841 825 141 | 26 a 36 | 1 979 460 237 | 0 |

El primer recorrido tardó 1082,61 s de reloj con cuatro procesos. El segundo tardó 1429,69 s con cinco. Se cotejaron los conjuntos completos no vacíos tras normalizar los seis nombres sin alterar el 6. Sus huellas SHA-256 fueron

- 4 a 8 · `16f9cc8530a4cde78ca6fc91718549d1dd6481b3fe04d5c4efb2ba7d0d12610e`
- 14 a 24 · `0899ee9e71961335ff25dd2521c44110d670dc197db3841b27cc398b733d9e7b`

Las ampliaciones sin reutilizar el 6 coinciden en la [tabla de 73](../proofs/dos-marcas.md#de-79-a-73). Al volver a permitirlo, dos recorridos coincidieron en todas las clases hasta longitudes 64 y 63. También se repitió la prueba de ampliación libre de los cuatro recortes anteriores. En el [control válido de 78](../experiments/casos.json) se cuentan al menos ocho apariciones de cada nombre en cada tramo de 73. Por tanto el tres demostrado no pretende ser óptimo.

Se compiló [DosMarcas](../lean/Erdos160/DosMarcas.lean) con las tres inspecciones de axiomas. Solo aparecen `propext`, `Classical.choice` y `Quot.sound`. Además de las hipótesis de `tresEn79`, la afirmación para 73 exige las cinco exclusiones de `Recortes73`. El argumento aritmético está en Lean. Las dos enumeraciones se han hecho fuera de él.

## Las ocho plantillas para 71

21 de diciembre de 2026. La [reducción a 14 parejas](../proofs/dos-marcas.md#de-73-a-71) se comprobó recorriendo los pares de 19 a 53 con suma al menos 72. De los 306, las nueve plantillas anteriores dejan solo las 14 parejas indicadas. En particular para (44, 53) hay que quitar la primera posición. Se cotejaron los parámetros de las 17 plantillas entre Python y Lean, incluidos los tamaños a los que se vacía cada familia. En la lista de 78 el mínimo en un tramo de 71 es ocho.

Cada algoritmo probó las 82 101 opciones iniciales de un bloque de once por plantilla. Se eligieron bloques diferentes para los dos algoritmos. La columna de nodos indica trabajo del recorrido y las posiciones de los bloques son inclusivas. No hubo listas completas en ninguna de las ocho plantillas de uno ni de otro.

| Distancia | Bloque inicial de desigualdades | Nodos | Bloque inicial de auditoría | Nodos |
|---|---:|---:|---:|---:|
| 32 a 33 | 26 a 36 | 764 667 536 | 29 a 39 | 1 437 698 343 |
| 26 | 26 a 36 | 1 089 612 674 | 29 a 39 | 2 063 494 991 |
| 20 a 21 | 28 a 38 | 2 726 533 135 | 30 a 40 | 5 692 306 332 |
| 18 | 30 a 40 | 1 911 470 927 | 33 a 43 | 4 332 829 981 |
| 12 a 13 | 15 a 25 | 2 349 467 703 | 18 a 28 | 7 199 425 713 |
| 8 | 15 a 25 | 1 681 555 290 | 18 a 28 | 4 832 684 075 |
| 2 a 3 | 16 a 26 | 1 955 498 190 | 19 a 29 | 6 477 150 287 |
| 9 a 10 | 21 a 31 | 658 161 257 | 24 a 34 | 1 613 559 397 |

[Órdenes de reproducción](../experiments/README.md#las-ocho-plantillas-para-71). La primera ejecución terminó en 895,84 s con siete procesos y 13 136 966 712 nodos. La segunda en 1528,67 s con ocho y 33 649 149 119 nodos. Se mantuvo el corte de 1700 s de reloj por ejecución. Se pasó también el control pequeño de `dos-marcas.py`.

[Lean](../lean/Erdos160/DosMarcas.lean) comprueba la cobertura y la deducción para cualquier color y cualquier tramo de 71. `#print axioms tresEn71` da solo `propext`, `Classical.choice` y `Quot.sound`. Sus premisas explícitas son el [catálogo de 65](../proofs/solitarias.md), las cuatro exclusiones de 79, las cinco de 73 y las ocho de 71. La formalización deja esas enumeraciones fuera del núcleo. El límite de 71 podría mejorarse.

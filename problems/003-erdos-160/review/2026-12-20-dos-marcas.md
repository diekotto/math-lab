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

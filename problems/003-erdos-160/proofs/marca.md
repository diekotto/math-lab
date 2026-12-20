# Un color que aparece una vez en un tramo

Consideramos listas válidas de siete colores. Se permiten menos de siete. En cada progresión de cuatro términos tiene que haber al menos tres colores. Las posiciones se numeran desde 1. Al contar clases se identifican cambios de nombre e inversión.

**Resultado asistido por ordenador.** Supongamos que en un tramo de 53 posiciones el color de la posición **36** del tramo no se repite en él. Se puede usar ese color tantas veces como se quiera fuera del tramo. La longitud máxima de la lista completa es **65**, con tres clases. La misma conclusión vale para la posición **18** por inversión.

```text
01023425216603013465634010425510503631164364346501044156350306632
01023452516603013462634010452210203631164364346201044126320306635
01223134124566353426162162551213435440635361242615313225040614350
```

En las dos primeras se empieza a contar en la posición 11 y se mira la posición relativa 18. Los colores 2 y 5, respectivamente, solo aparecen una vez en ese tramo. En la tercera se empieza en 3 y se mira la posición relativa 36. El color es 0. Cada palabra pasa sus 672 filas. Ninguna admite una cifra a izquierda o derecha.

La [clasificación posterior](ausencias.md) resuelve por separado el caso de un solo uso en la lista completa y mejora la condición para 79.

## Consecuencia en 79

**En todo intervalo de 70 posiciones aparecen al menos dos veces cada uno de los siete colores.** En particular se exige esto en los diez intervalos de 70 posiciones de una posible solución de 79.

En efecto, por la [clasificación anterior](seis.md) todo tramo de 53 posiciones dentro de una lista de longitud al menos 59 contiene los siete colores. Consideremos las primeras y las últimas 53 posiciones del intervalo de 70. Si un color aparece solo una vez, su índice $i$ en el intervalo tiene que estar en la intersección, de 18 a 53.

- Para $18\le i\le35$ tomamos las 17 posiciones anteriores, la posición $i$ y las 35 posteriores. La aparición ocupa el lugar 18 en esas 53 posiciones.
- Para $36\le i\le53$ tomamos las 35 anteriores, la posición $i$ y las 17 posteriores. Ocupa el lugar 36.

Ambos casos contradicen el límite de 65. Esto da una condición necesaria. No se presupone que una solución de 79 exista.

## Cómo se obtiene el máximo

Por inversión se puede exigir la aparición aislada en 36. Le damos el nombre 6. En las otras 52 posiciones solo se admiten los colores 0 a 5. En una fila que pasa por 36 las otras tres posiciones deben usar al menos dos colores. Esta última condición distingue el problema de borrar una posición.

El [primer programa](../experiments/desigualdades.cpp) fija uno de los 82 101 patrones de longitud 11 con seis colores en los lugares 15 a 25. Se conservan los dos sentidos porque invertir el intervalo movería la marca. Se propagan las exclusiones y desigualdades forzadas por parejas de igual color. El [segundo programa](../experiments/auditar.cpp) fija inicialmente solo la posición 36. Cuenta los colores y huecos en cada fila construida por sus extremos. Ambos conservan la simetría de los nombres ordinarios que aún no se han usado. El nombre 6 está fijado desde el principio. Se aplican las [justificaciones de la clasificación de seis colores](seis.md#clasificar-las-listas-de-53).

Desde cada partición válida, probamos los siete colores a izquierda y derecha. Quitar cualquier extremo fuera del tramo conserva la validez y el tramo elegido, así que las ampliaciones en ambos sentidos agotan todas las posibilidades. Un segundo procedimiento añade primero todas las cifras de la izquierda y después las de la derecha. Conserva todas las clases por la misma propiedad de las restricciones.

| Longitud | 53 | 54 | 55 | 56 | 57 | 58 | 59 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Clases | 57 682 | 82 807 | 69 052 | 33 978 | 21 282 | 7800 | 2600 |

| Longitud | 60 | 61 | 62 | 63 | 64 | 65 | 66 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Clases | 1003 | 185 | 58 | 28 | 21 | 3 | 0 |

## Qué comprueba Lean

[Marca.lean](../lean/Erdos160/Marca.lean) comprueba la tercera construcción de 65 directamente. La imposibilidad en 66 entra como premisa explícita `SinMarca66`. La demostración recorta un intervalo de 66 que siga conteniendo el tramo dado. La conclusión sobre 70 utiliza además `Exhaustiva datos`, la exhaustividad en seis colores. [Controles y alcance](../review/2026-12-20-marca.md).

# Cuántas progresiones necesita una obstrucción en cada posición

**Pregunta.** Si exigimos todas las filas que evitan una posición $t$, ¿podemos añadir además cualquier fila que pase por $t$? La [prueba de las omisiones](omisiones.md) permite quitar todas las filas por $t$. Aquí conservamos algunas.

Sea $F(w)$ el conjunto de progresiones que incumple una lista $w$. Para cada $t$ se han elegido $b_t$ listas cuyos conjuntos de fallos son disjuntos dos a dos y consisten únicamente en filas que contienen $t$. Escribimos $U_t$ para la unión de sus fallos.

**Proposición.** Toda familia de progresiones $R$ de las 79 posiciones que impida los siete colores debe satisfacer

$$|R\cap U_t|\ge b_t\qquad (1\le t\le79).$$

**Prueba.** Para descartar una lista concreta, $R$ debe contener alguna de sus filas fallidas. Ninguna de las filas de $U_t$ descarta dos listas del grupo elegido para $t$. Por tanto hacen falta al menos $b_t$ filas de ese conjunto. Invertir todos los índices prueba la misma cota para $80-t$.

| Posiciones | Cotas $b_t$ en orden creciente de posición |
|---|---|
| 1 a 10 | 5, 4, 3, 1, 3, 3, 4, 1, 1, 2 |
| 11 a 20 | 4, 7, 6, 5, 8, 10, 7, 9, 12, 12 |
| 21 a 30 | 13, 8, 14, 8, 12, 13, 14, 15, 9, 12 |
| 31 a 40 | 14, 13, 12, 8, 7, 7, 11, 12, 9, 8 |

**Ejemplo.** De las 64 filas que contienen el 28, el grupo certificado utiliza 39. Las 15 listas tienen $1,2,2,2,2,2,2,2,2,3,3,3,4,4,5$ fallos. Podemos exigir las 962 filas ajenas a $U_{28}$ y **cualesquiera 14** de las 39 restantes. El mismo argumento funciona en el 52. Esto permite 976 filas bajo esa condición. La [garantía de 451](subfamilias.md) se aplica sin condiciones sobre las filas seleccionadas.

**Límite.** Para 73 posiciones se obtiene $b_t\ge2$. Para $4,8,9,71,72,76$ la tabla solo da uno. Una cota de uno no afirma que exista una obstrucción con una única fila por el punto.

## Conservar tres filas incidentes

**Mejora.** Para 73 posiciones podemos exigir todas las filas que evitan $t$ y **tres filas cualesquiera** que lo contienen. Para las otras seis posiciones vale la misma garantía si se deja fuera una fila concreta por punto.

| Punto | Fila que queda fuera de la garantía |
|---:|---|
| 4 | 3, 4, 5, 6 |
| 8 | 3, 8, 13, 18 |
| 9 | 5, 9, 13, 17 |
| 71 | 63, 67, 71, 75 |
| 72 | 62, 67, 72, 77 |
| 76 | 74, 75, 76, 77 |

**Prueba.** En cada lista del grupo de $t$ reemplazamos el color de ese punto por un octavo color que no aparece en ninguna otra posición. Toda fila ajena a $t$ conserva sus colores. Una fila por $t$ falla exactamente cuando los otros tres puntos ya tienen el mismo color. En 73 grupos encontramos al menos una lista marcada sin fallos. Para los otros seis hay una lista marcada que falla únicamente en la fila de la tabla.

Tomamos esa lista. Cada fila permitida que pasa por $t$ tiene, en las otras tres posiciones, tres o dos colores. Si tiene tres, se puede reponer $t$ con cualquiera de los siete colores iniciales. Si tiene dos, basta evitar esos dos. Tres filas prohíben a lo sumo seis colores, así que queda uno disponible. Esta elección da una lista de siete colores para toda la familia solicitada.

En particular, en las 73 posiciones toda obstrucción necesitaría al menos $\max(4,b_t)$ filas incidentes. La tabla de seis excepciones describe lo que aún no cubre esta prueba. No prueba que esas seis filas sean necesarias para toda obstrucción.

**Comprobación independiente de la selección.** En [incidencias.txt](../experiments/incidencias.txt) cada línea da el punto y las 79 cifras. [`node experiments/incidencias.mjs`](../experiments/incidencias.mjs) lee los 326 registros y comprueba 644 casos al incluir las inversiones hasta el centro. Recorre directamente las filas, verifica la incidencia y rechaza cualquier repetición de una fila fallida dentro de un mismo grupo. No se presupone que los grupos sean máximos. La tabla es un certificado directo fuera de Lean. La idea de conjuntos de fallos disjuntos se usó en [iis:2612.00643v2, teorema 2](https://isitsolved.com/journal/1b6f1e069371) para los puntos 27 y 52 del intervalo de 78.

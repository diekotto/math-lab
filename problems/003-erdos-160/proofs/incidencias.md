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

**Límite.** Para 73 posiciones se obtiene $b_t\ge2$. Para $4,8,9,71,72,76$ la tabla solo da uno. La pregunta sigue abierta para ellas. Una cota de uno no afirma que exista una obstrucción con una única fila por el punto.

**Comprobación independiente de la selección.** En [incidencias.txt](../experiments/incidencias.txt) cada línea da el punto y las 79 cifras. [`node experiments/incidencias.mjs`](../experiments/incidencias.mjs) lee los 326 registros y comprueba 644 casos al incluir las inversiones hasta el centro. Recorre directamente las filas, verifica la incidencia y rechaza cualquier repetición de una fila fallida dentro de un mismo grupo. No se presupone que los grupos sean máximos. La tabla es un certificado directo fuera de Lean. La idea de conjuntos de fallos disjuntos se usó en [iis:2612.00643v2, teorema 2](https://isitsolved.com/journal/1b6f1e069371) para los puntos 27 y 52 del intervalo de 78.

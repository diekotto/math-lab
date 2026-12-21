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

## Grados mínimos por un punto

Una **obstrucción** es una elección de filas para la que no hay coloración de las 79 posiciones con siete colores. Su grado en $t$ es el número de filas distintas elegidas que contienen $t$. Las siguientes cotas mejoran el criterio de disjunción. Para la otra mitad se usa $k_{80-t}=k_t$.

**Teorema asistido por ordenador.** Toda obstrucción tiene grado en $t$ al menos $k_t$, con los valores siguientes en el orden de las posiciones.

| Posiciones | 1.ª | 2.ª | 3.ª | 4.ª | 5.ª | 6.ª | 7.ª | 8.ª | 9.ª | 10.ª |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 a 10 | 5 | 5 | 6 | 1 | 5 | 6 | 5 | 7 | 6 | 8 |
| 11 a 20 | 6 | 10 | 12 | 13 | 11 | 17 | 13 | 16 | 18 | 17 |
| 21 a 30 | 19 | 18 | 22 | 21 | 23 | 24 | 26 | 23 | 21 | 22 |
| 31 a 40 | 23 | 22 | 22 | 22 | 22 | 22 | 22 | 21 | 22 | 23 |

En particular, en **77 de los 79 puntos** se pueden exigir todas las filas que evitan el punto y cuatro cualesquiera de las que lo contienen. Para 4 y 76 la tabla solo prueba la posibilidad de exigir todas las filas que los evitan.

**Demostración.** En el bloque $t$ del [certificado](../experiments/grados.txt) cada palabra tiene el punto $t$ vacío. Todas las filas que lo evitan ya usan tres colores o más. Rellenamos el hueco de cada palabra de las siete maneras. Para cada resultado $w$ anotamos $F(w)$, que es un subconjunto de las filas que contienen $t$. Mantenemos un representante de cada conjunto mínimo por inclusión. Si $A\subseteq B$, tocar $A$ ya obliga a tocar $B$.

Llamemos $\mathcal F$ a la familia de esos conjuntos mínimos. Una transversal de $\mathcal F$ es una elección de filas que toca todos sus miembros. Cualquier obstrucción debe incluir una transversal entre sus filas por $t$. Para descartar transversales de tamaño inferior a $k_t$ se aplica la equivalencia siguiente. Para $A\in\mathcal F$ y $r\ge1$,

$$\tau(\mathcal F)\le r\quad\Longleftrightarrow\quad
\exists f\in A,\quad \tau(\{B\in\mathcal F:f\notin B\})\le r-1,$$

donde $\tau$ es el tamaño mínimo de una transversal. En un sentido se toma una fila que toque $A$ y en el otro se añade la fila elegida. Una familia vacía necesita cero filas. Si quedan conjuntos y no quedan elecciones, la respuesta es negativa. Si ya hay más de $r$ conjuntos disjuntos, se puede detener la rama, pues hacen falta filas distintas para tocarlos.

La [comprobación en Python](../experiments/grados.py) da respuesta negativa para $r=k_t-1$ en los 40 bloques. Una [segunda en JavaScript](../experiments/grados.mjs) separa las alternativas de incluir o excluir una fila hasta agotar los casos. Ambos lectores comprueban además una transversal de tamaño $k_t$ en la cabecera de cada bloque. Esto establece el umbral exacto **para las palabras de ese bloque**. Una transversal del bloque podría admitir otra palabra ajena a él. No se afirma que exista una obstrucción ni que tenga esos grados.

### Caso de 27 y 53

En 27 inciden 64 de las 1001 filas. Las 133 palabras parciales dan 931 palabras completas al rellenar el hueco. Hay 345 conjuntos mínimos de fallos. La transversal más pequeña tiene 26 filas. De este modo se pueden exigir las **937 filas que evitan el 27 y cualesquiera 25 de las otras 64**. Se obtiene una lista que satisface las 962 a la vez. La elección de la lista puede depender de esas 25 filas.

Hay una mejora incluso respecto a la mejor selección de conjuntos disjuntos que se encontró para este punto, con 21 en la muestra ampliada. El [resultado para 554](ternas.md) permite elegir filas sin restricción de incidencia. La presente garantía de 962 sí requiere esa restricción. [Reproducción y límites](../review/2026-12-21-grados.md).

## Rigidez de la lista sin el 4

Sea $S=[79]\setminus\{4\}$ y consideremos esta partición $w$ de $S$. El punto indica la posición omitida.

```text
502.223604014616551304314453522063621201606445352243132556260130341165065432010
```

Las 971 filas enteramente contenidas en $S$ son válidas. Las posiciones 3, 5 y 6 tienen el mismo color. Por eso la fila $(3,4,5,6)$ impide completar la lista **incluso con un color nuevo**.

**Resultado asistido por ordenador.** Escojamos dos clases distintas de $w$. Si una coloración válida de $S$ con siete colores conserva esas clases salvo en dos posiciones en total como máximo, coincide con $w$ salvo renombrado. Conservar significa aquí que cada punto prescrito de la primera clase recibe un color fijo y cada punto prescrito de la segunda otro color fijo distinto. No se restringe dónde más se pueden utilizar esos dos colores.

**Justificación.** Los tamaños de las clases, en orden de 0 a 6, son $12,11,12,11,10,11,11$. Para la pareja $i,j$ y tamaños $n_i,n_j$ hay $\binom{n_i+n_j}{2}$ formas de dejar dos puntos libres. Sumando para $i<j$ hay 4988 casos. Si la lista conserva más posiciones basta soltar dos arbitrarias que incluyan las excepciones. Podemos llamar 0 y 1 a los colores prescritos. [Dos enumeraciones](../review/2026-12-21-grados.md#la-lista-sin-el-4) dan exactamente la partición mostrada en cada uno de los 4988 casos. El cotejo renombra colores, sin invertir el intervalo.

**Consecuencia para $S$.** Cualquier otra partición válida en siete colores difiere de $w$ en al menos 13 posiciones, cualquiera que sea el renombrado. En efecto, si $e_i$ cuenta las diferencias en la clase $i$ de $w$, entonces $e_i+e_j\ge3$ para todo $i\ne j$. Si el menor es 0, los otros seis suman al menos 18. Si es 1, suman al menos 12. Si es al menos 2, el total es al menos 14.

**Consecuencia para las 79 posiciones.** Se necesitan al menos **18 cambios en los puntos de $S$** para una solución completa. Se escribe un 3 en el hueco y se descartan con [dos métodos](../proofs/un-fallo.md#cuántas-cifras-habría-que-cambiar-a-la-vez) todas las soluciones a distancia como máximo 18 de esa lista completa. Una solución que cambiara a lo sumo 17 puntos de $S$ estaría dentro de ese radio, pues en el 4 solo puede añadir una diferencia. Esta comprobación es independiente de la de los dos colores fijados. Ambas conclusiones se trasladan al hueco 76 por inversión.

Nada aquí descarta otra partición de $S$ más lejana ni que otra lista permita reponer el hueco.

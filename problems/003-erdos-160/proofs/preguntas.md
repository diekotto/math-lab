# Reconocer la partición de 53 a partir de igualdades

**Pregunta.** Se ha escogido una de las [198 particiones](seis.md) de 53 posiciones con seis colores. Solo podemos preguntar si dos posiciones distintas tienen el mismo color. Queremos recuperar la partición, incluidos los sentidos de lectura. Los nombres de los colores se olvidan. Medimos el número de preguntas en el peor caso.

| Regla del juego | Mínimo exacto |
|---|---:|
| Se permiten preguntas que dependan de las respuestas anteriores | 8 |
| Se eligen todas las posiciones de antemano | 22 |

Las dos cifras están demostradas en [Lean](../lean/Erdos160/Preguntas.lean) para el catálogo, con independencia de cómo se obtuvo. La afirmación para una partición válida cualquiera de 53 usa además la cobertura de [los dos enumeradores](../review/2026-12-20-seis.md).

## Preguntas adaptativas

Un árbol binario de altura siete tiene a lo sumo $2^7=128$ hojas. Aunque todas las preguntas permitidas dieran dos opciones, faltarían 70 hojas. Para alcanzar ocho hay que exhibir un árbol construido con preguntas legales.

Empezamos comparando 6 y 46. Si coinciden quedan 98 candidatos y se comparan 16 y 48. Si difieren quedan 100 y se comparan 4 y 32. Se continúa con el árbol completo de la definición `arbol`. Sus hojas indican el índice desde cero en el catálogo, ordenado por la forma normal de primera aparición. Las 198 lecturas terminan exactamente en la hoja que les corresponde. Hay 58 recorridos de siete pasos y 140 de ocho.

El [programa de control](../experiments/preguntas.py) reconstruye el árbol. En un conjunto de candidatos, dos preguntas que dan la misma separación, incluso intercambiando las dos ramas, dejan los mismos subproblemas. Se conserva la primera. Si quedan $d$ pasos, se descarta cualquier separación con más de $2^{d-1}$ candidatos en una rama. Se prueban primero los cortes más equilibrados, memorizando el resultado para cada conjunto y profundidad. Nada en el argumento del mínimo exige que este algoritmo sea exhaustivo. Solo se usa el árbol comprobado.

## Preguntas fijas

Las 22 comparaciones siguientes dan 198 cadenas binarias distintas. Cada pareja se refiere a posiciones de 1 a 53.

```text
[(1,5), (1,47), (2,13), (2,48), (2,52), (3,9), (4,9), (4,40), (5,41), (6,46),
   (7,39), (8,31), (14,50), (15,28), (18,53),
   (23,42), (23,49),
   (31,39), (45,50), (45,51), (48,52), (49,53)]
```

Para descartar 21 se usan los 30 grupos de `grupos`. Cada elemento de un grupo es una pareja de **índices de particiones**, de 0 a 197. Una pregunta separa esa pareja si da respuestas diferentes en las dos particiones. Toca el grupo si separa alguna de sus parejas. Se cuentan los grupos con multiplicidad. La comprobación de las $\binom{53}{2}=1378$ preguntas da estos dos histogramas.

| Cantidad observada | 0 | 1 | 2 | Más de 2 |
|---|---:|---:|---:|---:|
| Grupos tocados por pregunta | 908 | 280 | 190 | 0 |
| Parejas separadas por cada combinación de pregunta y grupo | 40 680 | 393 | 267 | 0 |

Hay 17 grupos de una pareja y 13 de tres. Para distinguir todas las particiones hay que separar cada pareja. Una pregunta separa a lo sumo dos parejas dentro de un grupo. Por tanto cada grupo pequeño exige al menos una pregunta que lo toque y cada grupo grande exige al menos dos. En conjunto se necesitan al menos $17+2\cdot13=43$ incidencias de pregunta y grupo.

Por la primera fila, $m$ preguntas aportan a lo sumo $2m$ incidencias. Luego $m\ge\lceil43/2\rceil=22$. Una repetición de un grupo aumenta también la carga de las preguntas que lo tocan. Así se justifican las multiplicidades.

## Alcance

La lista de preguntas sirve para identificar un elemento si se sabe que pertenece al catálogo. Una lista arbitraria puede dar las mismas 22 respuestas. Para usar esta información como clave al explorar otras longitudes habría que comprobar la partición completa antes de descartar cualquier estado. [Revisión y pruebas negativas](../review/2026-12-20-preguntas.md).

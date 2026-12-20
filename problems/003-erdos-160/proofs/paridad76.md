# Qué determinan 28 posiciones alternas

Sea $C$ el [catálogo de 145 listas](../experiments/paridad76.txt) válidas de longitud 76 con siete colores. Se identifican listas que difieren por inversión, cambio de nombres o ambos. Un patrón es la relación de igualdad entre las 28 cifras

$$w_i,w_{i+2},\ldots,w_{i+54},\qquad 1\le i\le22,$$

considerada también en sentido inverso. En $C$ aparecen 736 patrones distintos.

**Resultado asistido por ordenador.** Toda lista válida de 76 posiciones con siete colores que contenga uno de los 736 patrones pertenece a $C$ salvo las identificaciones anteriores. Por tanto, en una solución de 79 se deben evitar los 736 patrones, en **cualquiera** de los 25 comienzos posibles.

No se presupone que conozcamos todas las listas válidas de 76. La hipótesis de que la lista contiene uno de los patrones es esencial para esta prueba.

## Cierre en 76

Para cada patrón probamos ambos sentidos en las 22 colocaciones, dejando libres las otras 48 posiciones. Renombramos las cifras fijadas por orden de aparición y tomamos la menor de las dos lecturas de la plantilla **entera**, incluidos los huecos. Invertir 76 posiciones conserva todas las filas e intercambia las paridades. Invertir el patrón sin mover los huecos no tendría esa justificación.

Resultan 16 192 plantillas distintas. Cada una tiene 28 cifras fijas y emplea los siete nombres. Los huecos pueden usar cualquiera de ellos. Enumeramos todas sus terminaciones mediante dos cálculos. [El primero](../experiments/desigualdades.cpp) conserva las desigualdades forzadas por parejas de igual color. [El segundo](../experiments/independiente.cpp) genera las 925 filas por extremos y vuelve a comprobarlas al fijar un punto. La [regla de propagación](plantillas.md#comprobación-por-dominios) es necesaria y detecta toda fila inválida cuando se ha asignado el último color. Aquí no quedan nombres sin usar al empezar.

| Programa | Nodos | Terminaciones | Clases al quitar nombres y sentido |
|---|---:|---:|---:|
| Desigualdades | 354 217 996 | 3190 | 145 |
| Por extremos | 365 275 005 | 3190 | 145 |

En sentido inverso se puede predecir la salida exacta a partir de $C$. Para cada lista, sentido y comienzo, se renombran las 76 cifras según el orden de aparición en las 28 seleccionadas. Al usar los siete nombres, el renombrado queda determinado. Se conserva la salida si las 28 cifras están colocadas en una de las plantillas canónicas. Resultan 964 plantillas con alguna terminación y 3190 terminaciones contadas con multiplicidad. El [controlador](../experiments/paridad76.py) coteja las cadenas completas con sus multiplicidades. Las dos enumeraciones coinciden con la predicción.

## Paso a 79

Un tramo de 28 posiciones alternas ocupa un intervalo de longitud 55. En 79 posiciones siempre cabe dentro de alguna ventana de longitud 76. Por ejemplo, si el tramo empieza en $i$, tomamos la ventana que empieza en $\min(i,4)$. Toda fila interior conserva la distancia original. Si el tramo coincide con uno del catálogo, el cierre obliga a que la ventana pertenezca a $C$ salvo nombres y sentido.

Desde una lista válida, al añadir una cifra por la derecha basta comprobar para cada paso posible las filas que acaban en ella. Invertir primero cubre la izquierda. Probamos los siete colores en ambos lados después de cada ampliación. Las operaciones de inversión y cambio de nombres conservan las ampliaciones posibles.

Solo 29 de las 145 listas crecen a 77. Producen exactamente las [17 clases de 77](interiores77.md). De ellas se pasa a cuatro clases de 78 y ninguna de 79. Toda ventana de 76 en 79 puede ampliarse por los extremos de esta manera. Queda probada la exclusión bajo la hipótesis indicada.

[Órdenes de reproducción](../experiments/README.md#tramos-de-paso-dos) · [Origen de las listas y revisión](../journal.md#20-de-diciembre-de-2026--veintiocho-posiciones-alternas)

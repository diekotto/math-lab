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

## Otro centro de 76

**Resultado independiente del cierre anterior.** Hay al menos **178** clases de listas válidas de longitud 76 con siete colores. Se han añadido 33 clases a las 145 anteriores. Para obtener las nuevas basta exigir que las posiciones 25 a 52, una vez normalizadas y con la posibilidad de invertir, den la palabra

```text
0120034035512152366214366045
```

Por ejemplo, una lista completa es

```text
0123023435256603121356461462204352205135311064066536212545040322531612440143
```

La inversión conserva el intervalo de 28 posiciones. Como contiene los siete nombres, fijar literalmente el patrón solo elige un representante de cada renombrado. En las otras 48 posiciones se permiten todos los colores. El programa de desigualdades visitó 169 nodos y el de extremos 195. Cada uno devolvió 33 palabras. Se verificaron sus 925 progresiones, se compararon las clases completas y se comprobó que ninguna figura en el catálogo $C$. Las 462 adiciones posibles de un color en un extremo fallan en 77.

Por lo tanto, ninguna solución de 79 puede contener este patrón en las posiciones 25 a 52, 26 a 53, 27 a 54 o 28 a 55. En cada caso el patrón quedaría centrado en una de sus cuatro ventanas de 76 y al menos uno de los dos vecinos de la ventana estaría disponible para ampliarla. [Control reproducible](../experiments/cobertura.py).

El catálogo $C$ de las primeras 145 entradas se mantiene sin cambios. Su teorema es condicional a uno de sus 736 patrones de paso dos. Las nuevas clases no invalidan esa condición. Tampoco se ha establecido que las 178 agoten los casos.

## Dos clases más al desplazar la lista

Un recorrido libre en 79 con dos fallos dio el bloque normalizado por renombrado e inversión

```text
00120343515663166455020
```

al tomar de la posición 31 a la 53. Lo colocamos en las posiciones 27 a 49 de un intervalo de 76. Se probaron las dos orientaciones. Las otras 53 posiciones están libres. Los dos [enumeradores](../experiments/cobertura.py) recuperan estas dos clases.

```text
0120343561406012251530342644524636050116511300424332645465201663211305024134
0120345412231662435605063110304412256224546160350063014152533246402651016324
```

Las cadenas muestran un representante de cada clase, que puede estar invertido. Las dos pasan las 925 filas y ninguna de las 28 ampliaciones por una posición funciona. Si una lista válida de 79 tuviera el bloque, en cualquier orientación y con cualquier renombrado, empezando en 27, 28, 29 o 30, contendría una de estas dos clases en una ventana de 76 con al menos un vecino disponible. La inversión de la lista completa añade el inicio en 31 a los excluidos.

Las dos son distintas de las 178 anteriores. El total local alcanza 180 clases de longitud 76. La [reproducción](../experiments/README.md#deslizar-el-intervalo) no afirma exhaustividad fuera del patrón fijado.

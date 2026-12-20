# El mínimo al retirar un punto

Sea $h(S)$ el menor número de colores para asignar a los elementos de $S$ de manera que cada progresión aritmética de cuatro términos distintos contenida en $S$ muestre tres colores o más. Las distancias siguen siendo las originales.

**Resultado asistido por ordenador.** Si $71\le n\le79$ y $1\le t\le n$, entonces

$$h(\{1,\ldots,n\}\setminus\{t\})=7.$$

Así, las **79 maneras de quitar una posición de 79** tienen el mismo mínimo. En el intervalo completo seguimos sin decidir entre siete y ocho. La demostración siguiente no pretende que 71 sea el primer valor de $n$ con esta propiedad.

La [clasificación sin restricciones de posición](ausencias.md) amplía esta igualdad a todas las longitudes de 61 a 79.

## El paso a 53

La [construcción para cualquier subconjunto propio](omisiones.md) da la cota superior. Para la inferior, supongamos que seis colores bastan. Los dos lados del hueco son intervalos completos. Por el [máximo de seis colores](seis.md), cada uno mide a lo sumo 53. Si $n\ge71$, el más corto mide al menos $n-1-53\ge17$ y el más largo al menos $\lceil(n-1)/2\rceil\ge35$. Invertimos el intervalo si hace falta para que el más largo quede a la izquierda.

Al tomar 35 posiciones a la izquierda y 17 a la derecha obtenemos un intervalo de longitud 53 con el hueco en la posición 36. Podemos recuperar el intervalo original añadiendo posiciones por sus extremos. La siguiente enumeración se agota al pasar de 60 a 61, lo que da la contradicción. La cota inferior vale incluso para $n>79$.

## Una posición vacía entre 35 y 17

En 53 hay 442 progresiones. Descartamos las 41 que contienen el punto 36. Toda asignación de seis colores que pase las otras 401 es admisible. Quedan libres las relaciones entre los tres puntos que acompañan al hueco. En particular, los tres pueden tener el mismo color. Eso estaría prohibido si sustituyéramos el hueco por una [marca de color exclusivo](marca.md).

El [primer recorrido](../experiments/desigualdades.cpp) fija uno de los 82 101 patrones de las posiciones 15 a 25 y propaga desigualdades. El [segundo](../experiments/auditar.cpp) empieza con los 52 puntos sin pintar y procesa las filas por sus extremos. La [justificación de las podas](seis.md#clasificar-las-listas-de-53) se aplica sin ningún cambio a las filas restantes. En la salida el punto representa el hueco. Ambos recorridos producen las mismas **680 274 particiones** tras renombrar por orden de aparición. Exigir además que un color exclusivo en 36 pase las 41 filas recupera exactamente las 57 682 particiones del [caso con marca](marca.md).

En cada ampliación se consideran las nuevas filas que contienen el extremo añadido y evitan el hueco. Se permite cualquiera de los seis colores. Se identifican palabras por renombrado e inversión. Toda lista en este dominio de longitud mayor que 53 permite retirar un extremo sin perder el tramo exigido. Por inducción, se la alcanza desde la enumeración inicial. El [controlador](../experiments/marca.py) compara el conjunto completo de ampliaciones con el que se obtiene añadiendo primero todas las posiciones de la izquierda y después las de la derecha.

| Longitud con el hueco | 53 | 54 | 55 | 56 | 57 | 58 | 59 | 60 | 61 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Clases | 680 274 | 294 710 | 68 689 | 12 807 | 2726 | 405 | 40 | 3 | 0 |

Hay tres clases máximas **con al menos 35 puntos a un lado y 17 al otro**. Las 59 cifras y el punto dan 60 posiciones.

```text
01223020443252454115035310243320041.015524345013224341301145
01223020443252454115035310243320041.015524345013224345301145
0122313002104453542541201335030255141.4402300152335023415421
```

En las dos primeras el hueco ocupa la posición 36 y en la tercera la 38. Las tres pasan las 522 filas exigidas. Si se da al hueco un color exclusivo, fallan tres, tres y cuatro filas, respectivamente.

## Alcance de la comprobación

[Lean](../lean/Erdos160/Hueco.lean) comprueba directamente la primera construcción. El teorema `intervalo` usa las premisas externas `Exhaustiva datos` de la clasificación de seis colores y `Cota 61` para el tramo con hueco. El uso de la cota inferior y del cambio de orientación se demuestra en `imposible`. La cota superior ya está [verificada para cada punto](../lean/Erdos160/SinUnPunto.lean) sin premisas de búsqueda. [Revisión y reproducción](../review/2026-12-20-hueco.md).

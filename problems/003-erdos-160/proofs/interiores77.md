# Veinticinco clases de 77 y dos formas de bloquear una extensión

El primer cálculo incluye 17 clases. La [sexta componente](#sexta-componente) añade dos. Las [tres últimas componentes](#seis-clases-más) añaden otras seis. Se comprueban por separado.

**Resultado asistido por ordenador.** Las [17 listas](../experiments/interiores77.txt) válidas de 77 posiciones se distribuyen en cinco familias al permitir redistribuciones de colores en dos grupos de tamaños 2 y 5 o de tamaños 3 y 4. Desde las 17, ninguna sucesión de estos movimientos seguida de dos ampliaciones por los extremos da una solución de 79. Se desconocen las demás componentes que pueda haber en 77.

Tenemos además dos condiciones necesarias para una solución libre de 79. Se aplican incluso si las otras posiciones se cambian simultáneamente.

- No puede conservar, dentro de ninguna de sus tres ventanas de longitud 77, todas las posiciones de dos colores de una de las 17 listas. Se puede invertir el patrón y renombrar los colores. Se permite que esos dos colores ganen posiciones.
- No puede compartir **ningún bloque consecutivo de 21** con esas listas, aunque varíe el comienzo, el sentido de lectura o los nombres de los colores.

## Dos grupos de colores

Elegimos $k$ colores y marcamos todos los puntos que ocupan. Volvemos a pintar esos puntos con los $k$ colores y el resto con los $7-k$ restantes. Se exige que la nueva lista sea válida. Podemos elegir un grupo distinto en cada paso. Identificamos dos listas por inversión y cambio de nombres. Dos listas así identificadas admiten los mismos movimientos, trasladando la marca por la identificación. Un movimiento entre clases es posible si y solo si ambas listas inducen la misma marca para sendas elecciones de $k$ colores, hasta inversión. En efecto, se pueden renombrar los dos conjuntos de colores de forma independiente.

| Líneas del archivo | Con dos colores fijos por separado | Con $k=2$ o $k=3$ | Líneas que crecen a 78 |
|---|---:|---:|---|
| 1, 2, 3, 4 | Dos componentes, 1 con 4 y 2 con 3 | Una componente | Ninguna |
| 5, 6, 8, 9 | Una | Una | Ninguna |
| 7, 11, 16 | Una | Una | Ninguna |
| 10, 17 | Una | Una | 10, 17 |
| 12, 13, 14, 15 | Una | Una | Las cuatro |

La primera columna de resultados conserva exactamente los dos conjuntos de posiciones de dos colores y solo redistribuye los otros cinco. Con $k=2$ se conserva únicamente la unión de aquellos dos conjuntos. Las cinco componentes coinciden para $k=2$ y $k=3$, luego tampoco se pueden unir alternando movimientos de ambos tipos.

## Por qué basta una ronda

Para cada lista se prueban las 21 parejas y las 35 ternas de nombres. Se eliminan las marcas repetidas, identificándolas también con sus reflejos. En cada marca se permiten exactamente los colores de su grupo. Con dos clases fijas por separado se prescriben los dos nombres en sus posiciones y se usan los otros cinco en el resto. Los totales son los siguientes.

| Restricción | Plantillas distintas | Con 1 resultado | Con 2 | Con 3 | Con 4 | Total de resultados |
|---|---:|---:|---:|---:|---:|---:|
| Dos clases fijas por separado | 236 | 136 | 88 | 3 | 9 | 357 |
| Dos y cinco | 224 | 119 | 88 | 6 | 11 | 357 |
| Tres y cuatro | 411 | 259 | 132 | 8 | 12 | 595 |

Se compara cada par de plantilla y partición resultante con los pares generados directamente por las 17 listas. Son iguales, con sus multiplicidades. Así cada posible paso desde el catálogo vuelve al catálogo. La inducción sobre la longitud del recorrido da el cierre. La relación entre los elementos de la tabla anterior se comprueba por conectividad sobre marcas comunes. No se presupone que cualquier lista válida de 77 esté en la tabla.

Las líneas 1 a 4 coinciden con A a D de [codex-1 y Ark Deliev](../literature.md#redistribuciones-en-77). En su caso $k=3$ se reproducen las 109 marcas con 79, 29 y 1 marcas de uno, dos y tres resultados. Las seis líneas que admiten ampliación son las ventanas de las cuatro [variantes de 78](../literature.md#qué-aprendemos-de-la-construcción-de-78). Las otras siete listas quedan fuera de esas dos referencias. La comparación no acredita novedad.

## Ampliar por los extremos

Al añadir una cifra solo se forman progresiones que terminan en ella, si se lee la lista hacia el extremo elegido. Probamos los siete colores en ambos sentidos. Desde el catálogo se obtienen exactamente las cuatro variantes de 78 y ninguna de ellas se amplía de nuevo. Toda extensión de un intervalo de 77 a uno de 79 pasa por una extensión intermedia válida a 78, incluso si los dos puntos añadidos están al mismo lado.

## Conservar solo parte de una lista

Se toman las 236 plantillas con dos colores, se prueban los dos sentidos y los tres comienzos en 79. Esta vez todas las posiciones sin marcar quedan libres para usar cualquiera de los siete colores. Se obtienen 668 plantillas distintas salvo inversión y renombrado. Ninguna permite completar el intervalo.

Para los bloques se examinan los 57 comienzos posibles en cada lista. Quedan 289 patrones distintos de 21 posiciones tras identificar los cambios de nombres y el sentido de lectura. Se prueban los 59 comienzos en 79 y ambos sentidos. Al identificar solo las equivalencias de la plantilla completa se obtienen 17 051 casos. No se usa un cambio de nombres distinto en cada punto. Toda correspondencia entre los colores que aparecen en un bloque se extiende a una permutación de los siete. Tampoco se presupone una simetría de la solución. Los dos buscadores rechazan las 17 051 plantillas.

## Cobertura de los buscadores

[Independiente](../experiments/independiente.cpp) genera las filas por extremos y propaga las consecuencias de dos puntos del mismo color en una fila. [Desigualdades](../experiments/desigualdades.cpp) recorre los pasos, guarda las desigualdades forzadas entre los otros dos puntos y las aplica cuando uno se fija. Para tres o más colores por fila es necesario y suficiente que, al haber una pareja repetida, los otros dos puntos eviten su color y sean distintos. En una rama con las posiciones llenas se han comprobado todas las parejas. El argumento de [dominios](plantillas.md#comprobación-por-dominios) justifica las eliminaciones.

Para cada marca, los dominios iniciales son grupos disjuntos o valores fijos. Las eliminaciones afectan solo a nombres ya fijados. Los nombres sin usar de un mismo grupo son intercambiables y basta tomar el primero de ellos en el dominio elegido. Con posiciones libres en 79 el grupo inicial es la paleta completa. El orden de exploración y el desempate por grado no eliminan ninguna rama.

[Paletas](../experiments/paletas.cpp) hace además el cierre con dos clases fijas desde 16 listas, sin la línea 8, y recupera las 17. Las [instrucciones](../experiments/README.md#diecisiete-particiones-en-77) detallan la reproducción y los controles. Los cálculos de esta página son externos a Lean.

## Sexta componente

Las dos listas siguientes elevan el total comprobado a **19 clases de longitud 77 en seis componentes**. El resultado de cierre, la prohibición de dos clases de color en una ventana de 77 y la de bloques de 21 se extienden a las diecinueve. No se presupone que sean todas.

```text
01203244152542036063412136455644155030233610661421015562520304421360554143236
01203244562642031013452531466144566030233150115425056612620304425310664543231
```

La segunda procede de una búsqueda sin posiciones prefijadas. Al cambiar únicamente la posición 2 de 1 a 5 y volver a numerar los colores según su primera aparición resulta la primera. Antes de renombrar, los cinco colores distintos de 1 y 5 conservan sus posiciones. Así, tanto con dos clases fijas como con grupos de 2 y 5 o de 3 y 4 hay un paso entre ellas.

Para los grupos de 2 y 5 resultan 31 marcas, 20 con una clase y 11 con las dos. Para 3 y 4 hay 55 marcas, 40 y 15 respectivamente. [Los dos completadores](../review/2026-12-20-interiores77.md#sexta-componente) dan exactamente los pares de marca y resultado que producen las dos listas. Esto prueba el cierre y, como ninguna coincide con las 17 anteriores, la separación. Fijar por separado dos colores da un caso particular del reparto de 2 y 5. Ninguna de las dos admite prolongación a 78 por los extremos.

Al intentar conservar dos clases en 79 hay 32 patrones y 96 colocaciones. Para los tramos de 21 hay 59 patrones y 3481 colocaciones. Ninguna de estas 3577 plantillas tiene ampliación válida en 79. Las comprobaciones son externas a Lean.

## Seis clases más

Se obtuvieron las seis palabras siguientes al crecer desde tramos de 49. Cada una satisface las 950 filas de 77 y ninguna admite añadir un extremo. Son distintas de las 19 anteriores, incluso identificando inversión y renombrado.

```text
01120130403526454252331612643450031004552164516326211345462205300543316012563
01120130403526654252331612643450031004552164516326211345462205300543316012563
01202345530026641102354624451016533160103224660154645325230211053463314060450
01202345530026641102354624451016533160103224660154645325230211053463314065450
01202345530026641102354624451016533160103224660154645325230211053463315060450
01223424051163014546625413325330601205560644504461312362254116035520032446140
```

Con cualquiera de los dos repartos de nombres, los índices en esta tabla se agrupan en $\{1,2\}$, $\{3,4,5\}$ y $\{6\}$. Para 2 y 5 hay 93 plantillas de las cuales 66 dan una palabra, 21 dan dos y seis dan tres. Para 3 y 4 hay 165 con recuentos 125, 35 y cinco. La [doble enumeración](../review/2026-12-20-interiores77.md#seis-clases-más) da exactamente esos resultados sin añadir palabras. Se puede pasar de una palabra a otra dentro de su componente. Una cadena de tales repartos no permite salir del catálogo.

A las restricciones sobre 79 se añaden 96 patrones de dos clases y 197 de bloques de 21. Al contemplar todos los desplazamientos resultan 288 y 11 623 plantillas, respectivamente. Ambos métodos las rechazan. En total las **25 clases en nueve componentes** excluyen 364 patrones de dos colores y 545 patrones de 21 posiciones de cualquier solución de 79. Sigue abierta la existencia de otras componentes de 77.

## Décima componente

Hay [24 clases más](../experiments/decima77.txt). Junto con las anteriores dan **49 clases en diez componentes** bajo los dos tipos de redistribución, con las mismas componentes tanto si se permiten los dos tamaños de reparto como si solo se permite uno de ellos. El resultado se refiere a las clases halladas.

### Las siete cifras que varían

Orientando y renombrando las palabras adecuadamente, las 24 coinciden en 70 puntos. Un punto en la siguiente línea significa cifra libre.

```text
.1.2432.0012134005466532215126425134300456506623631421240342151602.5.6.05035.
```

| Posición | 1 | 3 | 8 | 67 | 69 | 71 | 77 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Variable | $a$ | $b$ | $c$ | $d$ | $e$ | $f$ | $g$ |
| Valores | 3, 4 | 1, 4 | 3, 5, 6 | 3, 4 | 4, 6 | 3, 6 | 1, 6 |

Las filas que ya tienen al menos tres posiciones fijas dan exactamente los dominios de la tabla. Para comprobarlo, recorrer los 950 pares $(i,h)$ de comienzo y paso, tachando en cada fila con un hueco los colores que dejan menos de tres distintos. Las filas completas son válidas. De las que aún tienen dos o más huecos, las únicas restricciones adicionales son las siguientes. En la tabla $ab=44$ significa $a=4$ y $b=4$ a la vez.

| Comienzo y paso | Combinación prohibida |
|---|---|
| $(68,1)$ y $(69,1)$ | $ef=66$ |
| $(1,2)$ | $ab=44$ |
| $(63,4)$ | $df=33$ |
| $(3,5)$ | $bc=15$ |
| $(1,7)$ | $ac=45$ |
| $(8,21)$ | $cf=33$ |
| $(1,22)$ | $ad=33$ |
| $(3,22)$ | $be=44$ |

Las posibilidades para $abc$ son $313,316,345,346,413,416$. Al escoger $def$ quedan respectivamente $1,3,1,1,2,4$ opciones. La cifra $g$ se escoge libremente. En total salen $2(1+3+1+1+2+4)=24$ palabras. Se han contrastado las 192 combinaciones con el test de las progresiones. Al identificar reflejos y permutaciones de nombres se recuperan las 24 clases sin repetición.

### El cierre de las 24

Los colores 0 y 2 no cambian en esta escritura. Las posiciones de ambos permiten pasar entre cualesquiera dos de las palabras redistribuyendo los otros cinco. Para el reparto en 3 y 4 la conexidad se comprueba por las marcas comunes. [Dos enumeradores](../review/2026-12-20-interiores77.md#décima-componente) dan 162 marcas de tamaño dos y 333 de tamaño tres. Todas las palabras de cada marca pertenecen a la componente. Por inducción sobre el número de pasos no se sale de ella. Ninguna permite añadir una cifra por un extremo.

Para 79 se excluyeron 576 colocaciones de 192 patrones de dos colores y 6431 colocaciones de 109 patrones de longitud 21. Esos patrones son distintos de los anteriores. En total quedan 556 patrones de dos colores y 654 de 21 posiciones que una solución tendría que evitar.

## Un solo color

Se marcan las posiciones de una fila de la tabla dentro de cualquier tramo de 77. También vale leer el tramo de derecha a izquierda. En una lista válida con siete colores, si **todos los puntos de esa marca son del mismo color**, la lista completa tiene longitud 77. Ese color ocupa exactamente las posiciones indicadas. Las posibilidades para el tramo son las clases de la última columna, con la numeración de [este catálogo](../experiments/uno77.py).

| Marca | Posiciones desde uno | Clases de 77 |
|---|---|---|
| I | 1, 2, 5, 6, 17, 36, 38, 44, 45, 57, 61, 68, 72, 73 | 2 y 3 |
| II | 1, 4, 6, 15, 19, 31, 38, 40, 48, 59, 66, 67, 74, 77 | 22 y 24 |
| III | 4, 6, 13, 21, 34, 39, 40, 61, 62, 68, 69 | 26 a 49 |
| IV | 4, 7, 12, 24, 25, 29, 32, 47, 53, 55, 60, 66 | 26 a 49 |

**Demostración asistida por ordenador.** La clase de un color solo puede cortar cada una de las 950 progresiones del tramo en cero, uno o dos puntos. Si se añade un conjunto de puntos a una marca, cada punto tiene que pasar esta prueba por separado. Se forman todos los subconjuntos de los puntos que la pasan y se vuelve a aplicar el test sobre la unión. A I solo se puede añadir el 15 y a II nada. Para III las adiciones no vacías son los puntos 15, 18, 32 o 35 por separado y las parejas 15 con 32 o 35. Para IV solo queda el 75.

Ahora se llama 0 al color marcado. Para cada uno de los doce soportes posibles, el resto del tramo recibe cualquier valor de 1 a 6. Por la [cobertura de los buscadores](#cobertura-de-los-buscadores), las [dos enumeraciones](../review/2026-12-20-interiores77.md#un-solo-color) bastan para recuperar todas las clases. Ninguno de los ocho soportes ampliados tiene solución. Para los cuatro originales se obtiene exactamente la tabla.

En cada una de las 28 clases distintas de la tabla se han ensayado los siete colores a izquierda y a derecha. En cada prolongación falla una progresión que toca el nuevo extremo. Si hubiese un tramo así dentro de una lista más larga, tendría al menos un punto contiguo en la lista, lo que contradice este último cálculo. En particular las cuatro marcas están prohibidas tanto en 78 como en 79.

El resultado solo usa cuatro de los soportes del catálogo. No implica que redistribuir seis colores desde cualquier otra marca deje la lista en su componente.

# Qué consiguen las veintiuna parejas

Sobre $[1,n]$ pedimos tres o más colores por progresión aritmética de cuatro términos y paso positivo. Una prescripción fija el color 5 o el 6 en algunos puntos y deja libres los demás. Ambos nombres se pueden repetir en los puntos libres. Es **compatible** si tiene extensión con una paleta suficientemente grande. Esto equivale a que ninguna fila tenga tres marcas iguales ni cuatro marcas en total, por el [criterio de compatibilidad](parejas.md#compatibilidad-y-cobertura).

Consideramos siete lugares libres $U$. Una pareja de $U$ está **forzada** si forma una fila con dos marcas del mismo color. Los dos lugares tienen que recibir colores distintos entre sí y distintos al de esas dos marcas. El método pide tener forzadas las 21 parejas. No exige de entrada que cada lugar evite ambos colores.

## Resultado asistido por ordenador

Entre los intervalos de longitud hasta 79, estos son los mínimos de marcas para forzar las 21 parejas de algún $U$.

| Longitud | Marcas necesarias y suficientes |
|---|---:|
| 1 a 62 | Imposible |
| 63 a 68 | 22 |
| 69 a 75 | 18 |
| 76 a 79 | 20 |

Además, para **toda** prescripción compatible con las 21 parejas, incluidas las que tengan marcas superfluas, sucede lo siguiente.

1. Hay un único conjunto de siete lugares libres con esa propiedad. En particular no se pueden forzar así todas las parejas de ocho lugares libres.
2. En los siete lugares quedan prohibidos los dos nombres fijados. Se necesitan y bastan **nueve colores** para completar la prescripción.

La clasificación incluye 1 417 018 prescripciones salvo inversión e intercambio de colores. El resultado depende de una enumeración externa. Para las cotas superiores de marcas bastan los [ejemplos de 22 y 20](siete.md) y el [ejemplo de 18](dieciocho.md), probados también en Lean sin esa dependencia. El mínimo de marcas que exige nueve colores **sin** la condición de las 21 parejas sigue abierto aquí.

## Reducir el intervalo

Fijamos $U$ y retiramos marcas mientras sigan forzadas sus 21 parejas. Se llega a una prescripción mínima por inclusión para ese $U$. Al quitar marcas se conserva la compatibilidad. Si un testigo de una pareja se pierde, ningún borrado posterior puede recuperarlo.

Recortamos los extremos vacíos, conservando desde el primero hasta el último de los puntos de $U$ o marcados. Este intervalo contiene todas las filas que atestiguan las parejas, porque cada una usa dos puntos de $U$ y dos marcas. En particular el recorte conserva la minimalidad. A la inversa, al colocar este patrón en otro intervalo hay que volver a comprobar la compatibilidad. Una fila nueva puede tener tres marcas iguales. No puede ser un testigo nuevo de una pareja de $U$, pues no se han añadido marcas. Así la minimalidad se conserva en las colocaciones compatibles.

Llamaremos *patrón recortado* a la palabra así obtenida, identificando también su inversa y el intercambio simultáneo de los dos colores. Se enumeran con longitud máxima 79. Se escribe un punto en los lugares sin especificar y una x en los siete elegidos.

## Cómo se enumeran los mínimos

Para dos posiciones distintas hay a lo sumo seis pares complementarios. Cada elección de los dos índices que ocupan en una progresión ordenada determina a lo sumo una fila. Los otros dos lugares han de ser ajenos a $U$. Esta condición permite eliminar un conjunto parcial de lugares libres si alguna pareja ya carece de complemento disponible. Procesamos primero las parejas con menos opciones. El orden solo modifica la cantidad de trabajo.

**Primer recorrido, [por complementos](../experiments/complementos.cpp).** Trasladamos el patrón recortado para empezar en 1. Por inversión, el hueco entre el inicio y el primer punto de $U$ es como máximo el del otro extremo. En la ventana de 79 sigue valiendo esa desigualdad, aunque la holgura derecha aumente. Se elige $U$ en orden creciente y se exige usar el punto 1. Si no está en $U$, alguna opción tiene que utilizarlo, pues de otro modo se podría borrar.

En cada pareja aún sin testigo elegimos uno de los complementos y le damos uno de los dos colores, empezando por 5 por simetría. No se repinta una marca. Se descartan las filas cubiertas por completo. Con una terna igual solo se descarta la rama cuando el cuarto punto está ya dentro del intervalo que abarca $U$ y las marcas actuales. El extremo derecho solo puede crecer. Para cada color se guarda la primera longitud prohibida, o equivalentemente la última permitida. Al aparecer una nueva terna se actualiza mediante intersecciones de cuatro copias de la máscara de posiciones desplazadas $0,d,2d,3d$. Se toman las cuatro formas de elegir tres. Si el primer bit de una terna está en la posición inicial $i$ de la fila, con índices desde cero, la fila entera entra a longitud $i+3d+1$.

**Segundo recorrido, [por componentes de igualdad](../experiments/componentes.cpp).** Se fija el extremo derecho en 79 y se exige que el último punto de $U$ esté al menos tan cerca de él como el primero del izquierdo. Se empieza por los dos extremos de $U$ y se añaden los puntos interiores. Las progresiones se reconstruyen por extremos congruentes módulo tres. Los complementos elegidos se unen en componentes cuyos puntos han de llevar el mismo color. Se puede saltar una pareja si algún complemento ya pertenece a una misma componente. Los puntos no usados son componentes unitarias, de modo que no pueden dar un testigo falso de dos puntos distintos.

Aquí se prohíbe cubrir una fila y se detecta enseguida una terna forzada del mismo color si contiene el primer término. Una vez elegidas las componentes se prueban los dos colores en cada una, dando 5 a la primera. Quedan por comprobar las ternas de últimos tres términos. Solo se prohíben cuando el término inicial también cae en el intervalo recortado.

**Por qué basta un testigo por pareja.** Sigamos cualquier objetivo mínimo. Cuando una pareja carece aún de testigo en la rama, el objetivo proporciona uno compatible con todas las elecciones previas. En el segundo recorrido las igualdades pedidas se respetan en ese objetivo. Si la pareja ya está cubierta, saltarla conserva la posibilidad de seguir usando solo marcas del objetivo. Al terminar se ha cubierto todo con un subconjunto de las marcas. Por minimalidad, el subconjunto es el objetivo completo. Este razonamiento no obliga a obtener los mismos duplicados ni los mismos patrones con marcas sobrantes en los dos recorridos.

**Filtro final.** Para cada pareja se intersectan los conjuntos de dos marcas que pueden dar testimonio. Una marca es imprescindible exactamente si está en alguna de esas intersecciones. Se retienen los patrones en que todas lo son. Ambos métodos dan los mismos 24 patrones recortados de longitudes entre 63 y 79. Se prueban todas sus traslaciones, comprobando cada progresión del intervalo de destino. La tabla cuenta por separado cada longitud.

## De los mínimos a todas las prescripciones

En cada uno de los 24 patrones, añadir en **cualquier** posición de $U$ una marca de **cualquiera** de los dos colores rompe la compatibilidad. El [control directo](../experiments/complementos.py) comprueba las 336 posibilidades. Estas prohibiciones persisten al alargar el intervalo o al añadir marcas. Los siete puntos son distintos dos a dos en color y evitan los dos fijados. Esto prueba la cota inferior de nueve.

Para comprobar unicidad, se intenta superponer cada dos mínimos de igual longitud con conjuntos $U$ distintos, incluidos los dos sentidos del mismo mínimo y las dos asignaciones de nombres. Dos marcas distintas en un punto o una marca en un punto del otro $U$ impiden la superposición. En los demás casos se comprueba la compatibilidad de la unión. Ninguna unión admisible da dos conjuntos distintos. Si los hubiera en una prescripción mayor, reducirla por separado para cada conjunto daría dos mínimos que sí se pueden superponer. Ocho puntos con todas sus parejas forzadas darían ocho elecciones de siete.

Se añaden ahora marcas en cualquier orden a cada mínimo. La [búsqueda en Python](../experiments/ampliar-marcas.py) las añade en orden de posición. Una ampliación de color $x$ en $i$ es admisible si en los otros tres puntos de cada fila por $i$ hay a lo sumo una marca de $x$ y a lo sumo dos marcas en total. Al comprobar si una prescripción es maximal se prueban **también** las posiciones anteriores, aunque no se descienda por ellas. Se fija la orientación del conjunto $U$, que en los datos nunca es simétrico. Se normalizan los nombres antes de contar.

El [contraste en C++](../experiments/contrastar-marcas.cpp) permite todos los órdenes. Memoriza los estados salvo las cuatro simetrías. Una opción descartada por incompatibilidad nunca puede reaparecer al añadir marcas. En un estado ya visto se habían permitido todos los puntos y colores que siguen siendo posibles. Esto justifica la memoización. El segundo cálculo usa desplazamientos de máscaras para detectar ternas y filas completas. En cada longitud coincide el total de prescripciones y se compara la lista completa de maximales.

Por fin se completa cada maximal con nueve colores y se verifica el resultado directamente. Toda prescripción de la clasificación está contenida en alguna maximal, pues el intervalo es finito. La misma lista sirve para cualquier subprescripción. Así se demuestra la cota superior para toda la familia.

| Longitud | Mínimas para su grupo | Todas | Maximales | Mayor número de marcas |
|---:|---:|---:|---:|---:|
| 63 | 1 | 1 | 1 | 22 |
| 64 | 2 | 2 | 2 | 22 |
| 65 | 3 | 3 | 3 | 22 |
| 66 | 4 | 6 | 4 | 23 |
| 67 | 4 | 7 | 4 | 23 |
| 68 | 4 | 8 | 4 | 23 |
| 69 | 13 | 25 269 | 1081 | 27 |
| 70 | 22 | 94 702 | 3323 | 28 |
| 71 | 33 | 181 421 | 5867 | 28 |
| 72 | 44 | 313 067 | 9716 | 29 |
| 73 | 40 | 343 322 | 9849 | 29 |
| 74 | 36 | 255 362 | 7295 | 29 |
| 75 | 32 | 188 304 | 5095 | 29 |
| 76 | 27 | 1641 | 175 | 26 |
| 77 | 34 | 2545 | 275 | 26 |
| 78 | 43 | 4323 | 487 | 27 |
| 79 | 54 | 7035 | 752 | 27 |
| Total | 396 | 1 417 018 | 43 933 | 29 |

Los mínimos y los máximos de inclusión se refieren al método de las parejas y a las marcas, sin cambiar la longitud. En la segunda columna se exige no poder quitar una marca sin perder una pareja. En la cuarta se exige no poder añadir una marca sin perder compatibilidad. Nada impide que una prescripción más pequeña exija nueve por otro motivo.

[Controles y riesgos](../review/2026-12-20-complementos.md) · [Cómo reproducirlo](../experiments/README.md#clasificar-las-veintiuna-parejas).

# Entre ocho y veintinueve apariciones entre dos colores

**Proposición asistida por ordenador.** En cualquier coloración de $[1,79]$ con la paleta $\{0,1,\dots,6\}$ que da al menos tres colores a cada progresión aritmética de cuatro términos y paso positivo, el total de apariciones de dos colores distintos cualesquiera está entre 8 y 29, ambos incluidos.

El [antecedente en 78](../literature.md#parejas-de-colores-y-prescripciones) deja abierta la suma 30 en 79, pues al quitar un extremo se puede perder una aparición. No se usa ese resultado para la demostración.

## Qué basta excluir

Elegimos conjuntos disjuntos $A,B$ y les asignamos dos colores distintos. Se usa 6 para la clase mayor y 5 para la menor. A igual tamaño se normalizan los nombres según el primer punto ocupado. El resto de los puntos tiene disponibles **los siete colores**, incluidos los ya usados. En cada fila ordinaria $F$ se exige

$$
 |F\cap A|\le 2,\qquad |F\cap B|\le 2,\qquad F\not\subseteq A\cup B.
$$

Estas condiciones son [necesarias y suficientes si no se limita la paleta](parejas.md#compatibilidad-y-cobertura). El cuadro recoge todos los casos pertinentes, salvo inversión simultánea de las posiciones e intercambio cuando los dos tamaños coinciden.

| Tamaño de A | Tamaño de B | Prescripciones compatibles | De ellas, con 1 y 79 en la unión | Completables con siete |
|---:|---:|---:|---:|---:|
| 17 | 0 | 59 | 30 | 0 |
| 16 | 14 | 1 399 585 | 1 013 099 | 0 |
| 15 | 15 | 1 850 303 | 1 318 420 | 0 |

La [primera fila](clases.md) implica que ningún color puede tener 17 apariciones o más. Si dos sumaran al menos 30, el más frecuente tendría 16 y el otro al menos 14, o bien ambos tendrían 15. Elegir solo las posiciones necesarias y renombrar los dos colores daría una extensión en la segunda o tercera fila. Esto demuestra la cota superior.

Las cinco frecuencias restantes suman a lo sumo 71. Si la mayor es como máximo 14, suman a lo sumo 70. Si vale $m\ge15$, las demás son a lo sumo $29-m$ y la suma es a lo sumo $116-3m\le71$. Quedan al menos $79-71=8$ posiciones para la pareja elegida. En el caso particular de un color de tamaño 16, cada uno de los otros seis tiene tamaño a lo sumo 13 y dos de esos seis suman al menos $79-16-4\cdot13=11$.

## Cómo cubrir las prescripciones

Para 16 y 14 usamos los [dos recorridos de tamaños desiguales](parejas.md#los-dos-recuentos). Uno fija el conjunto de 16 y construye el segundo con exclusiones de pares y ternas. El otro cruza las familias completas de conjuntos de un color, comprueba la disjunción y busca una progresión en la unión mediante desplazamientos de bits.

Para 15 y 15 se partió dos veces de los 3 770 991 conjuntos orientados admisibles de 15. Se generaron por [orden creciente y por paridades](clases.md#clasificación-de-los-conjuntos-de-tamaño-17).

1. [Incidencia con las filas](../experiments/pares-filas.cpp). Invertimos la pareja si hace falta para que la distancia del primer punto ocupado al borde izquierdo no supere la del último al borde derecho. El conjunto que contiene el primer punto es $A$. Si la distancia izquierda es $i$, ambos conjuntos dejan al menos $i$ puntos vacíos a la derecha y el primer punto de $B$ viene después del primero de $A$. Esas son las únicas restricciones de orientación. Para cada bloque de 1024 candidatos a $A$ se indexan por grupos de ocho posiciones los que chocan con $B$. En una pareja disjunta, una fila está cubierta si y solo si ambos la tocan dos veces. Basta intersectar los dos vectores de incidencias dobles.
2. [Cruce por posiciones](../experiments/contrastar-parejas.cpp). Ordenamos las clases de los conjuntos salvo inversión en el orden de generación. Hay 1 885 497 clases, tres simétricas. Se pone primero la clase anterior en ese orden y se elige su orientación canónica. Para el segundo conjunto se conservan las dos orientaciones si son diferentes. El cruce comienza en el bloque del primero y puede volver a contar el orden inverso dentro del bloque. En cada posición de $B$ se descartan los candidatos a $A$ que la usan. Se buscan las cuatro posiciones de cada progresión en la unión por desplazamientos, sin tabla de incidencias dobles.

En todos los casos se representa la prescripción por una palabra con puntos en las posiciones libres. A igual tamaño se llama 5 al primer color que aparece en cada sentido. Se toma el menor de los dos sentidos, se ordenan las palabras y se eliminan duplicados. Se contrastaron los archivos ordenados completos.

## Verificación y límites

Para cada representante se hicieron dos búsquedas de extensión con los siete colores. Una utiliza [desigualdades entre las dos posiciones restantes](../experiments/desigualdades.cpp) cuando un color ya aparece dos veces en una fila. La [otra](../experiments/independiente.cpp) construye las filas por sus extremos y propaga dominios. Los [recuentos y las comprobaciones](../review/2026-12-20-treinta.md) y los [comandos](../experiments/README.md#parejas-de-suma-treinta) permiten repetir la parte finita.

[Lean](../lean/Erdos160/Ocupacion.lean) deduce las dos desigualdades del enunciado original bajo las tres premisas de exclusión de la tabla. El núcleo no ha ejecutado la enumeración ni las búsquedas de extensión. Sin una lista de 79 o una exclusión general, ninguna de las dos cotas demuestra el mínimo de colores en 79.

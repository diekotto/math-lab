# ¿Cuántos puentes caben entre dos mitades?

## Con las mitades fijas

Fijamos un bit. Al borrarlo identificamos cada mitad con el mismo $Q_8$. Sean $A$ y $B$ dos conjuntos de aristas sin cuadrados en esas copias. Un **puente** en $x$ une las dos copias del vértice $x$. Hay 256 posiciones posibles.

Un cuadrado que atraviesa el corte consta de dos puentes en $x,y$ y dos copias de la arista $xy$. Se completa exactamente cuando elegimos ambos puentes y $xy$ pertenece a $A \cap B$. Los demás cuadrados están dentro de una mitad y ya los hemos descartado.

Por tanto, los puentes admisibles forman un conjunto independiente del grafo $H$ con **los 256 vértices**, incluidos los aislados, y aristas $A \cap B$. Su complemento es una cubierta de vértices. Como cada arista cambia la paridad del número de unos, $H$ es bipartito. Por el teorema de König, el tamaño mínimo de una cubierta coincide con el tamaño máximo $\nu(H)$ de un emparejamiento.

El máximo total para esas dos mitades en esa posición es

$$
|A| + |B| + 256 - \nu(H).
$$

**Cómo comprobar un máximo concreto.** Basta exhibir $m$ aristas comunes sin extremos compartidos y $256-m$ puentes compatibles. Cada una de esas aristas obliga a omitir un puente distinto. Así coinciden la cota y la construcción, incluso sin confiar en el algoritmo que encontró los pares.

## Qué mitades merece la pena buscar

Aquí sí usamos [el teorema 1.2 de Zhou y colaboradores](https://arxiv.org/html/2611.27284v3), que da un máximo de 682 por cara de dimensión ocho.

Supongamos que caben exactamente 1533 aristas. Sumamos en las 18 caras lo que le falta a cada una para llegar a 682. Cada arista cuenta en ocho caras, una por cada bit que no cambia. El déficit total es

$$
18 \cdot 682 - 8 \cdot 1533 = 12.
$$

Al menos seis caras alcanzan 682. Además, de las nueve parejas de caras opuestas, como máximo seis pueden consumir dos o más unidades de déficit cada una. **Al menos tres cortes tienen déficit conjunto 0 o 1.** En cualquiera de ellos, salvo intercambiar las mitades, se da una de estas posibilidades.

| Aristas en $A$ | Aristas en $B$ | Puentes necesarios | Máximo admisible de $\nu(H)$ |
|---:|---:|---:|---:|
| 682 | 682 | 169 | 87 |
| 682 | 681 | 170 | 86 |

Encontrar una sola pareja sin cuadrados que cumpla su umbral basta por la fórmula. Para excluir 1533 por esta vía hay que cubrir ambas filas y todas las posiciones relativas posibles. Una solución mayor también daría una de 1533 al quitar aristas.

Con 1534 el déficit sería 4. Al menos catorce caras y al menos cinco parejas completas alcanzarían 682 por cara. En cada pareja completa harían falta 170 puentes.

## Alcance del primer ensayo

En el [corte 0 de Bil812](../journal.md) hay 88 pares disjuntos y 168 puentes compatibles. Cambiar solo los puentes no permite ganar. El argumento tampoco permite ganar si solo quitamos aristas interiores y reajustamos puentes. Quitar $k$ aristas destruye como máximo $k$ de esos pares y recupera a lo sumo $k$ puentes. Recolocar una mitad sí puede cambiar la intersección sin perder aristas.

# Un color prescrito puede elevar el mínimo sin límite

**Resultado.** Para todo grafo simple finito $G$ con al menos una arista existe un conjunto finito $S$ de enteros positivos con una progresión de cuatro términos por arista y ninguna más. Sin marcas, $h(S)=3$. Al fijar en todos los puntos interiores de las progresiones un único color, el mínimo pasa a ser $1+\chi(G)$, donde $\chi(G)$ es el número cromático del grafo. Cada marca interviene en exactamente una fila. Los puntos libres pueden en principio usar el color prescrito.

## Dónde están los puntos

Numeramos los vértices desde cero. Para cada vértice $i$ ponemos $3\cdot7^i$ en el conjunto. Para cada arista $\{i,j\}$ con $i<j$ añadimos los dos puntos interiores de la progresión

$$3\cdot7^i,\quad 2\cdot7^i+7^j,\quad 7^i+2\cdot7^j,\quad 3\cdot7^j.$$

El paso es $7^j-7^i$. Cada punto tiene cifras en $\{0,1,2,3\}$ con suma tres en base siete. Las cifras determinan de manera única el par ordenado que produce el punto $2\cdot7^i+7^j$, incluido $i=j$.

**Ejemplo.** Para el triángulo los vértices son $3,21,147$. Solemos ver mejor las filas al colocar los puntos en columnas.

| Arista | Primero | Segundo | Tercero | Cuarto |
|---|---:|---:|---:|---:|
| 0 y 1 | 3 | 9 | 15 | 21 |
| 0 y 2 | 3 | 51 | 99 | 147 |
| 1 y 2 | 21 | 63 | 105 | 147 |

## Por qué no hay más progresiones

Las sumas de dos números del conjunto no producen acarreos. Por tanto las cifras en cada posición de una fila forman una progresión. Puesto que los extremos tienen igual suma de cifras y son distintos, en alguna coordenada la cifra baja y en otra sube. Deben ser $3210$ y $0123$. Ya agotan la suma tres en cada término. Los extremos son vértices y los dos puntos interiores certifican la arista.

## Cuántos colores hacen falta

Sin marcas, damos cero a los vértices, uno a cada segundo punto y dos a cada tercero. La existencia de una fila obliga a usar al menos tres colores. Con las marcas de color cero en segundo y tercer lugar, cada arista obliga a sus vértices a tener colores distintos y distintos de cero. Podemos recolorear los vértices aislados con un color distinto de cero, pues no pertenecen a ninguna fila. Recíprocamente, toda coloración propia permite usar esos colores en los vértices y reservar el cero para las marcas.

Con el grafo completo de $r\ge2$ vértices el conjunto tiene $r^2$ puntos y la prescripción exige exactamente $r+1$ colores. [Lean](../lean/Erdos160/Grafo.lean) comprueba la representación, la equivalencia para todo grafo y el salto para los completos. No se suponen cálculos de búsqueda.

## Decisión con marcas

Para cada $q\ge4$ fijo, la existencia de una extensión con $q$ colores es NP-completa incluso bajo estas condiciones. Usamos la coloración propia con $q-1$ colores y codificamos en binario. El mayor entero necesita un número de bits lineal en el número de vértices. Se puede verificar una extensión directamente por parejas de extremos. La clase de entradas con exactamente dos marcas interiores en cada fila y una fila por marca admite una lista válida sin marcas con tres colores por la misma regla. La [variante sin marcas](complejidad.md) requiere otra construcción. Ambas cuestiones tratan de subconjuntos, no de todo el intervalo entre el primero y el último de sus puntos.

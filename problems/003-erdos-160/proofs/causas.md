# Qué hace fallar una progresión

**Teorema.** En las posiciones de 1 a 79 hay 6266 condiciones elementales distintas en la formulación de abajo. Cualquier selección de **2678** admite una lista de siete colores que satisface toda la selección. Toda familia que impida usar siete colores ha de contener, en particular, las 56 condiciones de la tabla.

La lista puede depender de la selección. Se puede comprobar la afirmación con [dos programas independientes](../review/2026-12-21-564.md). La pregunta sobre las 1001 progresiones a la vez sigue abierta.

## Siete condiciones por fila

Para una progresión $a,b,c,d$ con paso positivo pedimos dos cosas.

1. Ninguna de sus cuatro ternas es monocroma.
2. En cada uno de los tres emparejamientos $ab|cd$, $ac|bd$, $ad|bc$, al menos una pareja tiene colores distintos.

Una infracción deja a lo sumo dos colores. Recíprocamente, con a lo sumo dos colores hay una terna monocroma o bien se reparten dos y dos. En una fila monocroma fallan las siete condiciones. En una fila con exactamente dos colores falla una sola.

Las condiciones sobre parejas determinan sus cuatro posiciones. Hay $3\cdot1001=3003$. En una terna, si las dos diferencias consecutivas son distintas, una dobla a la otra y el punto omitido queda determinado. Si son iguales, se puede añadir un extremo por cada lado cuando caben ambos. Esas dos progresiones juntas forman una de cinco términos y cada progresión de cinco corresponde a una terna compartida. Hay

$$\sum_{d=1}^{19}(79-4d)=741$$

de estas, por lo que quedan $4\cdot1001-741=3263$ ternas distintas. En total, $3003+3263=6266$.

## Cincuenta y seis condiciones imprescindibles

Una terna $(a,b,c)$ prohíbe que las tres posiciones tengan el mismo color. La expresión $ab|cd$ prohíbe que coincidan a la vez los colores de $a,b$ y los de $c,d$. Usamos paréntesis para separar los números de una pareja. Cada entrada de la tabla y su reflejo $i\mapsto80-i$ son necesarios.

| Condición | Reflejo |
|---|---|
| (3, 16, 29) | (51, 64, 77) |
| (3, 28, 53) | (27, 52, 77) |
| (5, 17, 23) | (57, 63, 75) |
| (6, 26, 66) | (14, 54, 74) |
| (10, 20, 40) | (40, 60, 70) |
| (12, 20, 24) | (56, 60, 68) |
| (12, 30, 66) | (14, 50, 68) |
| (14, 29, 59) | (21, 51, 66) |
| (15, 32, 49) | (31, 48, 65) |
| (16, 17, 19) | (61, 63, 64) |
| (16, 23, 30) | (50, 57, 64) |
| (16, 40, 52) | (28, 40, 64) |
| (19, 26, 40) | (40, 54, 61) |
| (20, 37, 54) | (26, 43, 60) |
| (21, 23, 25) | (55, 57, 59) |
| (21, 23, 27) | (53, 57, 59) |
| (21, 38, 55) | (25, 42, 59) |
| (25, 34, 43) | (37, 46, 55) |
| (26, 39, 52) | (28, 41, 54) |
| (30, 39, 48) | (32, 41, 50) |
| (31, 39, 47) | (33, 41, 49) |
| (32, 34, 35) | (45, 46, 48) |
| (33, 38, 43) | (37, 42, 47) |
| (34, 39, 44) | (36, 41, 46) |
| (8, 41) y (19, 30) | (39, 72) y (50, 61) |
| (17, 38) y (24, 31) | (42, 63) y (49, 56) |
| (31, 34) y (32, 33) | (46, 49) y (47, 48) |
| (32, 35) y (33, 34) | (45, 48) y (46, 47) |

Para cada entrada hay una [lista de 79 cifras](../lean/Erdos160/Condiciones.lean) que incumple únicamente esa condición. Cualquier familia que la omita admite esa lista. No se afirma que las 56 agoten las condiciones imprescindibles.

**Un ejemplo de dos filas a la vez.** La terna $(33,38,43)$ pertenece tanto a $(28,33,38,43)$ como a $(33,38,43,48)$. La lista correspondiente satisface todas las filas excepto esas dos. Una obstrucción formada por progresiones enteras tiene que elegir al menos una de las dos.

Entre las 56 condiciones hay veinte ternas compartidas. Las parejas de la terna $(21,23,25)$ y su reflejo ya contienen las filas $(21,2)$ y $(53,2)$, respectivamente, escritas como comienzo y paso. Las dieciocho parejas restantes son disjuntas y evitan las [36 filas imprescindibles](un-fallo.md). Las cuatro que aportan Q y R tienen pasos 12 y 19, que no figuran en esas parejas. Otras dos condiciones pueden exigir una misma fila. En particular, sobre 32, 33, 34, 35 hacen falta tanto la regla de la terna $(32,34,35)$ como la de las parejas $(32,35)$ y $(33,34)$. Esto explica que contar filas y contar condiciones dé resultados diferentes.

La [lista R y su inversa](un-fallo.md#un-único-fallo-monocromo) obligan a elegir al menos una condición de cada una de las dos filas de paso 19 y comienzo 12 u 11. En cada lectura se incumplen las siete condiciones de la fila respectiva y ninguna otra. Esas dos familias y las 56 condiciones de la tabla son disjuntas. Hace falta elegir al menos 58 condiciones dentro de esa colección de 70. Esto tampoco implica que las 14 de las dos filas sean necesarias por separado.

## Por qué bastan siete colores para 2678 condiciones cualesquiera

Tomamos las 2640 líneas del [certificado](../experiments/causas.txt). Cada una indica un peso entero positivo y una lista de 79 cifras, que usamos en los dos sentidos con el mismo peso. Para una condición $e$ definimos su carga $L(e)$ como la suma de los pesos de las listas que la incumplen. Si la misma terna aparece en dos filas de una lista, su peso solo se añade una vez para esa terna y ese sentido.

Sea $S$ una familia que excluyera todas las listas del certificado. Cada lista tendría que incumplir al menos una condición de $S$. Entonces

$$267\,833\,333\,312
=\sum_w p_w
\le \sum_{e\in S}L(e)
\le |S|\cdot100\,000\,002.$$

Para 2678 condiciones, el lado derecho es $267\,800\,005\,356$, menor que la suma de pesos. Por tanto **al menos una de las 5280 lecturas** satisface todas las condiciones pedidas. Para 2679 esta cuenta ya no permite concluir.

La programación lineal se usó para encontrar pesos. La prueba trabaja con las cifras y los enteros guardados. La validez no depende de la precisión del optimizador, de su optimalidad ni de haber recorrido todas las listas posibles.

## Comprobación formal

En [Causas](../lean/Erdos160/Causas.lean) cada regla se escribe con cuatro números $(i,j,k,l)$ y se exige $c_i\ne c_j$ o $c_k\ne c_l$. Para una terna se repite el índice central. La equivalencia con el enunciado original se prueba para todos los colores de la paleta. Al comprobar una muestra se admiten listas de excepciones que contengan más claves que las necesarias. Las [máscaras por paso](mascaras.md) permiten comprobar bloques enteros de una vez. Si la fila pasa, también pasa la fila inversa. Si falla, se comprueban las siete reglas en ambos sentidos.

El recuento formal separa por bits las claves de las excepciones. En cada división, todas las apariciones de una misma clave quedan en el mismo lado. Al final se comprueba que la suma total de cada grupo no supera $100\,000\,002$. Aunque dos claves distintas coincidieran, esto seguiría acotando la carga de cada regla.

[Condiciones](../lean/Erdos160/Condiciones.lean) contiene la tabla de pesos, la selección y la conclusión conjunta sobre cualquier obstrucción. Las 56 condiciones distintas se prueban directamente sin depender de la codificación numérica. [Universo](../lean/Erdos160/Universo.lean) enumera exactamente las 6266 reglas sin repeticiones. Conserva seis por fila y solo incluye la terna final si ya no hay una fila siguiente con el mismo paso. Se comprueba que las 56 condiciones pertenecen al universo, que las cifras guardadas las incumplen y que hay 48 ternas y ocho emparejamientos. La prueba de las 34 filas y las dieciocho parejas disjuntas vuelve a calcular directamente los fallos de los testigos.

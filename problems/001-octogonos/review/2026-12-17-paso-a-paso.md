# ¿Dónde podría esconderse una solución de 164?

Revisión interna de la [prueba para 11 × 11](../proofs/once.md). Numeramos filas y columnas de 0 a 10. Los ejemplos se pueden seguir con lápiz y papel. La exclusión completa utiliza el ordenador.

## ¿Una marca se cubre a sí misma?

En el [modelo directo](../experiments/directo_milp.py) cada vértice tiene una variable que vale 0 o 1. Para el norte de la celda (0, 0), la condición es

$$x_{0,0,E}+x_{0,0,O}+x_{10,0,S}\ge 1.$$

La variable de ese norte queda fuera de la suma. El oeste de la misma celda ve N y S de la propia celda y E de (0, 10). Estos dos ejemplos comprueban el sentido de los cruces de borde. La condición se impone para cada vértice, incluso si está marcado. Al minimizar la suma de las 484 variables se cuentan las marcas.

## ¿Cómo comprobamos las 165 marcas a mano?

Cada fila se obtiene moviendo la anterior un lugar a la izquierda, con vuelta. La primera es

```text
columna    0  1  2  3  4  5  6  7  8  9 10
marcas    NE  E  O SO  S  N NE  E  O SO  S
```

Hay cuatro celdas con dos marcas y siete con una. Eso da 15 por fila. A la izquierda y arriba de una celda se lee la entrada anterior de la banda. A la derecha y abajo se lee la siguiente.

- En NE o SO las marcas son vecinas entre sí y cubren también los otros dos vértices.
- En E u O quedan por cubrir O y E. La entrada anterior tiene E y la siguiente tiene O. Por ejemplo, en la columna 1, O recibe cobertura desde la columna 0 y la propia marca E desde la 2.
- En S o N quedan por cubrir N y S. La entrada anterior tiene S y la siguiente tiene N. En la columna 10, la última S recibe cobertura de la N de la fila inferior, donde ya empieza de nuevo la banda con NE.

## ¿Quitar una marca puede dejar otra aislada?

Supongamos que en una solución están marcados N y S de la misma celda. Quitamos N. Ambos cubrían a E y O, así que S sigue cubriéndolos. Solo el S de la celda superior puede quedar descubierto. Si ocurre, sus vecinos interiores E y O estaban ambos sin marcar. Marcamos uno de ellos. El nuevo marcado ya tenía cobertura porque antes del arreglo solo podía estar descubierto aquel S. No se crea otra pareja doble. Para E y O se gira el argumento.

Cada paso reduce el número de parejas dobles y nunca aumenta el número de marcas. Si terminamos con menos de 164, podemos añadir marcas en parejas vacías hasta alcanzar 164. Los nuevos marcados ya tenían un vecino marcado. Así, cualquier solución de tamaño a lo sumo 164 daría otra con exactamente 78 parejas vacías entre las 242.

## ¿Por qué una pareja vacía ocupa espacio en las celdas vecinas?

Si en la columna 1 faltan N y S, hacen falta E en la columna 0 y O en la 2 para cubrir O y E de la 1. Si también faltaran N y S en la 3, necesitaríamos E en la 2. Eso obligaría a marcar O y E en la 2, una pareja doble. Tampoco puede estar vacía la pareja horizontal de la 2.

Llamamos A a las columnas sin marca vertical y B a las columnas sin marca horizontal. En la fila 0 de la banda de 165 podemos comprobar los dos repartos de columnas.

| Parejas que se usan en la fila 0 | Exigidas por un lado | Vacías | Exigidas por el otro lado |
|---|---|---|---|
| Horizontales | A₀ − 1 = {0, 1, 6, 7} | B₀ = {4, 5, 10} | A₀ + 1 = {2, 3, 8, 9} |
| Verticales | B₁₀ = {0, 5, 6} | A₀ = {1, 2, 7, 8} | B₁ = {3, 4, 9} |

En cada línea de la tabla ninguna columna aparece dos veces. La primera usa 11 columnas y la segunda deja libre la 10. Si llamamos a y b a los tamaños de A y B, en cualquier fila i necesitamos

$$2a_i+b_i\le 11,\qquad b_{i-1}+a_i+b_{i+1}\le 11.$$

## ¿Basta con que cuadren las cantidades?

Este perfil de 78 parejas vacías pasa las dos desigualdades en las once filas.

```text
fila  0 1 2 3 4 5 6 7 8 9 10
a     4 3 3 3 4 4 4 4 4 4 4
b     3 4 5 4 3 3 3 3 3 3 3
```

Suma 41 verticales y 37 horizontales. En la fila 2 se necesitan 2 × 3 + 5 = 11 y 4 + 3 + 4 = 11 columnas. Aun así, el programa descarta este perfil al probar las posiciones.

## ¿Podría perderse una solución en la búsqueda?

1. **Cantidades.** Al sumar las 22 desigualdades cada pareja vacía se cuenta tres veces. Quedan exactamente 242 − 3 × 78 = 8 plazas libres. Cada fila aporta una cantidad no negativa. [El enumerador](../experiments/once.py) prueba todos los tamaños compatibles y corta si ya se han gastado más de ocho plazas. Reutiliza los dos primeros tamaños horizontales al dar la vuelta. Girar el tablero permite que haya a lo sumo 39 vacías horizontales. Podemos empezar en una fila con el mínimo de ellas, incluidos los empates.
2. **Posiciones.** En la fila i basta conocer B anterior y B actual. Se prueban todos los A actuales que respetan la tabla y todos los B siguientes que completan su segunda línea. Ninguna otra fila utiliza ese A. Por tanto, si existiera una solución, sus elecciones aparecerían entre los sucesores en cada paso.
3. **Vuelta al inicio.** Si empezamos por la fila 0, el par inicial es (B₁₀, B₀). Tras procesar la fila 0 tenemos (B₀, B₁). Tras once pasos hay que recuperar exactamente (B₁₀, B₀), con las mismas columnas. El programa empieza por una fila con a máximo, lo que solo cambia el punto de partida.

## ¿Qué falla si solo comprobamos que vuelve B₀?

En cada paso guardamos dos conjuntos de columnas. Para pasar de $(B_{i-1},B_i)$ a $(B_i,B_{i+1})$ hay que comprobar, entre otras cosas, que $B_{i-1}$ y $B_{i+1}$ sean disjuntos. El conjunto $A_i$ se puede olvidar una vez comprobada la fila. El par inicial se guarda aparte para comparar al final.

En el toro, cada fila tiene un único conjunto de columnas con la pareja horizontal vacía. El siguiente recorrido con 78 parejas vacías pasa las once comprobaciones locales y recupera B₀, pero da dos versiones de B₁₀.

| Momento | B₁₀ | B₀ |
|---|---|---|
| Antes de procesar la fila 0 | {2, 3, 7, 8} | {3, 8, 9} |
| Después de procesar la fila 10 | {1, 2, 4, 7} | {3, 8, 9} |

Miremos el vértice S de la fila 10, columna 1. La segunda versión de B₁₀ deja sin marcar a sus vecinos interiores E y O. Su tercer vecino es N de la fila 0, columna 1, que también está sin marcar porque 1 pertenece a A₀. Al pegar los bordes, S queda descubierto.

Se puede comprobar el recorrido desde la carpeta del problema con Python sin optimizaciones. Cada entrada de A o B da las columnas de una fila. En B se incluye la fila anterior al comienzo y la siguiente al final.

```python
from experiments.once import perfiles, siguientes

A = [{0,1,5,6}, {1,2,6,7}, {2,7,8}, {3,8,9}, {4,9,10}, {0,4,5,10},
     {0,1,5,6}, {1,2,6,7}, {2,3,7,8}, {3,8,9}, {4,7,10}]
B = list(map(frozenset, [
    {2,3,7,8}, {3,8,9}, {4,9,10}, {0,4,5,10}, {0,1,3,5,6}, {1,2,6,7},
    {2,7,8}, {3,8,9}, {4,9,10}, {0,5,10}, {0,1,5,6}, {1,2,4,7}, {3,8,9}
]))
a, b = tuple(map(len, A)), tuple(map(len, B[1:-1]))
assert sum(a) + sum(b) == 78 and (a, b) in perfiles()
for i, fila in enumerate(A):
    p, q, r = B[i:i+3]
    lados = {(j + d) % 11 for j in fila for d in (-1, 1)}
    assert len(lados) == 2 * len(fila) and not lados & q
    assert not (p & fila or p & r or fila & r)
    assert r in siguientes(p, q, a[i], b[(i+1) % 11])
assert B[1] == B[-1] and B[0] != B[-2]
assert B[-2] & A[0] == {1}
```

El caso simétrico falla igual. Si volviera B₁₀ y cambiara B₀, la fila 10 se habría comprobado con un B₀ distinto del que usaron las filas 0 y 1. Por eso se comparan los dos conjuntos. No hace falta recordar más filas. B₁₀ y B₀ son los únicos conjuntos que el recorrido supone al empezar y vuelve a obtener al acabar. Cada uno de los demás se usa siempre con un único valor.

El ejemplo muestra un falso positivo si se compara solo B₀. La exhaustividad se justifica en sentido inverso. Toda solución real determina un único B por fila y sus once transiciones se encuentran entre las enumeradas. Por tanto, rechazar los recorridos que cambian de par al cerrar conserva todas las soluciones reales.

## Comprobaciones del 17 de diciembre de 2026

Desde la carpeta del problema, con el entorno del [README](../README.md) activo.

```bash
python experiments/once.py
python experiments/sin_simetria.py
```

La primera ejecución cubrió los 484 vértices con 165 marcas y excluyó los 247 perfiles normalizados. La segunda excluyó los 1815 perfiles sin giro ni traslación. Como control, el cierre acepta el perfil de 165 con cuatro parejas verticales y tres horizontales vacías por fila. También se comprobó que los vecinos del modelo geométrico coinciden con los del modelo por fórmula para 11 × 11.

Se han reconstruido el intercambio y el cierre. Quedan pendientes la revisión externa y la formalización.

# Quitar puntos del intervalo sin cerrar los huecos

**Teorema.** Todo subconjunto propio de $\{1,\ldots,79\}$ se puede colorear con siete colores de modo que cada progresión aritmética de cuatro términos contenida en él tenga al menos tres colores.

Los índices son los originales. Por ejemplo, al quitar 4 se mantiene la fila $(1,3,5,7)$ y deja de exigirse $(1,2,3,4)$. Comprimir la numeración daría otro problema.

## Un punto

Al retirar un solo punto, [los siete colores son necesarios](hueco.md) en las 79 elecciones posibles. La cota inferior usa una búsqueda de seis colores. La construcción que sigue es independiente de esa búsqueda.

Para una lista $w$ de 79 cifras, sea $F(w)$ el conjunto de sus filas fallidas. Si todas las filas de $F(w)$ contienen $t$, la restricción de $w$ a cualquier conjunto que evite $t$ es válida. El valor de $w(t)$ no interviene. La inversión $i\mapsto80-i$ transforma un certificado para $t$ en uno para $80-t$, ya que lleva la fila de comienzo $a$ y salto $d$ a la de comienzo $80-a-3d$ y salto $d$.

Los [datos en Lean](../lean/Erdos160/SinUnPunto.lean) dan un certificado por representante hasta 40. Se leen como enteros decimales de 79 cifras, completando ceros a la izquierda. La primera lista usa la [construcción de 78](../literature.md#resultados-finitos). Otras reutilizan las [listas de un fallo](un-fallo.md), incluida la extensión de Canli.

Por ejemplo, la lista para $t=9$ es

```text
6523346504413262361150046005452153445321261300135260224564413031621004250615313
```

Sus únicas filas fallidas son $(5,9,13,17)$, $(9,21,33,45)$, $(9,26,43,60)$ y $(9,27,45,63)$. Ninguna está contenida en un conjunto que omita el 9.

## Cualquier subconjunto propio

Para cada uno de los 79 valores de $t$, `verificacionSinPunto` comprueba la paleta y, en cada una de las 1001 filas, que hay tres colores o aparece la posición retirada. La prueba incluye ambos sentidos de lectura. Dado un subconjunto propio $S$, elegimos cualquier $t$ del intervalo que falte en $S$. Por `enParte`, toda fila de $S$ cumple la primera alternativa. Esto prueba `subconjuntoPropio`. El caso $S=\{1,\ldots,79\}\setminus\{t\}$ se llama `sinUnPunto`.

**Consecuencia.** Si una familia de progresiones impide usar siete colores, la unión de sus filas debe contener las 79 posiciones. De otro modo la unión sería un subconjunto propio y podríamos colorearla, dando cualquier color a los puntos que sobren.

**Límite.** La lista depende de $t$. Al reponer cada punto se probaron los siete colores manteniendo las otras 78 cifras. Para los 79 certificados se obtuvieron respectivamente 14, 35, 18, 6, 4 y 2 mínimos de uno, dos, tres, cuatro, cinco y seis fallos. Ninguna de esas 553 pruebas dio una solución común. Otras coloraciones siguen siendo posibles.

## Reproducir

Desde la carpeta del problema, [`node experiments/omisiones.mjs`](../experiments/omisiones.mjs) comprueba las 79 listas por los extremos de cada fila y ensaya las reposiciones. En `lean/`, `LEAN_NUM_THREADS=1 lake build` compila el teorema y muestra sus axiomas. [Métodos de búsqueda y semillas](../experiments/README.md#reconstruir-los-extremos).

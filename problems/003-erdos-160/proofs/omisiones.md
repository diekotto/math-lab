# Quitar puntos del intervalo sin cerrar los huecos

**Resultado.** Todo subconjunto de $\{1,\ldots,79\}$ con a lo sumo 77 elementos se puede colorear con siete colores de modo que cada progresión aritmética de cuatro términos contenida en él tenga al menos tres colores. La comprobación de las listas es independiente del buscador.

Los índices son los originales. Por ejemplo, al quitar 4 se mantiene la fila $(1,3,5,7)$ y deja de exigirse $(1,2,3,4)$. Comprimir la numeración daría otro problema.

## Un punto

Para una lista $w$ de 79 cifras, sea $F(w)$ el conjunto de sus filas fallidas. Si todas las filas de $F(w)$ contienen $t$, la restricción de $w$ a cualquier conjunto que evite $t$ es válida. El valor de $w(t)$ no interviene. La inversión $i\mapsto80-i$ transforma un certificado para $t$ en uno para $80-t$, ya que lleva la fila de comienzo $a$ y salto $d$ a la de comienzo $80-a-3d$ y salto $d$.

Los [datos en Lean](../lean/Erdos160/SinUnPunto.lean) dan un certificado por representante hasta 40. Se leen como enteros decimales de 79 cifras, completando ceros a la izquierda. Un cero aislado señala un caso pendiente. La primera lista usa la [construcción de 78](../literature.md#resultados-finitos). Otras reutilizan las [listas de un fallo](un-fallo.md), incluida la extensión de Canli.

El teorema `sinUnPunto` cubre las **73 posiciones** distintas de $5,9,10,70,71,75$. Para cada una se comprueba la paleta y, en cada una de las 1001 filas, que hay tres colores o aparece la posición retirada. La prueba incluye ambos sentidos de lectura. `enParte` deduce el resultado para cualquier conjunto que omita una de esas posiciones. Los casos que faltan siguen abiertos.

## Dos puntos

Hay $\binom{79}2=3081$ parejas. Si falta algún punto de los 73 ya tratados, su certificado basta. Quedan $\binom62=15$ parejas dentro de las seis excepciones. En [pares.txt](../experiments/pares.txt) hay nueve representantes. Cada línea da las dos posiciones omitidas y una lista de 79 cifras. Las tres parejas fijas por inversión y las otras seis con su imagen cubren las 15.

El [verificador independiente](../experiments/omisiones.mjs) comprueba que cada fila fallida toca al menos una de las dos posiciones de su línea y que no falta ninguna pareja tras invertir. Esto concluye la prueba para dos puntos omitidos. Con más huecos basta elegir dos y restringir la misma lista. Esta última comprobación se hizo en JavaScript y queda fuera de Lean.

**Límite.** Las listas pueden depender del conjunto. La prueba no produce una lista común para 79. Tampoco afirma que las 78 posiciones admitan siete colores para cada elección de un solo hueco.

## Reproducir

Desde la carpeta del problema, `node experiments/omisiones.mjs` comprueba ambas partes y ensaya las siete formas de reponer cada punto de la primera. En `lean/`, `LEAN_NUM_THREADS=1 lake build` compila el teorema y muestra sus axiomas. [Métodos de búsqueda y semillas](../experiments/README.md#buscar-con-una-columna-libre-o-un-punto-omitido).

# B · Cuánto cuesta bloquear todas las potencias disponibles

[Partida 004](../README.md) · [Fuentes](../literature.md) · 87/100 · Propuesta

**Pregunta.** ¿Todo impar suficientemente grande es la suma de un entero positivo libre de cuadrados y una potencia de dos? El [enunciado de referencia](../../../research/erdos/problems/0011.md) permite el exponente cero. Empezamos por la versión más fuerte con exponentes positivos.

Para $k\ge1$ sea $B(k)$ el menor impar $n>2^k$ tal que, para cada $1\le a\le k$, algún cuadrado de primo divide $n-2^a$. Existe. Basta imponer una congruencia $n\equiv2^a\bmod p_a^2$ por exponente, con primos impares distintos, y exigir además que $n$ sea impar. El teorema chino del resto da soluciones arbitrariamente grandes.

**Victoria.** Demostrar que existe $k_0$ tal que $B(k)>2^{k+1}$ para todo $k\ge k_0$. En el intervalo abierto $(2^k,2^{k+1})$ las potencias positivas disponibles son exactamente las primeras $k$. Los extremos son pares. La desigualdad equivale a la afirmación eventual para exponentes positivos y basta para la original. Si falla, hay que comprobar por separado si $n-1$ salva la representación. Para refutar el enunciado original hacen falta excepciones arbitrariamente grandes también con esa opción bloqueada.

**Por qué 87.** El producto de los módulos da un periodo de soluciones, sin acotar por abajo el primer representante. Una cota de densidad tampoco excluye excepciones aisladas en infinitos intervalos.

## Primera jugada propuesta

1. Contrastar la definición de $B(k)$ con la espera de Towell y la convención de OEIS A377587 antes de importar valores. Para el control mínimo, $B(1)=11$ porque 9 es el menor impar positivo divisible por un cuadrado de primo.
2. Para intervalos pequeños contar directamente qué exponentes elimina cada primo y comparar con las clases de la [ruta C](coberturas.md). Separar los primos que eliminan varias potencias de los que solo eliminan una.
3. Intentar acotar cuántos de los exponentes supervivientes pueden bloquear simultáneamente los cuadrados restantes para un mismo $n<2^{k+1}$. Para cerrar el caso se necesita una cota estrictamente menor que el número de supervivientes, uniforme en $n$ y en todo $k$ suficientemente grande.

**Resultado parcial independiente.** Una cota para $B(k)$ en una familia infinita de índices o una cota sublineal del número de excepciones hasta $X$ tendría interés si mejora lo conocido. Dejar explícitos el rango y las hipótesis.

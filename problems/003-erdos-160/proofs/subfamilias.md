# Cualquier selección de 451 progresiones

**Teorema.** Sean $R$ a lo sumo 451 progresiones aritméticas ordinarias de cuatro términos de $\{1,\ldots,79\}$. Hay una coloración de los 79 números con los colores $0,\ldots,6$ que utiliza al menos tres colores en cada progresión de $R$. La coloración puede depender de $R$.

La pregunta se refiere a **cualquier** selección de ese tamaño. [Una lista con un fallo](un-fallo.md) sirve para una selección concreta de 1000 filas, pero puede fallar en la primera fila que elijamos.

## Certificado

En [Subfamilias.lean](../lean/Erdos160/Subfamilias.lean) se dan 384 registros. Cada uno contiene un peso entero positivo $p$, una palabra decimal $w$ de 79 cifras con ceros iniciales implícitos y una lista de claves. La fila $r=(a,a+d,a+2d,a+3d)$ se codifica como $100d+a$. El verificador formal comprueba que toda fila que falla en $w$ tiene su clave entre las indicadas. El [verificador por extremos](../experiments/subfamilias.mjs) comprueba además la igualdad exacta de ambas listas.

Se incluyen $w$ y su inversa, cada una con peso $p$. El peso total es $W=112\,760$. De los 384 representantes, 6 fallan en una fila, 229 en dos y 149 en tres.

La carga de una fila es la suma de pesos de las palabras que fallan en ella. Para calcular la contribución de un registro basta sumar $p$ si figura la fila y $p$ si figura su imagen por inversión. La imagen empieza en $80-a-3d$ y conserva el salto. Si la fila se refleja en sí misma, se cuenta dos veces. Hay 13 filas de este tipo, una para cada salto par de 2 a 26.

**Comprobación.** Las 1001 cargas están entre 247 y 250. En 506 filas se alcanza el máximo $B=250$. Dos recuentos con enteros coinciden en $W$ y $B$. En uno se invierten las palabras y en el otro las filas.

## Prueba

Si $R$ excluyera todas las palabras, al sumar las cargas de sus filas cada palabra contribuiría al menos una vez. Por tanto

$$112\,760 = W \le \sum_{r\in R}\operatorname{carga}(r) \le 451\cdot250 = 112\,750,$$

una contradicción. Quedan al menos diez unidades de peso en palabras que satisfacen todas las filas de $R$. El argumento admite repeticiones.

En [Pesos.lean](../lean/Erdos160/Pesos.lean), `gasto` cuenta los dos sentidos de una palabra si una familia fuera imposible. `necesaria` suma por registros y por filas. `garantia` aplica la desigualdad estricta. [`subfamilias`](../lean/Erdos160/Subfamilias.lean) concreta el resultado para toda lista de hasta 451 pares de comienzo y salto válidos. El predicado [`Admite`](../lean/Erdos160/Restricciones.lean) exige un color para cada posición de 1 a 79.

## Alcance

Cualquier obstrucción necesitaría **al menos 452 filas**, [todas las posiciones](omisiones.md) y [las filas individualizadas](un-fallo.md). La prueba no exhibe ninguna obstrucción, ni dice que 452 sea el umbral óptimo. La pregunta para las 1001 filas juntas continúa abierta en esta partida.

La [técnica de ponderación](../literature.md#quitar-posiciones) y el uso de los precios duales se aplicaron antes al intervalo de 78. Los [datos y los controles en 79](../experiments/README.md#cotas-por-ponderación) son específicos de este intervalo. No se presupone que los pesos maximicen nada.

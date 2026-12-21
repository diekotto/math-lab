# La primera regla de extremos 1 y 2 que resiste un traslado

Sea $A$ una regla de $m\ge4$ marcas, de mínimo 0, máximo $L$ y huecos exteriores 1 y 2 en ese orden. Un traslado tras una baja conserva al menos $m-2$ marcas y termina con $m-1$. Se admite trasladar el resultado entero, así que las posiciones nuevas pueden ser negativas. Buscamos diámetro a lo sumo $L-3$. Si esto funcionase para todos los óptimos suficientemente grandes con esos extremos, el salto 2 sería imposible a partir de cierto índice.

## Una obstrucción de diámetro 36

La regla $A=(0,1,6,19,22,26,34,36)$ resiste. Es de Sidon por inspección de las 28 distancias. Para conservar seis marcas en diámetro 33 hay que perder al menos un extremo. Si se conservan 36 o 0, hay que quitar también 1 o 34 respectivamente. Quedan tres casos. En cada fila, sea $D$ el conjunto de diferencias positivas de las seis marcas conservadas $B$. Un punto $x$ admisible debe estar en $[\max B-33,\min B+33]$, fuera de $B$, y evitar todas las distancias de $D$ a $B$.

| Marcas retiradas | Intervalo para $x$ | Supervivientes tras evitar $D$ |
|---|---|---|
| 0 y 36 | 1 a 34 | 20 y 28 |
| 0 y 1 | 3 a 39 | Ninguno |
| 34 y 36 | −7 a 33 | Ninguno |

20 es el punto medio entre 6 y 34, y 28 entre 22 y 34. En ambos casos se repite una distancia nueva. En cambio, con dos traslados basta la regla $(-2,0,1,6,15,19,26)$, de diámetro 28. El ejemplo invalida la hipótesis sin optimalidad. No es un fallo real de Erdős 155. Por ejemplo, $(0,1,4,9,15,22,32,34)$ tiene ocho marcas en menos espacio.

## Primer diámetro posible para esta obstrucción

Ejecutar `python3 experiments/cambio.py` desde la carpeta 005. El [recorrido](../experiments/cambio.py) prueba todos los diámetros de 6 a 36 incluidos y todos los interiores crecientes con los cuatro extremos fijados. No puede haber diez marcas porque necesitarían 45 distancias. Comprobar cada inserción en las tres filas anteriores con $L-3$ en lugar de 33 cubre todos los cambios. Hay 2630 reglas y solo resiste la indicada. Como contraste para la obstrucción se prueban todas las parejas de bajas y todas las posiciones de $-L$ a $2L$ por sumas con repetición. Toda posición admisible queda en ese intervalo porque se conserva alguna marca de $[0,L]$.

El caso de tres marcas se excluye expresamente. La regla $(0,1,3)$ no se puede reducir a dos marcas de diámetro cero.

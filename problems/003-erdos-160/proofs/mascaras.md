# Comprobar un paso con tres máscaras

La verificación de una palabra en 79 posiciones recorre 1001 progresiones. Los certificados de [filas](ternas.md) y [condiciones](causas.md) permiten unas pocas excepciones por palabra. Queremos saltarnos el recorrido individual de todas las filas de un paso cuando las podemos acreditar conjuntamente.

## Una condición suficiente por bit

Numeramos las posiciones del 1 al 79 y los bits del 0 al 78. Los tres enteros $P_k$ para $0\le k\le 2$ contienen en el bit $i$ el bit $k$ del color de la posición $i+1$. Para una distancia $d$ formamos

$$D_d=\bigvee_{k=0}^2\left(P_k\mathbin{\mathrm{xor}}(P_k\gg d)\right).$$

Solo se usan los bits $i$ para los que $i+d<79$. En ellos un uno implica que los dos colores difieren en al menos un bit. El recíproco no hace falta. Se comprueba aparte que el color pertenece a la paleta.

Sea $a,b,c,d$ una progresión de paso $h$. Escribimos $ab$ para la máscara que compara sus dos primeras posiciones, y análogamente para las demás parejas. Las seis máscaras, alineadas por el comienzo de la fila, son

| Pareja | Máscara | Pareja | Máscara |
|---|---|---|---|
| $ab$ | $D_h$ | $bc$ | $D_h\gg h$ |
| $ac$ | $D_{2h}$ | $bd$ | $D_{2h}\gg h$ |
| $ad$ | $D_{3h}$ | $cd$ | $D_h\gg 2h$ |

El cálculo bit a bit es

$$B_h=(ab\wedge((ac\wedge bc)\vee(ad\wedge bd)))\vee(ac\wedge ad\wedge cd).$$

Cada término suficiente exhibe tres colores distintos en $abc$, $abd$ o $acd$. Así, cuando $B_h\bmod 2^{79-3h}=2^{79-3h}-1$, se cumplen todas las filas de paso $h$. En cualquier otro caso se evalúan las filas de ese paso una por una con sus excepciones, igual que antes. Un bit sobrante fuera del intervalo no interviene.

## Dependencias

[Mascaras.lean](../lean/Erdos160/Mascaras.lean) deduce el predicado de tres colores para cada fila cubierta. El teorema `validacion` acepta cualquier predicado de excepción y devuelve la condición fila por fila. Conservamos los datos decimales y las excepciones. Cada reducción utiliza el núcleo de Lean y se puede exportar. No se presupone que una implementación externa de operaciones con bits sea correcta para deducir los teoremas.

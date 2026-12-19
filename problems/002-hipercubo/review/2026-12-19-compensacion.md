# Revisión · Contribuciones de signos en los cuadrados pares

**Resultado revisado.** [Con 1533 o 1534 hay al menos 8 o 12 unidades de desequilibrio en cada clase de paridad](../proofs/compensacion.md).

- **Signo en las esquinas.** En un cuadrado de dos lados contiguos los dos caminos que parten de la esquina que toca ambos tienen producto negativo. En los puntos que tocan exactamente uno, ambos productos son positivos. Un cuadrado de dos lados opuestos tiene producto negativo en los caminos de ambas diagonales.
- **Paridades.** La suma de $c$ en una clase usa la norma cuadrática de los déficits de la otra. Una permutación inadvertida de las dos clases daría la misma fórmula en ejemplos impares. El control incluye ejemplos con normas distintas y comprueba la identidad en las dos clases.
- **Modular frente a entero.** Con $t=0$ puede haber un peso de valor tres. Con $t=1$ puede haber un peso dos o un peso unitario junto a uno de valor tres. Se conservan por separado en la prueba. En el caso $(a,t)=(10,1)$, $N\le1$ impide que $(M e_v-c)/3$ tenga una entrada positiva, aunque se hayan cancelado contribuciones sin dejar rastro en $c$.
- **Solapamientos.** En (3) se resta el máximo de vecinos únicos que dejarían de serlo por incidencias con la otra cara. Para los casos diez y once se han revisado las paridades después de la traslación. En los casos de puntos pesados se deducen hasta cuatro incidencias por pareja que comparta vecinos, incluidas las dos de cada vértice repetido.
- **Dependencia externa.** La media de los pesos de posición utiliza $e(Q_8)\le682$ para caras arbitrarias. Una desigualdad restringida a caras impares no bastaría.

## Control reproducible

Desde la carpeta del problema ejecutar `python3 -B paper/balance.py`. Se comprueba el lema en 65 814 subconjuntos de una paridad en dimensiones uno a cinco. Se contrastan las identidades de signos con 30 subgrafos de los seis ejemplos de 1532 y con la pareja de 1528 descrita abajo. Es un control de la prueba escrita. No certifica por enumeración la dimensión nueve.

**Ejemplo de compensación.** En un ensayo de búsqueda local con la traslación por los cuatro bits inferiores se obtuvo el segundo grafo. El programa reproduce ambos con enteros sin repetir la búsqueda. Tomar los signos canónicos $(-1)^{|x\bmod 2^i|}$ en la arista que cambia el bit $i$, multiplicados por los dos signos de vértice que se leen en la constante `SPIN` (bit uno significa signo negativo). En los cuatro bits inferiores tomar el conjunto de máscara hexadecimal $5c3a$. En cada fila cuyo índice de cinco bits dista a lo sumo uno de 2, invertir las aristas del corte de ese conjunto. Se quitan y se añaden 48 aristas. El número de cuadrados pares pasa de cero a 320, todos de lados contiguos, y la contribución en cada vértice sigue siendo cero. El ejemplo ilustra la diferencia entre contar todos los cuadrados pares y contar sus contribuciones netas.

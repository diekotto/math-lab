# A1 · Qué mide la criba hasta 7

[Ruta A](../rutas/optimos.md) · [Código](../experiments/criba7.py) · [Contraste](../review/2026-12-21-a1.md)

Sea $A$ un conjunto de $k\ge1$ exponentes positivos distintos. Para cada $n$ contamos las etiquetas $a\in A$ tales que alguno de 9, 25 o 49 divide $n-2^a$. Cada etiqueta se cuenta una sola vez. Sea $h_j$ el número de residuos de $n$ módulo 11025 con exactamente $j$ etiquetas eliminadas, incluidos los ceros hasta $j=k$.

## Por qué coinciden los recorridos para cualquier k

El recorrido directo prueba la divisibilidad con $2^a\bmod 11025$. El módulo es impar, así que cada residuo tiene exactamente un representante impar módulo 22050. Para la densidad, la positividad de las diferencias solo excluye un prefijo finito.

Por el teorema chino del resto, recorrer los 11025 residuos equivale a recorrer todas las ternas módulo 9, 25 y 49. Los órdenes de 2 son 6, 20 y 21 respectivamente, como se comprueba buscando la primera potencia que vale 1 en cada módulo. En cada componente dos exponentes dan la misma potencia exactamente cuando coinciden módulo el orden correspondiente.

En un módulo $m$ con $b$ clases de exponentes ocupadas hay un resultado por cada bloque no vacío y $m-b$ que no eliminan ninguna etiqueta. Podemos agrupar estos últimos, multiplicando los pesos de las tres componentes. La unión de los bloques elegidos elimina exactamente las etiquetas del recorrido directo. Así se preserva cada $h_j$, con a lo sumo $7\cdot21\cdot22=3234$ ternas ponderadas.

Dos controles necesarios son

$$
\sum_{j=0}^k h_j=11025,\qquad
\sum_{j=0}^k j h_j=k(11025-8\cdot24\cdot48)=1809k.
$$

La segunda igualdad cuenta, etiqueta a etiqueta, los residuos que la eliminan. Ninguna de las dos igualdades por sí sola determina el histograma.

## Los 420 pares

Trasladar los exponentes por una constante multiplica las potencias por una unidad en cada módulo y permuta los residuos. Por tanto basta fijar el primer exponente en 1. La diferencia se toma en $1,\ldots,420$ porque $\operatorname{mcm}(6,20,21)=420$. El 420 representa la clase cero sin repetir un exponente.

Para cada par de módulo y periodo $(m,t)$, el número de residuos que no eliminan ninguna de las dos etiquetas es $m-2+[t\mid d]$, donde el corchete vale uno si $t$ divide la diferencia $d$ y cero en otro caso. Multiplicando los tres factores se obtiene $h_0$. Las dos identidades anteriores dan $h_1=18432-2h_0$ y $h_2=h_0-7407$.

| Periodos que dividen d | Diferencias | h₀ | h₁ | h₂ |
|---|---:|---:|---:|---:|
| Ninguno | 326 | 7567 | 3298 | 160 |
| 6 | 54 | 8648 | 1136 | 1241 |
| 20 | 14 | 7896 | 2640 | 489 |
| 21 | 10 | 7728 | 2976 | 321 |
| 6 y 20 | 6 | 9024 | 384 | 1617 |
| 6 y 21 | 9 | 8832 | 768 | 1425 |
| 6, 20 y 21 | 1 | 9216 | 0 | 1809 |

No existe una fila «20 y 21 solamente». Ser múltiplo de ambos implica serlo de 420 y por tanto de 6.

## Límite del modelo

El mínimo de $h_k$, el número de fallos completos de esta criba, es **1809, 160, 6 y 0** para $k=1,2,3$ y $k\ge4$, respectivamente. Los dos primeros valores se leen en los controles anteriores. Para tres etiquetas se pueden separar todos los bloques en individuales sin aumentar la probabilidad de fallo, por el [argumento de división de bloques](optimo.md#1-del-infinito-a-tres-cuadrados). En el modelo separado solo fallan las $3!$ asignaciones de las tres etiquetas a los tres primos. Los exponentes 1, 2 y 3 ya tienen esos bloques individuales. Con 1, 2, 3 y 4 cada primo elimina a lo sumo una de esas cuatro etiquetas, incluso si se añaden otras.

Así, para $k\ge4$ la mejor cobertura truncada ya es 1. Para comparar listas de 25 frente a los demás primos es fundamental conservar la distribución de eliminaciones parciales. La igualdad de $h_k$ no implica igualdad de densidad completa.

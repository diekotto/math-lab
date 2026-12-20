# Siete colores en los subconjuntos de 80 posiciones

**Teorema.** Sean $I=\{1,\ldots,80\}$ y $S\subseteq I$. Si $|S|\le77$, existe $c:S\to\{0,\ldots,6\}$ tal que para cualesquiera enteros $a,d\ge1$ con $a,a+d,a+2d,a+3d\in S$, los cuatro colores incluyen al menos tres distintos. La misma conclusión vale para 3147 de las 3160 formas de elegir 78 posiciones y 54 de las 80 formas de elegir 79.

Aquí las posiciones conservan sus índices originales. Las coberturas de 78 y 79 son cotas inferiores. Los casos que no cubrimos podrían admitir siete colores.

## Dos huecos

Sea $R_0=\{1,2,3,4,5,7,9,10,11,12,15,18,25\}$ y $R=R_0\cup\{81-i:i\in R_0\}$. El [certificado formal](../lean/Erdos160/Ochenta.lean) contiene 366 registros $(i,j,w)$. De ellos, 54 tienen $i=j$ y cubren todos los índices fuera de $R$. Un registro cubre cualquier subconjunto que omita los índices prescritos. Sus 80 cifras se comprueban contra las 1027 progresiones del intervalo. Todo fallo debe tocar $i$ o $j$.

Por tanto basta comprobar las parejas de puntos de $R$. De sus 325 parejas, 312 tienen registro. Estas son las 13 restantes. Cada pareja figura una sola vez.

| Primer índice | Posibles segundos índices pendientes |
|---:|---|
| 2 | 3, 7, 77 |
| 3 | 78 |
| 4 | 7, 10, 71, 79 |
| 10 | 77 |
| 71 | 77 |
| 74 | 77, 79 |
| 78 | 79 |

Ninguna de las parejas contiene el 80. Esto vuelve a demostrar que [todo subconjunto propio de las primeras 79 posiciones](omisiones.md) admite siete colores. En cambio, el 80 pertenece a $R$. La prueba no cubre el caso de las 79 primeras posiciones completas.

## Tres huecos

En el grafo de las parejas pendientes, los seis vértices $3,7,10,71,74,78$ tienen grado dos y sus vecinos no están unidos. Al retirarlos solo quedan las aristas $\{2,77\}$ y $\{4,79\}$. No hay triángulos. La [nota en inglés](../paper/eighty.tex) contiene el dibujo.

Si faltan tres puntos, alguna de sus tres parejas está cubierta. La correspondiente lista sigue siendo válida al restringirla, ya que las progresiones contenidas en el conjunto menor también lo estaban en el mayor. Por ejemplo, si faltan $2,7,77$, usamos la entrada para $7,77$. Así se cubren las 82 160 omisiones triples y todos los subconjuntos menores.

## Una sola fila fallida

La siguiente lista de 80, usada para omitir el 32, solo falla en $(32,33,34,35)$.

```text
16425534511623260532201143306164554045660223630152245112311605046456354003423210
```

Al invertirla solo falla en $(46,47,48,49)$. Por tanto, cualquier subfamilia de filas de 80 que impida los siete colores debe incluir esas dos filas. Es una comprobación directa adicional. El teorema formal sobre omisiones no necesita que la lista tenga exactamente un fallo.

[Prueba en Lean](../lean/Erdos160/Ochenta.lean) · [Control independiente](../experiments/ochenta.mjs) · [Revisión y límites](../review/2026-12-20-ochenta.md)

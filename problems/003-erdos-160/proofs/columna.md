# Dejar siete posiciones libres

La columna $C=(1,14,27,40,53,66,79)$ reúne los números congruentes con 1 módulo 13. Contiene los dos extremos y los otros dos puntos de la progresión que los une. El [programa](../experiments/columna.mjs) comprueba las cuentas de esta página.

## Una reducción exacta

Si dos términos de una fila están en $C$, su diferencia es $d$, $2d$ o $3d$, múltiplo de 13. Luego $13$ divide a $d$ y los cuatro puntos están en $C$. Cada una de las 1001 filas cae en uno de estos grupos.

| En la columna | Filas | Obligación |
|---:|---:|---|
| 0 | 684 | La asignación exterior debe satisfacerlas. |
| 1 | 312 | Cada fila puede prohibir colores en un solo hueco. |
| 4 | 5 | La columna debe ser una palabra válida de longitud 7. |

Para cada uno de los siete huecos reunimos los colores prohibidos por sus filas con tres puntos fuera. Si los tres puntos exteriores son iguales, se prohíben todos los colores. Si tienen dos colores diferentes, se prohíben esos dos. Si tienen tres, no se prohíbe ninguno. De izquierda a derecha intervienen 24, 42, 60, 60, 60, 42 y 24 filas.

Solo queda elegir una cifra permitida en cada hueco y comprobar cinco filas internas. Son las cuatro secuencias consecutivas de cuatro términos y la que usa las posiciones primera, tercera, quinta y séptima de la columna. Estas condiciones son necesarias y suficientes por la partición anterior. No se presupone que los colores sigan un periodo.

## Todas las clases de la columna

Enumeramos las $7^7=823\,543$ palabras con nombres y, por separado, las particiones en orden de primera aparición. Se comprueba que cada patrón válido de $k$ colores representa $7!/(7-k)!$ listas. Al admitir también inversión, cada patrón se empareja con su inverso o queda fijo. Invertir el intervalo entero preserva la columna. Para una asignación exterior fija no se puede invertir solo la columna sin comprobar las filas cruzadas.

| Colores | Patrones | Fijos al invertir y renombrar | Clases |
|---:|---:|---:|---:|
| 3 | 13 | 1 | 7 |
| 4 | 131 | 7 | 69 |
| 5 | 108 | 8 | 58 |
| 6 | 21 | 3 | 12 |
| 7 | 1 | 1 | 1 |
| Total | 274 | 20 | 147 |

Las 147 clases cubren toda posible solución. No se ha excluido ninguna clase completa.

## Por qué se atascan las dos listas

En las 113 [finalistas](../experiments/finalistas.txt) se encontraron 63 clases distintas y una columna inválida. Al dejar libres los siete huecos, 101 exteriores incumplen ya una de las 684 filas. Los otros 12 tienen algún hueco sin opciones. Por ejemplo, en la [lista A](un-fallo.md) la posición 27 está bloqueada por estas cuatro filas.

| Otros puntos | Colores | Prohibidos en 27 |
|---|---|---|
| 28, 29, 30 | 3, 4, 3 | 3 y 4 |
| 15, 19, 23 | 0, 5, 5 | 0 y 5 |
| 6, 13, 20 | 2, 6, 6 | 2 y 6 |
| 2, 52, 77 | 4, 1, 1 | 4 y 1 |

Las cuatro juntas prohíben los siete colores. En B ocurre lo mismo en 53 con las ternas $(54,55,56)$, $(55,57,59)$, $(60,67,74)$ y $(37,45,61)$. Toda reparación debe alterar al menos un punto exterior de cada bloqueo. Si se conservan las igualdades dentro de las cuatro ternas, hay que comprobar también qué colores comparten entre sí.

Para producir un bloqueo mínimo se procesa una fila tras otra. Para cada uno de los 128 subconjuntos de colores se guarda la lista más corta de filas ya procesadas que prohíben exactamente ese conjunto. Añadir la fila siguiente solo requiere tomar la unión de las prohibiciones. Por inducción basta guardar una lista mínima por conjunto. Se comprueba por separado que cada posible color falla en al menos una fila del bloqueo devuelto. En estos exteriores hay 19 huecos bloqueados, tres por una terna monocroma y dieciséis por cuatro ternas. El programa imprime todos los certificados.

## Qué bloqueos hay que recordar

Sin ternas monocromas, construimos un grafo con los siete colores como vértices. Cada terna de dos colores aporta una arista entre ellos. Las ternas de tres colores no aportan aristas. El hueco está bloqueado exactamente cuando el grafo no tiene vértices aislados.

**Lema.** Si un conjunto de ternas bloquea el hueco y ninguna se puede quitar, o bien es una sola terna monocroma, o bien su grafo es una unión disjunta de estrellas que cubre los siete colores.

En efecto, no puede haber dos copias de una arista. Cada arista tiene al menos un extremo de grado uno, pues en otro caso se podría quitar sin dejar vértices aislados. Una componente conexa no puede tener dos vértices de grado mayor que uno, ya que el primer paso de un camino mínimo entre ambos los uniría o llevaría a otro vértice de grado al menos dos. Luego cada componente es una estrella, incluida la de una sola arista. Recíprocamente, quitar cualquier arista de una estrella aísla una hoja.

Las únicas particiones de siete en tamaños de componentes de al menos dos son $3+2+2$, $4+3$, $5+2$ y $7$. Dan respectivamente cuatro, cinco, cinco y seis aristas. El argumento vale para cualquier número de colores ajustando la suma.

Esto permite guardar como prohibición el patrón de igualdades de los puntos exteriores de un bloqueo, incluidas las igualdades **entre** ternas. Si reaparece en los mismos puntos tras renombrar colores, se vuelven a prohibir los siete. Guardar solo la forma del grafo sin comprobar los colores que coinciden entre ternas podría provocar descartes incorrectos.

## Reproducción

```bash
node experiments/columna.mjs
```

Para repetir el ensayo heurístico dirigido, compilar [buscar.cpp](../experiments/buscar.cpp) como se indica en el [registro](../experiments/README.md) y pasar la ruta del ejecutable como único argumento de `columna.mjs`. Esto lanza 84 recorridos de 700 000 pasos, uno por clase ausente, con semillas consecutivas desde 79200, periodo 1733 y columna fija. Se comprueba el perfil y se cuentan directamente los fallos de cada salida. En la prueba local, dos listas dejaron tres fallos, once dejaron cuatro, 51 dejaron cinco y veinte dejaron seis. El mejor resultado general sigue siendo un fallo.

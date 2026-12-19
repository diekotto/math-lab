# Revisión de las tres retiradas

**Objeción.** El paso entre los niveles 1531 y 1530 podría ser circular. El [argumento](../proofs/tres-retiradas.md) usa primero el límite de cuatro retiradas desde 1532 para acotar $t+r_x$ en 1531. La exclusión en 1531 solo necesita esa cota, las propiedades de 1531 y la geometría de dos listas. Se aplica a 1530 una vez obtenida. No se presupone que los grafos de 1530 que carecen de grados cuatro se puedan elevar a 1531.

**Objeción.** Dos adiciones sin extremo común sí pueden compartir dos retiradas. En la notación de la prueba el enlace que se fuerza es $0,k$. Cada retirada común toca un extremo de una de las dos adiciones y es distinta de ese enlace. Esta distinción permite usar el emparejamiento del último caso.

**Objeción.** Con dos grados cuatro, una retirada por uno de ellos podría servir a una lista del otro. El único cuadrado posible exigiría que fueran hojas del mismo centro. Ya le faltan las dos aristas al centro. En una lista se cuentan únicamente los cuadrados con **una** ausencia antes de añadir.

## Control sobre 929 referencias

Desde la carpeta del problema ejecutar `python3 -B paper/deletions.py`. Para cada referencia, el [programa](../paper/deletions.py) enumera los tríos de aristas que cerrarían un cuadrado al añadir cada arista ausente. Por la cota $L\ge d_x+d_y-8$ solo se necesitan extremos con suma a lo sumo once. Elige una arista de cada trío y conserva todas las listas de tamaño a lo sumo tres.

Para hallar el máximo de adiciones habilitadas individualmente tras retirar hasta tres aristas basta considerar las listas y las uniones de hasta tres listas más cortas. En efecto, se puede quitar de una retirada todo elemento no usado por las adiciones habilitadas y cubrir cada elemento restante con una lista. Las adiciones pueden aún ser incompatibles entre sí.

| Tamaño de la referencia | Máximo 1 | Máximo 2 | Máximo 3 |
|---:|---:|---:|---:|
| 1531 | 42 | 42 | 0 |
| 1530 | 94 | 664 | 87 |

En 1531 se toman las catorce inversiones de cada uno de los seis ejemplos de 1532. En 1530 hay 838 pares de inversiones distintos en esos seis ejemplos, los cuatro testigos con dos centros de grado nueve y los tres derivados con centros de grado ocho. Esto comprueba ejemplos del teorema y no interviene en la prueba general. No se ha comprobado en Lean.

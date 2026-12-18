# Fuentes · 17 de diciembre de 2026

- [Eric W. Weisstein, OEIS A394109](https://oeis.org/A394109). La [versión indexada](https://oeis.org/A394109/internal) del 10 de marzo de 2026 incluye n = 1…10. El acceso directo a la ficha falló. Las búsquedas por «A394109» y «total domination truncated square lattice graph» no localizaron un valor para 11. Hay que volver a comprobar la ficha y su historial antes de atribuir novedad.
- MathWorld define la [red cuadrada truncada](https://mathworld.wolfram.com/TruncatedSquareLatticeGraph.html) con conexiones entre bordes opuestos y la [dominación total](https://mathworld.wolfram.com/TotalDominationNumber.html) mediante vecinos, sin contar al propio vértice.

- [Total and Double Total Domination on Octagonal Grid](https://www.mdpi.com/2075-1680/13/11/792), sección de definición de la rejilla. Estudia cadenas de octógonos con bordes, mientras que aquí conectamos los bordes opuestos. Las búsquedas por «A394109 165» y «total domination truncated square lattice graph 165» no dieron una referencia para el término 11. Sigue pendiente comprobar la ficha en directo.
- Ficha comprobada en directo el 17 de diciembre de 2026 mediante `https://oeis.org/search?q=id:A394109&fmt=json`: revisión 5, último cambio el 10 de marzo de 2026, diez términos, sin comentarios ni extensiones. El [historial](https://oeis.org/history?seq=A394109) no muestra cambios posteriores. La página de MathWorld describe un grafo cúbico cuyos bordes «wrap around» y da el tetraedro para n = 1, como nuestro tablero. No he podido ver si hay un borrador pendiente de aprobación.

- Consultas del 17 de diciembre de 2026, tercera revisión: «"truncated square lattice graph" "total domination number"» y «total domination number 4-8-8 torus "truncated square" tiling toroidal cubic graph exact values». El antecedente más próximo es [Cervantes y Harris, arXiv:2408.13331](https://arxiv.org/abs/2408.13331), que estudia dominación por difusión en trozos planos de la misma teselación, con borde y con otra definición de dominación. Ningún resultado da la dominación total del grafo toroidal ni el valor 165. Solo he leído los resúmenes de búsqueda, no los artículos.

## Búsqueda por otros nombres del grafo · 17 de diciembre de 2026

**Valor.** Entre las fuentes consultadas no encontramos el 165 para este tablero ni un teorema que lo implique. La [ficha pública de A394109](https://oeis.org/A394109) sigue en la revisión 5. La búsqueda no permite afirmar prioridad ni descartar propuestas pendientes.

### El mismo tablero

[Afshari y Maghasedi, *Rhomboidal C4C8 toris which are Cayley graphs*](https://arxiv.org/pdf/1807.00278#page=2) (arXiv v1, 2018, p. 2, definición anterior al problema 1) describen exactamente nuestro grafo como $TRC_4C_8(R)[11,11]$. Estudian cuándo es un grafo de Cayley. No calculan su dominación total.

El vértice $v^t_{j,i}$ ocupa nuestra celda $(i-1,j-1)$. Los índices $t=0,1,2,3$ corresponden respectivamente a E, S, N, O. Las aristas interiores forman el ciclo E–S–O–N–E. Las exteriores unen E con O de la columna siguiente y S con N de la fila siguiente, en ambos casos módulo 11. Esto conserva las adyacencias, incluidos los dos bordes.

### La misma pregunta en grafos próximos

- [*Total Domination in Certain Nanotori*](https://combinatorialpress.com/article/jcmcc/Volume%20112/total-domination-in-certain-nanotori.pdf#page=5) (2020, §2.3, pp. 91–92) es el antecedente más próximo que encontramos para el parámetro. Exige un vecino marcado incluso para las marcas y cierra ambos bordes. El teorema 2.5 trata la familia $C_4C_8(S)[m,3n]$. Su algoritmo C reparte todos los vértices en copias disjuntas de un árbol de seis vértices (definición 2.4 y figura, pp. 88–89). En nuestro caso $484=6\cdot80+4$, así que esa partición es imposible.
- [*Total and Double Total Domination on Octagonal Grid*](https://www.mdpi.com/2075-1680/13/11/792) (2024, §§2–4) deja bordes abiertos con vértices de grado dos. Además, el resultado general para tres o más filas y columnas exige dos vecinos marcados. Aquí basta uno.
- [Hu y Xu](https://arxiv.org/abs/1109.3928) consideran la dominación total en el producto de ciclos $C_m\square C_n$. Hay cierre en ambas direcciones, pero para 11 × 11 son 121 vértices de grado cuatro.

**Cotas aplicables.** Cada marca cubre tres vecinos, luego hacen falta al menos $\lceil484/3\rceil=162$ (lema 2.2 del artículo de 2020). La cota superior de [Henning y Yeo](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v14i1r65) (2007, enunciado del resumen) da $484/2=242$ para nuestro grafo conexo de grado tres. Estas dos cotas dejan abiertos los tamaños 162, 163 y 164 que excluye la [prueba local](proofs/once.md).

### Construcción y exclusión

- **Construcción.** No localizamos la banda diagonal de 15 marcas por fila en esas referencias. El [contraste del nanotoro](experiments/contraste_nanotoro.py) verifica que la banda también cubre la representación de Afshari y Maghasedi. Esto prueba que 165 bastan.
- **Exclusión.** Ya se usaba programación dinámica para dominación total en rejillas de caminos, según el resumen de [*Total Domination of Grid Graphs*](https://combinatorialpress.com/jcmcc-articles/volume-101/total-domination-of-grid-graphs/) (2016). En las fuentes revisadas no encontramos la reducción a parejas opuestas y perfiles con cierre periódico que usamos para descartar 164. Queda por revisar a mano esa reducción.

### Consultas y límites

- OEIS por identificador y por el sufijo `24,35,48,68,92,108,138`. En la web y arXiv buscamos el valor con `A394109` y combinaciones de `total domination` con `truncated square lattice`, `4.8.8`, `square-octagon`, `octagonal grid`, `toroidal mesh`, `nanotori`, `C4C8(R)` y `TRC4C8`.
- En [OpenAlex](https://openalex.org/) usamos el filtro `title_and_abstract.search` con `"total domination" AND ("nanotorus" OR "nanotori" OR "C4C8" OR "TRC4C8" OR "square octagon" OR "truncated square" OR "octagonal grid")`. Devolvió los trabajos de 2020 y 2024. Las consultas `cites:` para [W7249042022](https://openalex.org/W7249042022), [W4404523011](https://openalex.org/W4404523011) y [W2963646643](https://openalex.org/W2963646643) no revelaron una solución. La cobertura del índice es parcial y una consulta más amplia recibió HTTP 429.

## Comprobación editorial del 18 de diciembre de 2026

La [consulta directa](https://oeis.org/search?q=id:A394109&fmt=json) y el [historial de A394109](https://oeis.org/history?seq=A394109) coinciden en la revisión 5 del 10 de marzo de 2026. La ficha empieza en 1 y termina en a(10) = 138. La [página pública de borradores](https://oeis.org/draft/A394109) indicaba que no había cambios pendientes. Repetir la consulta antes de editar. La ausencia de términos en OEIS no acredita prioridad científica.

Según las [instrucciones de contribución](https://oeis.org/Submit.html) y la [guía de estilo](https://oeis.org/wiki/Style_Sheet), corresponde editar la ficha existente desde una cuenta de colaborador. Los términos consecutivos se añaden a Data y la ampliación puede acreditarse en Extensions. La firma se inserta con `~~~~`.

La [política sobre IA](https://oeis.org/wiki/Use_of_AI_for_OEIS_Submissions) (revisión aprobada el 5 de diciembre de 2026) exige autoría humana, comprobación de los resultados y comprensión de los programas. La persona responsable redactará los comentarios y las respuestas editoriales. La [nota de reproducción](review/oeis.md) es material interno. La política recomienda verificación formal al aportar pruebas asistidas por IA de conjeturas u observaciones empíricas existentes. La ficha consultada solo contiene la definición y los datos, sin conjetura sobre a(11). La propuesta prevista se limita a ampliar los datos.

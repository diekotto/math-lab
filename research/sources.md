# Dónde buscar la próxima partida

Revisión del 17 de diciembre de 2026. Nuestro catálogo de referencia es **Erdős Problems**. Para cada reto manda el enunciado de la fuente original. El estado de la investigación se contrasta por separado.

## Fuentes que usaría primero

| Fuente | Cuándo abrirla | Qué comprobar |
|---|---|---|
| [Erdős Problems](https://www.erdosproblems.com/) y [tabla de Bloom y Tao](https://teorth.github.io/erdosproblems/) | Para buscar por número, tema y tipo de solución. Empezaría por [posibles contraejemplos finitos](https://teorth.github.io/erdosproblems/?status=falsifiable). | La [clasificación es comunitaria](https://github.com/teorth/erdosproblems/blob/main/CONTRIBUTING.md). Revisar ficha, discusión, pruebas enlazadas y trabajos recientes. |
| [The Open Problems Project](https://topp.openproblem.net/) | Para jugar con dibujos, cortes, plegados y algoritmos geométricos. Sus fichas dan origen, resultados parciales y referencias. | El proyecto admite actualizaciones de fichas existentes. Mirar cuándo se revisó cada una y si ha cambiado el problema desde entonces. |
| [La Jolla Covering Repository](https://dmgordon.org/covering-designs/) | Para programar búsquedas con soluciones fáciles de comprobar. Por ejemplo, elegir el menor número de grupos de cinco personas para que cada pareja coincida al menos una vez. | Una construcción da una cota superior. Gordon remite al [repositorio de Acerbi](https://coveringrepository.com/) para mejoras posteriores. Comparar los mismos parámetros y buscar también cotas inferiores. |
| [OEIS](https://oeis.org/) | Para descubrir patrones y calcular un término desconocido mediante un algoritmo que podamos justificar. | Según el [glosario](https://oeis.org/wiki/Keywords), `more` pide más términos y `hard` indica que se desconoce el siguiente y puede ser difícil. Revisar fórmulas, comentarios, archivos de términos y referencias antes de reclamar novedad. |

## Cuándo ampliar la búsqueda

- El [American Institute of Mathematics](https://www.aimath.org/resources/) reúne listas de preguntas de sus talleres. Sirven para entender qué obstáculos interesaban a los especialistas en esa fecha. Buscar después los artículos que produjo el taller.
- El [Clay Mathematics Institute](https://www.claymath.org/millennium-problems/) es la fuente oficial para sus propios problemas del milenio. Útil para leer enunciados de gran alcance. Para jugar, buscar una pregunta concreta que podamos aislar.
- [Open Problem Garden](https://www.openproblemgarden.org/) ofrece pistas, sobre todo de grafos. Encontré publicaciones ajenas a las matemáticas en su actividad reciente. Solo usaría una ficha si se puede rastrear hasta otra fuente fiable.

## Cómo leer Erdős

Desde el 6 de octubre de 2026, según la [nota del proyecto](https://github.com/teorth/erdosproblems/blob/main/STATISTICS.md), la web principal dejó de mostrar estados. Para filtrar usamos la tabla o sus [datos YAML](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml). Ambos proceden de la misma base y cuentan como una sola fuente.

- `falsifiable` permite refutar con un ejemplo finito si la afirmación es falsa. `verifiable` permite probarla con un ejemplo finito si es verdadera. `decidable` reúne ambas posibilidades. Ninguna etiqueta garantiza que el cálculo sea asequible.
- La [guía de campos](https://github.com/teorth/erdosproblems/blob/main/CONTRIBUTING.md) distingue el estado matemático según lectores humanos, la formalización del enunciado y la de la solución. Incluso una fila marcada `open (Lean)` puede enlazar una solución formal pendiente de revisión humana.

## Dos números 64 para probar la escala

Ejemplos de lectura de las fuentes. Los niveles son nuestros. La revisión de novedad queda pendiente antes de elegir partida.

### Erdős 64 · 78/100

¿Puedes dibujar una red finita con al menos un punto en la que cada punto tenga al menos tres vecinos distintos y ningún ciclo simple tenga longitud 4, 8, 16, 32…? Usamos grafos simples, sin lazos ni aristas repetidas.

La [tabla](https://github.com/teorth/erdosproblems#table) clasifica la [conjetura de Erdős y Gyárfás](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/64.lean) como `falsifiable`. Un [preprint sobre contraejemplos mínimos](https://arxiv.org/abs/2609.28594) propone restricciones para acotar la búsqueda.

**Primera jugada.** Comprobar qué grafos podemos excluir gracias a esas restricciones. **Victoria.** Exhibir un grafo y certificar que evita todas las longitudes prohibidas, o demostrar que ninguno existe. Le doy 78 porque verificar un ejemplo pequeño es mucho más fácil que saber dónde buscarlo.

### TOPP 64 · 72/100

Pega cubos iguales cara con cara hasta formar un sólido cuya superficie sea topológicamente una esfera. ¿Puedes conseguir que sea imposible abrir esa piel por aristas de los cubos y extenderla en el plano en una sola pieza sin solapar caras?

La [ficha de TOPP](https://topp.openproblem.net/p64), revisada el 16 de diciembre de 2026, lo marca abierto. Hay [familias que se pueden desplegar](https://arxiv.org/abs/2407.01326) y [figuras imposibles si los cortes deben formar un único camino](https://arxiv.org/abs/1907.08433). El problema admite cortes ramificados.

**Primera jugada.** Intentar desplegar una de esas figuras permitiendo bifurcaciones. **Victoria.** Encontrar una figura y demostrar que fracasan todos los cortes admisibles, o demostrar que siempre hay un despliegue. Le doy 72 porque un dibujo convincente puede esconder un solo corte válido entre muchísimas alternativas.

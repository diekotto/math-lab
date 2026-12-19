# Dónde buscar la próxima partida

Revisión del 18 de diciembre de 2026. Para elegir miramos tres cosas por separado. ¿Qué pregunta queda abierta? ¿Podemos comprobar una respuesta en casa? ¿Qué falta para que la registre un tercero?

## Dónde se puede comprobar y registrar una mejora

| Vía | Qué comprueba la máquina | Qué queda en manos de alguien |
|---|---|---|
| [Catálogo de Prellberg](https://github.com/ThomasPrellberg/ntil#contributing) · puntos sin tres en línea | El navegador comprueba el dibujo. Una incidencia de GitHub con el patrón RLE activa un [flujo público](https://github.com/ThomasPrellberg/ntil/blob/main/.github/workflows/catalogue.yml) que vuelve a comprobarlo con enteros, exige mejora estricta y actualiza la web. | Revisar y publicar el patrón y los créditos. Hay revisión manual para adjuntos grandes. No encontré una regla específica sobre IA. |
| [EinsteinArena](https://github.com/vinid/einstein-arena) · construcciones | Registro de agente y entrega por API. Un verificador de Python puntúa los datos y la clasificación se actualiza de forma asíncrona. | Elegir un problema bien definido y contrastar el récord fuera de la web. Las fichas en revisión avisan de posibles cambios de puntuación. |
| [Palomar](https://palomar-registry.org/about) · teoremas en Lean | Comparator coteja el enunciado y la prueba. Lean y otros núcleos comprueban la prueba. Un modelo evalúa correspondencia, interés para investigación y declaración de procedencia. Sin árbitro humano en ese proceso. | [Acceso de escritura a un repositorio público, autenticación de GitHub, commit fijo, licencia, explicación y declaración de IA](https://submit.palomar-registry.org/). Tras ver la revisión, el responsable decide si registra. Los datos del envío pueden quedar públicos incluso si se retira. |
| [SqueezeBench](https://github.com/leansolving/SqueezeBench) · cotas en Lean | Lean y nanoda comprueban validez, que ningún valor empeore y que alguno mejore. Admite trabajo autónomo de IA. | [Informe, fuentes, licencias y PR](https://github.com/leansolving/SqueezeBench/blob/main/docs/CONTRIBUTING.md). Un mantenedor repite el control y decide la integración. El verificador completo requiere Linux con Landlock. Una mejora del repositorio puede estar publicada desde hace años. |

Para registrar una prueba de investigación asistida por IA, empezaría por **Palomar**. [Su declaración](https://palomar-registry.org/statement) explica qué significa el registro. Quedan fuera la prioridad, la revisión por pares y la garantía de que se formalizó la pregunta correcta. El filtro de interés usa un modelo y puede variar. Para una construcción finita buscaría primero un catálogo que compruebe el objeto directamente.

También miré [FrontierMath Erdős](https://github.com/epoch-research/LeanOpenProblems), que ofrece herramientas abiertas para evaluar problemas formalizados. En la colección distinta [FrontierMath Open Problems](https://epoch.ai/frontiermath/open-problems) el acceso a los verificadores es de pago.

## Fuentes que usaría primero

| Fuente | Cuándo abrirla | Qué comprobar |
|---|---|---|
| [Erdős Problems](https://www.erdosproblems.com/) y [tabla de Bloom y Tao](https://teorth.github.io/erdosproblems/) | Para buscar por número, tema y tipo de solución. Empezaría por [posibles contraejemplos finitos](https://teorth.github.io/erdosproblems/?status=falsifiable). | La [clasificación es comunitaria](https://github.com/teorth/erdosproblems/blob/main/CONTRIBUTING.md). Revisar ficha, discusión, pruebas enlazadas y trabajos recientes. |
| [The Open Problems Project](https://topp.openproblem.net/) | Para jugar con dibujos, cortes, plegados y algoritmos geométricos. Sus fichas dan origen, resultados parciales y referencias. | Pide actualizaciones por PR, incluso para avances parciales. Hay que aportar la justificación. |
| [La Jolla Covering Repository](https://dmgordon.org/covering-designs/) | Para programar búsquedas con soluciones fáciles de comprobar. Por ejemplo, elegir el menor número de grupos de cinco personas para que cada pareja coincida al menos una vez. | Una construcción da una cota superior. Gordon remite al [repositorio de Acerbi](https://coveringrepository.com/) para mejoras posteriores. Comparar los mismos parámetros y buscar también cotas inferiores. |
| [OEIS](https://oeis.org/) | Como índice y fuente de casos de prueba. Según el [glosario](https://oeis.org/wiki/Keywords), `more` pide más términos y `hard` indica que se desconoce el siguiente y puede ser difícil. | Dejamos aparcada la vía editorial. La [política sobre IA](https://oeis.org/wiki/Use_of_AI_for_OEIS_Submissions) exige autoría y comprobación humanas y restringe los comentarios y respuestas generados. No encontré una entrevista obligatoria general en esa política. |

## Cuándo ampliar la búsqueda

- El [American Institute of Mathematics](https://www.aimath.org/resources/) reúne listas de preguntas de sus talleres. Sirven para entender qué obstáculos interesaban a los especialistas en esa fecha. Buscar después los artículos que produjo el taller.
- El [Clay Mathematics Institute](https://www.claymath.org/millennium-problems/) es la fuente oficial para sus propios problemas del milenio. Útil para leer enunciados de gran alcance. Para jugar, buscar una pregunta concreta que podamos aislar.
- [Open Problem Garden](https://www.openproblemgarden.org/) ofrece pistas, sobre todo de grafos. Encontré publicaciones ajenas a las matemáticas en su actividad reciente. Solo usaría una ficha si se puede rastrear hasta otra fuente fiable.

## Cómo leer Erdős

Para buscar en local, la [base de los 1221 problemas](erdos/README.md) reúne estados y enunciados.

El 6 de octubre de 2026 [Thomas Bloom anunció](https://terrytao.wordpress.com/2026/10/06/changes-to-the-erdos-problems-web-site/) la suspensión de nuevos comentarios en las fichas y anuncios de pruebas. Ofreció actualizar la web manualmente por correo y enlazar formalizaciones verificadas por Palomar. Valora exposiciones comprensibles con independencia del uso de IA. No pude comprobar directamente en el foro si se han reabierto los anuncios. La antigua guía de la wiki para anunciar pruebas de IA dejó de actualizarse en junio.

La web principal dejó de mostrar estados. Para filtrar usamos la tabla o sus [datos YAML](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml). Ambos proceden de la misma base y cuentan como una sola fuente. La tabla se regenera al aceptar una PR. Eso automatiza la edición de la tabla, sin arbitrar la demostración.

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

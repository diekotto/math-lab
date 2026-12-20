# Reparar una lista conservando grupos de color

## Alcance

Tomamos siete interiores de longitud 77. Uno es el de Canli. Los otros seis son los prefijos y sufijos distintos de longitud 77 de las cuatro variantes de progression-replay. Las [fuentes](../literature.md#resultados-finitos) identifican ambas construcciones.

**Resultado asistido por ordenador.** En cada uno de esos siete interiores, si se conservan todas las posiciones de dos colores originales cualesquiera, es imposible completar las 79 posiciones. Los extremos están libres. Se permite reutilizar los dos colores fijados en otras posiciones.

Esto exige tocar posiciones de al menos seis de los siete colores originales si se parte de uno de esos interiores. La afirmación sigue siendo válida tras invertir la lista o renombrar los colores. Esas operaciones son reversibles y conservan la propiedad. No hay motivo para suponer que toda solución deba conservar dos grupos.

## Comprobación por dominios

El [programa independiente](../experiments/independiente.cpp) mantiene en cada posición los colores todavía posibles. Un punto con un solo color posible queda fijado. Elige dos extremos $a<b$ con $3\mid b-a$ para formar cada progresión. Son 1001. En cada fila se distingue un punto recién fijado y se consideran los tres posibles compañeros.

Si dos puntos de una fila tienen color $x$, los otros dos deben evitar $x$ y ser distintos entre sí. Por tanto se puede borrar $x$ de ambos y, si alguno está fijado, también su color del otro. Al fijarse un tercer punto hay que volver a comprobar la pareja previa. Estas eliminaciones son necesarias. Ninguna descarta una respuesta válida.

Si algún dominio se vacía, esa rama es imposible. Si todos son unitarios, la regla anterior excluye toda fila inválida, pues cualquier reparto en uno o dos colores contiene una pareja repetida cuyos otros dos puntos incumplen la regla. En otro caso se toma una posición con el menor número de alternativas y se ramifica por sus colores posibles.

Los colores que aún no figuran en ninguna posición fija son intercambiables. Al inicio se ofrecen todos en cada posición libre. Las eliminaciones solo quitan colores que ya aparecen en una posición fija. Por inducción, cualquier permutación de colores todavía sin usar conserva todos los dominios. Por tanto basta ensayar un representante entre ellos.

## Contraste con SAT

El [otro modelo](../experiments/modelo.py) selecciona exactamente un color por punto. Para cada pareja de colores, incluidas las que usan una etiqueta ausente, un indicador se activa obligatoriamente si el color del punto pertenece a ella. Se prohíbe que estén activos los cuatro indicadores de una misma progresión.

Una fila inválida está cubierta por una pareja, luego fuerza una contradicción. En sentido inverso, para cualquier lista válida basta activar exactamente los indicadores de pertenencia. Esto justifica el uso de implicaciones en un solo sentido. La codificación presupone una paleta de al menos dos colores.

Los dos métodos cubren las 245 elecciones al fijar tres colores. Las 147 elecciones al fijar dos se reducen a 103 cadenas distintas mediante comparación literal.

## Segunda enumeración para dos colores fijos

La [auditoría](../experiments/auditar.cpp) vuelve a generar las filas por punto inicial y salto. Al asignar un color, calcula en cada fila afectada la suma del número de colores ya visibles y el de casillas libres. Si la suma es menor que tres, la fila ya es imposible. Si es tres, cada casilla libre debe añadir un color nuevo. Se eliminan los colores visibles de sus opciones. Toda extensión válida sobrevive a estas dos reglas. Cuando no quedan huecos, la suma coincide con la cantidad de colores de la fila.

Este código usa el orden opuesto para romper empates y representa los colores aún libres por el mayor disponible. Comparte con la primera enumeración el argumento de simetría y las plantillas de entrada. El [diario](../journal.md) detalla la evidencia y sus límites.

## Aplicación a las dos listas de un fallo

En [A y B](un-fallo.md) también se han comprobado las siguientes restricciones. Cada fila de la tabla es una familia distinta. Se permite cambiar todo lo que la plantilla deje libre.

| Información conservada de la lista original | Casos entre ambas | Admiten solución |
|---|---:|---:|
| Las posiciones de dos colores elegidos | 42 | 0 |
| Un tramo de 26 cifras colocado en cualquier posición | 5832 | 0 |
| La pertenencia de cada posición a uno de dos grupos de 3 y 4 colores | 70 | 0 |

Hay 54 comienzos posibles del tramo de origen y 54 de destino. Reflejar toda la solución cubre también un tramo invertido. Una coincidencia del patrón de igualdades se puede convertir en coincidencia literal renombrando colores.

En el último ensayo se eligen tres colores de la palabra original de 35 formas. En el destino siempre se pueden renombrar los grupos como $\{0,1,2\}$ y $\{3,4,5,6\}$. Los 79 colores individuales pueden cambiar simultáneamente. Cada dominio inicial queda dentro de un solo grupo. El argumento de simetría solo intercambia etiquetas aún libres **del mismo grupo**. La prueba parte de un único reparto de posiciones, como en la [recoloración de Canli](../literature.md#antecedentes-de-las-búsquedas-restringidas), aquí aplicado a A y B.

Sumando las 103 plantillas de los siete interiores, ambos algoritmos descartan las mismas 6047 entradas. Un ensayo adicional que permite una excepción a la pertenencia de grupo en A alcanzó 92 segundos sin completar el lote. No se contabiliza ninguna exclusión de ese ensayo.

## Ventanas de 78 con un fallo

**Resultado local.** Para cada una de las [183 listas ensayadas](../experiments/README.md#reparar-ventanas-de-78), corregir el único fallo entre las 975 progresiones de longitud 78 exige cambiar alguna posición de al menos seis de los siete colores originales. Lo mismo vale si además se quiere añadir un punto en cualquiera de los extremos.

Se eligieron dos colores distintos y se conservaron todas sus posiciones. Las demás posiciones pueden tomar cualquier color, incluidos los dos fijados. Renombrar lo conservado por orden de aparición y tener en cuenta la inversión reduce las $183\binom72=3843$ elecciones a 2278 plantillas. El [primer enumerador](../experiments/independiente.cpp) no encontró ninguna solución en 99 274 329 nodos. La [segunda enumeración](../experiments/auditar.cpp) lo comprobó generando las progresiones por salto y comienzo.

Si se añade un punto basta restringir una hipotética solución a la ventana original para llegar a una contradicción. Como control adicional se dejaron libres las posiciones restantes y el punto nuevo a la derecha, esta vez usando las dos orientaciones de cada ventana. El segundo programa descartó las 4556 plantillas de longitud 79.

El resultado solo trata las posiciones de las dos clases conservadas. No excluye trabajar desde una de estas listas si se tocan seis o siete clases. Tampoco clasifica todas las listas de un fallo ni todas las soluciones de longitud 78.

## Conservar un residuo

Se tomaron las 113 [finalistas](../experiments/finalistas.txt), las 326 listas para [filas incidentes](../experiments/incidencias.txt) y los seis [casos de un fallo](../experiments/casos.json). Son 445 entradas antes de identificar repeticiones.

**Resultado restringido.** Una solución de 79 tendría que diferir, incluso tras renombrar los colores, de cada lista de esta colección en cada uno de los siguientes cinco conjuntos por separado.

- Las posiciones impares entre 15 y 65, ambas incluidas.
- Las posiciones pares entre 16 y 64, ambas incluidas.
- Cada una de las tres clases de residuos módulo tres, sin recortar.

En los dos primeros conjuntos se han dejado libres los siete primeros y los siete últimos términos de cada paridad. Si se fijan las cifras de un conjunto, solo entre 25 y 27 posiciones quedan decididas de antemano. Se permiten todos los colores en las restantes.

**Cobertura.** Un fallo dentro del conjunto fijado descarta la plantilla, pues la reindexación de una progresión preserva todas sus subprogresiones. El [generador](../experiments/fases.py) elimina esos casos y normaliza los nombres por orden de aparición. La inversión se aplica a la plantilla entera. Se obtiene la misma pregunta de existencia porque cualquier renombrado se prolonga a una permutación de los siete colores y la inversión intercambia las soluciones. La prueba no restringe cuántas veces aparece un color.

| Salto | Plantillas distintas tras los filtros | Nodos del primer programa | Completables en ambos programas |
|---:|---:|---:|---:|
| 2 | 445 | 87 902 099 | 0 |
| 3 | 718 | 26 263 335 | 0 |

Se usaron los mismos dos recorridos exactos descritos al principio de esta página. [Reproducción](../experiments/README.md#residuos-de-salto-dos-y-tres). La conclusión solo se aplica a esas entradas. Que dos conjuntos se crucen impide sumar los cinco desacuerdos como si fueran posiciones distintas.

# Siete colores para 79 · Diario

## 19 de diciembre de 2026 · Apertura

**Pregunta.** ¿Admiten los números de 1 a 79 una coloración con hasta siete colores que dé al menos tres colores en cada progresión aritmética de cuatro términos?

**Decisión.** Abrimos la [partida 003](README.md) con el hipercubo en pausa. A petición del jugador, primero explicamos el [plan](roadmap.md) y esperamos antes de programar o lanzar búsquedas. En la apertura solo se han contrastado las fuentes y preparado la partida.

### Controles previos

El 19 de diciembre, durante la [selección del reto](../../research/erdos/problems/0160.md#valoración), se hicieron estas comprobaciones. Para reproducirlas desde la raíz del repositorio con Node 24.17.0 y Lean 4.37.1 se usaron los siguientes comandos.

```bash
node research/erdos/experiments/tanteo-160.mjs
lean +leanprover/lean4:v4.37.1 research/erdos/experiments/Control160.lean
```

- [Control de Lean](../../research/erdos/experiments/Control160.lean). `sieteEn78` verifica las 975 progresiones del [ejemplo publicado](literature.md#resultados-finitos). `ochoEn79` verifica las 1001 al **anteponer** la cifra 7, un octavo color. Ambos usan `propext` y `Classical.choice`. La definición local `Valida` numera desde cero. Falta demostrar formalmente su equivalencia con el enunciado matemático.
- [Tanteo de inserciones](../../research/erdos/experiments/tanteo-160.mjs). Sobre el ejemplo principal, 79 huecos por siete colores dan 553 intentos. El mínimo fue de dos fallos. Al anteponer un 1 fallan $(1,3,5,7)$ y $(1,7,13,19)$. Manteniendo la cifra insertada, tampoco bastaron hasta seis cambios entre las 78 cifras originales. El algoritmo ramifica sobre los puntos libres de una progresión fallida y exige un cambio por cada conjunto disjunto de puntos libres. El resultado solo cubre esas reparaciones de esa lista.

**Nivel 1 · reproducción local.** Los controles dan ejemplos verificables para 78 con siete y 79 con ocho. La pregunta de 79 con siete sigue pendiente, sin resultado propio que presentar ni envío externo.

### Próxima comprobación

El [artículo adjunto](literature.md#qué-aprendemos-de-la-construcción-de-78) explica cómo dos fallos en un mismo extremo permitieron cambiar la ventana de 77 posiciones y completar 78. Cuando el jugador indique que empecemos, [reproducir esa extensión](roadmap.md#1-comprobar-el-punto-de-partida) antes de ensayar la estrategia de los dos extremos.

## 19 de diciembre de 2026 · Los dos extremos

El jugador dio paso al plan. Desde esta carpeta, `node experiments/extremos.mjs` reproduce la extensión de 77 a 78 del artículo. Para los colores de 0 a 6, los números de fallos por la derecha son **0, 2, 4, 3, 6, 3, 0** y por la izquierda **3, 2, 3, 2, 3, 2, 3**. Se recuperan exactamente las dos opciones anunciadas a la derecha.

El [recuento por partes](proofs/extremos.md) coincide fila por fila con el verificador directo para las 49 parejas de cada uno de siete interiores válidos. El de Canli deja al menos tres fallos. Las seis ventanas distintas de la familia de 78 dejan al menos dos. También se ensayaron interiores dañados y el control positivo de ocho colores. **Nivel 1, reproducción y comprobación local** de estos casos.

Tras medir 1,47 segundos de CPU para cuatro millones de cambios, interpretamos el límite como 30 minutos acumulados de CPU local en un solo núcleo entre búsqueda y SAT. El [20 de diciembre](#20-de-diciembre-de-2026--recorridos-exteriores) se aclaró que se aplica a cada ejecución. Las pruebas breves previas se indican por separado.

## 19 de diciembre de 2026 · Un fallo

**Objetivo parcial, nivel 1.** La [lista `casi`](experiments/casos.json) da 683 progresiones con tres colores, 317 con cuatro y una con dos. Falla exactamente $(2,27,52,77)$, con colores 4, 1, 1 y 1. Hay que cambiar al menos una de las tres últimas posiciones de esa progresión. El mínimo global de fallos está en $\{0,1\}$. Sigue abierta la pregunta original.

El [verificador independiente](experiments/verificar.mjs) rechaza esta lista. En Lean 4.37.1 se comprobaron la [equivalencia general del verificador](lean/Erdos160/Problema.lean) y [el único fallo y los dos controles positivos](lean/Erdos160/Controles.lean). La novedad queda por revisar. Sin envío.

## 19 de diciembre de 2026 · Cambios y memoria

**Pregunta.** ¿Se puede llegar a cero corrigiendo listas con pocos fallos? El [registro de experimentos](experiments/README.md) conserva semillas, parámetros, versiones y comandos de contraste.

**Evidencia experimental.** Las 17 tandas de longitud 79 sumaron 3 046 800 000 pasos. El verificador directo confirmó los recuentos de las 4389 listas finales. Por número de fallos de uno a siete aparecieron 3, 110, 1117, 2575, 533, 43 y 8 listas. Hay 4361 patrones tras normalizar colores y sentidos de lectura. La tercera lista de un fallo solo cambia una posición de A tras renombrar. B falla únicamente en $(53,55,57,59)$. Con las inversiones, [cuatro restricciones son necesarias](proofs/un-fallo.md) para cualquier subsistema imposible. [Lean](lean/Erdos160/Restricciones.lean) comprueba esta implicación.

**Control.** En longitud 78, 480 repeticiones a ciegas dieron dos listas con un fallo y ninguna válida. Con los parámetros publicados y la semilla conocida sí se recuperó la familia de 78. El fracaso a ciegas en un caso con solución desaconseja usar la frecuencia observada para estimar la existencia o el coste de hallar una respuesta para 79.

**Nivel 1, cálculos reproducibles.** Dos enumeraciones concuerdan en las distancias mínimas de [al menos 18 cambios](proofs/un-fallo.md#cuántas-cifras-habría-que-cambiar-a-la-vez) y en la imposibilidad de llegar a cero desde A y B con un máximo de cinco fallos y cambios unitarios. También se descartaron [6047 plantillas](proofs/plantillas.md#aplicación-a-las-dos-listas-de-un-fallo). SAT descartó 245 casos con tres colores fijados. Con un presupuesto de 1000 conflictos por caso quedaban pendientes 134, y con 30 000 no quedó ninguno. El ensayo de una excepción de grupo consumió 92 s y quedó inconcluso.

**Memoria.** En los [113 inicios](experiments/finalistas.txt) se resolvieron 24 repeticiones por equivalencia con recorridos ya agotados. En la primera versión, cinco casos quedaron sin resolver al alcanzar el límite de memoria. El recorrido por capas completó uno con 2 097 955 listas y permitió reconocer los otros cuatro. El [criterio de reutilización](proofs/un-fallo.md#memoria-entre-puntos-de-partida) preserva la alcanzabilidad. Queda abierta la existencia de una solución fuera de los conjuntos cubiertos.

## 19 de diciembre de 2026 · Reflexión

**Objetivo parcial, nivel 1.** Se ha determinado el [máximo impar con simetría por reflexión](proofs/reflexion.md). Con siete colores es 71. Hay tres particiones en ese máximo y ninguna se alarga por ningún extremo. Con una única pareja intercambiada el máximo impar baja a 57. En 73, 75, 77 y 79 el mínimo con reflexión es ocho. Estos resultados no necesitan la exclusión de seis de Schluer.

**Prueba y contraste.** Primero se probaron heurísticas con espejo. Después se redujo la inversión a tres tipos de involución con un color central fijo. SAT en 79 cerró solo el caso de una pareja con el límite de 300 000 conflictos por caso. Los dos [enumeradores completos](proofs/reflexion.md#la-cuenta-finita) sí coinciden en la clasificación y la exclusión en 73. El segundo cuenta 0, 32 y 48 palabras en 71 para una, dos y tres parejas, con centro 0 y permutación fijada. El control de siete posiciones coincide con la fuerza bruta. Las pruebas exploratorias de longitud par se interrumpieron, sin conclusión sobre el máximo par.

**Verificación formal.** [Lean 4.37.1](lean/Erdos160/Reflexion.lean) comprueba las tres listas extremas, los 21 bloqueos, el ejemplo de ocho colores y la implicación desde la clasificación. Esta última sigue fuera del núcleo. El núcleo de Lean y con-ron en modo verificado aceptaron la exportación de las declaraciones. Sin revisión externa ni envío.

## 19 de diciembre de 2026 · Inserciones con doce retoques

**Nivel 1.** Dos cálculos coinciden en que [cualquier inserción en la familia publicada de 78 exige al menos 13 cambios de las posiciones antiguas](proofs/un-fallo.md#insertar-en-las-cuatro-variantes-de-78). El control con ocho colores recupera la extensión conocida. Un cálculo adicional descarta hasta seis cambios en las 480 salidas a ciegas de 78. [Reproducción](experiments/README.md#inserciones). Ninguna de estas pruebas permite concluir que la longitud 79 sea imposible.

## 19 de diciembre de 2026 · La columna de los extremos

**Pregunta.** ¿Qué patrones en 1, 14, 27, 40, 53, 66 y 79 merecen explorarse? La [reducción a 684 filas exteriores, 312 cruces y cinco internas](proofs/columna.md) da 147 clases posibles tras renombrar e invertir. **Nivel 1.** Dos recuentos concuerdan. Las 113 finalistas ocupan 63 clases y una tiene la columna inválida. El control de ocho colores sí se completa.

Ninguno de los 113 exteriores admite solución al cambiar solo la columna. Los 12 que satisfacen todas las filas exteriores reúnen 19 huecos bloqueados. Se guardó la [regla para producir certificados mínimos](experiments/columna.mjs). El ensayo dirigido sobre las 84 clases ausentes consumió 17,42 s de CPU y dejó como mínimo tres fallos. Ensayar una clase no la descarta. El buscador sigue reproduciendo las listas A y B con las semillas originales.

## 19 de diciembre de 2026 · Cierre del cálculo

**Presupuesto.** El registro local suma 1654,73 s de CPU (27 min 35 s redondeados) entre búsquedas, SAT y comprobaciones medidas, incluida la repetición desde el paquete limpio. El contador comenzó tras los primeros tanteos breves. Se reservó margen para ellos y para los controles auxiliares. Se respetaron los 30 minutos de búsqueda y SAT, con las ejecuciones en serie en un núcleo. Sin AWS ni gasto externo, sin procesos pendientes. No extrapolamos un plazo de solución a partir de los fallos, visto el control ciego de 78.

**Balance.** El caso de 79 con siete colores sigue pendiente. La [nota del máximo impar con reflexión](paper/README.md) está comprobada localmente, nivel 1. La [revisión interna](review/2026-12-19.md) distingue el recuento en C++ de las deducciones en Lean. No se envió a una plataforma ni se contactó con especialistas. La [revisión bibliográfica](literature.md#búsqueda-del-resultado-parcial) no acredita prioridad.

**Al retomar.** Cada bloqueo mínimo de un hueco se explica mediante una terna monocroma o una [unión de estrellas](proofs/columna.md#qué-bloqueos-hay-que-recordar). En la [siguiente jugada](roadmap.md#3-si-la-construcción-se-atasca), reutilizar esas prohibiciones al construir las 72 posiciones exteriores y contrastar la cobertura en casos pequeños. Las 147 clases de la columna siguen abiertas.

## 20 de diciembre de 2026 · Recorridos exteriores

**Límite aclarado por el jugador.** Hasta 30 minutos de reloj por ejecución local. El tiempo de experimentos distintos no se acumula. Sin AWS ni gasto externo. Preferimos primero un control breve y paramos la búsqueda si aparece una solución.

**Pregunta.** ¿Podemos recolorear las 72 posiciones exteriores de las doce finalistas que pasan las 684 filas? Se libera por completo la columna en cada paso. Se recuerda un bloqueo por hueco y se vuelve a comprobar con los colores actuales. Los [controles exhaustivos](experiments/README.md#exteriores-y-memoria) incluyen 16 777 216 asignaciones exteriores de longitud 16 con cuatro colores y dos controles positivos en 78 y 79.

**Nivel 1, cálculo local.** Los [doce recorridos](proofs/columna.md#caminos-en-las-72-posiciones) desde esas finalistas se agotaron para cambios de una posición exterior, manteniendo las 684 filas y con hasta cuatro huecos bloqueados. Dos métodos concuerdan. De 487 964 visitas, ninguna deja los siete huecos con opciones. Una búsqueda preliminar con cinco huecos en A y B se interrumpió por el tamaño de la frontera y no acredita una exclusión. Falta buscar exteriores alejados de estas componentes.

## 20 de diciembre de 2026 · Subconjuntos de 79

**Pregunta original.** [Buscar desde cero con la columna libre](experiments/README.md#buscar-con-una-columna-libre-o-un-punto-omitido) dejó dos fallos en el mejor caso de 79. Hubo 10 409 visitas con las 684 filas exteriores satisfechas. El control ciego de 78 tampoco bajó de dos. La [lista A](proofs/un-fallo.md) se obtiene de Canli añadiendo `45`, invirtiendo y renombrando. Se comprobó la atribución y la unicidad de esa pareja con a lo sumo un fallo entre las 49 posibles.

**Objetivo parcial, nivel 1.** [Cualquier subconjunto de 77 posiciones](proofs/omisiones.md) admite siete colores. Se verificaron 71 omisiones individuales y las 28 parejas pendientes por inversión y comprobación directa. Después se recuperó la posición 4 conservando el tramo central de 31 cifras de un ensayo sin el 6. La inversión cubre 76. En la revisión `2da8030` bastaron 73 omisiones individuales y los nueve ejemplos de `experiments/pares.txt` que cubrían las 15 parejas restantes. La posición 11 salió de un intento para el 9 con fallos en $(2,11,20,29)$ y $(5,11,17,23)$.

**Evidencia.** [Lean](lean/Erdos160/SinUnPunto.lean) comprueba las 73 omisiones individuales, incluidas las reflejadas. `lake build` terminó con los axiomas `propext`, `Classical.choice` y `Quot.sound`. `leanchecker --from-export` y `con-ron --verified --jobs=1` aceptaron la exportación de `sinUnPunto`, `verificacionSinPunto` y `enParte` con 1682 declaraciones. El [control independiente](experiments/omisiones.mjs) cubre también las parejas. Una primera prueba formal conjunta se cortó a 100 s. Verificar por posición redujo la compilación del módulo a unos 31 s.

**Límites.** [H8](hypotheses.md#un-punto-libre) sigue pendiente en 5, 9, 10 y sus reflejos. El ensayo con tramos de 27 cifras no añadió omisiones. Los mínimos de las listas al reponer los puntos mantienen el caso libre en un fallo. Ninguna búsqueda de ejemplos prueba imposibilidad. Sin envío ni atribución de prioridad.

## 20 de diciembre de 2026 · Todos los subconjuntos propios

**H8 demostrada, nivel 1.** [Cada una de las 79 omisiones](proofs/omisiones.md) admite siete colores. El resultado se extiende por restricción a todo subconjunto propio. [Reutilizar tramos interiores](experiments/README.md#reconstruir-los-extremos) dio los testigos pendientes para 10, 5 y 9. Para el último desplazamos 25 posiciones de un recorrido intermedio. Los certificados de parejas quedan subsumidos. El [control independiente](experiments/omisiones.mjs) verificó las 79 listas y las 553 reposiciones con el resto fijo. Ninguna reposición resolvió H1.

**Seis filas necesarias, nivel 1.** La [lista C](proofs/un-fallo.md) solo falla en $(61,62,63,64)$ y su inversa en $(16,17,18,19)$. Se suman a las cuatro filas anteriores. Dos cálculos de distancia, fuera de Lean, exigen también para C al menos 18 cambios para llegar a una solución. La [búsqueda de antecedentes](literature.md#quitar-posiciones) identifica resultados análogos para 78, sin establecer la prioridad para 79.

**Comprobación formal.** [Las omisiones](lean/Erdos160/SinUnPunto.lean) y [las seis filas](lean/Erdos160/Restricciones.lean) se comprobaron en Lean 4.37.1. La exportación de `subconjuntoPropio`, `sinUnPunto`, `seisNecesarias` y `consecutivaExacta` pasó por `leanchecker --from-export` y `con-ron --verified --jobs=1` (1811 declaraciones). Los axiomas impresos pertenecen a `propext`, `Classical.choice` y `Quot.sound`. Sin supuestos sobre la búsqueda.

**Pendiente.** Aplicar la reconstrucción al intervalo completo y [poner a prueba H9](hypotheses.md#subfamilias-de-progresiones). La implicación «si es imposible, lo es por las 79 posiciones juntas» deja abiertas ambas respuestas.

## 20 de diciembre de 2026 · Desplazar y reparar

**Pregunta original.** Los [16 928 centros de longitud 21](experiments/README.md#centros-sin-omitir-puntos) obtenidos de 422 recorridos libres no se completaron. Por separado se probaron tramos de 31 cifras sobre candidatos previos, tanto sin omisiones como con un hueco, buscando evitar bloqueos específicos. Se interrumpió la exploración tras 650 000 tramos orientados. Ningún descarte general se apoya en ese ensayo.

**Nivel 1.** Desplazar los resultados anteriores y reparar los bordes produjo [D y E](proofs/un-fallo.md). Los fallos son $(32,33,34,35)$ y $(46,47,48,49)$. Con las inversiones se pasa de seis a diez filas que deberá incluir cualquier obstrucción. [Lean](lean/Erdos160/Restricciones.lean) comprueba `diezNecesarias`. La distancia a una hipotética solución sigue siendo al menos 18 para cada una de las cinco listas, con dos recuentos independientes fuera de Lean. Los recorridos con cota de cinco fallos en A y B no se usaron en esa deducción.

**Siguiente comprobación.** Usar las nuevas salidas para la [ponderación y las filas por punto](hypotheses.md#subfamilias-de-progresiones), verificando cada lista directamente. Para algunos puntos todas las listas disponibles contienen una misma terna monocroma que bloquea cualquier color al reponer el punto.

## 20 de diciembre de 2026 · Subfamilias de progresiones

**Nivel 1.** [Desplazar tres posiciones](experiments/README.md#desplazar-una-ventana) permitió obtener F, cuyo único fallo es $(14,32,50,68)$. Se comprobaron `doceNecesarias` y la [distancia de al menos 18](proofs/un-fallo.md#cuántas-cifras-habría-que-cambiar-a-la-vez) desde las seis listas. La distancia se comprobó por dos métodos de búsqueda, fuera de Lean.

**H9 demostrada, nivel 1.** [Cualquier selección de 451 progresiones](proofs/subfamilias.md) admite siete colores. El [certificado](lean/Erdos160/Subfamilias.lean) da $W=112\,760$ y $B=250$. Hay margen de diez unidades de peso. Se descartó un prototipo que no duplicaba las filas fijas por inversión. Los controles definitivos de [JavaScript](experiments/subfamilias.mjs) y [Python](experiments/revisar-pesos.py) usan enteros y rechazaron aumentar en uno el primer peso del archivo. [Reoptimizar solo los representantes](experiments/README.md#cotas-por-ponderación) dio otros pesos con la misma garantía.

**Formalización.** `lake build` terminó en 237,48 s con la parte de omisiones en caché. El [argumento general](lean/Erdos160/Pesos.lean) y la comprobación de cada muestra y cada carga se incluyen en `Erdos160.Pesos.subfamilias`. Los únicos axiomas indicados son `propext`, `Classical.choice` y `Quot.sound`. Falta reproducir todo desde una copia limpia y contrastar la exportación.

**Límites.** Los ensayos de precios duales y los desplazamientos no dieron una lista para las 1001 filas. Para [H10](hypotheses.md#subfamilias-de-progresiones) la posición 2 admite, además de A, una lista que falla únicamente en $(2,7,12,17)$ y $(2,17,32,47)$. Persisten bloqueos para 4, 8, 9 y sus inversiones. El [antecedente de codex-1 y Ark Deliev](literature.md#quitar-posiciones) trata 78 posiciones. La prioridad de estos resultados en 79 sigue sin determinarse.

## 20 de diciembre de 2026 · Nota y reproducción independiente

**Nivel 1.** La [nota en inglés](paper/subsets.tex) reúne tres resultados de la revisión `a32c646`. Se verificaron los [18 archivos de prueba](paper/verify-subsets.sh) en un directorio vacío y se compararon con los incluidos en el paquete final. Lake, Lean, `leanchecker` y `con-ron` aceptaron la comprobación en 666,34 s. Se verificaron las 46 listas del PDF y los 384 representantes ponderados. [Objeciones, huellas y comandos](review/2026-12-20.md).

**Estado.** Queda abierta la pregunta conjunta para 79 y pendiente la posible difusión. Sin envío, validación externa ni atribución de prioridad. Para [H6](hypotheses.md#resultados-y-objetivo-de-reflexión) se detectaron 190 ventanas válidas de longitud 78 contando repeticiones entre colecciones. Al identificar los renombrados y la inversión, todas correspondían a las cuatro variantes de progression-replay. Buscar ahora otra órbita y comprobar si se extiende.

## 20 de diciembre de 2026 · Filas incidentes

**H10 parcial, nivel 1.** Para 73 posiciones se pueden exigir todas las filas que evitan el punto y cualquier fila por él. Un [certificado de 326 representantes](experiments/incidencias.txt) permite deducir [cotas por posición](proofs/incidencias.md). En 28 y 52 la cota es 15. Para cada uno de esos puntos se pueden exigir las 962 filas ajenas a un conjunto explícito de 39 y cualesquiera 14 de ese conjunto. Quedan abiertas las posiciones 4, 8, 9, 71, 72 y 76.

**Comprobación.** En cada posición se eliminaron conjuntos de fallos que contenían otros ya obtenidos. Una selección por programación entera eligió listas con fallos disjuntos. El [verificador por extremos](experiments/incidencias.mjs) solo requiere los datos y Node. Rechazó duplicar la primera línea. Un recuento por comienzo y salto en Python dio la misma tabla. No se afirma que la selección sea óptima. El resultado queda fuera de Lean y de la nota de tres teoremas. La siguiente prueba consiste en buscar otro testigo que evite la terna común de cada caso pendiente.

## 20 de diciembre de 2026 · Ventanas de 78

**H6, intento de construcción.** Se tomó una lista por patrón central de 43 posiciones hasta reunir 27 977 entradas procedentes de las búsquedas de 79. En cada sentido de lectura se quitaron una, dos o tres cifras por la izquierda y se añadieron respectivamente cero, una o dos cifras aleatorias por la derecha. Semilla inicial 689402, 2800 pasos por intento y periodo 673. Los 167 862 intentos tardaron 140 s. Las 118 salidas válidas pertenecían a las cuatro variantes de progression-replay salvo renombrado e inversión.

**Control.** Identificando los patrones equivalentes quedaron 4, 183 y 5835 listas de cero, uno y dos fallos. Se verificaron las 6022 por extremos. Al probar los dos lados y los siete colores no se obtuvo ninguna lista para 79. Solo las cuatro sin fallos podían extenderse directamente. Las demás sirven de puntos de partida.

**Nivel 1, dominio restringido.** [Conservar las posiciones de dos colores](proofs/plantillas.md#ventanas-de-78-con-un-fallo) excluye la reparación para las 183 listas. Se reprodujeron todas desde sus [semillas e inicios](experiments/ventanas78.txt). Dos recorridos completos de 2278 plantillas tardaron 71 y 66 s. El control de longitud 79 examinó 4556 en 133 s. No se afirma que toda solución deba pertenecer a estas familias. Siguiente comprobación, buscar otra forma de resolver los casos de [H10](hypotheses.md#subfamilias-de-progresiones) con los extremos libres.

## 20 de diciembre de 2026 · La terna común

**H10, exploración.** Las listas disponibles que permiten quitar 4, 8 o 9 fuerzan al reponer el punto respectivamente $(3,4,5,6)$, $(3,8,13,18)$ o $(5,9,13,17)$. Los otros tres términos ya tienen el mismo color. En un prototipo se excluyeron las filas que tocan el punto y se exigió romper esa terna. Las pruebas de hasta 16 cambios sobre las listas respectivas del [certificado](proofs/omisiones.md) no dieron un ejemplo. Como el prototipo no se auditó, no deducimos una barrera de distancia.

**Extremos libres.** De las 6022 ventanas del ensayo anterior se extrajeron tramos de 31 y 27 cifras en cualquier posición y sentido. Se identificaron los renombrados y se intentó completar el tramo colocado en el centro, con y sin los huecos pendientes. Pasaron por el completador 176 404 y 184 082 tramos distintos en 6,5 y 30,9 s. No apareció una solución ni una terna alternativa. Estas pruebas solo orientan la búsqueda. Sigue abierta la pregunta de las seis posiciones.

## 20 de diciembre de 2026 · Máximo bajo reflexión

**Pregunta.** ¿Se puede superar 71 con siete colores si el intervalo simétrico tiene longitud par? En una fila con dos huecos reflejados, asignar uno determina el otro. Añadir la condición exacta de [la pareja reflejada](proofs/reflexion.md#longitud-par) permitió terminar las pruebas que el día anterior habían quedado interrumpidas.

**Resultado asistido por ordenador, nivel 1.** El máximo es 74. Dos programas coinciden en 32 particiones, once con dos intercambios y 21 con tres. Ninguna permite añadir un solo punto por ningún lado. Con ocho colores basta añadir dos copias del color nuevo a cada extremo de la primera lista para llegar a 78. El [resultado impar](proofs/reflexion.md#la-prueba-corta-del-máximo) y el par implican que en cualquier solución de 79 las cuatro ventanas de 76 serían mutuamente inequivalentes incluso al invertir y renombrar. La [comparación bibliográfica](literature.md#reflexión-en-longitud-par) separa las acciones multiplicativa y afín.

**Verificación.** Se probó primero una enumeración con simetría de nombres en los dos programas. Para la [comprobación definitiva](review/2026-12-20-reflexion.md) se retiró esa reducción del segundo. Los 1536 resultados con etiquetas se reducen exactamente a las mismas 32 particiones. La verificación completa del paquete desde una carpeta limpia tardó 737,17 s. Lean y los dos núcleos aceptaron las pruebas condicionales y los certificados. La exhaustividad de la clasificación queda fuera de Lean. Sin publicación ni revisión externa. La siguiente jugada ensaya [H11](hypotheses.md#simetrías-afines) incluyendo las 79 posiciones.

## 20 de diciembre de 2026 · Simetrías afines

**H11 refutada, nivel 1.** Con alguna simetría afín no trivial de las posiciones módulo 79, permitiendo renombrar los colores, [el mínimo es ocho](proofs/afines.md). Eliminar órdenes compuestos, traslaciones y orden 13 deja 160 casos de orden dos y 120 de orden tres. Los dos recorridos coinciden en que no hay solución. Se ha vuelto a comprobar el caso multiplicativo de orden tres con siete colores sobre los 78 residuos no nulos, ya tratado por [codex-1 y Ark Deliev](literature.md#acciones-afines-en-79).

**Verificación.** El primer prototipo se interrumpió en una involución. Se cambió el desempate y se evitó procesar dos veces filas equivalentes cuando la involución conserva la progresión. El [recorrido por posición](experiments/afines.cpp) tardó 140,91 s al repetirlo con los 25 controles y las 283 instancias grandes. El [recorrido por órbita](experiments/contrastar-afines.cpp) tardó 451,97 s en la parte grande. Se comprobaron los resultados con el [controlador](experiments/afines.py). [Revisión de la reducción](review/2026-12-20-afines.md). La exhaustividad se apoya en esos cálculos, fuera de Lean. No se ha enviado el resultado.

**Siguiente comprobación.** En el caso libre, fijar solo una clase de residuos y reconstruir las otras posiciones, sin exigir que se repita un patrón entre clases. Se intentará también eliminar las ternas forzadas de [H10](hypotheses.md#reutilizar-subprogresiones).

## 20 de diciembre de 2026 · Tres filas por un punto

**H10 reforzada, nivel 1 parcial.** Para 73 posiciones se pueden exigir todas las filas que evitan el punto y tres cualesquiera que lo contienen. Para cada una de las otras seis se garantiza lo mismo excluyendo una fila indicada. [La prueba](proofs/incidencias.md#conservar-tres-filas-incidentes) reutiliza los 326 testigos de grupos disjuntos y distingue un punto con un octavo color.

**Control.** `node experiments/incidencias.mjs` prueba también las 4508 reposiciones de un color de la paleta original en las 644 listas. Ninguna resuelve H1. Un recuento en Python por comienzo y paso reprodujo las seis excepciones y comprobó directamente las 1 935 914 ternas permitidas para los 79 testigos elegidos. La deducción solo necesita que cada una de las tres filas prohíba a lo sumo dos colores.

**Exploración.** En el prototipo se fijó el octavo color en las posiciones 4, 8 y 9 por separado. Tras corregir que ese punto pudiera volver a elegirse, se repitieron los controles pequeños con aserciones y sanitizadores. Con las 27 977 entradas de la prueba de ventanas en ambas orientaciones se antepusieron de cero a dos cifras nuevas manteniendo longitud 79. Se usaron semillas iniciales 82004, 82008, 82009, 1750 pasos y periodo 601. En 267,93 s, las listas de un fallo se redujeron por renombrado a 334, 463 y 629 respectivamente. El recuento directo no dio una solución marcada. Al ensayar las siete reposiciones se volvió a encontrar la misma terna en los casos que permitían quitar una de esas tres posiciones. Este ensayo no da una exclusión.

## 20 de diciembre de 2026 · Residuos

**H12, nivel 1 para la colección.** Se probó mantener por separado los colores de una de las dos paridades, liberando sus siete primeros y últimos términos, o los de una clase completa módulo tres. Los [dos programas](experiments/README.md#residuos-de-salto-dos-y-tres) descartan las 445 y 718 plantillas respectivas. El primero tardó 58,07 y 19,44 s. El segundo tardó 54,14 y 19,11 s. Un recuento por extremos reprodujo el conjunto de plantillas en los dos casos.

**Control.** En el primer ensayo para ocho colores se había colocado el color nuevo a la derecha, lo que deja una terna monocroma en 7, 31 y 55. La comprobación de la lista completa lo detectó. Se utilizó como control negativo para los dos residuos que conservan la fila completa. Al colocar el color nuevo a la izquierda ambos programas completan las cuatro plantillas de control. En total pasaron doce casos positivos y cuatro negativos. [Alcance](proofs/plantillas.md#conservar-un-residuo). La siguiente comprobación mira clases de un mismo color sin fijar una lista de partida.

## 20 de diciembre de 2026 · Los dos extremos en una sola clase

**Otras pruebas de H10 y H12.** El prototipo para saltos de dos recibió 28 422 entradas contando las 445 del ensayo reproducible. Se probaron las dos orientaciones, dejando libre la otra paridad. Se ensayó además una marca única en 4, 8 o 9. Al extraer tramos de salto dos quedaron 206 554 plantillas orientadas distintas. Al tomar tramos consecutivos y colocarlos en una paridad, 3 287 703. No hubo solución en ninguno de los dos ensayos, de 44,62 y 245,89 s. El resultado solo orienta la búsqueda.

**H13, clasificación asistida por ordenador, nivel 1.** Dos enumeraciones reprodujeron los 44 conjuntos de 17 posiciones que pueden recibir un único color en 78. En 79 coinciden en los [118 conjuntos](proofs/clases.md), 60 con ambos extremos. Ninguno se puede ampliar. Se verificaron [los 59 testigos de ocho colores](experiments/soportes8.txt) y sus inversiones por comienzo y paso y por extremos. El [control conjunto](experiments/README.md#conjuntos-de-un-color) tardó 12,20 s y rechazó también los cinco archivos alterados de prueba. Se contrastaron además los dos enumeradores con la enumeración de subconjuntos para 39 combinaciones de tamaño pequeño. La primera consulta rechazó pedir ocho posiciones en un intervalo de siete. Se corrigió el dominio del control.

**Límite.** Clasificar los conjuntos posibles cuando no se limita la paleta y realizarlos con ocho colores deja por decidir qué pasa con siete. Un tanteo con el segundo enumerador en tamaño 16 produjo 52 383 conjuntos. No se extendió la búsqueda de siete a ese dominio. La prueba con los conjuntos de 17 y la exploración de [cambios de varios colores](hypotheses.md#cambios-de-varios-colores) continúan por separado.

## 20 de diciembre de 2026 · Cambiar una paleta a la vez

**H14, experimento.** Elegimos tres colores y dejamos que cada posición de esos colores cambie a cualquiera de los tres en un único paso. Se permiten hasta dos filas fallidas entre pasos. Una prueba de cuatro inicios produjo 67, 105 y 164 repartos al permitir dos, tres y cuatro colores por salto. Se contrastó un paso en longitud ocho con el producto cartesiano de las opciones, con y sin una posición marcada, para cinco entradas y las tres cantidades de colores. Los 30 controles coincidieron. Se repitieron los 15 sin marca con el código final bajo sanitizadores.

**Nivel 1 para las salidas.** El [generador y los controles](experiments/README.md#redistribuir-una-paleta) reprodujeron los 1499 repartos desde las 113 finalistas. Se resolvieron 38 349 plantillas distintas de 52 465 consultas. La igualdad entre dos versiones se verificó byte a byte. El [control por extremos](experiments/revisar-paletas.mjs) confirmó los 12 repartos de un fallo y los 1487 de dos. Las inversiones dejan cuatro fallos individuales diferentes. Con las 445 entradas de H12, pasaron el filtro 198 inicios distintos y se obtuvieron 2973 repartos. Se resolvieron 75 174 plantillas de 104 055 consultas en 4,32 s. Las 40 listas de un fallo solo dan las doce filas conocidas.

**Búsqueda de otras parejas.** Se añadió una muestra por cada pareja de fallos mínimos disponible y por orientación salvo inversión, hasta reunir 758 inicios distintos. La cola se vació en 6,67 s con 4561 repartos. Se obtuvieron 1322 parejas que no contienen ninguno de los doce fallos individuales, 38 más que en la colección anterior. Un ensayo con un octavo color fijado por separado en 4, 8 y 9 y un solo fallo permitido dio 846, 1304 y 2323 repartos sin éxito completo. No se usa la exhaustividad de estos ensayos como prueba de imposibilidad. Siguiente comprobación, aprovechar las parejas en una garantía para cualquier selección de filas.

## 20 de diciembre de 2026 · De 451 a 470

**H15 demostrada, nivel 1.** Con las parejas de H14, la optimización individual sugirió un valor próximo a 454 para la masa relativa. Se ensayó exigir dos filas en la unión de tres conjuntos sin fallo común. El primer certificado de esta forma dio demanda 469 565 510 y carga 1 000 000. Buscar otros triángulos de intersección a precios duales bajos dio la [garantía de 470](proofs/ternas.md).

**Control.** Los [456 grupos de la revisión `2947c83`](review/2026-12-20-ternas.md) contienen 828 listas antes de invertir. Incluyendo las inversiones son 1656 listas con multiplicidad. El [cálculo por extremos](experiments/ternas.mjs) y el [cálculo por paso](experiments/revisar-ternas.py) dieron ambos demanda 470 246 302 y carga máxima 1 000 000 con aritmética entera. Pasaron los [controles negativos](experiments/README.md#grupos-de-tamaño-impar). Se repitió la [búsqueda bibliográfica](literature.md#garantía-por-grupos). La nota y la formalización previas tratan 451. El objetivo siguiente para esta prueba es formalizar el paso de intersección vacía a dos filas distintas y comprobar los datos en Lean.

## 20 de diciembre de 2026 · Siete no bastan si se prescribe una clase de 17

**H13 refutada, nivel 1.** Los 59 representantes de 17 posiciones de un mismo color no se pueden completar con siete colores en el intervalo de 79. [Los dos programas](experiments/README.md#extensiones-de-las-clases-de-17) terminaron en 869,46 y 504,47 s. Se comprobó que la entrada de la primera búsqueda coincidiese byte a byte con la emitida por los dos clasificadores. Como control, al permitir ocho colores en el primer conjunto ambos obtuvieron listas que pasaron la comprobación por extremos. Los 59 testigos de ocho ya estaban verificados en la [clasificación](proofs/clases.md).

**Alcance.** La [cota de 16](proofs/clases.md#con-siete-colores) se refiere a cualquier hipotética solución de siete colores en 79. La enumeración de los 60 conjuntos que contienen ambos extremos impide trasladar indebidamente el teorema de 78. Los cálculos están fuera de Lean. No acreditan la existencia de ninguna solución de siete ni afirman que 16 sea alcanzable.

## 20 de diciembre de 2026 · Otras redistribuciones

**H14 y H15, exploración.** Se permitieron también inicios con tres fallos para buscar enlaces a repartos con dos o menos. La colección de 17 854 inicios de tres fallos dio 3964 repartos de a lo sumo dos. Sumando las parejas disponibles se prepararon 771 inicios de dos fallos. Una ronda con cuatro colores libres resolvió 23 306 plantillas en 552 116 651 nodos y 156,27 s. Se encontraron 39 repartos de un fallo y 3672 de dos. Al exigir solo un fallo y repetir desde las 40 listas de un fallo disponibles se volvió a las mismas 40 tras 906 plantillas y 4 543 851 nodos.

**Resultado.** Tras invertir, las filas aisladas siguieron siendo las doce conocidas. Se pasó de 1322 a 1348 parejas sin fila aislada. El certificado tentativo con las 26 adicionales dio demanda 470 783 856 para carga máxima 1 000 000. Garantiza las mismas 470 filas, así que conservamos la [versión comprobada](proofs/ternas.md). Estos tanteos no prueban agotamiento fuera de las plantillas ensayadas.

## 20 de diciembre de 2026 · La prueba conjunta

**H15, verificación formal, nivel 1.** [Grupos.garantia](lean/Erdos160/Grupos.lean) prueba la desigualdad para grupos de cualquier tamaño con la condición de intersección vacía en los múltiples. [Ternas.lean](lean/Erdos160/Ternas.lean) comprueba las 456 entradas y la carga. [Erdos160.obstruccion](lean/Erdos160/Obstruccion.lean) exige 471 filas distintas, las 79 posiciones y las doce filas especificadas. La implicación no presupone que exista ninguna familia imposible.

**Comprobación.** Las 27 tareas del proyecto pasaron. Se actualizó la [nota](paper/subsets.tex) y se comprobó el paquete completo desde una carpeta vacía. La [reproducción de 1275,13 s](review/2026-12-20-ternas.md) incluye ambos núcleos, con 2925 declaraciones aceptadas por el segundo. La versión anterior de 451 queda identificada por separado. Sin publicación ni aceptación externa. La siguiente comprobación estudia [ventanas solapadas](hypotheses.md#ventanas-solapadas) y conserva la pregunta de las 1001 filas.

## 20 de diciembre de 2026 · Veinte ventanas

**H16, nivel 1.** El objetivo inicial eran las ocho ventanas de 72. [La prueba para las veinte de 60](proofs/ventanas60.md) lo implica. Dos ventanas de ese tamaño solo podrían repetirse en el mismo sentido a distancia tres. Eso obliga a un periodo de 21 en la unión de 63 posiciones. Hay un ejemplo, pero ni siquiera puede tener un vecino. Si se permite la inversión, las dos ventanas darían un bloque simétrico de 61 o 62 dentro de una lista demasiado larga. El umbral 75 para la longitud de la lista exterior es exacto porque hay una lista simétrica de 74.

**Comprobaciones.** La primera prueba de 64 y 63 posiciones centrales dio 231 731 y 2497 bloques. Al bajar a 62 y 61 los dos programas coincidieron en 1 069 799 y 13 469, comparando todas las particiones. Un prototipo en C++ que eliminaba de golpe los colores que fallarían al añadir un punto dio los mismos recuentos de extensiones que el recorrido por los siete colores en JavaScript. Para los desplazamientos, el prototipo por dominios de las órbitas y el programa por asignación de residuos coincidieron en la única posibilidad. El intento SAT directo de contraste se detuvo a los 50 s en el desplazamiento 19. No se deduce nada de ese corte.

El [control conjunto](experiments/README.md#ventanas-de-60) terminó en 189,59 s. Tras añadir la comprobación de uso de los siete colores, se cotejaron los mismos datos con el verificador actualizado en 38,87 s y se volvió a compilar el enumerador de desplazamientos. Se verificó la identidad de su salida. Fuera de Lean y sin revisión externa. La siguiente comprobación estudia repeticiones de bloques más cortos sin cambio de nombres y sin solapamiento.

## 20 de diciembre de 2026 · El límite circular

**H17, nivel 1.** Una prueba de patrones que se repiten con renombrado dio un ejemplo de periodo 23 en 64 términos. Se comprobó que llega a 69 y que dos copias ya imponen todas las condiciones circulares. Para cualquier orden de 1 a 79 se admiten siete colores si y solo si es impar y no supera 23. En 23 las 506 particiones forman una órbita. [Prueba y desglose](proofs/ciclos.md).

**Bloques que caben dentro de una lista más larga.** Se permitieron colores arbitrarios antes y después de dos copias. La longitud máxima con una repetición de al menos diez cifras en dos bloques seguidos es 72 en los intervalos de esta partida. Hay un testigo con repetición de 23. Para descartar 73 se compararon 9 321 512 colocaciones con dos implementaciones. El primer ensayo que prolongaba 38 cifras una a una se había detenido a los 70 s. La siguiente prueba utilizó el lado más largo para reducir el dominio antes de comprobar todas las colocaciones con ambos programas.

**Comprobación.** Las 479 033 listas circulares de orden impar hasta 23 coinciden una por una. Para los impares mayores coinciden las exclusiones por clases y por SAT. La [revisión](review/2026-12-20-ciclos.md) conserva los tiempos y límites. Las dos implementaciones del núcleo de Lean aceptaron la prueba con las dos premisas de exclusión explícitas. La pregunta de 79 sigue abierta. Siguiente comprobación, el orden nueve.

## 20 de diciembre de 2026 · Parejas dentro de un bloque

**H18, nivel 1.** Para los bloques de nueve, la primera comprobación directa en longitud 79 descartó 13 950 plantillas en 1 381 079 871 nodos y 394,67 s. En 73 descartó 12 600 plantillas en 1 570 810 236 nodos y 432,67 s. Invertir permite restringir en ambos casos el comienzo a la primera mitad de los posibles. Al incorporar el [caso de nueve](proofs/ciclos.md#desigualdades-que-impone-una-pareja), la cota exacta de 72 se aplica a bloques de ocho o más cifras. El caso libre sigue abierto.

**Método.** Sobre 63 plantillas de 79, visitar todas las filas incidentes costó 19,19 s y guardar la desigualdad entre las dos cifras libres de una fila costó 8,92 s, con los mismos 25 737 841 nodos. Eligiendo la primera posición en vez de la de mayor grado en caso de empate, el segundo recorrido pasó a 13 584 101 nodos y 4,59 s. Los controles pequeños y ambas comprobaciones formales figuran en la [revisión](review/2026-12-20-ciclos.md).

**Dónde parar.** Para un bloque de siete solo se descartaron las 78 particiones en una colocación central de 79 y en una de 73. Los pilotos de borde y de posiciones mixtas en 73 se detuvieron respectivamente a los 82 y 115 s. No hay conclusión sobre todas sus colocaciones. Volvemos al caso libre con un [desempate por parejas](hypotheses.md#desempatar-las-jugadas).

## 20 de diciembre de 2026 · Cuatro filas más

**H19, nivel 1.** Se añadió a [buscar.cpp](experiments/buscar.cpp) un desempate por la suma de las parejas iguales de las filas. Con la semilla 4632770162156062294 apareció G. Penalizando más las filas de precio dual alto y permitiendo cuatro posiciones iniciales al azar apareció H. Ambas se [reproducen](experiments/README.md#desempate-por-parejas) por separado. Sus fallos tienen pasos 17 y 7. Junto con las inversiones dan cuatro [filas necesarias adicionales](proofs/un-fallo.md). La prueba de `dieciseisNecesarias` pasó en los dos núcleos con 1539 declaraciones en el segundo.

**Controles.** Antes del ensayo se verificaron las salidas de 13, 10 y 66 búsquedas ciegas hasta el primer éxito en 74, 75 y 76, con semilla inicial 799111, 200 000 pasos, periodo 4093 y plazo de 6 a 13. En 76, castigar más a menudo las filas que seguían fallando dio un éxito entre 880 intentos y cambiar los plazos no dio ninguno entre otros 1080. Los dos lotes variaron semillas desde 77008 y 79899 en incrementos de 11400714819323198485 módulo $2^{64}$. Los ensayos de desempate en 76 dieron dos éxitos entre 1872 intentos. El recuento por extremos coincidió en todos. No se infiere de estas muestras que una variante sea superior en general.

**Comparación en 79.** Desde la semilla 1238085 con el mismo incremento, 512 inicios por variante, 320 000 pasos, periodo 4093, plazo de 6 a 13. El primer desempate buscaba aumentar la cantidad de filas con cuatro colores tres de cada cuatro veces y nunca bajó de tres fallos. Contar parejas en todos los empates dio un caso de un fallo y nueve de dos. El control habitual dio siete de dos. El conjunto consumió 179,34 s. Se verificaron los 1536 recuentos por extremos. El coste de la pareja se puede calcular sumando tres indicadores por progresión y actualizando solo los vecinos de la posición modificada.

**Precios.** Al combinar las listas con los grupos anteriores, la garantía provisional pasó de 470 a 472. Se desplazaron 2638 inicios en ambos sentidos, entre cero y cuatro cifras y un sexto desplazamiento aleatorio, con 4600 pasos por intento y semilla 79994. El verificador directo confirmó 34 463 salidas distintas de hasta cuatro fallos. Permitieron llegar a 475. Desde 38 422 inicios con tres o cuatro fallos se ensayó la reparación por conflictos admitiendo seis cambios y dos fallos residuales. Dio 2059 salidas distintas con las mismas catorce filas aisladas.

En el siguiente ensayo se eligieron 15 000 inicios entre 44 790 variantes del tramo central, con semilla 190501. Para cada sentido se probó una perturbación y dos desplazamientos de hasta doce cifras. Semilla inicial 847634, 3650 pasos, periodo 703, plazo de 6 a 13 y cinco asignaciones de precios. En 129,44 s se guardaron 269 561 listas distintas con hasta cuatro fallos. Al revisar todas las cifras, 177 tenían uno, 12 069 tenían dos, 237 707 tenían tres y 19 608 tenían cuatro. Una de ellas es H. En la nueva selección de grupos se alcanzó provisionalmente 480. Los tanteos sirven para producir testigos, sin acreditar cobertura ni optimalidad.

**Revisión.** Los dos [recorridos de distancia](proofs/un-fallo.md#cuántas-cifras-habría-que-cambiar-a-la-vez) coinciden en que no se puede reparar G ni H con 17 cambios o menos. Para G tardaron 20,10 y 19,85 s, y para H 23,55 y 23,91 s. Los dos [recorridos por residuos](proofs/plantillas.md#conservar-un-residuo) rechazaron las diez plantillas adicionales, cuatro de paso dos y seis de paso tres. El primero sumó 52 563 y 171 353 nodos a los recuentos anteriores. El resultado libre sigue en un fallo. La siguiente jugada es reforzar y comprobar la garantía de los grupos mientras buscamos una lista común.

**Verificación de H18.** La [nota de periodos](paper/periods.tex) se reprodujo en 779,55 s desde su ZIP local. El [control de seis tareas](review/2026-12-20-ciclos.md#reproducción-del-paquete) ya incluye ambos núcleos y las premisas externas explícitas. Nivel 1, sin envío.

## 20 de diciembre de 2026 · Más de la mitad de las progresiones

**H20, nivel 1.** [Cualquier selección de 502](proofs/ternas.md). La cuenta se generaliza de una o tres listas a grupos de tamaño impar. El salto de 470 a 502 garantiza por primera vez en la partida más de la mitad de las 1001 restricciones, con posibilidad de elegir una lista distinta según la familia. Quedan sin decidir las 1001 juntas.

**Generación.** Las pruebas por temperatura en 76 y 79 recuperaron listas conocidas sin resolver el intervalo. En 79 se comprobaron por extremos las 80 460 listas guardadas en el ensayo por temperatura con semilla 198341. En otras 1620 trayectorias con desempate por parejas se obtuvieron 8289 listas. Desplazar, truncar y volver a ampliar produjo los siguientes lotes. Se guardó cada partición una vez salvo inversión y renombrado dentro de su lote.

| Longitud de arranque | Semilla | Inicios | Intentos por inicio | Pasos por intento | Periodo | Salidas de 79 comprobadas | Tiempo de búsqueda |
|---|---:|---:|---:|---:|---:|---:|---:|
| 77 | 564891 | 50 000 | 5 | 1700 | 1409 | 741 279 | 148,87 s |
| 78 | 72782 | 46 000 | 4 | 1990 | 2347 | 1 773 794 | 138,37 s |
| 76 | 708009 | 50 000 | 4 | 1850 | 2029 | 53 521 | 132,82 s |

En 77 se completaron dos cifras a izquierda, una por cada lado o dos a derecha. En 78 se probaron los dos extremos por separado. En 76 se conservó como máximo un par de fallos hasta 78 y tres en el último paso. El plazo local de cada cambio varió de 6 a 13. El verificador por extremos contó respectivamente 48, 46 y 48 salidas de un fallo, todas cubiertas por las [dieciséis filas conocidas](proofs/un-fallo.md). Ninguna fue solución. Estos ensayos sirven para hallar testigos. No se usa una afirmación de cobertura de los inicios.

**Selección.** Se eliminaron los conjuntos de fallos que contenían otros completos. Tras incluir las inversiones quedaron 16 individuales, 1584 parejas, 58 489 ternas y 372 938 cuartetos. Se retuvieron los cuartetos cuya suma de precios anteriores era menor que 1,45. Se probaron [grupos con recorridos impares](experiments/README.md#grupos-de-tamaño-impar) y se actualizaron los precios. Las garantías intermedias fueron 488, 494 y 498. La última optimización duró 53,11 s. El [certificado final](experiments/ternas.txt) permite prescindir de los lotes completos y de la selección.

**Control.** Independientemente de los decimales del optimizador, JavaScript y Python dan demanda 502 794 176 y carga máxima 1 000 000. [Revisión y controles](review/2026-12-20-grupos.md). La siguiente comprobación sobre la construcción es cerrar las redistribuciones en 77 y buscar una forma de evitar las familias conocidas.

**Prueba formal.** La primera compilación falló al generar código para la tabla. El [control aislado](review/2026-12-20-grupos.md#compilación) permitió resolverlo sin cambiar los datos ni el límite de recursión. Lean 4.37.1 compiló el [resultado conjunto](lean/Erdos160/Obstruccion.lean) en limpio, con las 79 posiciones, las 16 filas y el mínimo de 503 filas distintas. En curso la revisión de la exportación.

## 20 de diciembre de 2026 · Los diecisiete interiores

**H21 y H22, nivel 1.** En los 250 000 intentos de longitud 77 de H20 hubo 348 éxitos y 16 particiones distintas. Al redistribuir cuatro colores se añadió la línea 8 del [catálogo](experiments/interiores77.txt). Permitir cinco no dio ninguna más. El [cierre por parejas, por grupos de dos y cinco y por grupos de tres y cuatro](proofs/interiores77.md) se comprobó por dos vías. Las particiones alcanzables en los dos últimos casos forman las mismas cinco componentes. Las 15 particiones de 77 alcanzadas en el ensayo desde 76 estaban ya en la tabla. El cotejo [bibliográfico](literature.md#redistribuciones-en-77) identifica cuatro en el trabajo de recoloración de Canli y seis en los prefijos y sufijos de las cuatro variantes de 78. Las otras siete no se atribuyen como novedad.

**Bloques.** Los dos [recuentos independientes](review/2026-12-20-interiores77.md) rechazan las 668 colocaciones de dos soportes y las 17 051 de un segmento de 21 en 79. Si existiera una solución de 79 necesitaríamos un interior de otro tipo. Un piloto fijando solo la clase más grande de las 17 se cortó a los 41 s. No se usa para excluir ninguna posibilidad.

**Desde 76.** Se reunieron las 103 particiones del ensayo de H20, los dos recortes de las 17 anteriores y el control de Schluer. El cierre redistribuyendo cuatro colores dio 131 particiones en 3219 plantillas. El piloto por grupos de tres y cuatro sobre esas 131 produjo 4585 hojas en 2645 marcas y ninguna partición adicional. Las ampliaciones directas dan las mismas 17 en 77 y cuatro en 78. Es una exploración para obtener inicios. No se certifica una clasificación de 76.

**Volver a 79.** Entre 2 961 367 salidas de siete lotes anteriores se eliminaron las que contenían un bloque descartado de 21 y se guardó una por patrón central de 21, salvo inversión y renombrado. Esta segunda selección es heurística. No se descartan sistemáticamente los demás interiores con ese centro. Desde los 37 235 representantes se probaron en ambos sentidos una perturbación de hasta ocho puntos y un desplazamiento de 1 a 12 cifras. Semilla 4191821, 3270 pasos, periodo 1201, plazo 6 a 13 y precios del último ajuste de H20. En 214,13 s se alcanzó un fallo en 84 de los 148 940 intentos. El control por extremos recorrió las 523 232 salidas distintas guardadas de hasta cuatro fallos. Las 266 de un fallo solo dan las dieciséis restricciones ya conocidas.

**H10.** Para 4, 8 y 9 se probó de nuevo el octavo color único, con 4570, 5019 y 5377 inicios distintos por su tramo de 47 posiciones. Semilla 136560 más el punto, cinco perturbaciones, 3860 pasos y periodo 1523. Se probó primero el punto 10, donde sí apareció una lista marcada válida, y luego muestras con sanitizadores. Los recorridos duraron 111,38 s. El verificador por extremos contrastó las 27 276 salidas con hasta dos fallos y sus siete reposiciones. Los bloqueos persisten en la muestra. La siguiente jugada es cruzar las listas de un fallo, sin limitar de antemano el número de puntos que cambian.

## 20 de diciembre de 2026 · Reproducción de las 502

**H20, nivel 1.** El [paquete de 27 archivos](review/2026-12-20-grupos.md#reproducción-del-paquete) de la revisión firmada `6f9999e` pasó en 1211,06 s los controles numéricos, la compilación desde cero y las dos comprobaciones de la exportación. Se ha conservado la entrega local de 470 por separado. Sin publicación ni revisión especializada. La siguiente comprobación sobre la construcción sigue siendo el contraste de los cruces de H23.

## 20 de diciembre de 2026 · Cruces de A a H

**H23, nivel 1.** Probamos [combinar dos de las ocho listas](proofs/un-fallo.md#cruzar-dos-listas) posición por posición. El tanteo sin color común agotó 362 880 elecciones y 8 906 932 nodos en 4,47 s. Con un color común opcional de los siete, los dos propagadores descartaron 2 540 160 elecciones. Por desigualdades fueron 519,07 s, por extremos 1150,33 s. Los bucles iniciales generaron las opciones comunes de 0 a 6 y de 6 a 0 respectivamente. Los recuentos finales constan en la prueba. Ninguna de estas dos exclusiones usa Lean.

**Revisión.** Se cotejaron las ocho cadenas de entrada con la prueba y se contó un fallo en cada una. Se comprobó que la pareja A con A recorre 70 560 opciones y 65 012 736 nodos por extremos. Los dos programas recuperaron 78 desde dos listas alteradas. Al reunir la generación en [un archivo](experiments/cruces.h), el primer recorrido con el control positivo reprodujo el mismo total de nodos en 531,79 s. Las [órdenes de reproducción](experiments/README.md#cruces-de-dos-listas) comparten el generador, por lo que un error en la cobertura afectaría a ambas. La reducción a una sola permutación y un solo sentido variable se justifica en la prueba. Siguiente comprobación, completar una paridad de cada lista guardada sin prescribir nada de la otra.

## 20 de diciembre de 2026 · Coste del caso libre

**H25, estimación experimental.** [Muestreo ponderado de centros](experiments/README.md#coste-de-las-plantillas-centrales). Las 117 649 palabras de longitud seis contienen 86 100 válidas en 49 clases. Se verificaron los tamaños de las clases y los 407 509 controles de propagación con sanitizadores. Con `MEDIR` se comprobó también que se descarta la palabra nula de 78 y se completa el prefijo publicado de 62.

| Centro | Semilla | Intentos | Completos | Nodos medidos | Segundos | Clases estimadas | Nodos estimados | Error estándar de nodos | Días a un núcleo |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 19 | 170196 | 12 000 | 8989 | 68 994 373 | 30,339 | 8 563 400 391 | 3,48 × 10¹³ | 8,37 × 10¹¹ | 177 |
| 21 | 170177 | 100 000 | 71 773 | 40 380 244 | 18,425 | 131 515 196 658 | 3,79 × 10¹³ | 4,26 × 10¹¹ | 200 |

La ejecución completa duró 51,84 s. Ningún centro probado sirvió. La dispersión de los tiempos entre pruebas anteriores de las mismas semillas dio 184 y 213 días. Solo interesa el orden de magnitud. Un ejemplo podría aparecer antes y otros algoritmos podrían costar mucho menos. El ensayo exploratorio de centros de 17 no terminó antes del límite de 266 s de la comparación. Se excluyó de la tabla. Tampoco se utiliza como predicción el muestreo directo de 28 decisiones sobre el árbol libre, donde una sola muestra aportaba más del 13 % del total.

**Decisión.** No acometer ese barrido ni asumir gasto. Estudiar exclusiones de conjuntos enteros de plantillas y la información aportada por las listas con dos o tres fallos. La respuesta para 79 sigue abierta.

## 20 de diciembre de 2026 · Veintiocho posiciones alternas

**H24, exploración.** En 3 484 599 salidas de los ensayos de hasta cuatro fallos se buscaron tramos válidos. Se identificaron cambios de nombres e inversión. Quedaron 26 567, 17 030, 10 341, 6083, 2807, 1276, 461, 126, 17 y 4 tramos de longitudes 69 a 78, respectivamente. Se añadieron los tramos disponibles de los ensayos previos de 76. Manteniendo tres clases y redistribuyendo las otras cuatro, también con un desplazamiento de una posición a cada lado, se pasó de 141 a 141 listas en 76, de 491 a 806 en 75, de 1819 a 3894 en 74, de 6886 a 16 290 en 73 y de 26 710 a 63 082 en 72. El recorrido más largo duró 571,73 s. Al ampliar por ambos extremos y comprobar cada lista, quedaron 145 de 76. Las cuatro adicionales aparecieron al ampliar desde 73.

En las mismas salidas se completaron los 312 120 patrones válidos de longitud 39 y los 142 616 de 40 extraídos de una sola paridad, contando también ambos tramos de 39 en la de 40. Las 454 736 plantillas de 79 fallaron en 35,63 s. Al recortarlas en todas las posiciones a longitud 77 y 78, las 723 512 y 624 240 plantillas dieron las 17 y cuatro clases conocidas. Fijar solo 30 o 31 cifras alternas centrales dio otros 224 925 intentos y 1 605 960 364 nodos en 611,96 s, sin solución. Estos recuentos describen una búsqueda, no se presupone que los lotes cubran todas las plantillas posibles.

**H10.** Se repitió el control con un octavo color único en 10 y se recuperó una lista marcada válida. Para 4, 8 y 9 se dejaron libres las posiciones de una paridad, salvo la marca, y se fijaron los patrones de la otra, en ambos sentidos, sustituyendo su cifra en la marca cuando correspondía. Se descartaron en la muestra 833 024, 865 258 y 893 933 plantillas respectivamente. Sigue abierta la garantía para las seis posiciones.

**H24, nivel 1.** La [prueba de las 145 listas](proofs/paridad76.md) solo necesita el catálogo y los [dos programas de verificación](experiments/README.md#tramos-de-paso-dos). Se reconstruyeron todas las plantillas y se compararon las cadenas, sin limitarse a su número. En ambos recorridos se recuperaron exactamente las 3190 salidas previstas con sus multiplicidades. Los tiempos fueron 129,88 y 255,08 s. El generador de plantillas es común y coincide byte a byte con la entrada del segundo recorrido. El primer tanteo de 34 posiciones se deduce ya del de 28. No hay un supuesto de exhaustividad del catálogo entre todas las listas válidas de 76. Los cálculos están fuera de Lean. La siguiente jugada es aprovechar las clases de fallos que aún no intervienen en el certificado.

**Centros.** De los mismos ocho lotes salieron 41 192 patrones centrales de longitud 23. Ninguno se extendió a 79 en 82 287 938 nodos y 36,35 s. Usar sus claves para orientar reinicios es una medida de diversidad. No permite excluir el resto de centros.

## 20 de diciembre de 2026 · De 79 a 80 y vuelta

**H23.** La orden integrada con el segundo motor reprodujo 2 540 160 casos y 1 221 675 940 nodos en 1123,66 s, incluido el control de 78.

**H26.** Desde los 81 733 centros distintos de 47 puntos, al ir añadiendo por uno de los dos extremos se limitaron a tres los fallos, rechazando los conjuntos de uno o dos que ya tenían testigo. Los 1 773 422 951 nodos dieron siete parejas nuevas salvo inversión en 138,22 s. El control de 18 centros de 73 con hasta dos fallos dio los mismos 14 conjuntos mínimos que la referencia directa, tras identificar inversiones. La memoria elimina candidatos que contienen un conjunto fallido conocido. No elimina una lista sin fallos.

Un ensayo con 900 centros, semilla 831914, cuatro recorridos de 4096 pasos y periodo 897, comparó el movimiento ordinario con exigir un cambio en el centro si se repetía uno de los 41 192 patrones descartados y quedaban a lo sumo cinco fallos. Desde los mismos inicios se guardaron 15 233 y 1416 listas. Las variantes dieron 0 y 1 parejas nuevas, respectivamente. Desde 63 207 listas de 72 se eligieron 18 825 arranques con centro de 23 no registrado, sembrando la selección con 601832. El buscador, con 714704, cuatro intentos de 4212 pasos por inicio y periodo 1201, consultó 836 178 centros, forzó 143 559 cambios y guardó 9472 listas en 120,28 s. El control independiente detectó 22 parejas nuevas respecto al lote anterior de 1618 parejas orientadas.

**H27, nivel 1.** Se buscó una solución de 79 dejando dos huecos en 80, con el [objetivo parcial](hypotheses.md#dejar-dos-huecos-en-80) de cubrir todas las parejas. Al añadir una cifra por la izquierda o por la derecha a las listas previas, se guardó un ejemplo por cada omisión que eliminaba todos los fallos. Para buscar parejas basta elegir un punto de la primera fila fallida y después un punto común a las restantes filas que aún fallen. El primer barrido pasó por 3 494 412 entradas contando repeticiones y obtuvo ejemplos para 3142 parejas y 54 puntos sueltos en 10,69 s.

Quedaban dos ternas de huecos sin cubrir, reflejos una de otra. Se completó un tramo válido de 69 posiciones dejando libres 2, 7 y 77. La búsqueda dirigida por parejas añadió 4 y 69, su reflejo y la pareja 15 y 66. El control de 1 y 2 recuperó la lista válida de 78. Se probaron hasta 8300 arranques por representante inicial, semilla 282139, 3019 pasos y periodo 1067. Duró 71,93 s. Al ampliar desde los tramos guardados de 69 a 72 se resolvió además la pareja 4 y 74, y por inversión 7 y 77. La tabla de parejas ya cubría todas las ternas sin usar el ejemplo especial.

Para las siete parejas pendientes salvo inversión se probaron 42 000 inicios por representante con 4281 pasos, periodo 1373 y semilla 9851163, variando los precios de las restricciones. En 436,10 s cada representante llegó a un fallo residual. El control por extremos comprobó las 37 252 salidas guardadas de los dos ensayos dirigidos. Probar todas las eliminaciones de un índice y repintar los huecos restantes en la numeración comprimida produjo 33 274 y 127 778 salidas distintas de hasta cuatro fallos por lote. De ellas, 60 y 132 dejaron un fallo y ninguna llegó a cero. Las 16 filas conocidas cubren los fallos aislados. No se usa exhaustividad de ningún ensayo para la prueba.

**Prueba.** La tabla de [366 registros](lean/Erdos160/Ochenta.lean) cubre los 54 puntos y las parejas que no se deducen de ellos, salvo las [13 excepciones](proofs/ochenta.md). El proyecto completo compiló en 146,72 s con el nuevo módulo y se probaron los [controles adversariales](review/2026-12-20-ochenta.md). La [reproducción en limpio](review/2026-12-20-ochenta.md#reproducción-del-paquete) terminó en 376,37 s. Los dos núcleos aceptaron la exportación. La siguiente jugada aprovecha los nuevos conjuntos de fallos de 79.

## 20 de diciembre de 2026 · De 502 a 506

**H26, nivel 1.** Los conjuntos de fallos obtenidos al excluir centros conocidos elevaron la demanda a 504 502 654 con carga máxima 1 000 000. Con las proyecciones desde 80 se reunieron 481 805 conjuntos antes de completar por reflexión y eliminar los que contenían otro completo. Se conservaron 16 fallos individuales, 1674 parejas, 62 805 ternas y 392 336 cuartetos. No se halló una lista con cero fallos.

Se filtraron los cuartetos por una suma de precios de hasta 1,45 para conservar 65 089 entradas entre todos los tamaños. Tras nueve rondas de recorridos impares de hasta 17 aristas había 65 580 grupos candidatos. La última selección tardó 54,23 s. El [certificado final](experiments/ternas.txt) requiere solo 460 grupos y permite [comprobar la cota](proofs/ternas.md) con enteros sin repetir la selección. Los conjuntos descartados no justifican ninguna exclusión.

**Comprobación.** Las cuentas por extremos y por paso dieron 506 148 594 de demanda y 1 000 000 de carga máxima. El [proyecto completo](review/2026-12-20-506.md#prueba-formal) compiló en 404,29 s. La afirmación obtenida en 79 es que toda obstrucción necesitaría al menos 507 filas distintas, usar todas las posiciones e incluir dieciséis filas determinadas. Una familia puede admitir siete colores sin que las demás admitan los mismos. La [reproducción desde el paquete de `225bd20`](review/2026-12-20-506.md#reproducción-del-paquete) terminó en 1078,16 s con los dos núcleos. A continuación se intenta reproducir la exclusión de seis colores de modo independiente.

## 20 de diciembre de 2026 · Las 99 clases de 53 y el límite de 58

**H28, nivel 1.** Se reprodujo por dos métodos el [máximo ya conocido de 53 con seis colores](literature.md#extremales-con-seis-colores). Los 12, 22 y 35 puntos de control dieron las particiones conocidas. Para 53 los programas coinciden en 198 particiones, 99 clases y 142 560 palabras etiquetadas. Ninguna admite una cifra más de los seis colores. Los programas comprobaron el conjunto completo de palabras y no solo el total. La [revisión](review/2026-12-20-seis.md) indica los tiempos, los ensayos interrumpidos y los límites.

**Coste.** Una muestra de 2400 intentos de centros de longitud 15, tras muestrear 2400 de 14 en 54, con semilla 283433, apuntó a unos 551 millones de nodos en 53 sin reducir la inversión. El primer recorrido sin prefijar centro visitó 3101 millones. Se muestrearon con semilla 582853 mil centros de 11 y cinco mil de 13 entre los no equivalentes por inversión. Las proyecciones fueron de 91,22 y 90,71 s. Agotar directamente los 41 218 centros de 11 duró 88,17 s. Se verificó el mismo conjunto sin fijar un centro, tanto con ese programa como con el segundo enumerador.

**H29, nivel 1.** Con un séptimo color, desde el catálogo de 53 se alcanzan [61, 49, 6, 2 y 1 clases](proofs/seis.md) al añadir de una a cinco posiciones. En 59 no queda ninguna. En los controles con tres, cuatro y cinco colores de partida se alcanzan como máximo 14, 24 y 37, respectivamente. El [teorema formal](lean/Erdos160/Seis.lean) verifica todas las entradas y deduce el límite, la unicidad y la condición sobre los tramos bajo la hipótesis explícita de exhaustividad. Queda por ver cómo distinguir las 198 particiones con una prueba independiente de la cobertura.

## 20 de diciembre de 2026 · Cuántas igualdades identifican una partición

**H30, nivel 1.** Se han probado [ocho preguntas adaptativas](proofs/preguntas.md) como mínimo y como máximo necesario en el peor caso para las 198 particiones. La raíz compara las posiciones 6 y 46 y deja 98 o 100 posibilidades. La búsqueda con memoria visitó 654 estados distintos. Las preguntas dan una prueba de separación de las 198 particiones y de 99 clases incluso sin presuponer la exhaustividad externa.

**H31, nivel 1.** Fijando las preguntas por adelantado el mínimo es 22. Se representaron las parejas de particiones por las preguntas que las separan. Tras eliminar preguntas de respuesta constante y respuestas repetidas se conservaron 697 columnas. Un intento general se detuvo a los 50 s. La optimización sobre las parejas con hasta 24 diferencias, añadiendo las colisiones observadas, dio 21 preguntas con 35 conjuntos de diferencias sin cubrir, 22 con cuatro y 22 que ya distinguían todas las particiones.

Se buscaron grupos de una pareja o de tres sin pregunta común a las tres. Una relajación lineal dio 21,5. Al multiplicar por dos los pesos útiles quedaron 30 grupos con multiplicidad. La [cuenta entera](proofs/preguntas.md#preguntas-fijas) da demanda 43 y carga máxima dos, de modo que 21 preguntas son insuficientes. Los dos [certificados de preguntas](lean/Erdos160/Preguntas.lean) se comprobaron en Lean y Python sin resolver ningún modelo de optimización. Se [rechazaron cinco alteraciones](review/2026-12-20-preguntas.md). Falta reproducir desde una extracción limpia la clasificación y sus dos aplicaciones.

## 20 de diciembre de 2026 · Reproducción del catálogo y sus aplicaciones

**H28 a H31, nivel 1.** La [nota de seis colores](paper/six.tex) quedó reproducida desde un ZIP limpio en 631,55 s. Pasaron los dos cálculos completos en C++, las dos comprobaciones de extensiones en Python, las preguntas y los dos verificadores de Lean. [Detalles y límites](review/2026-12-20-seis.md#reproducción-del-paquete). La existencia en 79 sigue abierta. Se usará el catálogo para medir la cobertura de la búsqueda a ciegas y el límite de 58 para estudiar [un posible color solitario](hypotheses.md#un-único-uso-del-séptimo-color).

## 20 de diciembre de 2026 · Aprender de las 99 clases

**H32.** Con semilla 531976 se hicieron 500 arranques de hasta 2500 cambios con desempate por parejas en 53 posiciones. Aparecieron cinco aciertos, cuatro distintos. Entre las 113 listas diferentes de hasta dos fallos se extrajeron 108 centros de 21 cifras. Bastaron 774 nodos de terminación exacta para recuperar 87 de las 99 clases. Acortar el centro a 17 o incluir todos los desplazamientos de 21 no mejoró ese resultado.

Con semilla 534323 se ensayaron 54 combinaciones de plazo tabú, periodo, tipo de movimiento y desempate, con 1100 arranques de 2800 pasos por combinación. Solo una produjo los ocho centros de las 99 clases. Se reservó una segunda muestra de cuatro semillas con ocho configuraciones y 3000 arranques por semilla y configuración. Las siguientes son las cifras de la variante sin desempate con periodo 47 y plazo de 2 a 6 elegida tras comparar las ocho. La última muestra tampoco da una estimación imparcial de su ventaja.

| Semilla | Aciertos distintos | Centros distintos | Clases al completar |
|---:|---:|---:|---:|
| 958471 | 17 | 753 | 99 |
| 2872593 | 15 | 742 | 99 |
| 5740007 | 17 | 774 | 94 |
| 13402351 | 18 | 758 | 94 |

La cobertura se comprobó ejecutando la [terminación](experiments/cobertura.py) y cotejando las particiones con el catálogo, en los 32 ensayos. Con periodo 1297, plazo de 5 a 14 y desempate por parejas, exigir un cambio en el centro de 21 al repetirlo con hasta tres fallos bajó de 51 a 21 la suma de aciertos distintos por muestra. Pasó de 94, 99, 37 y 99 clases recuperadas a 91, 91, 94 y 82. Las repeticiones se eliminan antes de completar. Forzar un movimiento para salir del centro no se adopta como regla.

**76, nivel 1.** Con semilla base 763121, 2600 arranques por variante, cinco variantes y hasta 9300 cambios, un inicio con el desempate por parejas y periodo 47 dio una lista válida fuera de las 145 anteriores. Su centro de 28 cifras da [33 clases adicionales](proofs/paridad76.md#otro-centro-de-76). Dos enumeraciones coincidieron y el verificador de JavaScript confirmó las 33 listas y las 462 extensiones fallidas. El control reproducible de 53 y 76 tardó 12,18 s. Las compilaciones ordinaria, con desempate y para 78 dieron los mismos 18 resultados que antes de introducir el modo de medición, con semilla 1234567, 8301 pasos y periodo 415.

**79, experimental.** Al recolocar los centros de 27 cifras visitados en 76 con hasta cinco fallos y los mínimos de hasta cuatro, se agotaron 133 669 plantillas en 10 031 140 nodos. Ninguna llegó a 79. Desde cero en 79, con semilla 790333, se probaron cuatro variantes de 6100 arranques de 11 810 pasos, 288 164 000 cambios en total. El mejor resultado, con periodo 1297 y sin desempate, volvió a fallar solo en 3, 28, 53 y 78. Los 3692 centros válidos distintos de 23 cifras guardados fallaron en 7 726 090 nodos. Recortar y completar a 76 y 77 dio 18 y cuatro clases conocidas. El siguiente paso explota la clasificación en 53 para estudiar una marca solitaria.

## 20 de diciembre de 2026 · La marca aislada

**H33, nivel 1.** Pasamos de una marca única entre 39 y 26 posiciones a una sola aparición de un color en la posición 36 de un tramo de 53. El recorte de 35 y 17 sirve en todo intervalo de 70 con un color solitario, pues el otro resultado de seis colores impide una ausencia en 53 posiciones consecutivas. Las ampliaciones aquí permiten todos los colores sin restricciones fuera del tramo.

Se muestrearon los 82 101 centros orientados de longitud 11 con semilla 3117531. Un ensayo de 1700 casos en longitud 66 proyectaba 444 s al empezar por la posición 28. Una serie de 240 muestras en 54 posiciones apuntó a 272 y 261 s al empezar el bloque en 14 y 17. Se eligió el bloque de posiciones 15 a 25 en el problema más fuerte de 53. Para el segundo programa se muestrearon las ramas a profundidad doce con semilla 83173391 y probabilidad 1/340. Desempatar hacia la posición 21 proyectaba 1788 millones de nodos frente a 3684 millones al desempatar hacia 27. Las estimaciones solo sirvieron para elegir el orden.

Los [dos programas](review/2026-12-20-marca.md) devolvieron las mismas 57 682 particiones en 263,62 y 599,91 s. Desde ellas se llega a [65 y a tres clases](proofs/marca.md), sin ninguna en 66. Cada intervalo de 70 debe contener cada color al menos dos veces. Lean comprueba un ejemplo y la deducción bajo las dos hipótesis de cobertura. A continuación se comprueba por separado si seis colores permiten omitir un punto. En diez posiciones los dos modelos ya dan respuestas diferentes.

## 20 de diciembre de 2026 · Quitar cualquier posición de 79

**H34, nivel 1.** Al eliminar una posición, ¿bastan seis colores? Se retiraron las 41 filas que tocan la posición 36 de 53. Los [dos programas](review/2026-12-20-hueco.md) produjeron exactamente las mismas 680 274 particiones en 393,27 y 790,02 s, con los controles. Reponer esas filas con una marca exclusiva recupera las 57 682 particiones anteriores. Al preservar el hueco y permitir seis colores en las ampliaciones quedan tres clases de longitud 60 y ninguna de 61. Eso vale cuando se conservan al menos 35 posiciones a un lado y 17 al otro.

El [recorte](proofs/hueco.md) y el máximo de 53 para seis colores prueban la cota inferior de siete para toda omisión individual en cualquier longitud desde 71. La cota superior por restricción da la igualdad para las 675 omisiones de 71 a 79. Lean verifica la primera construcción de 60 y la reducción con dos hipótesis de cobertura. Ninguna de ellas interviene en la prueba de que siete colores bastan al quitar un punto de 79.

A continuación se comprobará si la cota de 60 vale sin fijar la posición y si un color único permite llegar a 60. Se ensayarán también centros de 79 obtenidos de progresiones de otras listas.

## 20 de diciembre de 2026 · Cambiar de paso

**H37, exploración.** En 178 listas válidas de longitud 76, 17 de 77 y cuatro de 78 se tomaron todas las progresiones de longitud 25 y paso tres. Tras normalizar por renombrado e inversión se contaron 212 patrones por dos métodos. Colocarlos en las posiciones 28 a 52 de 79 y dejar libres las demás cifras agotó 3896 nodos, sin solución. El control de 77 recuperó clases conocidas al trasladar tramos consecutivos a un centro consecutivo y progresiones de paso tres a ese mismo paso.

Se añadieron a los 199 registros los 3 484 599 de los ocho lotes de H24, 456 831 representantes por conjunto de fallos y 8456 entradas de H32. En los 3 950 085 registros, con repeticiones, se obtuvieron 945 500 patrones de paso tres y 2 084 755 de paso dos, de 25 cifras. Se extrajo cada patrón en las dos orientaciones conservando solo la menor tras renombrar por orden de aparición. La clave memorizada contenía las 25 cifras de tres bits, cotejadas enteras. Se comprobaron las filas internas y se fijaron los 623 832 y 1 429 172 patrones que las superaron en el centro consecutivo de 79. Se agotaron 7 055 418 y 101 255 117 nodos, sin solución. Los tiempos de generación fueron 1,99 y 6,22 s y los de terminación fueron 5,37 y 48,55 s.

En el sentido inverso, se fijaron tramos consecutivos en las posiciones $4,7,\ldots,76$. En 36 s se terminaron 1784 casos de una muestra de 2100 extraída sin reemplazo de los 2 743 230 patrones válidos con `Random(463762)`. El coste observado proyectaba unas 15 horas para el conjunto. Se descartó el barrido. Sí se agotaron los 1701 patrones de los 199 registros válidos, en 109 815 025 nodos y 40,23 s. Estos tanteos usan archivos temporales de búsquedas anteriores. No se presupone que los patrones cubran el caso libre.

## 20 de diciembre de 2026 · La posición excepcional sin fijar

**H35 y H36, elección del método.** Se permitía poner una marca única o un hueco en cualquiera de las posiciones 30 a 59 de una lista de longitud 59. Dos prototipos coincidieron con la prueba directa sobre tres colores y un hueco o una marca en nueve y diez posiciones. Con el hueco en la mitad derecha, incluida la central en longitud impar, dieron 347 y 328 particiones. Con marca, 303 y 265. La marca y el hueco no participan en el renombrado.

Los prototipos se midieron con semilla 3117531 y muestras de 95 y 115 bloques de once posiciones respectivamente, empezando en 11, 14, 17 y 19. Las mejores proyecciones de reloj fueron 2087 s para la marca y 5293 s para el hueco. Los dos problemas pasan a un [recorte común](hypotheses.md#longitud-máxima-si-quitamos-una-posición-cualquiera). Cada hueco orientado corresponde a uno de cinco recortes de 54 posiciones y a un único reparto de las cinco ampliaciones entre los dos extremos.

**Orden de búsqueda.** El segundo programa retiene el índice mayor en caso de empate por distancia al centro elegido. Se preparó ese orden una sola vez y se detiene el recorrido de dominios al ver uno de tamaño uno. Se cotejó byte a byte la salida y el número de nodos antes y después en seis casos con 23, 143, 189, 7629, 422 092 y seis listas. En la misma muestra de 205 ramas a profundidad doce, semilla 83173391 y probabilidad 1/463, el tiempo de CPU pasó de 3,82 a 2,63 s. El orden usual para el hueco en 30 daba una proyección de 1281 s con una muestra mayor de 793 ramas. Para el primer programa se fijaron los bloques empezando en 11, 18 y 21 para los recortes de 30, 42 y 48. Los ensayos solo sirven para escoger el método.

**H35 y H36, nivel 1.** Tras [el cotejo de las tres enumeraciones nuevas](review/2026-12-20-ausencias.md) en 956,33 y 1267,29 s, se recuperaron todos los casos sin fijar el hueco. En [59 posiciones](experiments/huecos59.txt) hay 93 clases, en 60 hay diez y en 61 ninguna. En 59 se pueden rellenar con un color exclusivo cinco de las 93. En 60 ninguna. Las cinco de 59 fallan en las 70 ampliaciones, aun permitiendo repetir el color. Por tanto, en toda lista de siete colores de longitud al menos 60 cada tramo de 59 necesita dos usos de cada color. La [deducción en Lean](lean/Erdos160/Ausencias.lean) explicita las hipótesis de cobertura.

Al quitar un punto de 59, el mínimo es seis si se quita uno de los índices 19 a 41, y siete en los demás casos. Para 60 quedan diez índices con mínimo seis. De 61 a 79 el mínimo es siempre siete, para las 1330 parejas de longitud y hueco. Se va a reconstruir la frontera por número de colores para los tamaños anteriores. El caso libre de 79 sigue pendiente.

## 20 de diciembre de 2026 · Todos los mínimos con un hueco hasta 79

**H39, nivel 1.** ¿Cambia el mínimo al mover la posición retirada? Sí. Al retirar 30 de 60 se pueden usar seis colores y al retirar 29 hacen falta siete. La [tabla de pares](proofs/fronteras.md) permite obtener el mínimo de las 3160 instancias hasta 79. Se necesitan siete en 1494 de ellas. También se decide si bastan hasta seis colores para cualquier longitud.

Se enumeraron los recortes de 54 con hueco en 46 y de 51 con hueco en 50. Los [dos programas](review/2026-12-20-fronteras.md) coincidieron en 622 y 31 419 particiones y en todas las ampliaciones. Las pruebas consecutivas duraron 383,57 y 667,99 s respectivamente por método. Se cotejaron las longitudes cortas de dos maneras, reconstruyendo la frontera y probando directamente sus 29 exclusiones. Lean comprueba todos los testigos, la deducción por recorte y la lista de 48 premisas externas para la parte negativa. JavaScript comprobó las 3160 listas directamente.

**Siguiente comprobación.** Reproducir la nota desde una carpeta limpia. En el caso libre de 79 se están dejando dos cambios en un centro de 29 y las otras 50 posiciones sin fijar.

**H35, H36 y H39, reproducción parcial del ZIP, nivel 1.** Se comprobaron los ejemplos, los mínimos calculados a partir de la tabla y los teoremas de Lean desde una [extracción limpia](review/2026-12-20-fronteras.md#reproducción-del-paquete). La nota y el archivo de reproducción son locales. Se repiten además los cálculos de exclusión a partir del código extraído.

## 20 de diciembre de 2026 · Desplazar durante el recorrido

**H38.** Con cuatro semillas y 2600 salidas de 2800 pasos por semilla medimos la recuperación de clases de 53. Con periodo 47 sin desempate por parejas se obtuvieron 9, 18, 16, 22 clases directas sin desplazar y 19, 18, 17, 21 desplazando un lugar al perder la mejora. Tras completar los centros de longitud 21 se pasó de 84, 99, 94, 99 a 99, 97, 97, 99. Con el desempate el efecto fue el contrario, de 99, 96, 99, 99 a 94, 25, 99, 92. [Reproducción](experiments/README.md#deslizar-el-intervalo).

En 76, desde semilla 763829 con 4200 arranques de 10 000 pasos, el desplazamiento sin desempate por parejas dio un acierto. Al completar los centros válidos de las posiciones 26 a 51, con hasta cuatro fallos exteriores, se recuperaron 27 clases ya conocidas. El recorrido con desempate sin desplazar no recuperó ninguna en esta prueba. Comparar dos variantes que difieren en más de un parámetro no aísla el efecto del desplazamiento.

En 79, desde semilla 793801, se hicieron 12 100 arranques de 14 800 pasos, periodo 47 y desplazamiento de una posición. El recorrido tardó 100,18 s. Las 3098 clases distintas de hasta cinco fallos se repartieron en 1, 7, 98, 659 y 2333 según el número de fallos. El caso de un solo fallo coincide con F al invertir, sustituir los colores 0123456 por 2615430 y cambiar la cifra 7 de 5 a 6. La fila afectada sigue siendo $(12,30,48,66)$.

**Nivel 1 para los testigos.** En cuatro pruebas de 76 y la de 79 se recogieron centros válidos de 23 cifras, desplazados hasta dos posiciones en cada sentido alrededor de las ubicaciones centrales. Tras renombrar e invertir quedaron 47 746. Con ellos se visitaron 91 288 315 nodos al intentar llegar a 79. Tampoco se alcanzaron 78 ni 77. En 76 salieron 29 clases, [dos adicionales](proofs/paridad76.md#dos-clases-más-al-desplazar-la-lista). Provienen de un inicio de 79 con dos fallos en $(2,11,20,29)$ y $(3,18,33,48)$.

## 20 de diciembre de 2026 · Centros de 29 con dos cambios

**H40, búsqueda restringida.** Al mover hasta dos cifras de las posiciones 26 a 54 y dejar las demás libres, ¿se puede completar algún centro conocido? Se ensayaron 180 entradas por anchura en 27, 29, 31, 33 y 35. Los tiempos del propagador fueron 6,08, 1,55, 0,99, 0,58 y 0,54 s. En 27 la extrapolación superaba el límite. En 29 rondaba 510 s.

En [59 386 entradas](experiments/centros29.txt.gz) se generaron 24 110 716 plantillas. Tras quitar 537 805 duplicados se probaron 23 572 911 en 1 290 325 279 nodos y 568,84 s. Ninguna dio una lista de 79. El [control de 53](experiments/README.md#dos-cambios-en-el-centro-de-29) recuperó las 99 clases. El prototipo y el programa conservado dieron exactamente la misma huella SHA-256 para el flujo de plantillas de 79, `d827780327cae7ae628b0d6e5349f048ac84b53588e280532efab2513b74affe`.

La búsqueda de 79 usó un único propagador. Es un resultado experimental limitado a esos centros. La colección de origen incluye búsquedas dirigidas desde controles anteriores. La recuperación de patrones de 76 a 78 con esa misma colección no da una estimación imparcial de la probabilidad de encontrar una solución. La siguiente prueba cambia la reponderación de fallos para buscar centros distintos.

## 20 de diciembre de 2026 · Fallos persistentes

**H41.** Se añadió una variante que [incrementa el peso de los fallos al quedarse sin una mejora ni empate](experiments/README.md#reforzar-las-filas-cuando-no-queda-un-cambio-bueno). La prueba de 53 partió de la semilla 411907, 1200 arranques de 2800 pasos por configuración, con y sin desempate por parejas. Elegir solo una fila fallida al azar empeoró la media sin desempate desde 2,96 hasta 4,52 fallos. La reponderación en los atascos, con enfriamiento cada 17 pasos, dio 2,60. Se descartó la elección de una única fila. Una comparación adicional con semilla 1155041 ensayó periodos 5, 9, 13, 17, 23, 31 y 43, con 1240 inicios de 2600 pasos.

**Comprobación reservada de 53.** Cuatro semillas adicionales, 2600 arranques de 2800 pasos por semilla y variante. La penúltima columna suma el número de clases directas distintas dentro de cada semilla y la última suma las recuperables por sus centros de 21 con hasta dos fallos en la lista de origen. Se puede contar la misma clase en varias semillas. El máximo de cada columna de clases es 396.

| Reponderación | Desempate por parejas | Tiempo del buscador en s | Aciertos directos | Clases directas | Por centros |
|---|---|---:|---:|---:|---:|
| Fija, periodo 47 | No | 10,65 | 72 | 55 | 359 |
| En atasco, periodo 17 | No | 9,27 | 105 | 68 | 384 |
| Fija, periodo 47 | Sí | 11,69 | 94 | 67 | 388 |
| En atasco, periodo 17 | Sí | 9,74 | 104 | 70 | 393 |

**76, nivel 1 para la construcción.** Con semilla 760041, 1900 inicios de 8800 pasos y sin el desempate secundario, la media bajó de 4,85 a 4,16 fallos. El recorrido de periodo 17 produjo la siguiente lista en el inicio individual 14767970566248983534.

```text
0123243516015133546625231644036005105212454654633262400150361315253120463621
```

El [control](experiments/cobertura.py) la comprueba por comienzos y pasos y por extremos, verifica que pasa las 925 filas y que no coincide con ninguna de las [180 clases anteriores](proofs/paridad76.md#dos-clases-más-al-desplazar-la-lista). No admite añadir un color por ninguno de sus extremos. El total local es al menos 181.

**79, búsqueda experimental.** Con semilla 799417 y 5300 arranques de 12 600 pasos, el periodo fijo de 47 sin desempate dio una lista de dos fallos y media 7,01. El peso en atascos con periodo 17 dio cuatro de dos y media 5,91. Con el desempate se obtuvieron tres de dos y media 6,33. Ninguna llegó a un solo fallo en esta muestra. El cambio afecta al modo de reponderación y al periodo. La comparación no separa esas dos causas.

**Control de implementación.** En el prototipo se guardaban los fallos en un vector y se acumulaban costes en ocho bits. El nuevo tope de cuatro por fila no garantiza que el coste combinado quepa siempre en ocho bits para 79. Se pasó a nueve en el modo nuevo y a conjuntos de bits para las filas. Las cuentas finales se habían comprobado también de forma directa. La versión conservada reprodujo literalmente 160 inicios de 9050 pasos por longitud 53, 76 y 79 y por tipo de desempate con semilla 17201147. Se contrastaron además en 79 las variantes con desplazamiento contra la validación directa. Se usaron los sanitizadores de direcciones y comportamiento indefinido en 92 inicios adicionales con cinco configuraciones, incluidas las versiones habituales.

## 20 de diciembre de 2026 · Reproducción de las 48 exclusiones

**H39, nivel 1.** Se repitieron desde la extracción de `holes.zip` los cuatro cálculos externos de la [guía](paper/holes.md). Coinciden los 29 descartes de tres a cinco colores, los catálogos de los siete recortes con seis colores y las comprobaciones que de ellos deducen las 19 exclusiones restantes. El [registro](review/2026-12-20-fronteras.md#reproducción-del-paquete) incluye los tiempos, los trabajadores simultáneos y los recuentos que faltaban. El mayor tiempo de reloj de una ejecución fue de 1292,02 s. Sigue pendiente cualquier revisión de terceros. En el caso sin huecos se está estudiando la ocupación de dos colores juntos.

## 20 de diciembre de 2026 · Cuánto ocupan dos colores

**H42, nivel 1.** Dos enumeraciones dan [máximo 32 con cuatro patrones](proofs/parejas.md). El mínimo es ocho en tres y nueve en el segundo. Los dos recorridos confirman el control de 475 patrones de suma 31 en 78 y obtienen en 79 los mismos 4494 representantes de suma 31. Ninguno se completa con siete. La cota de 30 en 79 ya se sigue del [trabajo en 78](literature.md#parejas-de-colores-y-prescripciones). La comprobación aquí es directa. [Recuento, tiempos y alcance formal](review/2026-12-20-parejas.md).

**Borrados.** Al mover una marca de 66 a 64, el mínimo para el primer patrón pasa de ocho a nueve. Al liberar marcas del segundo, hay exactamente 19 subconjuntos que siguen exigiendo nueve. La [reducción formal](lean/Erdos160/Marcas.lean) comprueba 36 listas positivas y reduce todas las negaciones a ocho cálculos por dos procedimientos. En el patrón solo una obstrucción mínima usa 29 marcas. El antecedente ya tiene una de 27 en otra configuración. La siguiente prueba parte de esas 27.

**Ensayo libre de H41.** Tras nueve comparaciones con semilla 417927, 2480 inicios de 9800 pasos por configuración, se probó la variante de recargo al atascarse con periodo 23, sin desplazamiento ni desempate por parejas. Con semilla 41797937, 19 000 inicios de 18 050 pasos y parámetros finales `0 23 0 0 2 5`, se obtuvieron 15 listas distintas de dos fallos, ninguna de cero o uno y media de 5,5959 en 135,65 s. No cambia la mejor marca de un fallo.

## 20 de diciembre de 2026 · Veinte marcas para nueve colores

**H44, nivel 1.** El [ejemplo de veinte marcas](proofs/veinte.md) mejora en siete lugares el [antecedente de 27 en 78](literature.md#veinte-marcas-en-78). Se puede seguir usando los dos colores fijados en todos los lugares libres. Con el patrón íntegro hacen falta ocho colores en 75, 76 y 77 y nueve en 78 y 79. Si se libera una sola marca cualquiera, hacen falta ocho en los cinco intervalos.

**Descubrimiento exploratorio.** Partimos de la prescripción anterior de 27. Borrando una marca y trasladando el resto a 79 aparecieron cuatro descartes con ocho colores. El primer camino dio 23 marcas en 79. En los dos recortes de 78 se probaron 30 adiciones compatibles de una marca, con cuatro descartes. Tras nuevos borrados obtuvimos siete patrones de 23 en 78. Al recolocar los subconjuntos de 22, sólo uno de los 861 ensayos rechazó ocho colores. Quitar dos y añadir una marca compatible dio 3551 patrones de 21 con 26 descartes. De sus 499 subconjuntos de veinte se resolvieron 443 reutilizando soluciones conocidas y se encontró una obstrucción. El recorrido sólo explica cómo se llegó al patrón. La prueba parte directamente de sus veinte marcas. No se ha establecido que sea el menor tamaño posible.

**Comprobación independiente.** [Lean](lean/Erdos160/Veinte.lean) comprueba las 22 listas y reduce las exclusiones a dos verificaciones LRAT ejecutadas sobre las fórmulas de Lean. La [reproducción limpia](review/2026-12-20-veinte.md#reproducción-del-paquete) comprobó 362 162 y 1 543 811 pasos y ambos núcleos en 136,21 s. [Nota](paper/twenty.tex) y [guía](paper/twenty.md) para revisión humana. Ningún envío. Queda decidir en H43 si dos colores pueden ocupar 30 posiciones en la pregunta libre de 79 con siete colores.

## 20 de diciembre de 2026 · Veintiuna progresiones obligan a usar nueve colores

**H46, nivel 1.** Para buscar una prueba a mano fijamos siete puntos libres y pedimos que cada pareja comparta una progresión con dos marcas del mismo color. En un primer tanteo SAT aparecieron ejemplos para cuatro y cinco puntos. En siete se exploraron listas de parejas de los puntos libres por orden de número de opciones. Se descartó cualquier terna de marcas del mismo color en una fila y cualquier fila totalmente marcada. La búsqueda en 79 encontró ejemplos de 22, 21 y 20 marcas en 95,63 s. El de 21 no mejora las otras dos cotas. La búsqueda no entra en la prueba de los ejemplos.

**Resultado.** [Con veinte marcas bastan y hacen falta nueve colores desde 71 hasta 79. Con veintidós desde 63 hasta 79](proofs/siete.md). Liberar una marca cualquiera permite ocho en todo el rango correspondiente. No se afirma que sean necesarios ocho tras el borrado. La prueba inferior se lee en las dos tablas. Las dos construcciones de nueve y las 42 de ocho se comprobaron por extremos y en [Lean](lean/Erdos160/Siete.lean). La [reproducción limpia](review/2026-12-20-siete.md#reproducción-del-paquete) pasó los dos núcleos en 105,85 s sin premisas de búsqueda o SAT.

**Entrega local.** [Nota de dos páginas](paper/seven.tex) y [materiales para verificar](paper/seven.md), pendientes de revisión humana. Se ha vuelto a [contrastar el antecedente](literature.md#siete-lugares-libres-en-63-y-71). H43 sigue con el contraste independiente de las exclusiones en 79. En la cuestión de las marcas, H48 estudiará el número mínimo para el método de las 21 parejas y H47 su relación con la coloración de grafos.

## 20 de diciembre de 2026 · La suma de dos colores en 79

**H43, nivel 1.** ¿Puede haber dos clases de suma 30? Repetimos la construcción de parejas desiguales y creamos dos recorridos para los tamaños 15 y 15. El control de siete casos pequeños reprodujo los conjuntos de la definición directa. Los dos métodos dieron los mismos 1 399 585 representantes de tamaños 16 y 14 y los mismos 1 850 303 de tamaños 15 y 15. Se incluyeron también los que omiten algún extremo. Ninguno se pudo completar con siete, comprobado por dos métodos de extensión. El recorrido independiente más largo tardó 1228,21 s de pared con dos procesos simultáneos. [Parámetros y reproducción](experiments/README.md#parejas-de-suma-treinta).

**Conclusión.** Junto con la [exclusión de 17](proofs/clases.md), en cualquier solución de siete en 79 [dos nombres reúnen entre 8 y 29 posiciones](proofs/treinta.md). No se afirma que exista ni que se alcancen esos extremos. [Lean](lean/Erdos160/Ocupacion.lean) y los [dos núcleos](review/2026-12-20-treinta.md#parte-formal) comprobaron la deducción bajo las tres exclusiones externas. Pendientes la comparación de intercambios en la búsqueda libre y la clasificación de las 21 parejas forzadas. Sin gasto externo.

## 20 de diciembre de 2026 · Intercambiar dos posiciones a la vez

**H45, nivel 1.** Si los dos puntos están en la misma fila, intercambiar sus colores conserva el número de colores de esa fila. Cuando hay tres colores y los dos puntos tienen colores distintos, hacer los cambios por separado produce dos fallos si los otros dos puntos son iguales y uno si son distintos. Con cualquier otro número de colores, ambos cambios individuales conservan el estado de la fila. Así se restan los cargos contados de más en la suma de las dos variaciones individuales. Se comparó cada intercambio aceptado con un recuento desde cero para la mejor semilla de 79. Pasó también el [control de cobertura](experiments/README.md#intercambiar-dos-cifras) en 16,14 s.

**Comparación con tiempo parecido.** Misma semilla inicial en cada longitud, 2800 pasos en 53 y 11 800 en 79. Se calibró primero en muestras distintas. En 53 contamos aciertos directos y, entre ellos, clases salvo inversión y renombrado. En 79 se cuentan clases con uno y dos fallos.

| Longitud | Permutar | Inicios | Segundos | Aciertos directos | Clases válidas | Un fallo | Dos fallos |
|---|---|---:|---:|---:|---:|---:|---:|
| 53 | Sí | 3600 | 5,93 | 49 | 26 | — | — |
| 53 | No | 6600 | 5,72 | 83 | 25 | — | — |
| 79 | Sí | 5800 | 53,63 | 0 | 0 | 1 | 2 |
| 79 | No | 11 200 | 52,50 | 0 | 0 | 0 | 5 |

Con la semilla 7846849882722170015 apareció [A](proofs/un-fallo.md) al revés y con otros nombres. La única fila mal coloreada fue $(3,28,53,78)$. La media del mejor número de fallos por inicio en 79 bajó de 5,963 a 5,648 y casi se duplicó el coste de cada inicio. La muestra no permite estimar el tiempo hasta una solución ni concluir que sea preferible permutar. No se cuenta A dos veces. El siguiente ensayo utilizará los grupos de puntos ligados por filas de tres colores.

## 20 de diciembre de 2026 · Cuántas marcas hacen falta para las 21 parejas

**H48 y H50, nivel 1.** Dados siete sitios libres en un intervalo de hasta 79 posiciones, pedimos que cada pareja coincida con dos marcas de igual color en alguna progresión de cuatro términos. Se admiten a lo sumo dos colores de marcas y la prescripción debe ser compatible con alguna paleta. Buscamos primero las prescripciones mínimas para un grupo dado y luego todas las que las contienen. [Reproducción de los recuentos](experiments/README.md#clasificar-las-veintiuna-parejas).

**Resultado.** [No hay ninguna hasta 62. El mínimo de marcas es 22 de 63 a 68, 18 de 69 a 75 y 20 de 76 a 79](proofs/complementos.md). Al ampliar el intervalo aparecen nuevas filas, de ahí que el mínimo pueda subir. Los dos recorridos recuperaron los mismos 24 patrones recortados y 396 colocaciones mínimas. Sumando las ampliaciones compatibles hay 1 417 018 prescripciones salvo inversión y renombrado. En cada una hay un solo grupo de siete con la propiedad y se necesitan exactamente nueve colores. Se verificaron listas para las 43 933 maximales. La clasificación depende de cálculos externos y no caracteriza todas las formas de obligar a usar nueve.

**Ejemplo independiente.** En el [patrón de dieciocho](proofs/dieciocho.md) de longitud 69 se pueden añadir hasta tres posiciones por cada lado. Una cuarta por cualquiera de los lados crea una terna igual en una progresión de paso 20. Si se libera cualquiera de las marcas y se mantienen los márgenes de hasta tres, bastan ocho colores. [Lean](lean/Erdos160/Dieciocho.lean) comprueba el ejemplo completo sin suponer la clasificación. [Nota de cuatro páginas](paper/cliques.tex) y [reproducción limpia](review/2026-12-20-complementos.md#reproducción-del-paquete) en 511,04 s. Sin evaluación externa. Sigue pendiente resolver 79 sin marcas. Continuamos con la comparación de cambios conjuntos y la búsqueda con huecos.

## 20 de diciembre de 2026 · Entradas con huecos y grafos arbitrarios

**H54, nivel 1.** Se ha escrito una [reducción para cada número fijo de colores desde tres](proofs/complejidad.md). Permite representar la coloración propia de un grafo mediante la pregunta de las progresiones en un conjunto de enteros sin colores prescritos. La construcción garantiza que el mínimo es $k$ o $k+1$, incluye un testigo de $k+1$ y permite acotar por una constante el número de filas por punto. Probamos los pasos de la [revisión](review/2026-12-20-complejidad.md), corregimos la divisibilidad por tres al insertar puntos y comprobamos 63 grafos con el programa de control. [Fuentes y límites de la revisión](literature.md#complejidad-en-subconjuntos).

La reducción usa posiciones elegidas, mientras que en la partida principal deben estar las 79. Se siguen probando las clases de tramos de 70 y la comparación de búsquedas. En la nota queda verificar formalmente los pasos más delicados, reexaminar la novedad y preparar una reproducción independiente.

## 20 de diciembre de 2026 · La pieza universal en Lean

**H54, nivel 1.** Se ha comprobado el [teorema de existencia de una pareja obligada a diferir](lean/Erdos160/Pieza.lean) para cada $k\ge3$. La [revisión de la parte formal](review/2026-12-20-complejidad.md#la-pieza-en-lean) detalla las pruebas de Ramsey y de la esquina que se usan, la codificación de las palabras y la verificación por dos núcleos. Bastó tomar un primer prefijo imposible en vez de minimizar por inclusión y repetir una cifra en base nueve. Quedan la unión de las piezas y la proyección a enteros. La búsqueda de las extensiones desde tramos de 70 continúa en paralelo.

## 20 de diciembre de 2026 · La equivalencia de los grafos

**H47 y H54, nivel 1.** [Con marcas](proofs/grafos.md) aparece la diferencia entre tres y uno más que el número cromático. [Sin marcas](proofs/complejidad.md) se ha completado la equivalencia de la pregunta de las progresiones con la coloración de un grafo arbitrario, con una cota cuadrática en el número de aristas a grado acotado. [Lean](lean/Erdos160/Union.lean) llega hasta la formulación en enteros positivos con la paleta restringida al conjunto. Pasaron 4527 declaraciones por los dos verificadores. [Cobertura y límites](review/2026-12-20-complejidad.md#unión-y-proyección). Las afirmaciones computacionales de complejidad se argumentan a mano. Los [antecedentes sobre codificación de grafos](literature.md#complejidad-en-subconjuntos) aconsejan cautela al juzgar la novedad. Siguiente control de la nota en una copia limpia. La búsqueda de 79 sigue con los intercambios en tramos.

## 20 de diciembre de 2026 · Reproducción de la nota de grafos

**H47 y H54, nivel 1.** Se ha reproducido la [nota de grafos y progresiones](paper/graphs.tex) desde una [extracción limpia](review/2026-12-20-complejidad.md#reproducción-del-paquete) en 9,44 s. [Procedimiento](paper/graphs.md). Además de la prueba escrita y el proyecto Lean incluye un ejemplo con 64 enteros y 108 progresiones. Los dos verificadores aceptaron 4527 declaraciones. Sigue pendiente la evaluación humana de la novedad y de los argumentos de complejidad computacional. Está en curso la prueba H55 con tramos de 53.

## 20 de diciembre de 2026 · Grupos, huecos y costes

**H49, H51 y H53, nivel 1 experimental.** [Programas, controles y parámetros](experiments/README.md#probar-grupos-huecos-y-distintos-costes). En 53 conocemos [las 99 clases](proofs/seis.md). En 79 se detiene el ensayo ante una lista válida. Los resultados detallados corresponden a semillas distintas de las de ajuste. Los tiempos son de reloj en el Mac, un núcleo por proceso.

**Grupos de dos colores.** En 53 hubo 46 aciertos en 4800 inicios, 31 clases en 5,70 s. Con cambios individuales hubo 92 en 7550, 36 clases en 6,46 s. En 79 los grupos dieron cuatro clases de dos fallos en 6350 inicios y 34,33 s. El control dio seis en 9900 inicios y 47,83 s. Ninguna llegó a un fallo. Los grupos no dieron una ventaja clara por tiempo.

**Huecos móviles.** En 53 se completaron cinco listas de clases distintas en 4200 inicios. En 79, con 2100 inicios por variante, los vetos de cero a tres pasos y de uno a tres dejaron seis y tres finales de dos huecos. En los nueve casos el mejor relleno dejó de seis a doce fallos. La validez parcial es demasiado permisiva para inferir cercanía por el número de huecos.

**Recargos por forma del fallo.** El desempate minimiza las parejas iguales. Se usaron 4300 inicios en 53 y 8650 en 79, los mismos en cada columna comparada. Agrupamos por inversión y renombrado.

| Recargos $3+1$, $2+2$ | Aciertos en 53 | Clases en 53 | Media de mínimos en 79 | Clases de dos fallos en 79 | Segundos en 79 |
|---|---:|---:|---:|---:|---:|
| 0, 0 | 58 | 33 | 6,0999 | 4 | 53,64 |
| 1, 0 | 42 | 20 | 5,7288 | 10 | 69,37 |
| 0, 1 | 36 | 21 | 6,4149 | 1 | 61,60 |
| 1, 1 | 51 | 21 | 6,0635 | 10 | 53,10 |

Ninguna lista de 79 bajó de dos fallos en este ensayo. Encarecer solo las ternas mejoró la media en 79 y redujo los aciertos en 53. Por sí sola la media no basta para preferir un coste. Se mantienen los ocho ejemplos de un fallo como mejor resultado de la partida. La siguiente comprobación es medir qué se puede alcanzar conservando las posiciones de tres colores dentro de un tramo y permitiendo cambiar todas las demás.

## 20 de diciembre de 2026 · Tres colores en cualquier tramo de 53

**H52 y H55, nivel 1.** A partir de 3175 centros de 22 se enumeraron 732 830 clases de listas de 70. Conservar tres de sus colores y completar el resto a 75 dio 1137 clases, 185 más que las 952 del punto de partida. La memoria redujo 51 298 100 elecciones a 18 696 272 plantillas. El cierre con tramos de 65 no creció. Con tramos de 59 aparecieron cuatro listas, una primero y tres al repetir. Con 53 aparecieron las cuatro ya en la primera ronda. Los dos últimos catálogos coinciden elemento por elemento.

**Resultado para 79.** [Cada tramo de 53 de una solución debe diferir en al menos cinco lugares de cualquiera de los 4931 del catálogo](proofs/tramos.md), incluso cambiando los nombres y el sentido. Dos recorridos independientes desde las 1141 clases de 75 verificaron el cierre y las ampliaciones. Dieron 181 clases de 76, 17 de 77, cuatro de 78 y ninguna de 79. [Órdenes](experiments/README.md#tres-colores-de-un-tramo) y [control de supuestos, tiempos y alcance](review/2026-12-20-tramos.md). No se afirma que el catálogo incluya toda lista de 75.

El ensayo auxiliar de H52 sobre las [excepciones de los puntos 4, 8 y 9](proofs/incidencias.md) quedó en un fallo aun exigiendo solo la fila especial además de las filas ajenas al punto. No elimina las seis excepciones. En el caso libre sigue faltando un testigo de 79 o una prueba completa de imposibilidad. Siguiente comprobación con clases de listas que ya tienen algún fallo, incluidas las que carecen de un tramo válido de 75.

## 20 de diciembre de 2026 · Reducir el tamaño de las posiciones

**H57, nivel 1.** Para el [problema de subconjuntos](proofs/complejidad.md) hemos escrito una [reducción desde grafos de $r$ aristas](proofs/rutas.md) con entero mayor a lo sumo $r\exp(O_k(\sqrt{\log(r+2)}))$. Fijando la dimensión, se puede pedir cualquier exponente fijo mayor que uno y un número lineal de puntos. Cada punto participa en al menos una progresión y a lo sumo en un número acotado en función de la paleta. Bajo la hipótesis del tiempo exponencial se deducen las [consecuencias de tiempo](proofs/rutas.md#6-qué-implica-para-el-tiempo-de-cálculo). No se emplea esa hipótesis para la reducción.

Se han probado ocho pasos de la codificación en [Lean](lean/Erdos160/Direcciones.lean) y se han contrastado 40 746 permutaciones y seis conjuntos de enteros. [Qué se ha comprobado](review/2026-12-20-rutas.md) · [Referencias](literature.md#direcciones-y-progresiones). Queda incorporar la mejora a la nota de grafos y rehacer la reproducción limpia. El caso libre de 79 sigue en estudio con las clases de listas que tienen fallos y con la elección previa de una progresión.

## 20 de diciembre de 2026 · Nota ampliada de grafos

**H57, nivel 1.** El [teorema 3](paper/graphs.tex) y sus [controles](paper/graphs.md) ya están juntos. La [extracción limpia](review/2026-12-20-rutas.md#reproducción-del-paquete) incluye los nueve módulos, la inspección de 35 teoremas y los dos programas de ejemplos. Duró 12,83 s. La revisión de la reducción en el texto sigue siendo necesaria. El resultado se refiere a conjuntos elegidos, con las posiciones en la entrada. No decide el mínimo para un intervalo de tamaño dado.

## 20 de diciembre de 2026 · Cambiar cinco colores del centro

**H56, nivel 1.** ¿Servirían de base las listas con errores que no tienen un tramo válido de 75? Entre las 878 de uno o dos fallos del [archivo](experiments/casi79.txt.gz) hay 839 así. Se probaron dos clases en toda la lista para las 878 y tres en las 53 posiciones centrales para las 32 856 de uno a tres fallos. [Dos métodos](experiments/README.md#clases-de-listas-con-errores) agotaron las plantillas y recuperaron una solución en los controles de 78. Los [límites de seis y cinco colores afectados](proofs/tramos.md#partir-de-listas-con-errores) dependen de la muestra, sin formalización. Seguimos probando si conviene seleccionar primero una fila y si los mejores intentos regresan a componentes conocidas.

## 20 de diciembre de 2026 · Escoger primero una fila

**H58, experimento.** Se elige un fallo al azar en una fracción de los pasos. En estos pasos solo se cambia uno de sus cuatro puntos, se exige que el color antiguo esté repetido en la fila y se propone uno ausente. Corrige tanto un reparto de tres y uno como dos parejas. Si los cuatro coinciden, ningún cambio individual repara la fila. El resto de los pasos conserva el método de recargos y tabú. En la prueba previa de 1600 arranques de 11 000 pasos en 79, elegir la fila en cada paso dio una media de 12,61 fallos con el filtro y 12,45 sin él, frente a 6,02 sin selección previa. Para el ensayo siguiente conservamos el filtro y probamos frecuencias menores.

Con las [mismas semillas en cada variante](experiments/README.md#escoger-primero-una-fila) se hicieron 5100 arranques de 3200 pasos en 53 y 8200 de 18 200 en 79. Se cuentan clases salvo renombrado e inversión por separado en cada columna. Tiempo en segundos de reloj del prototipo.

| Frecuencia | Aciertos en 53 | Clases válidas en 53 | s en 53 | Clases en 79 con 1, 2, 3 fallos | Media en 79 | s en 79 |
|---|---:|---:|---:|---|---:|---:|
| 0 % | 72 | 33 | 5,85 | 0, 5, 110 | 5,6410 | 64,70 |
| 2 % | 71 | 32 | 5,79 | 1, 8, 145 | 5,4204 | 69,13 |
| 5 % | 62 | 31 | 5,75 | 0, 9, 152 | 5,3806 | 70,15 |
| 11 % | 76 | 32 | 5,77 | 1, 9, 145 | 5,4561 | 73,71 |

En 79 no apareció una solución. El 11 % recuperó A invertida. El 2 % dio A con un cambio en el punto 72, tras renombrar. En las dos quedan 683 progresiones con tres colores y 317 con cuatro. La variante de A tiene el mismo fallo que A. La reducción de la media en 79 cuesta tiempo y no vemos evidencia de un mejor porcentaje de acierto en el control de 53.

La versión guardada reproduce las dos semillas de un fallo y coincidió con el prototipo en 79 arranques de 4760 pasos por longitud y porcentaje para 2 y 11. Con 100 % se cotejaron 18 arranques de 2570 pasos por longitud bajo sanitizador y recalculando los costes. [La regresión sin la opción](experiments/cobertura.py) pasó en 16,60 s. Siguiente comprobación de las clases que pertenecen a los caminos de pocos fallos ya examinados.

## 20 de diciembre de 2026 · Revisión de una vía editorial

Para los resultados de grafos [se propone estudiar Theory of Computing Systems](review/2026-12-20-editorial-grafos.md). Quedan por resolver la revisión del argumento escrito, las aportaciones frente a los antecedentes y las condiciones de autoría, responsabilidad y declaración del uso sustantivo de IA. Se prepararon borradores de declaraciones que quedan sin suscribir. No se ha iniciado ninguna entrega. Se mantiene el nivel 1.

## 20 de diciembre de 2026 · Cuántas listas hay detrás de un fallo

**H59, nivel 1.** Hay [48 formas en las componentes estudiadas](proofs/variantes.md) y un mínimo de 18 cambios para cada una. En los 887 inicios obtenidos de los dos archivos aparecieron 39 formas. La lista de un fallo en 32 a 35 con dos parejas coincide con el prefijo del ejemplo de 80. Al incorporar las representantes originales, C ya era alcanzable y D dio nueve formas más. Hay 889 inicios inequivalentes en total y 454 se pueden omitir una vez agotados los anteriores.

[Reproducción](experiments/README.md#variantes-de-un-fallo). El recorrido por capas tardó 156,97 s. El control de Node se hizo primero sobre los 887 inicios en 1173,29 s y después sobre la componente de D en 6,76 s. Los 435 histogramas, distancias, listas y totales ensamblados coincidieron byte por byte con los del recorrido único por capas. El control de vecinos inmediatos y ampliaciones tardó 3,22 s. El radio 17 de las 40 variantes nuevas se comprobó en dos grupos, 38 y dos. Para las primeras tardamos 753,61 y 648,99 s. Para las últimas dos se midieron 60,67 s sumando ambos programas. No se verificó en Lean. Siguiente comprobación de las condiciones elementales y de los movimientos que mezclan desplazamiento y sustitución.

## 20 de diciembre de 2026 · Cambios y desplazamientos

**H61, H63 y H64, nivel 1 experimental.** [Siete recorridos y sus histogramas](proofs/capas.md) desde las 32 867 particiones elegidas para las progresiones y las 31 251 que permiten también el coste por condiciones. El primer tanteo de este último se detuvo al sobrepasar el tope ya en una entrada. Se verificó el filtro por monocromía. Pasaron los [dieciséis controles de generación de vecinos](review/2026-12-20-capas.md).

El recorrido por condiciones con tope cuatro examinó 16 802 435 listas en 119,14 s y retuvo como máximo 6 962 511 a la vez. A tope tres tardó 3,57 s. Todos los recorridos por progresiones dan las mismas 48 clases de un fallo. A tope tres la versión unificada reprodujo los tres conjuntos completos de listas en 1,82, 5,00 y 41,16 s. Las variantes de una sustitución y permutación con tope cuatro requirieron 47,88 y 125,60 s en los prototipos. [Comandos](experiments/README.md#cambios-y-desplazamientos). No se concluye nada sobre otras componentes.

**Pendiente.** Volver a comprobar las garantías de subfamilias con los testigos de estos recorridos y auditar la deducción para dos apariciones de un color.

## 20 de diciembre de 2026 · Cuántas condiciones hay que imponer

**H60, nivel 1.** [Separar las cuatro ternas y las tres parejas de parejas](proofs/causas.md) permite distinguir qué hace fallar cada fila. Tras identificar las ternas repetidas quedan 6266 condiciones. Cualesquiera 2468 se pueden cumplir simultáneamente. Una obstrucción necesitaría las 28 indicadas y al menos 2469 en total. [Dos comprobaciones y controles negativos](review/2026-12-20-causas.md), [datos](experiments/causas.txt) y [Lean](lean/Erdos160/Condiciones.lean). La cota es una garantía para cualquier selección, no un máximo.

El ensayo exploratorio de penalizar la condición concreta reprodujo 65 aciertos en 5100 intentos de longitud 53. En 8200 intentos de 18 200 cambios en 79, el mínimo fue dos fallos. El certificado utiliza también listas de los recorridos por componentes. Queda medir cuánto mejora la garantía para progresiones completas y terminar el contraste de H62.

## 20 de diciembre de 2026 · La frecuencia de un solo color

**H62, nivel 1 asistido por ordenador.** En una lista válida de 79, cada color tendría que aparecer al menos tres veces. [Los cuatro recortes](proofs/dos-marcas.md) reducen las 741 parejas de posiciones a 38 distancias. [Dos programas](review/2026-12-20-dos-marcas.md) coinciden en las listas y en los límites al prolongarlas. Tiempos de reloj de 1134,34 s y 1453,71 s. [Lean](lean/Erdos160/DosMarcas.lean) prueba la implicación bajo las coberturas indicadas. No se afirma que exista una lista válida de 79.

En las dos familias con recortes realizables se obtienen [máximos exactos de 66 y 63](proofs/dos-marcas.md#si-permitimos-repetir-el-color-fuera-del-recorte) al volver a permitir cualquier cifra fuera de ellos. [Comandos](experiments/README.md#un-color-con-dos-apariciones). Para H65, averiguar si la conclusión de frecuencia mínima se mantiene en 73, donde hay listas válidas conocidas.

## 20 de diciembre de 2026 · Siete colores para cualquier selección de 514

**H61, H63 y H64, nivel 1.** [La ponderación de 473 grupos](proofs/ternas.md) garantiza cualquier selección de 514 progresiones. Los dos verificadores y el recuento por parejas dan demanda 514 026 430 y carga máxima 1 000 000. [Controles y prueba formal](review/2026-12-20-514.md). El [teorema conjunto](lean/Erdos160/Obstruccion.lean) exige al menos 515 progresiones distintas, incluidas las dieciséis indicadas, y el uso de todas las posiciones en cualquier obstrucción.

Se han revisado la [nota](paper/subsets.tex) y sus [instrucciones](paper/subsets.md). Falta reproducir el archivo limpio, contrastar las comprobaciones en 73 y probar los desempates de H66 en el caso libre de 79.

## 20 de diciembre de 2026 · Los saltos 4 y 11

**H66 y H67, nivel 1.** [La comparación con semillas reservadas](review/2026-12-20-saltos.md) dio una pequeña mejora en la media con aspiración. El método de referencia llevó a las dos nuevas familias. La primera apareció directamente. La segunda se obtuvo al desplazar dos lugares una lista con tres fallos.

Hay [doce clases adicionales](proofs/un-fallo.md#doce-variantes-adicionales) y suman 60. Los dos recorridos descartan en ellas una reparación de 17 posiciones. [Lean](lean/Erdos160/Obstruccion.lean) comprueba directamente que toda obstrucción necesitaría las 20 progresiones identificadas. Los cómputos de distancia quedan fuera del núcleo. Ningún ejemplo satisface las 1001.

Sigue el [contraste de los tramos de 73](hypotheses.md#tramos-donde-se-alcanzan-los-siete-colores). En 79 probaremos [reconstruir los extremos tras desplazamientos más largos](hypotheses.md#recuperar-desplazamientos-de-varios-lugares).

## 20 de diciembre de 2026 · Reproducción independiente del entorno de 514

**Nivel 1.** [Repetición desde el archivo limpio](review/2026-12-20-514.md#reproducción-del-paquete) en 1285,63 s. Los dos núcleos aceptaron la prueba con dieciséis progresiones concretas de `ca3c0f5`. El [nuevo teorema con veinte](lean/Erdos160/Obstruccion.lean) se comprobó aparte. Se conserva la versión exacta probada mientras se investiga si las nuevas listas permiten subir la garantía de subfamilias.

## 20 de diciembre de 2026 · La garantía alcanza 518 progresiones

**H67, nivel 1.** Al incorporar nuevas listas la demanda sube a 518 429 900 y la carga máxima se mantiene en 1 000 000. [Las dos lecturas independientes y los controles negativos](review/2026-12-20-518.md) respaldan la cuenta. [Lean](lean/Erdos160/Obstruccion.lean) comprueba sin premisas de búsqueda que toda obstrucción necesitaría 519 progresiones distintas como mínimo, incluidas las veinte señaladas, y utilizaría todas las posiciones de $[79]$.

Hemos actualizado la [nota](paper/subsets.tex) y sus [instrucciones](paper/subsets.md). Falta reproducir el paquete limpio. Sigue el análisis de los tramos de H68 a H71 y el caso general de 79 sigue sin decidir.

## 20 de diciembre de 2026 · Tres apariciones en 73

**H65, nivel 1.** [Los nueve recortes](proofs/dos-marcas.md#de-79-a-73) fuerzan tres apariciones por color en cada tramo de 73. [Dos recorridos independientes](review/2026-12-20-dos-marcas.md#los-cinco-recortes-adicionales-para-73) cubren también los cinco casos nuevos. Lean verifica la deducción con los recuentos como premisas. Hay listas válidas de longitud 78, así que el resultado tiene contenido aunque no se alcance 79. Se desconoce la longitud mínima con esta propiedad.

En el caso libre sigue el [contraste de los desplazamientos](hypotheses.md#recuperar-desplazamientos-de-varios-lugares). Se estudia también si dentro de listas largas puede aparecer un tramo menor con una única aparición de un color.

## 20 de diciembre de 2026 · Cambiar ambos extremos de una vez

**H68 a H70, nivel 1.** Se completaron los tramos admisibles de las semillas reservadas de H66 y de otros 4500 recorridos. Al admitir también los estados intermedios, de 14 213 779 tramos admisibles hubo que explorar 407 561 distintos. [Comparación completa y controles](review/2026-12-20-recortes.md). Se alcanzó el catálogo de 53 en el control pequeño. En 79 el mínimo observado sigue en un fallo.

En 75 dos semillas proporcionan 31 clases nuevas. Al conservar tres clases de colores de un tramo de 53 se alcanzaron [68 listas adicionales](proofs/tramos.md#otras-68-clases-y-418-tramos). Ninguna admite crecer a 76. Los dos métodos coinciden y la garantía de cinco diferencias se extiende a 5349 tramos. El siguiente experimento [estudia todos los tramos de 53 donde un color se usa una sola vez](hypotheses.md#el-tramo-crítico-de-seis-colores-dentro-de-una-lista-de-siete).

## 20 de diciembre de 2026 · Reproducción de la garantía de 518

**H67, nivel 1.** [Repetición desde el paquete](review/2026-12-20-518.md#reproducción-del-paquete) en 1570,31 s. Los dos verificadores del certificado y los dos del fichero de prueba aceptaron la deducción. La validación sigue siendo local. Continúa la comprobación de la frecuencia de los colores en tramos de 53.

## 20 de diciembre de 2026 · Reglas que pueden cubrir dos filas

**H73, nivel 1.** Se supera la garantía anterior para [selecciones de hasta 2486 condiciones](proofs/causas.md). Hay 32 condiciones que una obstrucción tendría que incluir. De ahí se extraen, además de las veinte progresiones fijas, diez parejas disjuntas de las que habría que elegir una o ambas. [Lean verifica el recuento y la deducción](review/2026-12-20-2486.md#alcance-formal) sin premisas de búsqueda. Dos programas coinciden y rechazan las tres manipulaciones.

Se deja [una nota](paper/conditions.md) para revisión. Sigue pendiente reproducir la prueba desde su paquete. La comprobación de las posiciones solitarias continúa por separado.

## 20 de diciembre de 2026 · Cuatro formas de llegar a 65

**H71 y H72, nivel 1.** Se repuso un color en siete recortes donde antes había un hueco. Los máximos de esas familias van de 58 a 65. Para un tramo de 53 con un color solitario en cualquier posición, ambos recorridos dieron las mismas 1 195 625 listas. [Controles y huella](review/2026-12-20-solitarias.md). Al admitir prolongaciones con los siete colores aparecen [cuatro clases máximas en 65](proofs/solitarias.md), tres ya conocidas y una con la marca en la posición relativa 28. [Lean](lean/Erdos160/Solitarias.lean) comprueba las cuatro directamente y la cota superior con la exhaustividad como premisa.

En cualquier intervalo válido de longitud al menos 66 con siete colores, todos aparecen por lo menos dos veces en cada tramo de 53. Sigue abierta la pregunta de las 79 posiciones. La comprobación siguiente mide el nuevo criterio de desempate en esa longitud. También se ensayan los ocho recortes elegidos para 71.

## 20 de diciembre de 2026 · La lista K

**H75.** En 8200 semillas reservadas por método, preferir una sustitución que deje más alternativas mejoró de 97 a 153 o 159 aciertos en 53. En 12 400 semillas por método para 79 salieron 251, 330 y 385 listas de hasta tres fallos. Más intentos prometedores por semilla, a costa de más CPU. [Semillas, comprobaciones y tiempos](review/2026-12-20-alternativas.md).

**Nivel 1.** Al recorrer 2 460 763 clases a partir de las 6874 con cuatro fallos o menos apareció [K](proofs/un-fallo.md#la-lista-de-paso-diez). Solo falla en 10, 20, 30, 40. [Lean](lean/Erdos160/Obstruccion.lean) incorporó las dos lecturas para las 22 filas necesarias junto con las otras condiciones. Con dos programas se excluyeron las reparaciones a distancia 17 y las trayectorias con a lo sumo cinco fallos. Son ya 61 clases a un fallo. Ninguna solución de 79. Sin envío.

**Siguiente comprobación.** Las ocho plantillas de 71 y, en paralelo, las sumas de pesos para las nuevas listas. En la búsqueda directa interesa saber si anticipar la jugada siguiente mejora el coste por acierto.

## 20 de diciembre de 2026 · Comprobación por pasos

**H76, nivel 1.** Se demostró en Lean que [tres máscaras de bits](proofs/mascaras.md) bastan para comprobar un paso completo cuando se encienden todos los bits pertinentes. Se conserva la prueba individual en los demás casos. La reproducción inicial con el método anterior llegó al corte de 1700 s. Con la misma tabla, las máscaras, un control positivo y cuatro negativos, la [reproducción de las 2486 condiciones](review/2026-12-20-2486.md#reproducción-del-paquete) ya cabe en 775,94 s. Se verificaron 9603 declaraciones con el segundo núcleo. Esto mejora la posibilidad de revisión en otra máquina. La cota es la de H73. Sin publicación ni evaluación externa.

**Siguiente comprobación.** Aplicar las máscaras a los nuevos pesos de H77 para progresiones y condiciones sin modificar los enunciados de validez. Continúa aparte el segundo recuento en 71.

## 21 de diciembre de 2026 · Una sola premisa para las listas de 65

**H80, nivel 1.** ¿Hace falta clasificar los tramos de 53 con seis colores para descartar que un color falte desde longitud 65? El [argumento de la ventana deslizante](proofs/solitarias.md#por-qué-basta-estudiar-una-aparición) elimina esa dependencia. Lean confirma con 728 controles que la conclusión para cero usos se deduce del catálogo de cuatro clases para un uso. Se ha comprobado el caso de un color ausente en todo el intervalo. [Comprobación de la formalización](review/2026-12-20-solitarias.md#retirar-la-segunda-hipótesis). Sigue pendiente la incorporación a una nota reproducible y continúa el contraste de los recortes de 71.

## 21 de diciembre de 2026 · Tres apariciones en 71

**H74, nivel 1.** ¿Se puede bajar de 73? El resultado de H72 deja 595 parejas posibles, 306 salvo inversión. Las nueve exclusiones anteriores cubren 292 de las 306. Ocho recortes con los bloques iniciales en posiciones distintas en cada programa eliminan las otras 14. [Prueba](proofs/dos-marcas.md#de-73-a-71) y [reproducción](review/2026-12-20-dos-marcas.md#las-ocho-plantillas-para-71). Los recorridos duraron 895,84 y 1528,67 s. [Lean](lean/Erdos160/DosMarcas.lean) comprueba la deducción con los 17 recortes y el catálogo de 65 como premisas. Para el control de 78 el mínimo en 71 es ocho. Queda abierta la cota óptima y el caso libre de 79.

**Siguiente comprobación.** Medir el beneficio de anticipar dos cambios, revisar los interiores recuperados y aprovechar las nuevas listas para buscar un ejemplo de 79.

## 21 de diciembre de 2026 · Preguntas para las cuatro clases

**H81, nivel 1.** Para identificar las ocho particiones de 65 conociendo solo igualdades de posición, ¿bastan tres preguntas? [La estrategia adaptativa y los dos mínimos](proofs/solitarias.md#tres-preguntas-adaptativas-o-cuatro-fijas) se comprobaron en Lean y Python. De 2080 comparaciones solo 132 reparten las ocho listas por mitades. Todas confunden la segunda y la tercera en la orientación dada. Por eso se necesitan cuatro si se eligen antes de ver la primera respuesta. [Controles](review/2026-12-20-solitarias.md#consultas-de-igualdad). Para extenderlo a toda la familia máxima se usa el catálogo de H72. Sin publicación ni revisión especializada.

**Siguiente comprobación.** En paralelo a H78, reunir la prueba de 65, las dos enumeraciones y los controles en un paquete de verificación independiente.

## 21 de diciembre de 2026 · La sexta componente de 77

**H78, experimento.** Al anticipar un segundo cambio disminuye el promedio de fallos en los tres tamaños, pero el tiempo aumenta. En 79 la referencia da 321 finales con hasta tres errores, el recuento de alternativas da 491 y anticipar da 476. Por segundo gana la referencia. [Ensayo y controles](review/2026-12-20-alternativas.md#anticipar-un-segundo-cambio). El cierre desde las 9201 salidas con cuatro fallos o menos de las tres series devuelve 15 con un fallo, todas conocidas. Las otras listas ayudan a la ponderación de H77.

**H82, nivel 1.** La semilla `14926312300427425265` del control sin anticipación dio un acierto fuera del catálogo de 17 clases. Al cambiar una sola posición se obtuvo otra clase. [Estas dos](proofs/interiores77.md#sexta-componente) forman por sí solas una componente para los repartos de dos y cinco y de tres y cuatro colores. Los programas coinciden en todas las soluciones de sus 86 marcas. Coinciden también en que no se puede conservar ningún bloque de 21 ni dos clases de color al pasar a 79. [Controles y alcance](review/2026-12-20-interiores77.md#sexta-componente). La familia ya cuenta 19 clases en seis componentes. No se afirma exhaustividad en 77. Los cálculos de cierre son externos a Lean.

**Siguiente comprobación.** Revisar las listas de 80 con uno o dos puntos omitidos, en particular las recuperadas con los cambios de H75. Probar también el efecto de las frecuencias como desempate.

## 21 de diciembre de 2026 · Reponer una marca

**H83, experimento.** [Desequilibrar las frecuencias](review/2026-12-20-alternativas.md#desempatar-por-frecuencias) dio unas pocas salidas más con tres fallos o menos en 79, pero costó más por acierto. Los cierres devolvieron clases conocidas en 77 y 79. Se mantuvo la referencia.

**H79, H84 y H85, nivel 1 para las listas.** [Un octavo color en 9](review/2026-12-21-reponer.md#cómo-aparecieron) unido al de 8 cubre cuatro puntos más contando inversos. Dos intentos fallidos de pintar 4 y 9 con esa marca dieron al reponer el color [las seis variantes de L y M](proofs/un-fallo.md#dos-familias-al-reponer-una-marca). Por dos métodos se acreditan 67 particiones de un fallo con radio 17 sin solución. [Lean](lean/Erdos160/Obstruccion.lean) comprueba las 26 filas imprescindibles sin presuponer la corrección del buscador. [Controles](review/2026-12-21-reponer.md#correcciones). No hay exclusión general ni publicación.

**Siguiente comprobación.** En paralelo a la revisión de 80, probar con la posición 4 totalmente libre y con marcas repartidas por 79. Contrastar las familias nuevas, recalcular las cotas y repetir las verificaciones afectadas.

## 21 de diciembre de 2026 · Reproducción de longitud 65

**H72, H80 y H81, nivel 1.** [La nota](paper/singletons.md) reúne la clasificación, las preguntas de igualdad y la frecuencia mínima que esto impone. [Desde el ZIP limpio](review/2026-12-20-solitarias.md#reproducción-del-paquete) pasaron las dos comprobaciones del núcleo, ambas enumeraciones y los dos procedimientos para ampliar las 1 195 625 listas. La prueba formal mantiene una hipótesis de cobertura y la reproducción por sí sola no acredita prioridad. No se ha enviado el paquete.

**Siguiente comprobación.** Incorporar a la revisión de 79 las listas aparecidas al quitar por completo la posición 4.

## 21 de diciembre de 2026 · La familia N

**H86, nivel 1 para los seis ejemplos.** Ignorar las filas que tocan 4 y reponer su color ha dado [otras seis clases con un único fallo](proofs/un-fallo.md#la-familia-de-paso-trece). Las 73 formas resisten correcciones arbitrarias de hasta 17 símbolos por dos recorridos externos. [Las 28 filas necesarias](lean/Erdos160/Obstruccion.lean) se han comprobado en Lean sin esa hipótesis. [Semilla, controles y límite del cálculo](review/2026-12-21-reponer.md#el-hueco-sin-marca). No queda probado que sean las únicas familias ni que el mínimo sea uno.

**Siguiente comprobación.** Volver a completar las ventanas de las listas casi válidas. Las únicas parejas de 80 sin ejemplo por el momento son $(2,3)$, $(3,78)$ y $(78,79)$.

## 21 de diciembre de 2026 · De 518 a 551

**H77, nivel 1.** Se ha comprobado que [cualesquiera 551 progresiones](proofs/ternas.md) y, por separado, [cualesquiera 2623 condiciones](proofs/causas.md) admiten siete colores. Se usaron las listas hasta N, incluyendo las pruebas de marca fija. [La auditoría](review/2026-12-21-551.md) registra las dos lecturas independientes y la corrección del testigo para la fila de comienzo 21 y paso 2. La prueba formal impone 28 filas y una elección en cada una de doce parejas disjuntas. Las dos garantías permiten una lista distinta para cada selección. Sigue faltando una lista que sirva para las 1001.

**Siguiente comprobación.** Repetir ambas verificaciones desde sus paquetes limpios y determinar cuántas filas exigiría una obstrucción en cada posición.

## 21 de diciembre de 2026 · Tres parejas de huecos y seis clases de 77

**H79, H84, H86 y H88, nivel 1.** Al extender las listas por los dos extremos se alcanzan [64 puntos y 3157 parejas cubiertas en 80](proofs/ochenta.md). Al no formar triángulo las tres parejas restantes se mantiene la garantía para todos los subconjuntos de hasta 77. [Comprobación de los 82 160 tríos y de los teoremas de Lean](review/2026-12-20-ochenta.md#tres-parejas-pendientes) desde una copia limpia. En 79 se sabe [poner una marca en 8 y 9](review/2026-12-21-reponer.md), y falta el 4 y su reflejo.

**H88, nivel 1 con cálculo externo.** Halladas [seis particiones adicionales de 77](proofs/interiores77.md#seis-clases-más) y comprobado que forman tres componentes sin salida al redistribuir dos grupos de colores. Las 25 clases acumuladas no pueden compartir con una solución de 79 ni un solo bloque de 21. [Controles y plantillas](review/2026-12-20-interiores77.md#seis-clases-más). No se ha clasificado el conjunto de todas las palabras de longitud 77.

**Siguiente comprobación.** Medir el número de filas necesarias por punto en 79 al variar los colores en las listas de un hueco. Estudiar por separado el 4.

## 21 de diciembre de 2026 · Cuántas filas pasan por cada punto

**H10, H85 y H91, nivel 1 con cálculo externo.** En 77 puntos se pueden conservar cuatro filas incidentes cualesquiera además de todas las que los evitan. En 27 y 53 se pueden conservar 25. [Tabla y prueba](proofs/incidencias.md#grados-mínimos-por-un-punto). La redistribución de colores mejoró la cota del 23 y el 57 de 21 a 22. [Dos comprobaciones](review/2026-12-21-grados.md) certifican los umbrales exactos de las palabras de cada bloque. No se suponen óptimos para todas las listas posibles.

**Siguiente comprobación.** En 4 y 76 solo se consiguió una partición por punto. Determinar qué parte de la palabra obliga a conservarla entera y buscar otra que evite el trío de igualdades.

## 21 de diciembre de 2026 · Reproducción de 551 y 2623

**Nivel 1.** Se extrajeron y comprobaron por separado la [nota de 551 filas y la de 2623 condiciones](review/2026-12-21-551.md#reproducción-de-los-paquetes) en 997,86 y 1158,65 segundos. Los dos núcleos aceptaron cada exportación. La primera incluye 28 filas concretas obligatorias en esa versión. La segunda incluye 44 condiciones concretas. Sigue pendiente determinar si la elección de colores puede ser la misma para todas las restricciones.

## 21 de diciembre de 2026 · Los pasos 6 y 20

**Nivel 1, H90 y H93.** Dos semillas de 80 con huecos producen mediante [tramos de 48](review/2026-12-21-tramos.md) cuatro formas de O y dos de P. Dos cambios unitarios alternativos producen otras dos de O. La cifra anterior sube de 73 a [81 clases de un fallo](proofs/un-fallo.md#de-80-a-79). [Lean](lean/Erdos160/Obstruccion.lean) comprueba las 32 filas imprescindibles contando la inversión. Dos enumeraciones independientes descartan una solución a distancia 17 y dos recorridos descartan un camino de cambios unitarios con cinco fallos o menos desde las ocho nuevas.

Con tramos de 52 de otras 81 339 salidas y los controles [reaparecieron ocho clases conocidas](review/2026-12-21-tramos.md#control-con-otras-semillas). Falta decidir el caso libre. Se contrastarán los tramos más cortos sin filtrar por errores totales y se comprobará cuánto se puede cambiar el ejemplo del hueco 4.

## 21 de diciembre de 2026 · De 551 a 554

**H95, nivel 1.** Se añadieron los candidatos de O, P y la marca móvil. La [selección de grupos](review/2026-12-21-554.md) da una garantía para [554 progresiones](proofs/ternas.md). La [selección de condiciones](proofs/causas.md) alcanza 2635, de las que 50 son necesarias en cualquier obstrucción. Esto último implica 14 alternativas por parejas fuera de las 32 filas imprescindibles. Se rechazó una estimación espuria de 2747 por mezclar dos índices de restricciones. Los verificadores detectaron la discrepancia y se regeneraron los datos desde las palabras.

Las dos implementaciones de cada control y las 95 tareas de Lean aceptaron los datos definitivos. [Controles negativos](review/2026-12-21-554.md#intentos-de-refutación). Queda repetir desde los paquetes y determinar si siete colores sirven para las 1001 filas a la vez.

## 21 de diciembre de 2026 · La lista que omite el 4

**H92 y H96, nivel 1.** Al fijar dos clases salvo dos puntos se obtiene la [misma partición](proofs/incidencias.md#rigidez-de-la-lista-sin-el-4) en las 4988 plantillas, por dos algoritmos. Otra partición de los 78 puntos necesita 13 diferencias al menos. Una solución de todo el intervalo requeriría al menos 18 diferencias en esos 78 puntos, por las dos comprobaciones del radio 18 con el cuarto punto repuesto en el color 3. [Tiempos, controles y límites](review/2026-12-21-grados.md#la-lista-sin-el-4). El ensayo con una única clase prescrita se cortó, de modo que siguen abiertas su rigidez y la unicidad sin prescripciones.

Para buscar listas distintas vamos a comparar movimientos en posiciones sin conflicto con el criterio de escoger solo las involucradas en fallos.

## 21 de diciembre de 2026 · Reproducción de 554 y 2635

**H95, nivel 1.** Los [dos paquetes de 30838df](review/2026-12-21-554.md#reproducción-de-los-paquetes) pasaron los controles de los pesos y ambas verificaciones de cada exportación desde extracciones limpias. Se acreditan coloraciones que pueden depender del subconjunto elegido. Sigue abierta la existencia de una que sirva para las 1001 progresiones.

## 21 de diciembre de 2026 · Cambios en cifras sin conflictos

**H87, H89 y H94.** Las pruebas con [marcas fijas y móviles](review/2026-12-21-movimientos.md#una-marca-fija-o-móvil) y [tramos de 48 sin filtro](review/2026-12-21-tramos.md#tramos-sin-filtro-previo) recuperaron clases conocidas. Tras identificar tres duplicados se unificó la comparación por renombrado e inversión.

**H97, nivel 1.** Una jugada periódica sin restringir a cifras en conflicto dio una lista de tres fallos que se convierte en [Q](proofs/un-fallo.md#el-paso-doce) al desplazar. Ya son **82 clases de un fallo** y **34 progresiones necesarias**. Q y su inversa están comprobadas en [Lean](lean/Erdos160/Obstruccion.lean). La separación de al menos 18 cambios y el coste intermedio de al menos seis fallos dependen de [dos enumeraciones por prueba](review/2026-12-21-movimientos.md#la-lista-q). El control con el hueco 4 no mejoró la muestra. Las notas archivadas de H95 recogen las 32 filas anteriores.

Sigue abierto el objetivo de las 79 cifras. Próxima comprobación, [dos copias de siete](hypotheses.md#dos-copias-de-siete) en intervalos más cortos extensibles por ambos lados.

## 21 de diciembre de 2026 · Cuándo caben dos copias

**H98 a H100, nivel 1.** Para cada periodo individual de 6 a 79, dos copias contiguas idénticas obligan a que la lista tenga a lo sumo 72 cifras. [El umbral es exacto](proofs/ciclos.md#el-umbral-exacto). La lista de 73 con copias de cinco lo atestigua. En el máximo hay exactamente 58 clases con inversión y cambio de nombres, repartidas en 11 de periodo 7, nueve de 9 y 38 de 23.

Las [dos enumeraciones](review/2026-12-21-dobles.md) coinciden. El catálogo y la exclusión de los órdenes circulares mayores son premisas explícitas de [la deducción en Lean](lean/Erdos160/Dobles.lean). La validez de los 58 representantes, sus 116 lecturas distintas, sus bloqueos y el testigo de 73 se comprueban sin esas premisas. Ni el periodo mayor de 79 ni la pregunta sin repetición exigida quedan resueltos.

Se comprobarán dos cuestiones separadas. Para volver al caso libre, medir una pequeña probabilidad de elegir un movimiento más caro. Para precisar el resultado sobre repeticiones, buscar el máximo de cada periodo impar de 11 a 21.

## 21 de diciembre de 2026 · La primera progresión monocroma aislada del catálogo

**H101, nivel 1.** Al permitir a veces una jugada una unidad más cara cuando no hay mejora, la [semilla de R](review/2026-12-21-movimientos.md#la-lista-r) alcanzó 1000 aciertos. La fila 12, 31, 50, 69 es monocroma. Una variante cambia la cifra 78 sin crear más fallos. [Comprobación de las dos](experiments/README.md#desviarse-una-unidad). Son 84 clases. Dos programas excluyen arreglos de hasta 17 cambios en ambas nuevas. [Lean](lean/Erdos160/Obstruccion.lean) comprueba el fallo de R y su aportación a las **36 filas necesarias**. No se ha encontrado una solución común. Falta precisar qué garantizan las listas de las dos últimas búsquedas para subconjuntos de progresiones y condiciones, además de terminar el control por periodos.

## 21 de diciembre de 2026 · Los nueve periodos posibles a partir de seis

**H102, nivel 1.** Para dos copias contiguas de un bloque de 7, 9, 11, 13, 15, 17, 19, 21 o 23 cifras, los [máximos](proofs/ciclos.md#máximo-por-tamaño-de-bloque) son 72, 72, 69, 66, 66, 64, 66, 68 y 72. [Dos recorridos](review/2026-12-21-dobles.md#los-seis-tamaños-intermedios) reproducen las 179 clases. [Lean](lean/Erdos160/Dobles.lean) comprueba las listas y excluye sus 2506 extensiones por un extremo. Para cada cota superior usa como hipótesis explícita la cobertura del catálogo correspondiente. La [nota](paper/periods.md) queda en fase de reproducción limpia. Sigue pendiente el caso general sin repeticiones. La siguiente prueba trata la aportación de las nuevas listas a la cota para subconjuntos.

## 21 de diciembre de 2026 · La décima componente de 77

**H104, nivel 1.** En los [70 600 intentos en 78](review/2026-12-21-desde78.md) no apareció una lista válida de 78. Una semilla de un fallo dio [24 clases nuevas en 77](proofs/interiores77.md#décima-componente). Solo varían siete cifras. Las [dos enumeraciones](review/2026-12-20-interiores77.md#décima-componente) coinciden en los dos repartos de colores y excluyen las 7007 plantillas indicadas en 79. Tenemos 49 clases en diez componentes. Se conocen más restricciones para cualquier solución de 79, sin excluir todo el dominio. La prueba siguiente consiste en conservar un único color.

## 21 de diciembre de 2026 · Garantías de 564 y 2678

**H103, nivel 1.** Tras Q, R y el hueco 4 se llegó a 562 progresiones y 2663 condiciones. Añadir las listas de H104 produjo certificados para [564 progresiones](proofs/ternas.md) y [2678 condiciones](proofs/causas.md). [Dos verificadores por certificado y Lean](review/2026-12-21-564.md#prueba-formal) prueban las dos garantías, las 56 condiciones individuales y la contribución de R. Al usar filas completas se exigirían al menos 565 filas distintas, las 36 concretas y al menos una fila de cada una de dieciocho parejas disjuntas adicionales. Los ZIP de revisión se están comprobando desde cero. El caso libre sigue abierto y no sabemos si las garantías son óptimas.

## 21 de diciembre de 2026 · Reproducción de las repeticiones

**H102, nivel 1.** El [ZIP limpio](review/2026-12-21-dobles.md#reproducción-del-paquete) reprodujo las 179 clases por dos vías. Se aceptó la exportación formal en los dos verificadores. El recorrido más largo duró 28 min 24 s. Se mantiene la salvedad de la cobertura externa y sigue en curso la redistribución de seis colores de H105.

## 21 de diciembre de 2026 · Reproducción de 564 y 2678

**H103, nivel 1.** Ambos [paquetes limpios](review/2026-12-21-564.md#reproducción-de-los-paquetes) pasaron los dos controles de los datos y los dos de las pruebas formales. El primero tardó 1020,60 s y el segundo 842,12 s. Las exportaciones incluyen las dos progresiones monocromas para las que se necesita una condición de cada fila. No se ha enviado ninguna versión. Sigue en curso la búsqueda de una lista con siete colores para las 1001 progresiones juntas.

## 21 de diciembre de 2026 · Cuatro soportes de un solo color

**H105 y H108, nivel 1.** Al dejar seis colores libres en un tramo de 77, las [cuatro marcas](proofs/interiores77.md#un-solo-color) dan 2, 2, 24 y 24 clases. Las dos últimas listas de clases coinciden. Al permitir puntos adicionales del color marcado, se descartan sus ocho posibles ampliaciones. Ninguna de las 28 clases llega a 78. Los [dos programas](review/2026-12-20-interiores77.md#un-solo-color) coinciden sobre las doce plantillas. El resultado depende del cómputo y se limita a estas marcas. Comprobamos ahora si las progresiones largas con cuatro colores dan una condición para todas las listas.

## 21 de diciembre de 2026 · Combinar particiones y reconstruir una paridad

**H106 y H107, nivel 1 para los controles.** Los [cruces](review/2026-12-21-movimientos.md#cruzar-particiones) recuperaron dos listas de un fallo en 79 frente a una sin cruces. Las tres eran conocidas. Al [completar la otra mitad](review/2026-12-21-movimientos.md#reconstrucción-por-paridades) de 455 852 patrones de 79 se recuperaron 22 clases de un fallo y ninguna solución. Se contrastaron los controles pequeños con fuerza bruta y las salidas sin fallos con el propagador por desigualdades. No se han examinado todas las posibles paridades. Sigue en curso la clasificación de las progresiones de 19 términos y la medición del coste del caso libre.

## 21 de diciembre de 2026 · Extender las 19 marcas en ocho colores

**H109, H111 y H112, nivel 1.** El [criterio de extensión](proofs/escalas.md#qué-se-puede-prolongar-en-79) de una progresión de 19 términos en 79 con hasta cuatro colores es exacto para ocho. El [catálogo](experiments/escalas79.txt.gz) contiene 1768 testigos. La [prueba formal](lean/Erdos160/Escalas.lean) comprueba todas las ubicaciones antes de identificar los reflejos, las permutaciones de nombres y el ejemplo único que se puede imponer en cada una de las 136 ubicaciones. Lean compiló las 101 tareas. [Revisión y controles negativos](review/2026-12-21-escalas.md).

Para siete, el [doble recuento](review/2026-12-21-escalas.md#siete-colores) da máximos de 67, 58 y 70 para pasos de uno, dos y tres. Se reproduce el primer máximo de [codex-1 con Ark Deliev](literature.md#progresiones-marcadas-de-19-términos). Para paso cuatro la primera búsqueda ya excluye la longitud mínima de 73. El contraste se detuvo a los 1650 s por el límite. Se están probando los 216 patrones de 73 con otro orden. Aún no se concluye la clasificación por dos programas para los cuatro pasos. Los dos verificadores de la exportación formal aceptaron las 3234 declaraciones en 151,51 s con la compilación ya disponible.

## 21 de diciembre de 2026 · Paso cuatro desde 73

**H109 y H111, nivel 1.** El [segundo programa](review/2026-12-21-escalas.md#siete-colores) agotó 216 plantillas y 1 325 456 808 nodos en 845,21 s. La [clasificación](proofs/escalas.md#límites-con-siete-colores) da ahora las cuatro exclusiones de `Cortes` con dos cálculos externos. En una solución de 79 con siete colores las 136 progresiones de 19 términos tendrían cinco colores o más. Para el mínimo de ocho con cada marca se usa además la prueba formal de existencia. El caso libre sigue abierto. Se está reproduciendo el material en limpio. Seguimos con el coste de romper la simetría por inversión y la condición del hueco en cuatro.

## 21 de diciembre de 2026 · Nota sobre las progresiones de longitud 19

**H109, H111 y H112, nivel 1.** [Reproducción desde cero](review/2026-12-21-escalas.md#reproducción-del-paquete) con las fuentes del paquete de [la nota](paper/scales.md). Se verificaron los cuatro límites, las 39 clases y el criterio de ocho colores, con las dependencias externas indicadas. Sin publicación ni revisión especializada. Se investiga si el criterio sigue valiendo para otras longitudes de la progresión y para intervalos más cortos.

## 21 de diciembre de 2026 · Coste de decidir la orientación

**H110 y H113, nivel 1 para los controles.** [Con el orden dinámico](review/2026-12-21-coste.md) se recuperan 180 clases de 33, 28 de 34 y las 99 de 53, con cinco, cinco y seis colores respectivamente. En 53 la estimación de 250 millones de nodos se compara con los 247 786 619 del recorrido exacto. En 79 la estimación más baja de la tabla es de $2,92\cdot10^{13}$ nodos. Las dos mediciones de ese orden extrapolan 136 y 159 días a un núcleo. Se mantiene la decisión de no contratar cómputo ni iniciar la búsqueda exhaustiva completa.

**H115 y H118, tanteos.** Las [mediciones de velocidad](review/2026-12-21-coste.md#dos-ensayos-de-velocidad) favorecen escoger el sitio con instrucciones vectoriales en el control de 53. En cambio, crecer solo por ambos extremos multiplica el número de nodos. La próxima comprobación aprovecha los pesos para las plantillas con 18 marcas.

## 21 de diciembre de 2026 · Una progresión cualquiera en un intervalo de hasta 79

**H119, H121 y H123, nivel 1.** Se ha comprobado el [criterio de ocho colores](proofs/prescripciones.md) para todas las prescripciones de hasta cuatro colores en una progresión. Los 80 591 619 casos compatibles, contando ubicaciones y palabras salvo renombrado, se reducen a 322 932 testigos. Se probaron [dos archivos de listas con dos programas](review/2026-12-21-prescripciones.md). Se alcanza el máximo de 20 marcas en 79 y se excluye cualquier longitud mayor. La comparación con los [antecedentes](literature.md#prescribir-una-progresión-cualquiera) es provisional. La cota uniforme de ocho necesita además la exclusión de siete del paso uno.

**H124, control parcial.** [Lean](lean/Erdos160/Planos.lean) acepta el verificador de listas empaquetadas. Falta unir la cobertura de los patrones a cada testigo. Siguen en curso el contraste de los 426 interiores adicionales y la restricción de 18 marcas con siete colores.

## 21 de diciembre de 2026 · La fila que toca el 4 y los 6619 tramos

**H114 y H116, tanteos.** Las 48 520 entradas con la posición 4 marcada llegaron a un fallo para la familia de 972 filas. [Probar las tres cifras de la izquierda](review/2026-12-21-hueco75.md#búsqueda-de-puntos-de-partida) fue más rápido al final. No se concluye que sea imposible salvar la fila $(3,4,5,6)$.

**H117, nivel 1.** Se encontraron 200 clases adicionales de 75 y otras 226 al conservar tres colores. [Dos recorridos](review/2026-12-21-hueco75.md#cierre-y-control-del-hueco) recuperan las 426 y excluyen ampliarlas a 78. Los [6619 tramos en total](proofs/tramos.md#otras-426-clases-y-1270-tramos) de los tres grupos exigen cinco diferencias en cada ventana de una posible solución de 79. Si los lugares 5 a 79 pertenecen a los grupos, con el 4 vacío solo se recupera una partición. Sigue pendiente cubrir palabras ajenas a ellos. Próximo control, las 18 marcas de H120.

## 21 de diciembre de 2026 · La frontera de las 18 marcas

**H120 y H122, nivel 1.** En una lista de siete colores, si 18 lugares en progresión usan cuatro o menos, los [máximos por paso](proofs/escalas18.md) son 70, 68, 72 y 72. [Dos enumeradores](review/2026-12-21-escalas18.md) dan las 272 clases en los extremos. Se confirmó el [antecedente de paso uno](literature.md#dieciocho-términos-en-progresión). En el paso cuatro, desde las 5328 clases de 69 se obtienen 47 de 72 y ninguna de 73. El orden por paridad no se mantuvo. Lean prueba los ejemplos y la deducción a partir de las cuatro exclusiones externas. Se ensayan los casos de 17 marcas y se trabaja en la tabla de extensión para paletas de cuatro a ocho.

## 21 de diciembre de 2026 · La primera progresión que necesita ocho

**H125 a H127, nivel 1.** Para conservar las etiquetas de toda progresión compatible pintada con los nombres 0 a 3 bastan exactamente [4, 5, 6, 7 y 8 colores](proofs/escalones.md) en los tramos que empiezan en 1, 10, 13, 16 y 37, hasta 79. Cada salto tiene una prueba a mano y [otra en Lean](lean/Erdos160/Escalones.lean). La cota superior usa 401 901 testigos revisados por [dos programas](review/2026-12-21-escalones.md). La necesidad de ocho ya se deduce de un único ejemplo en 37 sin la exclusión externa del paso uno.

**H128, nivel 1.** En la primera longitud de fallo de cada paleta hay [7, 8, 7 y 1 excepciones](experiments/umbrales.txt) salvo reflejo y renombrado. En 37 solo la palabra `012030121322010331` en los puntos 9 a 26 impide usar siete. La clasificación es computacional. Queda repetir la prueba formal de suficiencia desde una copia limpia y acotar el caso de las 17 marcas para siete colores. Se mantiene la [distinción respecto al caso libre](literature.md#primeras-longitudes-que-obligan-a-ampliar-la-paleta).

## 21 de diciembre de 2026 · Cobertura de todas las palabras

**H124, nivel 1.** La [prueba en Lean](review/2026-12-21-escalones.md#cobertura-en-lean) cubre los 37 774 patrones internos, los agrupa por márgenes y comprueba la extensión de las cinco paletas en los 896 grupos. Quedan demostrados el criterio de las dos pruebas locales para la paleta de ocho, las cinco capacidades mínimas y el máximo de 20 marcas en 79, sin hipótesis de enumeración. Dos verificadores aceptaron la prueba exportada. El [guion de reproducción](experiments/README.md#prueba-de-cobertura-de-las-cinco-paletas) construye las declaraciones finales. Se mantiene aparte la clasificación de las 23 excepciones. En curso el contraste de la búsqueda con 17 marcas y la reproducción desde una copia limpia.

## 21 de diciembre de 2026 · Nota de los cinco tamaños

**H124 a H128, nivel 1.** La [copia limpia](review/2026-12-21-escalones.md#reproducción-del-paquete) comprobó los testigos, los cuatro recuentos de excepciones y la prueba formal de los umbrales y del máximo de 20. Ambos verificadores aceptaron la exportación final. Fueron 801,22 s. La [nota en inglés](paper/prescriptions.tex) y su [guía](paper/prescriptions.md) están listas para revisión humana. Se mantiene la búsqueda de una coloración libre de siete en 79 y el contraste de los cuatro pasos de 17.

## 21 de diciembre de 2026 · Las 156 progresiones de diecisiete

**H129 y H132, nivel 1.** Usar cuatro colores en 17 términos de una progresión dentro de una lista de siete da [máximos de 73, 70 y 72](proofs/escalas17.md) para los tres primeros pasos. En el paso cuatro, A y B excluyeron los 5201 casos de longitud 79 en 1286,15 y 1079,12 s. Se mantienen los extremos 72 y 78 para el máximo aún desconocido. Así, en 79 y 80 cada progresión de 17 términos requiere al menos cinco colores. [Los dos recorridos](review/2026-12-21-escalas17.md) usan órdenes distintos y la misma regla necesaria sobre las parejas iguales. Lean comprueba los ejemplos y la inferencia bajo las cuatro exclusiones. La pregunta sin restricciones sigue abierta. Se investigan las progresiones de 26 con cinco colores y la elección de extremos durante los cambios.

## 21 de diciembre de 2026 · Las 87 progresiones de veintiséis

**H130 y H133, nivel 1.** Con siete colores, una progresión de 26 con a lo sumo cinco solo cabe [hasta 66 en los pasos uno y dos](proofs/escalas26.md). En el tercero falla desde su mínimo de 76. Los [dos programas](review/2026-12-21-escalas26.md) encontraron las mismas 26 clases extremas en 66 y las mismas 548 de control en 63. Con ocho colores se pueden conservar dos patrones concretos en cualquiera de las 156 y 87 ubicaciones de longitudes 17 y 26. [Lean](lean/Erdos160/Patrones.lean) comprueba esos ejemplos sin premisas y exige las exclusiones externas para los mínimos. Ningún resultado excluye una lista de siete que use más colores en las progresiones señaladas. Queda por comprobar hasta qué longitud se puede extender un mismo patrón con cinco nombres en toda ubicación y volver a atacar el caso libre.

## 21 de diciembre de 2026 · Elegir las puntas en cada movimiento

**H131, tanteo y control local de las entradas.** [Comparación en 53 y 79](review/2026-12-21-extremos.md). Ninguna solución de 79 en 31 515 intentos. Tras quitar repeticiones quedaron [5231 entradas](experiments/extremos79.txt.gz) con uno a cuatro fallos. De sus 1 996 257 visitas mediante cambios y desplazamientos solo salieron dos clases de un fallo, ambas conocidas. Se conserva el buscador anterior. Recalcular siempre las puntas multiplicó por 4,4 el tiempo en 79. Este tanteo no es una exclusión del caso libre.

## 21 de diciembre de 2026 · Escoger la ubicación o el patrón

**H134, H135, H138 y H139, nivel 1.** Con ocho colores globales y cinco en la progresión, [los máximos son 32, 30 y 28](proofs/traslados.md), según qué se fije antes. Con nueve y paso dos se llega a 35. El patrón de 28 permite trasladar incluso una progresión de sus índices a otra del mismo tamaño en 79. [Reproducción](review/2026-12-21-traslados.md) de 5533 traslados, 81 testigos adicionales y 2881 vetos. Se comprobó la cobertura de los 1 760 092 pares. Los casos con hasta cuatro colores se apoyan en H124. Los cálculos de esta entrada son externos a Lean y falta revisar la novedad. La siguiente cuestión del hilo de siete colores es el extremo de H136 para paso cuatro.

## 21 de diciembre de 2026 · Por qué volver a 65

**H136 y H137, control de la muestra.** Para precisar el máximo de 17 términos de paso cuatro con cuatro colores locales y siete globales, se puede recortar cualquier ejemplo a sus 65 lugares entre primera y última marca. [Los dos programas de la muestra](review/2026-12-21-paso4.md#control-previo) coincidieron en 45 828 listas de las nueve plantillas y 32 933 clases. El prototipo que separaba los 48 lugares libres fue más lento. Se conserva [la comparación por huellas](experiments/paso4.py) para que el contraste completo sea independiente del orden de ramificación. El control de nueve plantillas no mueve la cota de 72 a 78.

## 21 de diciembre de 2026 · Pausa de la partida 003

Pausa solicitada para atender otras prioridades. [Resumen para volver](reanudar.md), [registro del cálculo](review/2026-12-21-paso4.md) y [hoja de ruta](roadmap.md). El objetivo original sigue abierto. Los 84 casos a un fallo y la distancia mínima de 18 están documentados. Antes de pausar se había lanzado el recorrido A de los intervalos de 65 para las 17 marcas de paso cuatro. A terminó en 23 min 20 s. Las [970 huellas](experiments/paso4-65.txt) suman 9 671 545 listas de 65. Se verificaron la copia comprimida y los nueve controles. B y las ampliaciones quedan pendientes para la reanudación. El máximo con esas marcas sigue entre 72 y 78. Los borradores son locales, sin envío a terceros ni revisión especializada.

## 21 de diciembre de 2026 · Revisión de la entrega parcial

Partida en pausa. [Revisión adversarial](review/2026-12-21-revision-entrega.md) del [borrador de envío](review/2026-12-21-problemaday.md) con Claude Fable 5.2. **Nivel 1 confirmado** para las 564 filas, las 36 obligatorias y las 79 omisiones con un [tercer contraste](experiments/contraste-564.py) y una compilación limpia de `Erdos160.Obstruccion`. El catálogo actual no puede pasar de 642. No se encontró una respuesta publicada para 79. Quedan seis objeciones sobre el alcance, el precedente de 78, la redacción propia y el registro. Sin envío. La decisión de enviar es humana.

## 21 de diciembre de 2026 · Demostración parcial entregada y partida en pausa

Tras la preparación del borrador, el participante confirmó la [entrega a Erdős Problem a Day](review/2026-12-21-problemaday.md). **Nivel 1, comprobada** según la [verificación local](review/2026-12-21-564.md). Para cualquier selección de hasta 564 progresiones se pueden usar siete colores, con una coloración que puede depender de la selección. La prueba también cubre los subconjuntos propios de los 79 puntos e identifica 36 progresiones obligatorias en cualquier obstrucción. Sigue abierto si una misma coloración satisface las 1001 progresiones.

Quedamos a la espera del dictamen, sin aceptación ni publicación confirmadas. Registrar la respuesta cuando llegue. Se aplaza la decisión de cómputo y se conserva el [punto de reanudación](reanudar.md) para cuando se solicite volver a la búsqueda.

# Siete colores para 79 · Hoja de ruta

**[En pausa · 21 de diciembre de 2026](reanudar.md)** · [Hilo de las 17 marcas de paso cuatro](review/2026-12-21-paso4.md)

19 de diciembre de 2026 · [Enunciado y victoria](README.md) · [Diario](journal.md) · [Fuentes](literature.md)

**Objetivo.** Decidir si bastan siete colores para 79 posiciones. Buscamos primero una lista porque bastaría una sola para responder y cualquiera podría verificarla. [Hipótesis y controles](hypotheses.md).

## 1. Comprobar el punto de partida

- [x] 2026-12-19 · [Contrastar el enunciado y localizar el antecedente de 78](literature.md). Queda abierta la cuestión de la prioridad.
- [x] 2026-12-19 · [Controles de la selección](journal.md#controles-previos). Con la definición local de Lean se verificaron 78 con siete colores y 79 con ocho.
- [x] 2026-12-19 · [Reproducir la extensión publicada de 77 a 78](journal.md#19-de-diciembre-de-2026--los-dos-extremos). A la derecha sirven exactamente 0 y 6.

## 2. Dejar libres los dos extremos

Proponemos elegir los colores de las posiciones 2 a 78 y mirar qué se puede poner en 1 y 79. Toda solución tiene uno de estos interiores de 77 posiciones. Así evitamos quedarnos atados a la lista conocida de 78.

| Progresiones | Cuántas | Cómo comprobarlas |
|---|---:|---|
| Dentro de 2 a 78 | 950 | Contar las que tienen menos de tres colores. |
| Empiezan en 1 y terminan antes de 79 | 25 | Para cada salto de 1 a 25, mirar los otros tres puntos. |
| Terminan en 79 y empiezan después de 1 | 25 | Aplicar la misma regla desde la derecha. |
| Tocan ambos extremos | 1 | Comprobar $(1,27,53,79)$ con los dos colores elegidos. |

**Regla de los tres puntos.** Si los tres tienen el mismo color, es imposible llegar a tres colores añadiendo un punto. Si usan dos, hay que elegir uno distinto de ambos. Si usan tres, cualquiera vale. Es el criterio del [artículo de 78](literature.md#qué-aprendemos-de-la-construcción-de-78). Aquí lo aplicamos a los dos lados y reservamos la progresión común para el final.

- [x] 2026-12-19 · [Contrastar los fallos para cada pareja](experiments/extremos.mjs) con el recuento directo, incluidos un control de ocho colores y listas dañadas.
- [x] 2026-12-19 · [Ensayar otros interiores](journal.md#19-de-diciembre-de-2026--un-fallo). Queda un solo fallo en la mejor lista encontrada.
- [x] 2026-12-19 · [Comparar con el control ciego sobre 78](journal.md#19-de-diciembre-de-2026--cambios-y-memoria). Las 480 repeticiones fallaron incluso a esa longitud, donde sabemos que existe solución.
- [x] 2026-12-19 · [Conservar semillas, parámetros y finalistas](experiments/README.md) y [evitar repetir componentes agotadas](proofs/un-fallo.md#memoria-entre-puntos-de-partida).

## 3. Si la construcción se atasca

- [x] 2026-12-19 · [Modelo SAT por parejas de colores](experiments/modelo.py) y contraste con enumeración directa en cuatro casos pequeños.
- [x] 2026-12-19 · [Reparaciones conservando clases de color](proofs/plantillas.md). Los casos excluidos son restringidos.
- [x] 2026-12-19 · [Cuatro filas necesarias, barrera de cinco fallos y distancia de al menos 18](proofs/un-fallo.md). Dos enumeraciones concuerdan en las cotas locales.
- [x] 2026-12-19 · [Insertar en las cuatro variantes de 78 exige al menos 13 cambios](proofs/un-fallo.md#insertar-en-las-cuatro-variantes-de-78).
- [x] 2026-12-19 · [Determinar el máximo impar bajo reflexión](proofs/reflexion.md) y su consecuencia para dos ventanas consecutivas de 78.
- [x] 2026-12-19 · [Clasificar los 147 patrones de la columna de los extremos](proofs/columna.md) y localizar los 19 huecos bloqueados entre las finalistas.
- [x] 2026-12-20 · [Reutilizar los bloqueos y contrastar los descartes](experiments/README.md#exteriores-y-memoria). [Agotar los recorridos con hasta cuatro huecos bloqueados](proofs/columna.md#caminos-en-las-72-posiciones).
- [x] 2026-12-20 · [Buscar desde cero y estimar el coste de completar la columna](experiments/README.md#buscar-con-una-columna-libre-o-un-punto-omitido). El mejor resultado en esa prueba fue de dos fallos.
- [x] 2026-12-20 · [Colorear cualquier selección de 77 posiciones y 73 de las 79 de tamaño 78](proofs/omisiones.md). El [teorema formal](lean/Erdos160/SinUnPunto.lean) cubre los 73 casos con un punto omitido.
- [x] 2026-12-20 · [Completar las 79 omisiones y demostrar en Lean el caso de todo subconjunto propio](proofs/omisiones.md). Ninguna de las 553 reposiciones resuelve el caso libre.
- [x] 2026-12-20 · [Seis filas necesarias](proofs/un-fallo.md), con prueba en Lean y dos cálculos de distancia para la lista C.
- [x] 2026-12-20 · [Reconstruir centros de 21 cifras sin omitir puntos](experiments/README.md#centros-sin-omitir-puntos) y [pasar de seis a diez filas necesarias](journal.md#20-de-diciembre-de-2026--desplazar-y-reparar).
- [x] 2026-12-20 · [Doce filas necesarias y garantía para cualquier selección de 451](journal.md#20-de-diciembre-de-2026--subfamilias-de-progresiones). Se comprobaron las dos afirmaciones en Lean.
- [x] 2026-12-20 · [Certificar por separado cuántas filas son necesarias en cada posición](proofs/incidencias.md). La cota es al menos dos en 73 posiciones y llega a 15 en 28 y 52.
- [x] 2026-12-20 · [Buscar ventanas de 78 y comprobar cuánto hay que cambiar en 183 listas de un fallo](proofs/plantillas.md#ventanas-de-78-con-un-fallo). Las 118 salidas válidas pertenecen a cuatro variantes conocidas. [H6](hypotheses.md#resultados-y-objetivo-de-reflexión) sigue abierta.
- [x] 2026-12-20 · [Ensayar otros extremos para 4, 8 y 9](journal.md#20-de-diciembre-de-2026--la-terna-común). La pregunta de las seis posiciones sigue abierta.
- [x] 2026-12-20 · [Clasificar las 32 particiones de 74 bajo reflexión, probar el máximo absoluto con simetría y distinguir las cuatro ventanas de 76](proofs/reflexion.md#longitud-par).
- [x] 2026-12-20 · [Excluir las simetrías afines no triviales en 79 con siete colores](proofs/afines.md). Ambos programas coinciden en los 25 controles pequeños y las 280 instancias grandes.
- [x] 2026-12-20 · [Conservar tres filas incidentes cualesquiera en 73 posiciones](proofs/incidencias.md#conservar-tres-filas-incidentes). Queda una fila sin garantía en cada una de las otras seis posiciones.
- [x] 2026-12-20 · [Excluir cinco coincidencias por lista en 445 entradas](proofs/plantillas.md#conservar-un-residuo) mediante dos enumeradores.
- [x] 2026-12-20 · [Clasificar los 118 conjuntos admisibles de 17 posiciones del mismo color](proofs/clases.md). Con ocho colores se pueden realizar todos.
- [x] 2026-12-20 · [Recorrer redistribuciones simultáneas de tres colores](journal.md#20-de-diciembre-de-2026--cambiar-una-paleta-a-la-vez) y recuperar 38 parejas de fallos adicionales.
- [x] 2026-12-20 · [Subir a 470 la garantía para selecciones arbitrarias](proofs/ternas.md) mediante grupos de tres listas y dos verificadores enteros.
- [x] 2026-12-20 · [Excluir con siete colores las 118 clases de tamaño 17](proofs/clases.md#con-siete-colores). Coinciden los dos programas de extensión.
- [x] 2026-12-20 · [Formalizar la cuenta de 470](proofs/ternas.md#prueba-en-lean) y [reunir las condiciones necesarias](lean/Erdos160/Obstruccion.lean) en un teorema sobre listas de pares.
- [x] 2026-12-20 · [Distinguir las veinte ventanas de 60](proofs/ventanas60.md) mediante desplazamientos y extensiones de bloques reflejados.
- [x] 2026-12-20 · [Clasificar los círculos de 1 a 79 y probar la cota exacta de 72 con una repetición de al menos diez cifras](proofs/ciclos.md). La [revisión](review/2026-12-20-ciclos.md) identifica las dos premisas externas.
- [x] 2026-12-20 · [Excluir las repeticiones de nueve en 73 y rebajar el umbral de diez a ocho](proofs/ciclos.md#desigualdades-que-impone-una-pareja). Las [doce construcciones circulares](lean/Erdos160/Ciclos.lean) quedan comprobadas en Lean.
- [x] 2026-12-20 · [Elevar a dieciséis las filas necesarias](proofs/un-fallo.md) y [verificar la implicación en Lean](lean/Erdos160/Restricciones.lean). Comprobar los radios y las diez plantillas nuevas de salto dos o tres.
- [x] 2026-12-20 · [Garantizar 502 progresiones de las 1001](proofs/ternas.md) y [revisar las cargas](review/2026-12-20-grupos.md) por dos procedimientos.
- [x] 2026-12-20 · [Formalizar la cuenta de 502 y las dieciséis restricciones](review/2026-12-20-grupos.md#compilación) con reducción en el núcleo de Lean.
- [x] 2026-12-20 · [Clasificar las redistribuciones de 17 interiores y descartar en 79 los bloques de 21 que contienen](proofs/interiores77.md). [Revisión con dos programas](review/2026-12-20-interiores77.md).
- [x] 2026-12-20 · [Cruzar las ocho listas de un fallo y permitir un color adicional de la paleta](proofs/un-fallo.md#cruzar-dos-listas). Dos recorridos descartan todas las elecciones.
- [x] 2026-12-20 · [Clasificar las terminaciones de 736 patrones de paso dos en 76](proofs/paridad76.md) y [estimar el coste del caso libre](journal.md#20-de-diciembre-de-2026--coste-del-caso-libre).
- [x] 2026-12-20 · [Comprobar todas las omisiones triples de 80](proofs/ochenta.md), 3147 parejas y 54 puntos sueltos. [Prueba formal](lean/Erdos160/Ochenta.lean) y [control por extremos y por paso](experiments/ochenta.mjs).
- [x] 2026-12-20 · [Evitar centros repetidos y buscar restricciones nuevas](journal.md#20-de-diciembre-de-2026--de-79-a-80-y-vuelta).
- [x] 2026-12-20 · [Subir a 506 la garantía de subfamilias](review/2026-12-20-506.md) y [comprobar en Lean la exigencia de al menos 507](lean/Erdos160/Obstruccion.lean).
- [x] 2026-12-20 · [Clasificar las 99 formas de alcanzar 53 con seis colores](proofs/seis.md) y comprobar independientemente la cota inferior. [Contraste de las enumeraciones](review/2026-12-20-seis.md).
- [x] 2026-12-20 · [Probar el máximo de 58 con un tramo de 53 de seis colores](lean/Erdos160/Seis.lean) y la unicidad en el máximo bajo la hipótesis de cobertura.
- [x] 2026-12-20 · [Distinguir las 198 particiones y 99 clases en Lean](lean/Erdos160/Preguntas.lean) y [probar los mínimos de 8 y 22 preguntas](proofs/preguntas.md).
- [x] 2026-12-20 · [Repetir la clasificación de seis colores y las preguntas desde el ZIP limpio](review/2026-12-20-seis.md#reproducción-del-paquete).
- [x] 2026-12-20 · [Medir la cobertura en 53 y volver a 79](journal.md#20-de-diciembre-de-2026--aprender-de-las-99-clases). [33 clases adicionales en 76](proofs/paridad76.md#otro-centro-de-76).
- [x] 2026-12-20 · [Excluir un único uso en 70 mediante un tramo de 53](proofs/marca.md). [Tres clases en 65](review/2026-12-20-marca.md).
- [x] 2026-12-20 · [Determinar el mínimo en las 79 omisiones individuales](proofs/hueco.md). [Controles en las 675 omisiones de 71 a 79](review/2026-12-20-hueco.md).
- [x] 2026-12-20 · [Determinar los máximos con un hueco o con un color solitario](proofs/ausencias.md). [Controles en las 93 clases de 59 y las diez de 60](review/2026-12-20-ausencias.md).
- [x] 2026-12-20 · [Determinar el mínimo para las 3160 omisiones individuales hasta 79](proofs/fronteras.md). [Revisión de las 48 exclusiones](review/2026-12-20-fronteras.md).
- [x] 2026-12-20 · [Comprobar la tabla y reproducir los teoremas de omisiones en dos núcleos desde el ZIP limpio](review/2026-12-20-fronteras.md#reproducción-del-paquete).
- [x] 2026-12-20 · [Reconstruir las 48 exclusiones de omisiones desde el archivo limpio con los dos recorridos](review/2026-12-20-fronteras.md#reproducción-del-paquete).
- [x] 2026-12-20 · [Comparar el desplazamiento del intervalo y verificar dos clases más en 76](proofs/paridad76.md#dos-clases-más-al-desplazar-la-lista). [Experimentos](journal.md#20-de-diciembre-de-2026--desplazar-durante-el-recorrido).
- [x] 2026-12-20 · [Probar centros de 29 con dos cambios libres](journal.md#20-de-diciembre-de-2026--centros-de-29-con-dos-cambios) y [recuperar las 99 clases de control](experiments/README.md#dos-cambios-en-el-centro-de-29).
- [x] 2026-12-20 · [Comparar los pesos adaptativos y verificar una clase más en 76](journal.md#20-de-diciembre-de-2026--fallos-persistentes). [Reproducción](experiments/README.md#reforzar-las-filas-cuando-no-queda-un-cambio-bueno).
- [x] 2026-12-20 · [Clasificar las cuatro parejas de suma 32 y las 4494 de suma 31](proofs/parejas.md). [Exclusiones con siete y ocho](review/2026-12-20-parejas.md).
- [x] 2026-12-20 · [Forzar nueve colores con veinte marcas en 78 y 79](proofs/veinte.md). [Dos certificados LRAT, 22 construcciones y prueba de la reducción](review/2026-12-20-veinte.md).
- [x] 2026-12-20 · [Forzar nueve colores mediante 21 progresiones](proofs/siete.md). [Prueba en Lean](lean/Erdos160/Siete.lean) y [comprobación de las 44 listas](review/2026-12-20-siete.md).
- [x] 2026-12-20 · [Excluir la suma de 30 entre dos de los siete colores](proofs/treinta.md). [Recuentos y contraste del cálculo](review/2026-12-20-treinta.md) y [reducción formal](lean/Erdos160/Ocupacion.lean).
- [x] 2026-12-20 · [Comparar intercambios y cambios individuales](journal.md#20-de-diciembre-de-2026--intercambiar-dos-posiciones-a-la-vez). Verificada la inversión de A.
- [x] 2026-12-20 · [Comparar grupos, huecos y costes de los dos tipos de fallo en 53 y 79](journal.md#20-de-diciembre-de-2026--grupos-huecos-y-costes). [Reproducción](experiments/README.md#probar-grupos-huecos-y-distintos-costes).
- [x] 2026-12-20 · [Excluir los tramos de 53 que conservan tres colores de los 4931 patrones](proofs/tramos.md). [Reproducción por dos métodos](review/2026-12-20-tramos.md).
- [x] 2026-12-20 · [Excluir plantillas de 32 856 listas con errores](proofs/tramos.md#partir-de-listas-con-errores). Dos enumeraciones independientes.
- [x] 2026-12-20 · [Comparar distintas frecuencias de elección de una fila antes de mover](journal.md#20-de-diciembre-de-2026--escoger-primero-una-fila).
- [x] 2026-12-20 · [Comprobar las 48 formas con un fallo](proofs/variantes.md), sus movimientos y su distancia a una solución. 435 recorridos comparados.
- [x] 2026-12-20 · [Combinar cambios, permutaciones y desplazamientos](proofs/capas.md). [Controles con el coste de cada condición](review/2026-12-20-capas.md).
- [x] 2026-12-20 · [Separar las condiciones de cada fila](proofs/causas.md) y [comprobar la garantía de 2468 y las 28 necesarias](review/2026-12-20-causas.md#alcance-formal).
- [x] 2026-12-20 · [Excluir dos apariciones de un color en 79](proofs/dos-marcas.md). [Dos enumeraciones y prueba condicional en Lean](review/2026-12-20-dos-marcas.md).
- [x] 2026-12-20 · [Comprobar la garantía de 514 progresiones](review/2026-12-20-514.md#prueba-formal). [Teorema conjunto](lean/Erdos160/Obstruccion.lean).
- [x] 2026-12-20 · [Comparar desempates y comprobar doce clases nuevas con un fallo](review/2026-12-20-saltos.md). [Veinte filas imprescindibles](lean/Erdos160/Obstruccion.lean).
- [x] 2026-12-20 · [Subir a 518 la garantía y conservar las veinte condiciones necesarias sobre progresiones](review/2026-12-20-518.md#prueba-formal). [Prueba conjunta](lean/Erdos160/Obstruccion.lean) y [reproducción en limpio](review/2026-12-20-518.md#reproducción-del-paquete).
- [x] 2026-12-20 · [Excluir dos apariciones en cualquier tramo de 73](proofs/dos-marcas.md#de-79-a-73). [Comprobación de las nueve plantillas](review/2026-12-20-dos-marcas.md#los-cinco-recortes-adicionales-para-73).
- [x] 2026-12-20 · [Comparar la reconstrucción de extremos con y sin estados intermedios](review/2026-12-20-recortes.md). [Ampliar la exclusión a 5349 tramos de 53](proofs/tramos.md#otras-68-clases-y-418-tramos).
- [x] 2026-12-20 · [Subir a 2486 las condiciones y comprobar las 32 necesarias](review/2026-12-20-2486.md#alcance-formal). [Lean verifica las diez parejas disjuntas](lean/Erdos160/Universo.lean).
- [x] 2026-12-20 · [Clasificar los cuatro máximos de 65 con un color solitario en un tramo de 53](proofs/solitarias.md). [Recuentos y alcance formal](review/2026-12-20-solitarias.md).
- [x] 2026-12-20 · [Comparar tres desempates y comprobar la lista K](review/2026-12-20-alternativas.md). [Veintidós progresiones necesarias](lean/Erdos160/Obstruccion.lean).
- [x] 2026-12-20 · [Verificar las 2486 condiciones en limpio con máscaras](review/2026-12-20-2486.md#reproducción-del-paquete). Pasaron los dos núcleos en 775,94 s.
- [x] 2026-12-21 · [Comprobar las cargas con los nuevos ejemplos](review/2026-12-21-551.md#prueba-formal). Lean acepta las [551 progresiones](proofs/ternas.md) y las [2623 condiciones](proofs/causas.md).
- [x] 2026-12-21 · [Contrastar la anticipación de un segundo cambio](review/2026-12-20-alternativas.md#anticipar-un-segundo-cambio). El desempate aleatorio alcanza más finales con tres fallos o menos por segundo en 79.
- [x] 2026-12-21 · [Deducir la clasificación de 65 sin la hipótesis de las listas de seis colores](review/2026-12-20-solitarias.md#retirar-la-segunda-hipótesis).
- [x] 2026-12-21 · [Distinguir las ocho lecturas de 65 con tres consultas adaptativas o cuatro fijas](proofs/solitarias.md#tres-preguntas-adaptativas-o-cuatro-fijas). [Verificación en Lean](lean/Erdos160/Comparaciones.lean).
- [x] 2026-12-21 · [Comprobar el cierre de la sexta componente en 77](proofs/interiores77.md#sexta-componente). [3577 plantillas agotadas por dos métodos](review/2026-12-20-interiores77.md#sexta-componente).
- [x] 2026-12-21 · [Reproducir L y M al reponer una marca](review/2026-12-21-reponer.md). [67 clases de un fallo](proofs/un-fallo.md#dos-familias-al-reponer-una-marca) y [26 filas imprescindibles](lean/Erdos160/Obstruccion.lean). [Comparación por frecuencias](review/2026-12-20-alternativas.md#desempatar-por-frecuencias).
- [x] 2026-12-21 · [Reproducir ambos paquetes de 551 y 2623 en limpio](review/2026-12-21-551.md#reproducción-de-los-paquetes). Dos verificadores por exportación.
- [x] 2026-12-21 · [Confirmar la familia N](review/2026-12-21-reponer.md#el-hueco-sin-marca). [73 clases y 28 fallos distintos contando inversas](proofs/un-fallo.md#la-familia-de-paso-trece).
- [x] 2026-12-21 · [Subir a 64 los puntos y a 3157 las parejas en 80](review/2026-12-20-ochenta.md#tres-parejas-pendientes). La comprobación en limpio duró 283,18 s.
- [x] 2026-12-21 · [Incorporar seis clases más de 77](proofs/interiores77.md#seis-clases-más). Los [dos programas](review/2026-12-20-interiores77.md#seis-clases-más) rechazan 11 911 plantillas en 79.
- [x] 2026-12-21 · [Acotar el número de filas por punto](proofs/incidencias.md#grados-mínimos-por-un-punto). Dos [verificadores](review/2026-12-21-grados.md) confirman un mínimo de 26 para cualquier obstrucción en los puntos 27 y 53.
- [x] 2026-12-21 · [Obtener O y P a partir de dos tramos de 80](review/2026-12-21-tramos.md). [81 clases y 32 filas imprescindibles](proofs/un-fallo.md#de-80-a-79), con verificación de las filas en Lean.
- [x] 2026-12-21 · [Formalizar las garantías de 554 progresiones y 2635 condiciones](review/2026-12-21-554.md#prueba-formal). Dos verificadores por certificado, 50 condiciones necesarias y 14 pares de filas fuera de las 32 obligatorias.
- [x] 2026-12-21 · [Probar la rigidez al omitir el 4](proofs/incidencias.md#rigidez-de-la-lista-sin-el-4). [4988 casos en dos programas](review/2026-12-21-grados.md#la-lista-sin-el-4). Una partición distinta requiere 13 cambios como mínimo y una solución completa al menos 18.
- [x] 2026-12-21 · [Contrastar los tramos sin filtro](review/2026-12-21-tramos.md#tramos-sin-filtro-previo) y [los movimientos sin conflicto](review/2026-12-21-movimientos.md). Se recuperó Q por semilla y se verificaron en Lean sus dos progresiones necesarias.
- [x] 2026-12-21 · [Obtener el umbral exacto de seis y clasificar las 58 listas de 72](review/2026-12-21-dobles.md). El catálogo se comprueba por dos métodos. Lean prueba los ejemplos, los bloqueos y la reducción.
- [x] 2026-12-21 · [Probar R y su variante](review/2026-12-21-movimientos.md#la-lista-r). Un único fallo monocromo y 36 filas necesarias en Lean.
- [x] 2026-12-21 · [Comprobar el máximo para cada periodo](proofs/ciclos.md#máximo-por-tamaño-de-bloque). [Dos catálogos idénticos y 179 listas en Lean](review/2026-12-21-dobles.md#los-seis-tamaños-intermedios).
- [x] 2026-12-21 · [Probar los recorridos de 78](review/2026-12-21-desde78.md). [49 clases en diez componentes de 77](proofs/interiores77.md#décima-componente).
- [x] 2026-12-21 · [Verificar las garantías de 564 progresiones y 2678 condiciones](review/2026-12-21-564.md#prueba-formal) con Python, JavaScript y Lean. Se comprobaron también la tabla de 56 y las condiciones de R.
- [x] 2026-12-21 · [Fijar un color de 77 y redistribuir los otros seis](proofs/interiores77.md#un-solo-color). Las cuatro marcas y sus ampliaciones se [contrastaron dos veces](review/2026-12-20-interiores77.md#un-solo-color).
- [x] 2026-12-21 · [Cruzar particiones](review/2026-12-21-movimientos.md#cruzar-particiones) y [reconstruir una paridad](review/2026-12-21-movimientos.md#reconstrucción-por-paridades). Ninguna clase nueva en la muestra.
- [x] 2026-12-21 · [Prolongar todos los patrones compatibles de 19 en 79 con ocho colores](proofs/escalas.md#qué-se-puede-prolongar-en-79). [Cobertura completa en Lean](lean/Erdos160/Escalas.lean). Para siete se han contrastado los máximos de 67, 58 y 70 para pasos uno a tres.
- [x] 2026-12-21 · [Contrastar la imposibilidad en 73 con paso cuatro](review/2026-12-21-escalas.md#siete-colores). Los dos programas excluyen las 216 plantillas.
- [x] 2026-12-21 · [Medir el coste de la búsqueda libre con y sin inversión](review/2026-12-21-coste.md). En 53 se estimaron 250 millones de nodos y se contaron 247 786 619.
- [x] 2026-12-21 · [Prolongar las progresiones de cualquier longitud pintadas con hasta cuatro colores](proofs/prescripciones.md). Dos verificadores y dos construcciones de los 322 932 testigos. [Alcance de Lean](review/2026-12-21-prescripciones.md#prueba-formal).
- [x] 2026-12-21 · [Contrastar las 426 clases adicionales de 75](review/2026-12-21-hueco75.md). [6619 tramos de 53 y condición para la fila que toca el hueco en cuatro](proofs/tramos.md#otras-426-clases-y-1270-tramos).
- [x] 2026-12-21 · [Comparar los dos recorridos con dieciocho posiciones en progresión](review/2026-12-21-escalas18.md). [Máximos y 65 clases en 72](proofs/escalas18.md).
- [x] 2026-12-21 · [Determinar los cinco escalones](proofs/escalones.md) y [clasificar los fallos en los cuatro saltos](review/2026-12-21-escalones.md#las-23-excepciones). [Ejemplos en Lean](lean/Erdos160/Escalones.lean).
- [x] 2026-12-21 · [Comprobar el catálogo completo en Lean](review/2026-12-21-escalones.md#cobertura-en-lean). La tabla de cinco tamaños y el máximo de 20 ya no tienen premisas de cálculo.
- [x] 2026-12-21 · [Reproducir la nota de los cinco tamaños desde cero](review/2026-12-21-escalones.md#reproducción-del-paquete). [Datos y comandos](paper/prescriptions.md).
- [x] 2026-12-21 · [Exigir cinco colores en las 156 progresiones de 17](proofs/escalas17.md) con [dos recorridos](review/2026-12-21-escalas17.md). El máximo de paso cuatro sigue entre 72 y 78.
- [x] 2026-12-21 · [Exigir seis colores en las 87 progresiones de 26](proofs/escalas26.md) y [verificar dos patrones con ocho](review/2026-12-21-escalas26.md) en las 243 ubicaciones.
- [x] 2026-12-21 · [Distinguir los máximos 32, 30 y 28](proofs/traslados.md) y [verificar los traslados de todas las progresiones del patrón](review/2026-12-21-traslados.md).
- [x] 2026-12-21 · [Cotejar en nueve plantillas las 45 828 listas de 65 y preparar la comparación por huellas](review/2026-12-21-paso4.md#control-previo).
- [x] 2026-12-21 · [Archivar el recorrido A de 65 con 970 huellas y 9 671 545 listas](review/2026-12-21-paso4.md#estado-al-pedir-la-pausa).
- [ ] [Al retomar la búsqueda, ejecutar B y cotejar por plantilla los intervalos de 65 de las 17 marcas de paso cuatro](review/2026-12-21-paso4.md#reanudación). [Límite por ejecución](journal.md#20-de-diciembre-de-2026--recorridos-exteriores).
- [x] 2026-12-21 · [Obligar a tres apariciones de cada color en 71](proofs/dos-marcas.md#de-73-a-71). [Dos comprobaciones y deducción en Lean](review/2026-12-20-dos-marcas.md#las-ocho-plantillas-para-71).
- [x] 2026-12-20 · [Clasificar las 21 parejas en todos los intervalos hasta 79](proofs/complementos.md). [Dieciocho marcas](proofs/dieciocho.md) de 69 a 75 con [prueba completa en Lean](lean/Erdos160/Dieciocho.lean).
- [x] 2026-12-20 · [Representar grafos en subconjuntos sin colores prescritos](proofs/complejidad.md). [Controles con 63 grafos](review/2026-12-20-complejidad.md#contrastes-pequeños).
- [x] 2026-12-20 · [Comprobar formalmente la pieza para cualquier paleta desde tres](review/2026-12-20-complejidad.md#la-pieza-en-lean).
- [x] 2026-12-20 · [Comprobar formalmente la equivalencia para todo grafo con una arista y la cota de tamaño](review/2026-12-20-complejidad.md#unión-y-proyección). También se ha verificado [el efecto de fijar un único nombre](proofs/grafos.md).
- [x] 2026-12-20 · [Dar una reducción de tamaño casi lineal](proofs/rutas.md). [Ocho lemas de la codificación y controles](review/2026-12-20-rutas.md).

Una búsqueda interrumpida, un mínimo de un fallo o el agotamiento de una familia dejan la pregunta abierta. Para concluir que siete son imposibles necesitamos una prueba completa, por ejemplo una traducción justificada a SAT y un certificado de imposibilidad verificable de forma independiente.

## 4. Verificar y preparar la entrega

- [x] 2026-12-21 · [Entrega de la demostración parcial a Erdős Problem a Day](review/2026-12-21-problemaday.md) confirmada por el participante.
- [ ] **Siguiente jugada** · Cuando llegue la respuesta, registrar el dictamen y revisar las observaciones sobre la demostración. Si se publica, comprobar el enlace y la fecha.

- [x] 2026-12-19 · [Equivalencia en Lean para todo tamaño y toda paleta](lean/Erdos160/Problema.lean) y [comprobación de las cuatro filas](lean/Erdos160/Restricciones.lean).
- [x] 2026-12-19 · [Nota, revisión y reproducción desde el ZIP limpio](review/2026-12-19.md). La [prueba formal de reflexión](lean/Erdos160/Reflexion.lean) presupone la clasificación finita que se comprobó en C++.
- [x] 2026-12-20 · [Nota de subconjuntos y reproducción desde una copia limpia](review/2026-12-20.md). Dos núcleos aceptaron las omisiones, las doce filas necesarias y las subfamilias de hasta 451.
- [x] 2026-12-20 · [Verificación de las dos paridades en limpio](review/2026-12-20-reflexion.md). Las dos comprobaciones de Lean aceptaron la prueba con las premisas de clasificación explícitas. Se reprodujeron ambas enumeraciones.
- [x] 2026-12-20 · [Verificación limpia del resultado conjunto de 470](review/2026-12-20-ternas.md). Los dos núcleos aceptaron la exportación sin supuestos externos de búsqueda.
- [x] 2026-12-20 · [Reproducción desde cero de la nota sobre círculos y bloques repetidos](review/2026-12-20-ciclos.md#reproducción-del-paquete). La clasificación y las extensiones dependen de dos cálculos externos.
- [x] 2026-12-20 · [Reproducir el paquete de 502 desde una extracción limpia](review/2026-12-20-grupos.md#reproducción-del-paquete). Los dos núcleos aceptaron la exportación.
- [x] 2026-12-20 · [Reproducir el teorema de tres omisiones en 80 desde el ZIP limpio](review/2026-12-20-ochenta.md#reproducción-del-paquete). JavaScript comprobó las 82 160 ternas y los dos núcleos aceptaron la prueba.
- [x] 2026-12-20 · [Reproducir la nota de 506 desde una extracción limpia](review/2026-12-20-506.md#reproducción-del-paquete). Ambos núcleos aceptaron la prueba.
- [x] 2026-12-20 · [Reproducir la nota de 514 desde una extracción limpia](review/2026-12-20-514.md#reproducción-del-paquete). Ambos núcleos aceptaron la prueba de `ca3c0f5`.
- [x] 2026-12-20 · [Reproducir la nota de veinte marcas desde una copia limpia](review/2026-12-20-veinte.md#reproducción-del-paquete). Pasaron ambos certificados y las dos comprobaciones del núcleo.
- [x] 2026-12-20 · [Repetir la verificación de las dos tablas y las 44 listas en limpio](review/2026-12-20-siete.md#reproducción-del-paquete). Ambos núcleos aceptaron los teoremas sin premisas externas de búsqueda.
- [x] 2026-12-20 · [Reproducir la nota de las 21 parejas desde el ZIP limpio](review/2026-12-20-complementos.md#reproducción-del-paquete). Pasaron los dos núcleos y las cuatro enumeraciones.
- [x] 2026-12-20 · [Repetir la verificación de la nota de grafos desde una copia limpia](review/2026-12-20-complejidad.md#reproducción-del-paquete). Ambos núcleos y los ejemplos.
- [x] 2026-12-20 · [Incorporar las rutas y reproducir los tres teoremas con su alcance formal](review/2026-12-20-rutas.md#reproducción-del-paquete). 35 inspecciones de axiomas y seis pruebas de las direcciones.
- [x] 2026-12-20 · [Examinar una revista y preparar las declaraciones de trabajo](review/2026-12-20-editorial-grafos.md). Quedan por revisar la prueba, la novedad y los requisitos de autoría y de IA.
- [x] 2026-12-21 · [Reproducir la nota de las cuatro clases de 65 desde el ZIP limpio](review/2026-12-20-solitarias.md#reproducción-del-paquete). Dos núcleos, dos enumeraciones y doble comprobación de las extensiones.
- [x] 2026-12-21 · [Reproducir las notas de 554 y 2635 desde sus ZIP](review/2026-12-21-554.md#reproducción-de-los-paquetes). Ambos verificadores de Lean y las dos comprobaciones numéricas de cada paquete.
- [x] 2026-12-21 · [Reproducir la nota de los nueve periodos](review/2026-12-21-dobles.md#reproducción-del-paquete). Coinciden las 179 clases desde el ZIP limpio y pasan las dos comprobaciones de Lean.
- [x] 2026-12-21 · [Reproducir la nota de 564 y la de 2678 desde las copias de revisión](review/2026-12-21-564.md#reproducción-de-los-paquetes). Se incluyó R en ambas exportaciones.
- [x] 2026-12-21 · [Reproducir el criterio para 19 posiciones y sus cuatro límites](review/2026-12-21-escalas.md#reproducción-del-paquete). Los dos programas coinciden en las 39 clases y los dos verificadores aceptan la exportación.
- [ ] Revisar con una persona la nota y su interés para un registro. [Palomar](literature.md#entrega) requiere una comparación formal del enunciado, atribución, licencia, responsables humanos y repositorio público. Sin autorización de envío.
- [ ] Para la aportación sobre reflexión, revisar la clasificación con una persona, resolver autoría, novedad y licencia, y decidir si interesa un depósito reproducible. Cualquier envío requiere autorización expresa.

- [ ] **Si encontramos una lista**, guardar las 79 cifras, verificar longitud, paleta y las 1001 progresiones sin depender del buscador. Demostrar en Lean que el verificador con índices desde cero refleja el enunciado desde uno, compilar el teorema y revisar sus axiomas. Justificar por separado la cota de seis si afirmamos el mínimo exacto.
- [ ] **Si hay una exclusión**, auditar la cobertura completa y repetir la comprobación del certificado con un verificador independiente. Conservar también el ejemplo de ocho colores.
- [ ] Para la vía que prospere, repetir la búsqueda de antecedentes y reproducir el resultado desde un entorno limpio. Preparar una nota, datos, versiones y prueba con atribuciones. Revisar el [canal de entrega](literature.md#entrega) y solicitar autorización expresa antes de publicar o contactar con terceros.

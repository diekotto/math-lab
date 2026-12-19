**Objetivo científico.** Exhibir al menos 1533 aristas distintas del hipercubo de dimensión nueve sin completar ningún cuadrado. Una sola construcción válida mejoraría en una arista la cota inferior de Bil812 y respondería afirmativamente a la pregunta de la partida.

# A · Construir 1533

## Plan de ataque · 18 de diciembre de 2026

1. **Fijar el punto de partida.** Contrastar los certificados de veinte sin reanudar el barrido. Una fila válida certifica una pareja fija. Para excluir un dominio hay que justificar también su cobertura.
2. **Buscar un cambio que gane puentes.** Partir del criterio de los dos colores y deducir condiciones necesarias para una mejora, independientes de la distancia al corte. Contrastar las condiciones con los dos empates y con los dos testigos de 1532.
3. **Cubrir las posibilidades restantes.** Usar los [déficits de las caras](../proofs/mitades.md#qué-mitades-merece-la-pena-buscar) para tratar las parejas de 682 y 682 con 169 puentes y las de 682 y 681 con 170. Distinguir las restricciones particulares de las condiciones necesarias para todo grafo. Si se demuestra una imposibilidad general, documentarla en la [ruta C](descartar-1533.md).
4. **Auditar la respuesta y preparar la entrega.** Para una construcción, contrastar las aristas con el enunciado, comprobar los cuadrados y los vecinos comunes y verificar el certificado en Lean. Para una exclusión, revisar todas las hipótesis y la cobertura. Comparar con la literatura y preparar el manuscrito para revisión humana antes de comunicar nada.

El barrido por tamaño queda en pausa. Usar pruebas locales cortas con límites explícitos y parar cualquier vía que requiera horas de cómputo. El criterio de éxito sigue siendo una respuesta verificable a la pregunta de 1533.

## Conseguir un puente más

- [x] 2026-12-18 · [Comprobar los nueve cortes de Bil812](../journal.md). En el corte 0 hay 682 aristas en cada mitad. Las 88 aristas comunes disjuntas limitan los puentes a 168 y el ejemplo ya los usa todos.
- [x] 2026-12-18 · [Probar y certificar los 256 desplazamientos por XOR](../journal.md#18-de-diciembre-de-2026--los-256-desplazamientos). La máscara cero reproduce los 88 pares y 168 puentes. Las otras 255 dan al menos 118 pares.
- [x] 2026-12-18 · [Probar los 28 intercambios de dos bits](../journal.md#18-de-diciembre-de-2026--los-28-intercambios) con 256 desplazamientos cada uno. Máximo de 144 puentes entre las 7168 posiciones.
- [x] 2026-12-18 · [Cambiar la mitad alta por otras ocho caras](../journal.md#18-de-diciembre-de-2026--otras-ocho-mitades). Máximo de 141 puentes entre las 2048 posiciones.
- [x] 2026-12-18 · [Representar la mitad alta mediante un corte](../proofs/mitades.md#el-corte-entre-las-dos-mitades). Los cambios de uno a siete vértices pierden al menos dos aristas.
- [x] 2026-12-18 · [Comprobar los cambios de ocho vértices](../journal.md#18-de-diciembre-de-2026--ocho-vértices). El único que conserva 682 deja 96 pares disjuntos y 160 puentes.
- [x] 2026-12-18 · [Comprobar los cambios de nueve vértices](../journal.md#18-de-diciembre-de-2026--nueve-vértices). Todos pierden al menos dos aristas interiores.
- [x] 2026-12-18 · [Comprobar los cambios de diez vértices](../journal.md#18-de-diciembre-de-2026--diez-vértices). Reparto 4 + 6 descartado. Dos ciclos de 5 + 5 conservan 682, con un máximo de 160 puentes entre ambos casos.
- [x] 2026-12-18 · [Comprobar los cambios de once vértices](../journal.md#18-de-diciembre-de-2026--once-vértices). Solo tres extensiones conservan 682. En cada una hay 97 pares disjuntos y 159 puentes compatibles.
- [x] 2026-12-18 · [Comprobar los cambios de doce vértices](../journal.md#18-de-diciembre-de-2026--doce-vértices). Tres conjuntos de reparto 6 + 6 conservan 682 y admiten 160, 158 y 158 puentes.
- [x] 2026-12-18 · [Comprobar los cambios de trece vértices](../journal.md#18-de-diciembre-de-2026--trece-vértices). Cuatro admiten 159 puentes y dos admiten 157.
- [x] 2026-12-18 · [Comprobar los cambios de catorce vértices](../journal.md#18-de-diciembre-de-2026--catorce-vértices). Cinco admiten 158 puentes y dos admiten 156.
- [x] 2026-12-18 · [Comprobar los cambios de quince vértices](../journal.md#18-de-diciembre-de-2026--quince-vértices). Los cuatro que conservan 682 admiten 157 puentes.
- [x] 2026-12-18 · [Comprobar los cambios de dieciséis vértices](../journal.md#18-de-diciembre-de-2026--dieciséis-vértices). Tres admiten 156 puentes y otro admite 168. Este último da un [segundo testigo de 1532](../experiments/testigo_dieciseis.txt) con todos sus cortes saturados de puentes.
- [x] 2026-12-18 · [Revisar la cota de 1532 con cuadrados impares](../review/2026-12-18-cuadrados-impares.md) y [comprobar los dos empates](../review/2026-12-18-contraste-cuadrados-impares.md) en las 62 filas disponibles.
- [x] 2026-12-18 · [Excluir dos mitades con cuadrados impares](../proofs/dos-mitades-impares.md) para cualquier mezcla de puentes. Incluye todos los tamaños del corte y las recolocaciones de caras impares.
- [x] 2026-12-18 · [Caracterizar los grados de todo óptimo impar y excluir quitar cuatro aristas o menos para ganar una](../proofs/rigidez-1532.md), permitiendo añadir aristas en cualquier dirección.
- [x] 2026-12-19 · [Excluir la simetría que gira una terna de bits](../proofs/giro-tres-coordenadas.md), sin imponer paridad en los cuadrados. [Ejemplos de la búsqueda directa](../experiments/testigos_directos.py).
- [x] 2026-12-19 · [Acotar la desviación de los grados](../proofs/grados.md) en un grafo arbitrario, sin la hipótesis del giro. Al menos 448 vértices tendrían grado seis.
- [x] 2026-12-19 · [Excluir hasta cuatro direcciones implicadas en cuadrados pares](../proofs/direcciones.md). La prueba permite cualquier número de cuadrados de cada tipo.
- [x] 2026-12-19 · [Excluir los cambios de salidas de una cara](../proofs/salidas.md). Dentro del bloque de direcciones que intervienen hacen falta dos cuadrados pares paralelos.
- [x] 2026-12-19 · [Excluir hasta cinco direcciones](../proofs/cinco.md) con 4759 certificados enteros de desigualdades locales. Quedan de seis a nueve direcciones.
- [x] 2026-12-19 · [Conservar las aristas elegidas en dos direcciones](../proofs/dos-direcciones.md) de cualquiera de seis testigos descarta 1533. Se caracterizan los empates y se obtienen otros dos ejemplos de 1532 entre esos seis.
- [x] 2026-12-19 · [Reducir todas las referencias impares de 1531 a las de 1532](../proofs/rigidez-1531.md) mediante una inversión de vértice.
- [x] 2026-12-19 · [Excluir hasta treinta cuadrados pares](../proofs/treinta-y-dos.md) en cualquier posición. También se excluye añadir sin retirar desde una referencia impar de grado mínimo tres o mayor.
- [x] 2026-12-19 · [Determinar el máximo de las extensiones impares de una cara de 682 y la unicidad de los puentes de todo óptimo impar de 1532](../proofs/extensiones.md).
- [x] 2026-12-19 · [Clasificar las caras de 682 con hasta catorce cuadrados pares](../proofs/caras.md) y [probar los cuatro ejemplos con su cara opuesta de referencia](../review/2026-12-19-caras.md). Máximos de 1531, 1531, 1531 y 1530.
- [x] 2026-12-19 · [Excluir hasta catorce cuadrados pares en cada cara](../proofs/169.md) para cualquier posición y cualquier elección de 169 o 170 puentes en un candidato de 1533.
- [x] 2026-12-19 · [Encontrar una cara de 682 con veinte cuadrados pares](../proofs/veinte.md) y extender la exclusión a veinte en las caras de 682 y quince en las de 681.
- [x] 2026-12-19 · [Probar que como máximo seis direcciones tienen una cara impar](../proofs/siete-caras.md) en cualquier candidato. También se excluyen los cambios alrededor de [varios cuadrados separados](../proofs/siete-caras.md#6-varios-cuadrados-separados).
- [x] 2026-12-19 · [Exigir al menos ocho unidades de desequilibrio por paridad con 1533, y doce con 1534](../proofs/compensacion.md), con independencia del número de cuadrados pares.
- [x] 2026-12-19 · [Probar que un grado siete requiere cerca un grado menor que seis o un cuadrado de lados opuestos](../proofs/grados-altos.md). Con 1534 queda excluido el grado nueve.
- [x] 2026-12-19 · [Proyectar la paridad de los grados](../proofs/proyecciones.md). Con 1534 y a lo sumo un cuadrado vacío más que de lados opuestos, los cuadrados pares usan al menos ocho direcciones.
- [x] 2026-12-19 · [Forzar siete direcciones activas con 1533 si $Z\le O$](../proofs/siete-direcciones.md). El verificador entero solo necesita columnas de ocho vértices.
- [x] 2026-12-19 · [Excluir las involuciones que fijan algún vértice, las traslaciones de peso uno y dos y el giro de siete coordenadas](../proofs/simetrias-fijas.md).
- [x] 2026-12-19 · [Clasificar las referencias impares de 1530](../proofs/rigidez-1530.md). Hay cuatro extensiones máximas a distancia tres y una sola a cinco o siete desde una cara impar de 682 con excepciones separadas.
- [x] 2026-12-19 · [Exigir al menos ocho cambios](../proofs/ocho-cambios.md) sobre toda referencia impar y [cuarenta cuadrados pares](../proofs/cuarenta.md) en el cubo completo.
- [x] 2026-12-19 · [Excluir hasta tres retiradas](../proofs/tres-retiradas.md) desde cualquier grafo impar de 1530 o 1531. [Control sobre 929 referencias](../review/2026-12-19-tres-retiradas.md).
- [x] 2026-12-19 · [Excluir 1533 y 1534](../proofs/diagonales.md) cuando los cuadrados pares solo cruzan una partición de dos y siete direcciones y tienen dos lados contiguos. [Verificación de la bola de ocho puntos](../review/2026-12-19-diagonales.md#la-bola-y-el-caso-de-1533).
- [ ] Estudiar la distribución de los cuadrados pares en las demás caras. En cada corte mínimo hace falta una cara de 682 con al menos 22 cuadrados pares o una de 681 con al menos 17.
- [x] 2026-12-18 · [Contrastar los trece certificados de veinte](../journal.md#18-de-diciembre-de-2026--veinte-vértices). Máximo de 156 puentes.
- [ ] Barrido en pausa al iniciar 21. Validar el [ejecutor por bloques](../experiments/ruta_a.md), su reanudación y la cobertura de 17 a 20 antes de usar esos recuentos en una exclusión.
- [x] 2026-12-18 · Descartar por la [misma prueba](../proofs/dos-mitades-impares.md) que permutar y trasladar la cara del bit 2 permita 169 puentes. No es necesario enumerar las 7168 posiciones.
- [ ] Si el emparejamiento **máximo** tiene tamaño 87 o menos, obtener una cubierta mínima de vértices. Usar su complemento para elegir 169 puentes y reconstruir las aristas de las dos mitades y los puentes en nueve bits. [Por qué funciona](../proofs/mitades.md).
- [ ] Si falla el ensayo, comparar el coste de más permutaciones con el de buscar parejas de 682 y 681 con 170 puentes. Quitar una arista de una pareja ya descartada no basta, por el [argumento de los pares disjuntos](../proofs/mitades.md#alcance-del-primer-ensayo).

## Cuándo hemos terminado

- [ ] Entregar la lista y verificar extremos, distancia de un bit, ausencia de duplicados y los 4608 cuadrados. Contrastar por separado que ninguna pareja de vértices tiene dos vecinos comunes.
- [ ] [Publicar](../roadmap.md#3-publicar-la-aportación) la construcción, el método y ambas comprobaciones. Si llegamos a 1534, conservar todas las aristas y pasar a [D](construir-1534.md).

Agotar los desplazamientos de esta pareja deja abiertas las demás. Solo una exclusión general permitiría responder que no caben 1533.

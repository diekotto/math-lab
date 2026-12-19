**Objetivo científico.** Demostrar que es imposible conservar 1533 aristas del hipercubo de dimensión nueve sin completar un cuadrado. Como ya existe una construcción de 1532, esto demostraría que es óptima y cerraría el caso de dimensión nueve.

# C · Descartar 1533

## Cerrar los dos casos

- [x] 2026-12-18 · [Reducir la exclusión a dos tipos de corte](../proofs/mitades.md#qué-mitades-merece-la-pena-buscar). Si cada mitad admite como máximo 682 aristas, al menos tres cortes de una hipotética solución de 1533 tendrían uno de estos dos tamaños.
- [ ] **682 y 682.** Probar que siempre hay 88 aristas comunes sin extremos compartidos. Quedarían como máximo 168 puentes. Los 87 pares de la [ruta B](descartar-1534.md) dejarían abierta la posibilidad de 169.
- [ ] **682 y 681.** Probar que siempre hay 87 aristas comunes sin extremos compartidos. Quedarían como máximo 169 puentes. Empezar por las mitades de 681 que admiten una arista más. Al quitarla de la ampliación se pierde como máximo un par del caso anterior. Tratar por separado las de 681 que no admitan ampliación.

## Resultados parciales

Estas restricciones se obtuvieron mientras buscábamos ejemplos en [A](construir-1533.md). Quedan abiertas las dos filas del apartado anterior.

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
- [x] 2026-12-19 · [Forzar siete direcciones activas con 1533 si $Z\le O$](../proofs/siete-direcciones.md). El verificador entero solo necesita columnas de ocho vértices.
- [x] 2026-12-19 · [Excluir las involuciones que fijan algún vértice, las traslaciones de peso uno y dos y el giro de siete coordenadas](../proofs/simetrias-fijas.md).
- [x] 2026-12-19 · [Clasificar las referencias impares de 1530](../proofs/rigidez-1530.md). Hay cuatro extensiones máximas a distancia tres y una sola a cinco o siete desde una cara impar de 682 con excepciones separadas.
- [x] 2026-12-19 · [Exigir al menos ocho cambios](../proofs/ocho-cambios.md) sobre toda referencia impar y [cuarenta cuadrados pares](../proofs/cuarenta.md) en el cubo completo.
- [x] 2026-12-19 · [Excluir hasta tres retiradas](../proofs/tres-retiradas.md) desde cualquier grafo impar de 1530 o 1531. [Control sobre 929 referencias](../review/2026-12-19-tres-retiradas.md).
- [x] 2026-12-19 · [Excluir 1533 y 1534](../proofs/diagonales.md) cuando los cuadrados pares solo cruzan una partición de dos y siete direcciones y tienen dos lados contiguos. [Verificación de la bola de ocho puntos](../review/2026-12-19-diagonales.md#la-bola-y-el-caso-de-1533).

La extensión a dos direcciones que tocan todos los cuadrados pares queda como [pregunta lateral](side-quest-dos-direcciones.md).

## Cuándo hemos terminado

- [ ] Auditar ambos casos para todas las posiciones relativas. Una clasificación limitada a cuadrados con uno o tres lados dejaría casos fuera. Si aparece una pareja que admite los puentes necesarios, construir y verificar el contraejemplo en [A](construir-1533.md).
- [ ] Comprobar la exclusión de forma independiente y [publicar](../roadmap.md#3-publicar-la-aportación) la igualdad junto con la [construcción atribuida a Bil812](../literature.md). Todo ejemplo mayor se reduciría a 1533 quitando aristas.

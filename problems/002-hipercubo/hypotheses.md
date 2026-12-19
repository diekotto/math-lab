# ¿Dónde buscar la arista que falta?

## Hipótesis activa · El reparto de ocho dimensiones excluye 1533 en nueve

¿Dan las desigualdades locales con las que Zhou y colaboradores excluyen 683 en dimensión ocho, planteadas en $Q_9$, una cota menor que 1533? Se refuta para esa familia de desigualdades si el óptimo lineal es 1533 o más. En ese caso conservar la configuración que da la holgura. Obstáculo central, no hemos reproducido el reparto ni sabemos si la cota de 682 se alcanza con holgura. Seguimiento en la [ruta C](rutas/descartar-1533.md#plan).

## Hipótesis en pausa · Reconstruir dos caras con puentes prefijados

¿Podemos repartir las aristas de dos caras de 682 de modo que no compartan ninguna arista entre dos posiciones de un conjunto de 169 puentes? En el [ensayo de 169](experiments/puentes_169.py) hay dos conflictos. Quitar una arista por conflicto da 1531. Al recuperar ambas por adición directa se pierde un puente. Probar cambios que retiren y añadan aristas distintas en ambas caras. Comprobar el total en el cubo completo según la [ruta A](rutas/construir-1533.md).

## Hipótesis anteriores

## 1. Cambiar solo los puentes · Refutada para el ejemplo de Bil812

Si en algún corte los puentes originales dejan margen, podemos sustituirlos por un conjunto independiente mayor en la intersección de las dos mitades. Los [nueve certificados](journal.md) descartan esta posibilidad para la lista estudiada.

## 2. Desplazar una mitad · Refutada para el corte 0 de Bil812

En el corte 0 ambas mitades tienen 682 aristas. ¿Existe una máscara de ocho bits $t$ tal que, al sustituir cada vértice $x$ de la segunda mitad por $x \oplus t$, el [emparejamiento máximo](proofs/mitades.md) de la intersección baje de 88 a 87 o menos?

Los [256 certificados](journal.md#18-de-diciembre-de-2026--los-256-desplazamientos) dan 88 pares para la identidad y al menos 118 para cualquier otro desplazamiento. El máximo de puentes cae de 168 a 138 o menos.

## 3. Intercambiar dos direcciones · Refutada para el corte 0 de Bil812

¿Alguno de los 28 intercambios de dos bits de la mitad alta, seguido de un desplazamiento, deja sitio para 169 puentes? El [máximo entre las 7168 posiciones](journal.md#18-de-diciembre-de-2026--los-28-intercambios) es 144. Las permutaciones más generales siguen abiertas.

## 4. Cambiar la mitad alta · Refutada para las ocho caras elegidas

Manteniendo el orden de los ocho bits libres y probando todas las traslaciones, el [máximo es 141](journal.md#18-de-diciembre-de-2026--otras-ocho-mitades). La mejor cara fija el bit 2 en cero.

## 5. Permutar la mejor de las ocho caras · Descartada para 1533

La [prueba de las dos mitades](proofs/dos-mitades-impares.md) descarta alcanzar 1533 por esta vía. Queda sin decidir si cambia el óptimo de los puentes para algún caso por debajo de ese umbral.

¿Permite esa cara 169 puentes si intercambiamos dos direcciones antes de trasladarla? En el ensayo anterior el [grupo de color mayor](proofs/mitades.md#dos-grupos-de-puentes-compatibles) siempre alcanzó el máximo. Contrastar esa igualdad con los emparejamientos también aquí. Si falla, conservar un contraejemplo y seguir buscando con el máximo certificado.

## 6. Variar el corte · Refutada

La [exclusión de dos mitades con cuadrados impares](proofs/dos-mitades-impares.md) cubre todos los tamaños y mezclas de puentes, incluso con pérdidas interiores. Se conservan a continuación los ensayos previos.

Partimos de las dos caras originales del bit 0. ¿Existe $T$ tal que $B'=B\triangle\delta T$ conserve 682 aristas y $\nu(A\cap B')\le 87$? Los cuadrados siguen teniendo uno o tres lados. Podemos identificar $T$ con su complemento porque tienen el mismo corte.

El [lema local](proofs/mitades.md#cuánto-cuesta-cambiar-el-corte) descarta de uno a siete cambios para esta hipótesis. Con ocho, $B[T]$ debe ser conexo y cumplir

$$e_B(T)-e_{\bar B}(T)=8+\sum_{v\in T}(d_B(v)-5).$$

La [clasificación](proofs/mitades.md#cambios-de-ocho-vértices) deja dos formas. El [único cambio de ocho que conserva 682](journal.md#18-de-diciembre-de-2026--ocho-vértices) da 96 pares y 160 puentes. Queda refutada la hipótesis para $|T|\le8$. Si permitimos perder $d$ aristas, el umbral baja a $87-d$ y habría que revisar los cambios descartados por tamaño.

**Nueve vértices.** El [máximo interior de 680](proofs/mitades.md#cambios-de-nueve-vértices) descarta conservar 682 también con nueve cambios.

**Diez vértices.** Si hubiera un vértice de grado interno cero o uno en la mitad alta, retirarlo del cambio dejaría al menos 682 con nueve, imposible. Con grado interno mínimo dos, contar las parejas de vecinos como en el caso anterior deja solo los repartos de paridad 4 + 6 y 5 + 5. La [prueba por grados y cuerdas](proofs/mitades.md#cambios-de-diez-vértices) excluye 4 + 6 y deja tres formas en 5 + 5. Solo dos ciclos inducidos conservan 682. Ninguno alcanza 169 puentes.

**Once vértices.** Solo [tres de las 492 extensiones](journal.md#18-de-diciembre-de-2026--once-vértices) conservan 682 y permiten 159 puentes. Fuera de ellas, el [reparto 5 + 6](proofs/mitades.md#cambios-de-once-vértices) no da más soluciones.

**Doce vértices.** Dos de las 734 extensiones y un tercer conjunto de [tres caminos entre 70 y 101](proofs/mitades.md#cambios-de-doce-vértices) mantienen 682. Todos tienen reparto 6 + 6 y dejan como máximo 160 puentes.

**Trece vértices.** Cuatro de las 732 extensiones y [dos conjuntos adicionales](proofs/mitades.md#cambios-de-trece-vértices) conservan 682. Todos tienen reparto 6 + 7 y dejan como máximo 159 puentes. En uno de ellos solo hay 428 aristas comunes y aun así el máximo de puentes baja respecto a la identidad.

**Catorce vértices.** Siete de las 1457 extensiones conservan 682. Los [recorridos por formas y por grados](proofs/mitades.md#cambios-de-catorce-vértices) excluyen otros casos. Dos tienen reparto 6 + 8 y cinco tienen 7 + 7. El máximo es 158 puentes.

**Quince vértices.** Cuatro de las 1692 extensiones mantienen 682 y admiten 157 puentes. Todas tienen reparto 7 + 8. El [análisis de los tres repartos](proofs/mitades.md#cambios-de-quince-vértices) excluye otros casos. En 6 + 9 basta estudiar seis vecinos de un mismo centro.

**Dieciséis vértices.** Dos extensiones y dos cambios adicionales mantienen 682. El [entorno de los dos centros de grado siete](proofs/mitades.md#un-segundo-testigo-de-1532) recupera los 168 puentes pese a elevar las aristas comunes de 430 a 438. El grafo resultante tiene tres ciclos de seis menos que el original. En los nueve cortes los puentes ya son óptimos. Queda por investigar qué cambios interiores admite este segundo testigo.

**Diecisiete a veinte vértices.** Se contrastaron los [certificados disponibles](journal.md#18-de-diciembre-de-2026--veinte-vértices). La exclusión de dos caras impares evita tener que prolongar este barrido para la ruta A.

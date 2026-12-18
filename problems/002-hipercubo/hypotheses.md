# ¿Dónde buscar la arista que falta?

## 1. Cambiar solo los puentes · Refutada para el ejemplo de Bil812

Si en algún corte los puentes originales dejan margen, podemos sustituirlos por un conjunto independiente mayor en la intersección de las dos mitades. Los [nueve certificados](journal.md) descartan esta posibilidad para la lista estudiada.

## 2. Desplazar una mitad · Refutada para el corte 0 de Bil812

En el corte 0 ambas mitades tienen 682 aristas. ¿Existe una máscara de ocho bits $t$ tal que, al sustituir cada vértice $x$ de la segunda mitad por $x \oplus t$, el [emparejamiento máximo](proofs/mitades.md) de la intersección baje de 88 a 87 o menos?

Los [256 certificados](journal.md#18-de-diciembre-de-2026--los-256-desplazamientos) dan 88 pares para la identidad y al menos 118 para cualquier otro desplazamiento. El máximo de puentes cae de 168 a 138 o menos.

## 3. Intercambiar dos direcciones · Refutada para el corte 0 de Bil812

¿Alguno de los 28 intercambios de dos bits de la mitad alta, seguido de un desplazamiento, deja sitio para 169 puentes? El [máximo entre las 7168 posiciones](journal.md#18-de-diciembre-de-2026--los-28-intercambios) es 144. Las permutaciones más generales siguen abiertas.

## 4. Cambiar la mitad alta · Pendiente

¿Puede la mitad baja del corte 0 admitir 169 puentes con una de las ocho caras de 682 aristas de los cortes 1 a 8? Para comparar, borrar en cada cara el bit fijo, mantener el orden de los otros ocho y probar los 256 desplazamientos. Un fracaso solo excluiría esas ocho elecciones con esa identificación de direcciones.

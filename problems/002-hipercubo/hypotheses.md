# ¿Dónde buscar la arista que falta?

## 1. Cambiar solo los puentes · Refutada para el ejemplo de Bil812

Si en algún corte los puentes originales dejan margen, podemos sustituirlos por un conjunto independiente mayor en la intersección de las dos mitades. Los [nueve certificados](journal.md) descartan esta posibilidad para la lista estudiada.

## 2. Desplazar una mitad · Refutada para el corte 0 de Bil812

En el corte 0 ambas mitades tienen 682 aristas. ¿Existe una máscara de ocho bits $t$ tal que, al sustituir cada vértice $x$ de la segunda mitad por $x \oplus t$, el [emparejamiento máximo](proofs/mitades.md) de la intersección baje de 88 a 87 o menos?

Los [256 certificados](journal.md#18-de-diciembre-de-2026--los-256-desplazamientos) dan 88 pares para la identidad y al menos 118 para cualquier otro desplazamiento. El máximo de puentes cae de 168 a 138 o menos.

## 3. Intercambiar dos direcciones · Pendiente

¿Alguno de los 28 intercambios de dos bits de la mitad alta, seguido de un desplazamiento, deja sitio para 169 puentes? Cambiar las direcciones modifica qué aristas pueden coincidir. Si ninguna de estas posiciones mejora el ejemplo, seguirán abiertas las permutaciones más generales y otras parejas de mitades, incluidas las de 682 y 681.

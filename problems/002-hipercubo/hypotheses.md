# ¿Dónde buscar la arista que falta?

## 1. Cambiar solo los puentes · Refutada para el ejemplo de Bil812

Si en algún corte los puentes originales dejan margen, podemos sustituirlos por un conjunto independiente mayor en la intersección de las dos mitades. Los [nueve certificados](journal.md) descartan esta posibilidad para la lista estudiada.

## 2. Desplazar una mitad · Pendiente

En el corte 0 ambas mitades tienen 682 aristas. ¿Existe una máscara de ocho bits $t$ tal que, al sustituir cada vértice $x$ de la segunda mitad por $x \oplus t$, el [emparejamiento máximo](proofs/mitades.md) de la intersección baje de 88 a 87 o menos?

La operación conserva las aristas de cada mitad salvo el cambio de etiquetas. Probar las 256 máscaras, incluida la identidad como control. Para descartar una máscara bastan 88 pares disjuntos. Si parecen caber 169 puentes, construirlos y verificar el grafo completo.

## Si falla

Los desplazamientos dejan fijas las direcciones. Una permutación de los bits puede cambiar qué aristas coinciden. Otra vía es buscar mitades distintas, incluidas las parejas de 682 y 681. El obstáculo para una prueba negativa es cubrir todas las parejas pertinentes, incluso las que tienen cuadrados con cero o dos lados.

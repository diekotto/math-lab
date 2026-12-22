# Revisión de las cotas de 31 y 35 marcas

Se revisó la versión 158f243 de [la reducción](../proofs/siguientes.md) y [el recorrido](../experiments/siguientes.cpp), con contexto nuevo. Se comprobaron los pesos, los seis testigos por diferencias, los márgenes y la traducción a 675 y 879. La cuenta de 220 de aquella versión se refiere a las primeras cinco ventanas. Las trece añadidas más tarde no entraban en esta revisión.

## Objeciones examinadas

- **Cobertura.** Se exige que la menor de las dos primeras diferencias esté a la izquierda. No se suponen de antemano los valores 1 y 2. La poda experimental que seguía pidiendo tres huecos entre los índices 3 y 7 al ocupar el 6 no está en la versión examinada. Se aplica el mínimo por suma de huecos solamente hasta la vecina más próxima de cada lado.
- **Rangos.** Los máximos de valor absoluto de la base más $L\sum |C_i|$ son 18910, 27782 y 42957. La división de un numerador positivo por un divisor negativo puede dar cero por truncamiento. No pierde una suma admisible, ya que las sumas son positivas.
- **Máscaras.** Se contrastaron dos implementaciones con las diferencias directas en 256 secuencias de adiciones de diámetro 677, con `mt19937(155)`, AddressSanitizer y UndefinedBehaviorSanitizer. Coincidieron 3 863 922 consultas de admisibilidad y 113 980 intervalos de próxima posición.

## Reproducción por otros recorridos

El revisor programó dos cálculos temporales independientes. La fuente publicada en el repositorio para reproducir los enunciados es la [versión sometida a revisión](../experiments/siguientes.cpp). Aquí se explica cómo repetir los contrastes sin reutilizar las máscaras ni el generador de proyecciones.

**29 y 35.** Para cada uno de los 7 y 1 perfiles iniciales, se repartió el margen restante entre los excesos de todas las filas. Al eliminar la primera de las restantes, el sistema cuadrado de las $p_i$ tiene determinante de valor absoluto 10 y 264 respectivamente. Se comprobó la inversa por multiplicación exacta. Para $i>j$, las dos diferencias del mismo lado suman $p_i-p_j$. Se acotaron sus cargos en cada fila y se enumeraron los repartos de cada suma que respetan las diferencias anteriores. De 521 123 y 21 381 647 repartos, pasaron los cocientes enteros 104 233 y 969 035. Tras orden y mínimos quedaron 36 262 y 193 858. Pasaron todas las parejas 2 y 0. Ninguna extensión de las dos primeras cubrió las 29 marcas.

**31.** Dos pruebas por reparto superaron el límite de un minuto por ejecución. Se cambió a la enumeración de los soportes del núcleo de las columnas futuras. Por eliminación racional se conservaron los de dimensión de núcleo uno con un vector estrictamente positivo. Se verificaron en las columnas tras quitar denominadores. Se usó `std::bitset` para los conjuntos de diferencias y una poda adicional de capacidad. Entre marcas fijadas consecutivas con $h$ índices pendientes deben caber $h$ posiciones admisibles separadas al menos por la menor diferencia sin usar. Se toma en cada paso la primera posible, lo que deja al menos tanto sitio como cualquier otra elección. El programa visitó 14, 3817, 179236, 4513906, 12367223, 25886123, 7301641, 29 y 0 estados desde la cuarta pareja hasta la duodécima en unos 44 segundos de CPU en un núcleo.

**Resultado.** No quedó ninguna objeción abierta a las exclusiones ni a su aplicación a $k=3$. Es revisión interna. Los dos nuevos enteros no forman parte del certificado de Lean. No se afirma novedad ni se deduce la finitud de los fallos.

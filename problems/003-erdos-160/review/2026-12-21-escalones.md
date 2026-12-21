# Auditoría de los cinco tamaños de paleta

21 de diciembre de 2026 · H125 a H128 · [Resultado](../proofs/escalones.md) · [Reproducción](../experiments/README.md#los-cinco-escalones) · [Antecedentes](../literature.md#primeras-longitudes-que-obligan-a-ampliar-la-paleta).

## Encontrar el primer fallo

Con la marca `0102113032201321030` en los puntos 17 a 35 de 52, el enumerador por desigualdades con prioridad de grado terminó en 63 llamadas sin solución con siete colores. Se probó a reducir el intervalo y se buscaron otras palabras. El primer fallo acabó en 37 con 18 marcas. Una vez localizado el ejemplo, la [demostración a mano](../proofs/escalones.md#el-salto-a-ocho-en-37) solo necesita comparar seis sitios. Una revisión directa de las tablas comprobó las diferencias iguales, las posiciones, las cifras y la exclusión de los cuatro nombres en cada punto.

**Posible error de monotonía.** La búsqueda de las fronteras se organizó por la afirmación de que se puede completar hasta $N$ inclusive. Esta afirmación es monótona en $N$ por la propia cuantificación. La posibilidad de completar una marca concreta en un intervalo mayor requiere comprobar que la marca sigue siendo compatible. En los cuatro ejemplos de la cota inferior y en las 23 excepciones no hay ninguna terna monocroma.

**Cota inferior formal.** En [Escalones](../lean/Erdos160/Escalones.lean), la prueba de `inferior` asigna a cada hueco un color nuevo y distinto. En cada sitio del ensayo se prueban todos los nombres de la paleta. Una fila con menos de tres colores no se puede reparar al sustituir los nombres de huecos por colores definitivos. [Seis.fila](../lean/Erdos160/Seis.lean) demuestra este paso para cualquier cambio de nombres, incluso cuando identifica colores. Para el último ejemplo el orden de los lugares es 1, 8, 6, 3, 4 y 2. Lean verifica las filas citadas, la validez interna de la marca y la ausencia de ternas. La prueba es independiente de los dos enumeradores.

## Cota superior por dos verificadores

Se usan los cinco límites en [prescripciones.py](../experiments/prescripciones.py) y [contrastar-prescripciones.cpp](../experiments/contrastar-prescripciones.cpp). La construcción de los testigos se ejecutó en Python 3.13.18 y C++20. Las comprobaciones de las cinco paletas dieron estas sumas sobre los tamaños de intervalo de 1 a $N$.

| $N$ | $k$ | Internas | Compatibles | Casos finales | Testigos | Python en segundos | C++ en segundos |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 9 | 4 | 4464 | 4368 | 936 | 490 | 0,69 | 0,36 |
| 12 | 5 | 42 738 | 40 418 | 5307 | 2706 | 0,70 | 0,15 |
| 15 | 6 | 229 166 | 200 929 | 14 768 | 7457 | 0,76 | 0,15 |
| 36 | 7 | 13 650 069 | 6 089 172 | 136 095 | 68 316 | 2,31 | 0,35 |
| 79 | 8 | 199 372 714 | 80 591 619 | 644 419 | 322 932 | 34,95 | 2,28 |

C++ revisa por los extremos todas las combinaciones de palabra, paso y márgenes, incluidas las que Python omite al pasar directamente a un intervalo mayor. Los [controles para ocho colores](2026-12-21-prescripciones.md) detallan la diferencia de construcción. En cuatro se probaron además cinco archivos alterados. Faltaba una lista, sobraba una, se cambiaron tres marcas, se alargó una lista o se introdujo la etiqueta 4. Los dos verificadores rechazaron los cinco. Tras añadir el modo de comprobación de las excepciones, C++ devolvió de nuevo las cinco tablas completas, idénticas byte por byte.

## Las 23 excepciones

[Umbrales](../experiments/umbrales.py) genera las prescripciones compatibles de cada una de las cuatro longitudes a partir de las ternas. Exige que [el buscador](../experiments/desigualdades.cpp) devuelva una lista o el signo menos. En el primer caso se comprueban por separado paleta, marcas y filas. En el segundo, C++ prueba todas las posibilidades en los primeros ocho huecos o hasta agotar los lugares libres. En una rama solo se puede descartar una lista si alguna fila tiene menos de tres colores incluso contando cada hueco como nuevo. Que queden ramas al llegar al límite de ocho huecos es un fallo de la prueba. Se rechazó el signo menos para la primera prescripción de 10, que sí tenía solución.

El contraste de C++ recorre todas las prescripciones compatibles a ese tamaño calculando la prohibición por los extremos, sin ampliar las marcas. Al leer una negativa vuelve a construir la plantilla y la imprime solo tras demostrar la contradicción. La lista de negativas de ambos códigos coincide por contenido y orden con las [23 plantillas](../experiments/umbrales.txt). Se recorrieron 2739, 16 959, 44 523 y 297 234 clases en 19,22 s, incluidos compilación y contraste. El recuento y la unicidad son resultados asistidos por ordenador. El teorema `inferior` en Lean solo usa un ejemplo de cada tamaño.

SHA-256 de `umbrales.txt` · `ddbea5271b8ee42d2d69855669e9e386c0df021b04e166625c657802a2a1e1cf`.

## Cobertura en Lean

El teorema `Erdos160.Cierre.intervalos` establece para todo $1\le n\le79$ y todo $k$ natural que `Uniforme n k` equivale a $F(n)\le k$. La definición de [Uniforme](../lean/Erdos160/Escalones.lean) cuantifica sobre toda palabra de etiquetas 0 a 3 en una progresión no vacía de paso positivo, sujeta a las dos pruebas locales. Exige una coloración de $[n]$ según la [definición original](../lean/Erdos160/Problema.lean) que reproduzca esas etiquetas. El teorema `prolongar` identifica las pruebas locales con la existencia de una extensión sobre alguna paleta y con la existencia de una sobre ocho. El teorema `maximo` excluye más de 20 marcas en 79 con cualquier paleta final y `alcanza` verifica el ejemplo de 20.

1. [Márgenes](../lean/Erdos160/Margenes.lean) demuestra la necesidad de los dos controles, el cambio de sentido, la normalización de nombres y el transporte de la extensión al intervalo original.
2. [Reducción](../lean/Erdos160/Reduccion.lean) demuestra que la tabla basta por inducción en $158-(m+n)$. A cada palabra se le asocian sus dos márgenes máximos en pasos completos y dos cotas para añadir una marca a izquierda o derecha. Para la derecha, si $g>0$ se da una etiqueta que respeta las filas interiores y no forma una terna nueva de paso inferior a $g$. Con márgenes $u,v$ en pasos enteros, $1\le v\le g$ y $m+u<3g$ bastan para añadir esa marca. No se presupone que el umbral escogido sea el mayor. Una cota más débil solo obliga a presentar más testigos.
3. [Planos](../lean/Erdos160/Planos.lean) y [Perfiles](../lean/Erdos160/Perfiles.lean) verifican los márgenes, las dos etiquetas adicionales, cada prolongación aportada y su paleta. Cada posición se lee en tres enteros, un bit por entero, dejando 80 lugares por lista. Los desplazamientos están enmascarados para no comparar sitios de dos listas. Se comprueba que la concatenación de los grupos de hasta 13 ubicaciones da exactamente la lista requerida.
4. [Clasificar](../lean/Erdos160/Clasificar.lean) establece que los índices de los datos recuperan las palabras previstas, que se consideran todos los hijos desde la palabra inicial y que las hojas no tienen hijos. La división en 144 prefijos a nivel siete se recompone en el núcleo. El límite de 20 se comprueba por palabra. Para $m>20$ necesariamente $d\le3$. Los márgenes máximos $x,y$ de cada una de esas palabras dan $3(m+1+x+y)\le79$, y el intervalo mediría a lo sumo $d(m+1+x+y)-1<79$.
5. [Certificar](../experiments/certificar.py) prepara 37 774 palabras en 896 grupos. Las 13 786 combinaciones de grupo y ubicación, incluida la paleta, aportan 446 930 listas. Al centrar una palabra se usan ambos sentidos para no depender de cómo se eligió el representante. De ahí que se comprueben más listas que las 401 901 distintas por paleta almacenadas.

**Confianza.** La biblioteca por sí sola demuestra la suficiencia bajo la premisa de cobertura. [El guion](../paper/verify-prescriptions.sh) construye los módulos que la descargan. [El lector hexadecimal](../lean/Literales.lean) acelera la elaboración de los numerales. Los datos, el lector y el generador quedan fuera de las premisas. El núcleo vuelve a evaluar las pruebas con los números que realmente figuran en los términos. La división en módulos controla la memoria. Un primer intento con todos los prefijos en uno solo superó el límite. Se rechazaron por separado una marca modificada, una cota falsa en el margen izquierdo y una ubicación eliminada sin quitar su lista.

**Primer contraste.** En Lean 4.37.1 se comprobaron los teoremas sin premisas de cálculo, con `propext`, `Classical.choice` y `Quot.sound`. Se exportaron junto a `inferior` y `alcanza`. El primer ensayo con el mismo contenido y nombres de módulo provisionales se exportó en 55,99 s. `leanchecker --from-export` lo aceptó en 223,43 s y `con-ron --verified --jobs=1` en 110,91 s, con 21 095 declaraciones. Son dos comprobaciones de una misma prueba. Ninguna de ellas presupone la unicidad en 37, que se ha comprobado por separado.

## Reproducción del paquete

La [nota de seis páginas](../paper/prescriptions.tex) y la [guía](../paper/prescriptions.md) acompañan a cinco tablas comprimidas y sus comprobadores. Se copió solo el conjunto necesario de fuentes en un directorio vacío, con `Erdos160.lean` limitado al módulo `Clasificar`. No se copiaron los archivos compilados. La ejecución de `gtimeout -k 2 1700 bash paper/verify-prescriptions.sh` terminó correctamente en 801,22 s. El guion comprobó los 401 901 testigos, las 23 excepciones, los 34 trabajos de Lake, los módulos de datos y el cierre. Los dos verificadores aceptaron la exportación de las declaraciones definitivas. `con-ron` dio 21 095 declaraciones en modo verificado. Los cuatro informes de axiomas listaron únicamente los tres habituales. Las pruebas incluyen los casos de una sola marca y de paradas anteriores al máximo.

Se compilaron las seis páginas con Tectonic, se revisó visualmente el PDF y se volvió a leer su ejemplo de 79 cifras para comprobar los 1001 requisitos y las veinte marcas de paso tres. También se revisaron las 9, 15, 18 y 45 filas internas de los cuatro ejemplos y la ausencia de ternas monocromas. El ZIP local `paper/output/prescriptions.zip` contiene 39 archivos, 10 405 952 bytes, SHA-256 `e2eb10043b6e62d63c6b3cf3a5426b97561682bc2e90e7f685e6e83652710c08`. Se verificó la integridad del archivo y se comparó cada entrada con la versión revisada. Las cinco tablas, el PDF y el ZIP son salidas locales regenerables. El texto y el código se conservan en Git.

La [comparación bibliográfica](../literature.md#primeras-longitudes-que-obligan-a-ampliar-la-paleta) no establece prioridad. La nota incorpora la declaración de asistencia de IA. Quedan la revisión científica y editorial humana y la decisión de comunicar o publicar. No se ha remitido a terceros.

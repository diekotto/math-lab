# Máximo bajo reflexión para las dos paridades

20 de diciembre de 2026 · [Prueba](../proofs/reflexion.md) · [Antecedentes](../literature.md#reflexión-en-longitud-par) · [Nota](../paper/reflection.tex) · [Reproducción](../paper/README.md)

## Objeciones

| Objeción | Respuesta y control |
|---|---|
| ¿Y si en longitud par ningún color está fijo? | Una involución de siete colores siempre tiene un punto fijo. Se pueden fijar los nombres no usados. No se asigna de antemano ningún punto del intervalo. |
| ¿Se da por fijada una orientación del intervalo? | Invertir una partición simétrica equivale por definición a renombrarla. El segundo programa conserva todas las etiquetas compatibles con la permutación. |
| ¿Se pierden asignaciones cuando quedan dos huecos reflejados? | Las etiquetas de los huecos son $x$ y $s(x)$. El primer programa elimina valores a partir de los colores vistos. El segundo cuenta literalmente los colores al probar cada una de las siete opciones. La cuenta directa de las 16 807 mitades izquierdas por permutación en longitud 10 coincide con ambos. |
| ¿Se acreditó la igualdad de conjuntos de soluciones? | Cada palabra se comprueba por sus progresiones y ecuaciones de reflexión. El controlador exige la igualdad de los conjuntos de palabras normalizadas. Se verifican además los recuentos con nombres, 528 y 1008 en 74. |
| ¿Y si la lista de 75 rompe la simetría? | Las 448 pruebas de prolongación no imponen una permutación al nuevo punto. Toda reflexión par más larga tendría un bloque central de 74 y un punto nuevo a cada lado. |
| ¿Se cubren los casos con menos colores? | El espacio incluye etiquetas sin usar. Cada representante encontrado en 71 y 74 usa siete nombres. |
| ¿La restricción sobre las simetrías en 78 implica la misma en 79? | No se presupone esa implicación. El corolario multiplicativo se refiere a los 78 residuos no nulos, usa el teorema 1 de iis:2612.00604v2 y no excluye por sí mismo todas las simetrías afines. |

## Alcance de la comprobación

Las dos implementaciones comparten la reducción a involuciones. La verificación en Lean del máximo tiene dos premisas explícitas de exhaustividad. Los dos núcleos comprueban los teoremas condicionales y los certificados positivos. Las enumeraciones externas respaldan las premisas. El argumento de las ventanas y la deducción a partir del teorema multiplicativo previo se comprueban en el texto.

La lista de 78 con ocho colores y la de 79 con ocho son ejemplos bajo reflexión. La cota no certifica que ocho sean necesarios en ausencia de esa condición. Las búsquedas bibliográficas siguen siendo parciales. Se mantienen pendientes la revisión humana y la decisión de difusión de la [primera nota](2026-12-19.md#valor-y-entrega). No se ha remitido el material a terceros.

## Ensayo limpio

El control se hizo con Node 24.17.0, Apple Clang 21 y Lean 4.37.1 sin paquetes adicionales. Los catorce archivos de verificación del ZIP, sin cachés, se extrajeron en una carpeta vacía. Allí se ejecutó `gtimeout -k 5 1540 bash paper/verify.sh`, que terminó con código cero en 737,17 s. Se observaron 34 868, 402 040 528 y 700 707 980 llamadas a `contar` a longitud 74. Se compararon los [conjuntos normalizados](../proofs/reflexion.md#la-cuenta-finita) y se repitieron los controles de 7 y 10 en los dos programas. El proyecto completo compiló en 21 tareas. En la copia limpia se compiló solo lo necesario para la nota, ocho tareas.

El núcleo por defecto aceptó la exportación de `Erdos160.Par`. `con-ron --verified --jobs=1` aceptó 1902 declaraciones. Los únicos axiomas indicados por `#print axioms` fueron `propext`, `Classical.choice` y `Quot.sound`. No se ha hecho la comparación de Palomar.

El paquete final añade el README, LaTeX y PDF a los catorce archivos de verificación, comparados byte a byte. Se inspeccionaron las cuatro páginas renderizadas. Las 36 cadenas impresas coinciden con los datos verificados y se recalcularon los recuentos de las páginas 1 y 4. Huellas SHA-256 de esta copia local.

| Archivo | Huella |
|---|---|
| `paper/output/reflection.zip` | `251a6b144fd92741b68c8a666d2feaaee227735db47fe7333a162bbd9a366b6e` |
| `paper/output/pdf/reflection.pdf` | `3ede894809579791f2e70bbeddba25ef99bc4f895765873094911afbcdcd1246` |

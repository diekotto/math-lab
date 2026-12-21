# Comprobación de las posiciones solitarias

20 de diciembre de 2026 · [Argumento y ejemplos](../proofs/solitarias.md) · [Reproducción](../experiments/README.md#un-color-solitario-en-cualquier-lugar-del-tramo-de-53)

## Las siete posiciones de H71

Al rellenar un hueco con el color 6 hay que restituir todas las filas que lo tocan. Las otras tres cifras no pueden ser iguales. Las filas restantes siguen siendo válidas por el cálculo del catálogo de huecos.

Partimos de los ficheros ya comprobados en [H36](2026-12-20-ausencias.md) y [H39](2026-12-20-fronteras.md), con las huellas SHA-256 de [ausencias.py](../experiments/ausencias.py) y [fronteras.py](../experiments/fronteras.py). Al terminar las ampliaciones por niveles se comparó la unión de todos los niveles con la calculada añadiendo primero todas las cifras por la izquierda y después las de la derecha. Se pueden usar los siete colores en ambos lados. La comprobación de las ampliaciones tardó 13,94 s con los ficheros previos.

| Longitud del tramo | Aparición única | Listas tras la reposición | Máxima longitud total | Clases al máximo |
|---:|---:|---:|---:|---:|
| 54 | 30 | 15 189 | 64 | 3 |
| 54 | 36 | 10 168 | 65 | 3 |
| 54 | 42 | 824 | 61 | 2 |
| 54 | 46 | 140 | 60 | 6 |
| 54 | 48 | 45 | 59 | 1 |
| 54 | 54 | 61 | 58 | 1 |
| 51 | 50 | 19 930 | 60 | 6 |

Las posiciones iniciales se cuentan desde 1 y los tramos se pueden invertir. Las seis entradas de longitud 54 cubren posiciones concretas. Para la afirmación sobre un tramo arbitrario de 53 se necesita el cálculo siguiente.

## Control de la enumeración en 53

En un tramo de nueve posiciones y cuatro colores se probaron por fuerza bruta siete plantillas del [control](../experiments/dos-marcas.py). En tres de ellas la marca se elige entre varios lugares o en uno solo sin que esté fijada todavía. En cuatro hay una posición fija y una adicional por elegir. Los dos métodos coinciden con la referencia, incluidas todas las particiones y sus multiplicidades tras normalizar.

Se ensayaron también 128 bloques de once en tres desplazamientos. Se compararon las listas de ambos recorridos por bloque. Durante el recuento completo el [primero](../experiments/desigualdades.cpp) impone desigualdades entre las posiciones que quedan libres después de igualar dos. El [segundo](../experiments/auditar.cpp) comprueba por los extremos qué colores están aún disponibles en cada posición. Ambos consideran el 6 distinto de los demás colores aún sin usar. Esto es esencial porque los seis ordinarios se pueden permutar entre sí y el 6 tiene dominios y frecuencia diferentes.

Cada lista tiene exactamente un 6 y este está en 27 a 53. Todas las palabras se renombraron por primer uso de los otros seis colores, se ordenaron y se comprobó que no había duplicados. Para el segundo recorrido se verificaron además las 82 101 entradas iniciales por enumeración directa con el otro programa, partiendo de once lugares libres.

| Cálculo | Posiciones iniciales | Nodos | Salidas | Segundos de reloj |
|---|---|---:|---:|---:|
| Desigualdades | 13 a 23 | 15 199 745 916 | 1 195 625 | 926,81 |
| Extremos | 14 a 24 | 32 310 805 085 | 1 195 625 | 1331,45 |

Se compararon los ficheros completos byte por byte, con LF después de cada lista. Su SHA-256 es `751d6abf6a2cc05209e2a0e41a6585fd0e00d73fb68f9c5e800d4879108ac67e`.

## Control de las extensiones

En la posición 36 del tramo se recuperaron exactamente las 57 682 listas de [la búsqueda con esa posición fija](../proofs/marca.md). Huella SHA-256 `d945e8fef5534ff3a42194262757e51abefde5fb020888bfc6150b2db52831c2`. Se comprobaron los mínimos de los seis colores restantes y la cuenta de las marcas centrales que coinciden con su inversa. Se compararon las 27 frecuencias por posición y las 14 cantidades por longitud con las tablas del argumento. Se contrastaron directamente las dos listas que alcanzan un mínimo de cuatro y las cuatro de longitud 65 con sus diez tramos indicados.

- [Python](../experiments/marca.py) prueba ambos extremos en cada nivel y elimina duplicados. Si las tres cifras anteriores de una progresión son iguales, no hay forma de completarla. Si hay dos colores se prohíben ambos. Si ya hay tres no se restringe la cuarta cifra.
- [C++](../experiments/recortes.cpp) vuelve a comprobar todas las listas de entrada, tabula los siete costes posibles con máscaras de colores y suma únicamente las contribuciones de las filas que terminan en la nueva posición. Usa un orden distinto. Primero se permiten ampliaciones a la izquierda y al empezar a crecer a la derecha ya solo se puede añadir a la derecha. Como todo intervalo intermedio de una coloración válida es válido, basta este orden.

El contraste final con `liberar 53` duró 134,14 s de reloj. En las 1 195 625 entradas se comprobaron las 442 filas de cada una. Se obtuvieron 1 141 332 clases iniciales. C++ visitó 6 462 259 nodos para el objetivo 65 y los mismos para 66. En 65 hubo diez hojas que representan cuatro clases. Se cotejaron las palabras de las cuatro clases con las de Python y las de Lean. Para 66 no quedó ninguna hoja.

## Auditoría formal

La [formalización](../lean/Erdos160/Solitarias.lean) se incluyó en la raíz y se completaron las 91 tareas del proyecto. Las seis inspecciones de axiomas solo emplean `propext`, `Classical.choice` y `Quot.sound`. Los controles positivos y la inexistencia de ampliaciones inmediatas de las cuatro listas no dependen de la enumeración. La existencia de una marca única en un intervalo de longitud 65 solo implica la pertenencia al catálogo bajo la premisa `Catalogo`, comprobada fuera de Lean. La primera versión para cero apariciones usaba además la exhaustividad externa de [las listas de seis colores](2026-12-20-seis.md).

## Retirar la segunda hipótesis

21 de diciembre de 2026. La [prueba por desplazamiento del tramo](../proofs/solitarias.md#por-qué-basta-estudiar-una-aparición) permite prescindir de la segunda clasificación. Para evitar depender de la orientación se comprobaron las dos lecturas de cada ejemplo. Hay $4\cdot2\cdot13\cdot7=728$ búsquedas de un color en un tramo. `completos` garantiza que en cada una existe una posición adecuada.

**Caso extremo.** Si el color no aparece nunca, mover el tramo no basta. La prueba `aparece` lo asigna solo a la primera posición. La condición local de tres colores se conserva mediante el lema `separar`. En cualquier progresión afectada, esa posición solo puede ser la primera al usar saltos positivos. Las posiciones 13 a 65 siguen sin contener el color.

La compilación del proyecto completó 93 tareas en 5,25 s con las demás dependencias ya compiladas. Se revisaron las nueve inspecciones de axiomas en `Solitarias`, incluidas `completos`, `aparece`, `clasificacion` y `dosEn53`. Solo aparecen `propext`, `Classical.choice` y `Quot.sound`. `Catalogo` queda visible como premisa en el enunciado de las tres últimas. Los módulos de seis colores siguen proporcionando definiciones y lemas genéricos.

## Consultas de igualdad

21 de diciembre de 2026. Se planteó el problema de identificación para las ocho particiones orientadas con un tramo casi sin un color. Cada pregunta permite saber si dos cifras coinciden, sin conocer sus nombres. Las cuatro comparaciones iniciales ya constaban en `distintas`. [Un control en Python](../experiments/solitarias.py) lee las cuatro listas del código Lean, comprueba los 672 requisitos de cada lista, los dos extremos y los tramos. Luego cuenta 2080 parejas de posiciones, 37 patrones diferentes y solo 132 parejas con cuatro respuestas afirmativas. Se cotejaron las frecuencias y las 16 secuencias de respuestas con [las tablas](../proofs/solitarias.md#tres-preguntas-adaptativas-o-cuatro-fijas).

**Posibles objeciones.** Una estrategia puede terminar antes de formular tres preguntas. Para el límite inferior se pueden completar las hojas cortas con ceros. Ocho resultados no caben en dos bits y un código inyectivo de tres bits entre ocho casos los usa todos. Intercambiar el orden en una pareja no da información adicional y comparar una posición consigo misma siempre devuelve uno.

**Lean.** El módulo [Comparaciones](../lean/Erdos160/Comparaciones.lean) comprueba directamente que dos bits son insuficientes para cualquier función, la invariancia por renombrado, la estrategia adaptativa y la imposibilidad de tres preguntas fijas. El argumento formal para preguntas fijas recorre las parejas, sin depender de las frecuencias de la tabla. La compilación del proyecto completó 95 tareas en 3,44 s con las demás dependencias compiladas. Las cinco consultas de axiomas solo dan `propext`, `Classical.choice` y `Quot.sound`.

## Reproducción del paquete

21 de diciembre de 2026. Archivo local `paper/output/singletons.zip`, 25 entradas, SHA-256 `f63a2f6b1014d6bce85b7d7c1645e9acb7eeb6c2dd3be33393368f964f4d6de6`. Se cotejaron los ficheros extraídos con los originales. La raíz reducida importa únicamente Comparaciones y sus dependencias. Se comprobó el texto de las cuatro listas, las diez ventanas y los códigos de igualdad en el PDF de [la nota](../paper/singletons.tex).

La [prueba rápida](../paper/verify-singletons.sh) pasó desde la extracción sin compilaciones anteriores en 94,82 s. Incluye la reconstrucción en Python de las lecturas, controles pequeños de ambos programas, las 14 inspecciones de axiomas y la revisión de la exportación. Tanto leanchecker como con-ron en modo verificado aceptaron el resultado, con 2189 declaraciones.

Con los [comandos de la guía](../paper/singletons.md) en la misma copia limpia, pero con salidas de búsqueda nuevas, las dos enumeraciones de 53 reprodujeron las 1 195 625 listas, los recuentos de nodos de la tabla y la misma huella. Duraron 910,91 y 1309,85 s de reloj con seis trabajadores cada una. La comprobación de extensiones en Python y C++ recuperó las cuatro clases de 65 en 116,05 s. El control final comparó las cuatro con las declaradas en Lean. La comprobación manual de la reducción y la revisión de novedad siguen separadas de esta reproducción.

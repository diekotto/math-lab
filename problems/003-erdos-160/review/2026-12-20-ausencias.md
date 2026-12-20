# Revisión del hueco libre y de las cinco listas con un color solitario

20 de diciembre de 2026 · [Argumento y cantidades](../proofs/ausencias.md) · [Controlador](../experiments/ausencias.py) · [Verificación por extremos](../experiments/ausencias.mjs) · [Lean](../lean/Erdos160/Ausencias.lean)

## Cobertura de los recortes

Las posiciones $p+s$ recorren sin saltos ni solapamientos las treinta posiciones del 30 al 59. Invertir en caso necesario incluye la otra mitad. Esta unicidad solo sirve para 59. Las dos ampliaciones adicionales que se cuentan dos veces en 60 están presentes tanto desde 30 como desde 36. Los controles comparan conjuntos completos después de normalizar. Sumar las dos cantidades de 60 daría una respuesta falsa.

En el primer recorrido de los dos métodos se reutilizaron para 36 las 680 274 particiones de [53 con hueco](2026-12-20-hueco.md), ampliando solo por la derecha y manteniendo las posiciones. Para 54 se usaron las 198 particiones de [53 sin hueco](2026-12-20-seis.md) seguidas del punto. Estos dos catálogos se habían cotejado enteros con los mismos métodos. El controlador de reproducción permite generar directamente las cinco colecciones en longitud 54. Las tres colecciones nuevas se compararon byte a byte, ordenadas con salto LF tras cada entrada.

| Posición | Filas exigidas | Desigualdades | Extremos | Particiones |
|---|---:|---:|---:|---:|
| 30 | 416 | 3 092 299 335 | 6 819 652 942 | 386 527 |
| 42 | 424 | 680 451 988 | 1 767 498 086 | 4721 |
| 48 | 433 | 577 117 692 | 1 561 266 081 | 149 |

Las dos columnas centrales cuentan nodos. La enumeración con verificación de las filas tardó 956,33 s con tres trabajadores por desigualdades y 1267,29 s con dos por extremos. Los dos recorridos coincidieron en las ampliaciones de cada posición, comparando los resultados completos del crecimiento por ambos lados con los del crecimiento por la izquierda seguido por la derecha. La [lista de 59](../experiments/huecos59.txt) tiene huella SHA-256 `b6c3def94db98dbd61ba395b51edc605231c7a7294d6cee8db103924fc5c3cc9`.

## Objeciones y controles

- **¿Se pierde el hueco central al invertir?** El recorte de 30 incluye el índice 30 de 59. En el control impar de once posiciones con tres colores las referencias de diez tienen el punto en 6, 8 y 10. En el de doce lo tienen en 7 y 10. Los dos programas recuperan exactamente las 256 y 157 clases de la comparación directa sobre $11\cdot3^{10}$ y $12\cdot3^{11}$ asignaciones.
- **¿La marca siempre sirve?** Las diez listas de 60 fallan en 8, 8, 7, 4, 6, 6, 6, 3, 3 y 4 filas al reponer el punto con el color 6. Por ejemplo, en la primera la posición 28 comparte fila con 2, 15 y 41, todas de un mismo color. En las 120 ampliaciones con el punto vacío hay al menos un fallo que evita el hueco.
- **¿Los mínimos en 59 y 60 presuponen que se usan seis colores?** Las ramas prueban también asignaciones con menos nombres. El catálogo final contiene los seis en cada lista. Se contrastó el conjunto de índices admitidos leyendo las cadenas en los dos sentidos.
- **¿Puede repetirse la marca al ampliar una lista de 59?** Sí. Se probaron las 70 ampliaciones, también las diez que reutilizan el color aislado. Ninguna funciona. En las cinco originales las cantidades de filas con tres y cuatro colores fueron (414,137), (397,154), (396,155), (397,154) y (396,155).

## Parte formal

Los teoremas de [Ausencias.lean](../lean/Erdos160/Ausencias.lean) usan dos premisas externas claramente delimitadas.

- `Cubre 60 datos` dice que toda coloración de seis colores con una posición vacía en 60 se lleva a una de las diez cadenas con una inversión opcional y un renombrado. El nombre 6 se reserva para el punto. Una permutación de seis nombres se extiende a los naturales fijando todos los demás. `test` verifica los bloqueos en ambas orientaciones. `tope` excluye 61 y `minimoSiete` da el mínimo en 61 a 79 con esa premisa. `dosEn60` utiliza la misma cobertura.
- `CubreAisladas` dice que las cinco listas marcadas de 59 representan todos los casos hasta permutar e invertir. `bloqueadas` comprueba directamente que no pueden crecer con ninguno de los siete colores. `dosEn59` combina ambas premisas. `alcanza59` y la construcción de [60 con hueco](../lean/Erdos160/Hueco.lean) se verifican sin hipótesis de búsqueda.

Los dos programas de enumeración aportan evidencia externa para esas premisas. La parte de identificación de todas las clases, el mínimo por punto en 59 y 60 y las huellas no están formalizados. El argumento en Lean no depende de que se haya demostrado previamente el máximo de 53 sin hueco.

El proyecto completo compiló en 2,45 s con las dependencias en caché, sin advertencias. Los axiomas impresos pertenecen a la lista de `propext`, `Classical.choice` y `Quot.sound`. En JavaScript se contrastaron directamente las 1330 elecciones de posición y longitud de 61 a 79 con los testigos de 79 restringidos a la longitud respectiva. Pasaron las 999 780 filas supervivientes en conjunto.

**Nivel 1.** Comprobación local. La [búsqueda de antecedentes](../literature.md#longitud-con-una-posición-excepcional) no establece prioridad.

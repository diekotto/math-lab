# Revisión de las primeras 115 distancias

22 de diciembre de 2026 · Commit examinado `8e8357c` · [Proposición y prueba](../proofs/sumas.md#ampliación-hasta-115)

Un revisor interno con contexto nuevo contrastó los pesos, las 28 cargas, congruencias y coeficientes centrales, los 34 cortes y las dos nuevas cantidades, 1870 y 1017. Recuperó los cortes por eliminación de Fourier–Motzkin y comprobó los 106 perfiles por emparejamiento independiente de listas crecientes de cuatro marcas. El reparto por huecos iniciales fue 102, 3 y 1.

Reprodujo el [recorrido completo](../experiments/proyeccion.cpp) en unos 21 segundos de CPU con Apple Clang 21 y aserciones habilitadas. Escribió en un directorio temporal un segundo enumerador con la misma reducción y orden de índices. Acotó las posiciones de cada lado por $176+\lfloor1017/18\rfloor=232$, pues todos los pares con la primera marca de ese lado están incluidos en la fila de 175. Precalculó los intervalos de distancias admisibles para cada margen entre 0 y 1017. El recorrido comprobó las veinte marcas por sumas. Los conjuntos de 65745 configuraciones coincidieron al compararlos completos. El segundo enumerador sirvió de control adicional y no interviene en la prueba.

## Control del centro por sumas

Se conservan la emisión opcional de las configuraciones en C++ y un [verificador en Python](../experiments/centro.py). Dadas las veinte marcas $P$, se comprueban sus 210 sumas con repetición. Para cada posición central libre $x$ se construye $T_x=\{2x\}\cup\{x+p:p\in P\}$. Se descartan las que chocan con $P+P$. Dos posiciones $x,y$ son compatibles si $T_x,T_y$ son disjuntos y $x+y$ no pertenece a $T_x\cup T_y\cup(P+P)$. Es necesario que las nueve posiciones añadidas sean compatibles dos a dos. Las colisiones que requieren tres o cuatro nuevas posiciones pueden ignorarse.

El máximo se calcula eligiendo cada vez el mayor índice de un posible conjunto de vértices mutuamente compatibles y restringiendo a sus vecinos anteriores. El número de candidatos que quedan basta como cota para descartar una alternativa. Con Python 3.15.3, desde la carpeta 005,

~~~bash
set -euo pipefail
directorio="$(mktemp -d)"
c++ -std=c++20 -O3 -Wall -Wextra -Werror -pedantic -DEMITIR_CENTROS \
    experiments/proyeccion.cpp -o "$directorio/proyeccion"
"$directorio/proyeccion" 2>"$directorio/puntos.txt"
python3 -B experiments/centro.py < "$directorio/puntos.txt"
~~~

| Máximo de marcas compatibles dos a dos | Configuraciones |
|---|---|
| 0 | 103 |
| 1 | 11022 |
| 2 | 46454 |
| 3 | 8100 |
| 4 | 66 |

La huella SHA-256 tras ordenar numéricamente cada tupla y luego las tuplas en orden lexicográfico numérico es `aabf5f71d8829f117ea7de0d4d8e561698468726ab41a029d662267d7ba7629e`. Se separan enteros por un espacio y se termina cada línea con LF. La huella solo identifica las listas. El contenido se comprueba por la enumeración y los dos análisis del centro.

No quedaron objeciones sobre la orientación, los redondeos, la ausencia o la cobertura. La revisión interna no amplía la [formalización en Lean hasta 99](2026-12-21-proyeccion.md), no acredita novedad y no prueba que exista o sea imposible una regla de diámetro 587.

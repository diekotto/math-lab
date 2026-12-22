# Borradores para revisión humana

## Separación de los fallos de paso tres

[Manuscrito en inglés](spacing.tex) · [Antecedentes](../literature.md#varias-escalas) · [Pruebas por escalas](../proofs/escalas.md) · [Versión entera](../proofs/bloques.md) · [Cálculo para cuatro fallos](../proofs/cuatro.md) · [Cálculo para cinco fallos](../proofs/cinco.md) · [Revisión del texto](../review/2026-12-22-manuscrito.md)

El teorema 1 estudia en qué tamaños puede haber muchos fallos cerca del último. El teorema 4 cuenta a la vez los incrementos de la función extremal en todos los intervalos con un mismo final. El 5 precisa las proporciones de tamaños que deben dar intervalos dispersos. Las secciones 11 a 13 exhiben ejemplos con distancias repetidas que impiden mejorar los coeficientes principales con la sola restricción acumulada. No dan conjuntos de Sidon. El teorema 8 prueba las separaciones 12, 35 y 71 desde $N=1$. El teorema 9 añade la separación 122 para cinco fallos. En la igualdad hay una única pareja de extremos y cualquier fallo anterior dista al menos 134 del primero de los cinco.

La sección 3 contiene las desigualdades finitas para las que se dispone de una [prueba formal](../lean/Erdos155.lean). Lean 4.37.1 cubre también las separaciones 12 y 35. El control de 71 es una enumeración con dos recorridos en el laboratorio y una versión autónoma en la sección 15. La sección 18 contiene el recorrido con los dos diámetros libres para 122. La [revisión de la ampliación](../review/2026-12-22-cinco.md) incluye otro recorrido por prefijos y las 872 posibilidades de los recortes en la igualdad. Los resultados analíticos no necesitan la enumeración. El [informe de verificación](../review/2026-12-22-bloques.md) distingue los enunciados comprobados por Lean de sus consecuencias asintóticas.

## Una cota de cardinalidad para conjuntos de Sidon finitos

[Manuscrito en inglés](sidon.tex) · [Antecedentes](../literature.md#energía-de-las-reglas) · [Segunda prueba en español](../proofs/traslaciones.md) · [Inversión](../proofs/incrementos.md) · [Primera vía](../proofs/energia.md)

El teorema 1 acota el diámetro medio de reglas que comparten un límite de multiplicidad. El corolario 2 identifica qué distribución tendrían que tener las marcas de los extremos en el límite de igualdad. El corolario 3 da una cota para $F$ con error aditivo que tiende a cero y otra para sus incrementos. El corolario 4 la aplica al espaciado de los fallos de paso tres de Erdős 155. El [teorema 5 y el corolario 6](../proofs/efectiva.md) dan una alternativa efectiva con término $1/5$ en lugar de $4/9$ desde $2^{22}$. Se conservan las [observaciones sobre la primera parte](../review/2026-12-21-manuscrito.md) y la [revisión de la prueba efectiva](../review/2026-12-21-efectiva.md). Sigue abierta la posibilidad de infinitos fallos aislados.

La prueba es analítica. No depende de los óptimos publicados, los programas de búsqueda, Lean ni una tabla de valores precalculados. El manuscrito incluye el argumento para el perfil de Cintioli y sus identidades de traslación. Revisar especialmente el signo en la convolución de la sección 6, las constantes uniformes en familias y el cambio de variable de la sección 8.

## Reproducción

Desde este directorio, con Tectonic 0.17.0 y sus paquetes ya en caché, más las utilidades de Poppler para inspeccionar el PDF.

```bash
set -euo pipefail
mkdir -p output/pdf
for nombre in sidon spacing; do
    tectonic --only-cached --keep-logs --outdir output/pdf "$nombre.tex"
    pdfinfo "output/pdf/$nombre.pdf"
    pdftoppm -scale-to 1100 -png "output/pdf/$nombre.pdf" "output/pdf/$nombre"
done
```

En una instalación sin caché hay que obtener primero los paquetes de TeX. Cada fuente es autónomo e incluye la bibliografía. Se ha repetido la compilación local con cada uno por separado y se han inspeccionado las trece y diecinueve páginas, respectivamente. Los PDF se generan localmente. Para reproducir los cálculos de las secciones 14 a 18 del artículo de separación con Apple Clang 21 o un compilador compatible se puede extraer el código directamente del fuente.

```bash
set -euo pipefail
mkdir -p output
for seccion in 15 18; do
    tabla="output/tabla$seccion"
    sed -n "/^\\\\parttitle{$seccion\\./,/^\\\\newpage/p" spacing.tex |
        sed -n '/^\\begin{verbatim}/,/^\\end{verbatim}/p' | sed '1d;$d' > "$tabla.cpp"
    c++ -mcpu=native -std=c++20 -O3 -Wall -Wextra -Werror -pedantic "$tabla.cpp" -o "$tabla"
    "$tabla" > "$tabla.txt"
    cat "$tabla.txt"
done
```

La sección 15 devuelve 2, 11 y 13 líneas con primer valor 4, 6 y 8 respectivamente. El segundo valor es siempre 14, 37 o 73 según el grupo. El tercero tiene mínimo 17 en el grupo de seis. En el de ocho, las tres líneas que acaban en 73 dan los siete valores de la sección 15. Para contrastar hay [dos recorridos y verificación de los repartos](../proofs/cuatro.md#comprobación-finita).

La sección 18 devuelve tres líneas de veinte enteros. Cada línea da las dos listas de diez marcas, ordenadas por separado. Sus vectores de máximos de recortes son los de la sección 17, en otro orden. Para auditar las [tres parejas](../proofs/cinco.md#ampliación-y-clasificación-de-la-igualdad) se puede ejecutar desde aquí `python3 -B ../experiments/repartos_cinco.py < output/tabla18.txt`. El programa de la sección 18 es el cálculo más largo. En esta máquina tarda del orden de un cuarto de hora con un solo proceso. En sistemas distintos se puede omitir `-mcpu=native`.

## Responsabilidad editorial

La dirección y la elección del problema fueron humanas. Codex desarrolló las pruebas, redactó los manuscritos y realizó las comprobaciones internas con asistencia de modelos de OpenAI. Los documentos no asignan autoría. Quedan pendientes la lectura y defensa humanas, el contraste de prioridad y cualquier decisión sobre autoría, licencia o canal de difusión. No se ha enviado ni publicado.

# Even squares in dense square-free subgraphs of the nine-cube

**Versión interna del 19 de diciembre de 2026.** El [manuscrito](nine-cube.tex) demuestra restricciones para cualquier mejora de 1532. Se necesitan al menos 40 cuadrados pares, ocho cambios desde cualquier grafo impar, seis direcciones implicadas en ellos y 448 vértices de grado seis. Los cuadrados pares han de dejar contribución neta en cada clase de paridad. Con 1534 se descarta el grado nueve. Si los cuadrados vacíos no exceden a los de dos lados opuestos, hacen falta siete direcciones con 1533 y ocho con 1534. En cada dirección mínima, alguna cara de 682 necesita al menos 22 cuadrados pares o una de 681 necesita al menos 17. Además, toda familia de cuadrados a distancia mutua tres o mayor deja algún cuadrado par sin tocar. También clasifica los grados de los óptimos impares y los dos niveles siguientes, 1531 y 1530. La existencia de 1533 en general sigue abierta. No se ha enviado el trabajo. La autoría, la revisión de las pruebas por una persona y la decisión de publicación quedan pendientes.

## Reproducción

Desde el directorio que contiene `paper/`, `lean/` y `experiments/`, con Python 3.10 o posterior, C++20, Lean 4.37.1 y Tectonic 0.17. Las verificaciones no requieren reanudar el barrido. En el ZIP se incluyen los enteros para que se puedan comprobar sin buscarlos. En una copia de Git que aún no los tenga, el mismo control los genera y comprueba.

```sh
set -eu
python3 -B paper/check.py
python3 -B paper/levels.py
python3 -B paper/third.py
python3 -B paper/forty.py
python3 -B paper/pairs.py
python3 -B paper/extensions.py
python3 -B paper/central.py
python3 -B paper/four.py
python3 -B paper/balance.py
python3 -B paper/stars.py
python3 -B paper/projection.py
python3 -B paper/wedge.py
python3 -B paper/fixed.py
directorio=$(mktemp -d)
c++ -O3 -std=c++20 -Wall -Wextra -pedantic paper/square.cpp -o "$directorio/square"
"$directorio/square"
python3 -B paper/square.py
python3 -B experiments/contraste_caras.py
python3 -B experiments/contraste_169.py
python3 -B experiments/contraste_treinta_y_dos.py
python3 -B experiments/contraste_grados.py
python3 -B experiments/contraste_direcciones.py
if test -f paper/cinco.txt; then
  python3 -B experiments/contraste_cinco.py --leer paper/cinco.txt
else
  python3 -B experiments/contraste_cinco.py --guardar paper/cinco.txt
fi
(cd lean && lake build)
(cd paper && tectonic --keep-logs nine-cube.tex)
```

- [check.py](check.py) lee el entero hexadecimal directamente del LaTeX. Comprueba los extremos y las 1532 aristas distintas, los 4608 cuadrados, los recuentos por dirección y los ciclos de seis en las [dos listas de Bil812](../experiments/bil812/) y el nuevo testigo. Debe devolver 7736, 7708 y 7726 ciclos, respectivamente.
- [levels.py](levels.py) comprueba las cuentas del lema módulo tres y las 84 inversiones que dan 1531 a partir de seis ejemplos. [pairs.py](pairs.py) reconstruye las seis listas, comprueba los ciclos de seis y certifica qué extensiones se pueden hacer conservando dos direcciones. El máximo observado es de 173 rondas.
- [Tercer nivel](third.py) incluye cuatro ejemplos de 1530 y comprueba las extensiones a partir de tres caras de 682 por los vectores módulo tres. [Cuarenta cuadrados](forty.py) verifica las tablas de emparejamientos, la geometría local y las dos restricciones sobre hojas en 84 ejemplos de 1531.
- [Extensiones](extensions.py) reconstruye los seis ejemplos desde cada una de sus diez caras de 682 y verifica la unicidad de puentes en sus 54 cortes. [El caso central](central.py) descarta trece torneos de la prueba de unicidad para todos los óptimos impares.
- [Caras](../experiments/contraste_caras.py) genera cuatro caras de 682 con doce o catorce cuadrados pares. [La tabla de los caminos](../experiments/contraste_169.py) y [Puentes.lean](../lean/Hipercubo/Puentes.lean) comprueban por separado las desigualdades locales que acotan los pesos dos. Lean usa cinco de los ocho bits, con la reducción explicada en el texto.
- [Cuatro cambios](four.py) verifica las 28 clases locales hasta veinte cuadrados pares en las caras de 682. Incluye una cara con 18 cuadrados de lados adyacentes y dos de lados opuestos.
- [Cuadrados separados](square.cpp) calcula las dos tablas de la prueba de las capas. Tras las restricciones iniciales se consideran 24 321 referencias locales. [Comprobación de las identidades](square.py) en las 55 296 posiciones de doce grafos.
- [Contribuciones](balance.py) contrasta el recuento en los cuadrados, comprueba los vecinos únicos en dimensiones hasta cinco y reproduce el ejemplo de 1528 con 320 cuadrados pares. [Estrellas](stars.py) incluye el ejemplo de radio dos y los controles del argumento de grado nueve.
- [Proyecciones](projection.py) contrasta los soportes binarios y las sumas por corte. [La matriz antisimétrica](wedge.py) descarta dos extremos libres, una columna adicional, siete marcas y el extremo siete. Con el extremo cero quedan once parejas tratadas en el texto.
- [Simetrías](fixed.py) contrasta las órbitas de aristas y los vértices fijos de las involuciones con puntos fijos y del giro de siete coordenadas.
- [Correcciones](../experiments/contraste_treinta_y_dos.py), [grados](../experiments/contraste_grados.py) y [cuatro direcciones](../experiments/contraste_direcciones.py) contrastan las tablas y cuentas auxiliares de tres argumentos matemáticos.
- [Cinco direcciones](../experiments/contraste_cinco.py) compila el [enumerador](../experiments/patrones_cinco.cpp) y comprueba los 4759 certificados con enteros. El mínimo del paquete es 735 952, estrictamente mayor que 600 000. Para rehacer la búsqueda de coeficientes ejecutar `python3 -B experiments/contraste_cinco.py`. La búsqueda usa coma flotante para proponer enteros y puede variar según la plataforma. Basta que todos los certificados sean aceptados. La prueba requiere también la cobertura de la enumeración.
- [Giro.lean](../lean/Hipercubo/Giro.lean) comprueba el cierre aritmético del giro bajo sus desigualdades combinatorias. [Grados.lean](../lean/Hipercubo/Grados.lean) comprueba las tablas reducidas y la conclusión aritmética de la cota de grados. El proyecto incluye, por separado, la comprobación de la primera lista de Bil812. Las pruebas combinatorias completas están en el manuscrito. El argumento del corte mínimo, los dos perfiles de 1534, la cota de desequilibrio, las secciones de cinco direcciones, de proyecciones y del giro y el primer apéndice usan la cota externa de 682 de Zhou y colaboradores.
- Tectonic produce `paper/nine-cube.pdf`. La primera compilación puede descargar paquetes. El cierre aritmético y los ejemplos se pueden comprobar sin compilar el PDF.

El paquete para revisión se genera tras ejecutar los controles, desde el mismo directorio en Bash o Zsh. Se excluyen intencionadamente la carta y los resultados de exploración.

```sh
zip -q -X -FS paper/nine-cube.zip paper/{nine-cube.tex,corrections.tex,third.tex,facets.tex,separated.tex,local.tex,projection.tex,fixed.tex,uniqueness.tex,nine-cube.pdf,check.py,levels.py,third.py,forty.py,pairs.py,central.py,extensions.py,four.py,balance.py,stars.py,projection.py,wedge.py,fixed.py,square.cpp,square.py,README.md,cinco.txt} \
  experiments/bil812/{LICENSE,edges_q9_1532.txt,q9b_spin_6.txt} experiments/testigo_dieciseis.txt \
  experiments/{mitades,desplazamientos,contraste_cuadrados_impares,contraste_caras,contraste_169}.py \
  experiments/contraste_{treinta_y_dos,grados,direcciones,cinco}.py experiments/{patrones,coeficientes}_cinco.cpp \
  lean/{lean-toolchain,lakefile.toml,lake-manifest.json,Hipercubo.lean} lean/Hipercubo/*.lean
```

## Antes de entregar a la revista

Propuesta provisional, [Algebraic Combinatorics](https://alco.centre-mersenne.org/). El uso de matrices de signos y simetrías de grafos encaja con su línea. Dos precedentes metodológicos son [Normal covers of 2-arc-transitive graphs of prime-power order](https://alco.centre-mersenne.org/articles/10.5802/alco.415/) y [Binomial Cayley graphs and applications to dynamics on finite spaces](https://alco.centre-mersenne.org/articles/10.5802/alco.361/). El principal riesgo editorial es que estudiamos una dimensión fija y el máximo exacto sigue abierto.

1. Repetir la búsqueda de antecedentes por enunciado exacto y revisar cada argumento, cita y ejemplo. Confirmar las personas responsables, sus datos y el uso de IA declarado. La [política editorial](https://alco.centre-mersenne.org/page/journal-policy_en/) exige comprobación humana de las pruebas y declarar la intervención de IA. Admite preprints y publicación abierta sin cargos, con licencia CC BY 4.0.
2. Actualizar la nota de borrador, incorporar la autoría confirmada y revisar la carta `cover-letter.md` en el repositorio. Reproducir la versión definitiva en limpio. Preparar una ubicación citable de los materiales si se autoriza su publicación. No se localizó un requisito de depósito de datos por separado.
3. Con autorización expresa, seguir las [instrucciones de envío](https://alco.centre-mersenne.org/ojs/about/submissions). PDF único, clase `amsart` recomendada. La clase propia y la bibliografía en BibTeX serán necesarias si se acepta. No enviar simultáneamente a otra revista.

Fuentes editoriales consultadas el 19 de diciembre de 2026. Confirmar la versión vigente antes de enviar.

# Odd facets and symmetries of square-free subgraphs of the nine-cube

**Versión interna del 19 de diciembre de 2026.** El [manuscrito](nine-cube.tex) demuestra tres restricciones para mejorar 1532. La existencia de 1533 sin hipótesis sigue abierta. No se ha enviado el trabajo. La autoría, la revisión de las pruebas por una persona y la decisión de publicación quedan pendientes.

## Reproducción

Desde el directorio que contiene `paper/`, `lean/` y `experiments/`, con Python 3.10 o posterior, Lean 4.37.1 y Tectonic 0.17. Las verificaciones no requieren reanudar ninguna búsqueda.

```sh
python3 -B paper/check.py
(cd lean && lake build)
(cd paper && tectonic --keep-logs nine-cube.tex)
```

- [check.py](check.py) lee el entero hexadecimal directamente del LaTeX. Comprueba los extremos y las 1532 aristas distintas, los 4608 cuadrados, los recuentos por dirección y los ciclos de seis en las [dos listas de Bil812](../experiments/bil812/) y el nuevo testigo. Debe devolver 7736, 7708 y 7726 ciclos, respectivamente. Fijar el menor vértice de cada ciclo y los dos vecinos que usa lo cuenta una vez. La ausencia de cuadrados garantiza que los vértices intermedios sean distintos.
- [Giro.lean](../lean/Hipercubo/Giro.lean) demuestra `Hipercubo.Giro.cota`. Supone las desigualdades combinatorias y concluye que hay a lo sumo 1532 aristas. Las variables `r,s` representan el doble de las dos cantidades ρ. El factor seis en `arboles` elimina los denominadores. Solo depende de `propext`, `Classical.choice` y `Quot.sound`. La prueba de grafos sigue en el manuscrito. El proyecto incluye, por separado, la comprobación de la primera lista de Bil812.
- Tectonic produce `paper/nine-cube.pdf`. La primera compilación puede descargar paquetes. El cierre aritmético y los ejemplos se pueden comprobar sin compilar el PDF.

El paquete para revisión se genera tras compilar, desde el mismo directorio. Se excluyen intencionadamente la carta y los resultados de exploración.

```sh
zip -q -X paper/nine-cube.zip paper/{nine-cube.tex,nine-cube.pdf,check.py,README.md} \
  experiments/bil812/{LICENSE,edges_q9_1532.txt,q9b_spin_6.txt} \
  lean/{lean-toolchain,lakefile.toml,lake-manifest.json,Hipercubo.lean} lean/Hipercubo/*.lean
```

## Antes de entregar a la revista

Propuesta provisional, [Algebraic Combinatorics](https://alco.centre-mersenne.org/). El uso de matrices de signos y simetrías de grafos encaja con su línea. Dos precedentes metodológicos son [Normal covers of 2-arc-transitive graphs of prime-power order](https://alco.centre-mersenne.org/articles/10.5802/alco.415/) y [Binomial Cayley graphs and applications to dynamics on finite spaces](https://alco.centre-mersenne.org/articles/10.5802/alco.361/). El principal riesgo editorial es que solo acotamos familias en una dimensión fija.

1. Repetir la búsqueda de antecedentes por enunciado exacto y revisar cada argumento, cita y ejemplo. Confirmar las personas responsables, sus datos y el uso de IA declarado. La [política editorial](https://alco.centre-mersenne.org/page/journal-policy_en/) exige comprobación humana de las pruebas y declarar la intervención de IA. Admite preprints y publicación abierta sin cargos, con licencia CC BY 4.0.
2. Actualizar la nota de borrador, incorporar la autoría confirmada y revisar la carta `cover-letter.md` en el repositorio. Reproducir la versión definitiva en limpio. Preparar una ubicación citable de los materiales si se autoriza su publicación. No se localizó un requisito de depósito de datos por separado.
3. Con autorización expresa, seguir las [instrucciones de envío](https://alco.centre-mersenne.org/ojs/about/submissions). PDF único, clase `amsart` recomendada. La clase propia y la bibliografía en BibTeX serán necesarias si se acepta. No enviar simultáneamente a otra revista.

Fuentes editoriales consultadas el 19 de diciembre de 2026. Confirmar la versión vigente antes de enviar.

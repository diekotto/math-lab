# A394109 · Comprobación de los términos 11 y 12

Nota interna de reproducción · 18 de diciembre de 2026 · Sin envío

El objetivo de bronce es que [A394109](https://oeis.org/A394109) incorpore **a(11) = 165**. También se puede justificar **a(12) = 192** en la misma edición. La revisión 5 empieza en n = 1 y termina en a(10) = 138. El primer término que queda abierto en nuestros cálculos es a(13).

## Qué se cuenta

En cada celda hay un ciclo N–E–S–O–N. E se une a O de la celda de la derecha y S a N de la celda de abajo. Ambas coordenadas se toman módulo n. Cada uno de los 4n² vértices debe tener un vecino marcado, incluso si él mismo está marcado. Son las definiciones de [red cuadrada truncada](https://mathworld.wolfram.com/TruncatedSquareLatticeGraph.html) y [dominación total](https://mathworld.wolfram.com/TotalDominationNumber.html) enlazadas desde la ficha.

## Dos construcciones y dos formas de demostrar el mínimo

La celda (i, j) usa la entrada (i + j) módulo n de su banda, contando desde cero.

```text
11    NE E O SO S N NE E O SO S
12    NE E O SO S N NE E O SO S N
```

En NE y SO las dos marcas vecinas cubren el cuadrado. En E u O la marca cubre N y S, y las entradas anterior y siguiente contienen E y O, respectivamente. En S o N cubre E y O, y las entradas anterior y siguiente contienen S y N. Esto vale también al leer cada banda de forma circular.

**11 × 11.** Hay 15 marcas por fila. Si existiera una solución con 164 marcas o menos, el [lema de intercambio](../proofs/once.md#por-qué-basta-excluir-164-sin-parejas-dobles) eliminaría las parejas dobles sin aumentar el número de marcas. Si quedaran menos de 164, se podrían añadir marcas en parejas vacías distintas hasta llegar a 164. De las 242 parejas quedarían 78 vacías. La [enumeración](../proofs/once.md#enumeración-finita) agota los perfiles posibles y comprueba todas las posiciones compatibles. Al cerrar el toro se deben recuperar los dos conjuntos iniciales de columnas. Ninguno de los 247 perfiles normalizados lo permite.

**12 × 12.** Hay 16 marcas por fila, en total 192. El tablero tiene 576 vértices y cada marca cubre tres. Hacen falta al menos 576/3 = 192 marcas. La banda alcanza esa cota, así que para este término basta el argumento a mano.

## Reproducción local

Desde `problems/001-octogonos/`, con Python 3.15.3 y solo la biblioteca estándar, ejecutar la [prueba finita de 11](../experiments/once.py).

```bash
python3 -IB experiments/once.py
```

Salida esperada tras una ejecución completa.

```text
165 marcas cubren los 484 vértices
247 perfiles excluidos. Mínimo: 165
```

Para comprobar ambas bandas de forma independiente, este recorrido cuenta los vecinos marcados de cada vértice, incluidos los de las esquinas.

```python
from collections import Counter

for n, banda in [(11, "NE E O SO S N NE E O SO S"),
                 (12, "NE E O SO S N NE E O SO S N")]:
    fila = banda.split()
    cobertura = Counter()
    for i in range(n):
        for j in range(n):
            celda = fila[(i + j) % n]
            for d, (di, dj) in enumerate([(-1, 0), (0, 1), (1, 0), (0, -1)]):
                vecino = fila[((i + di) % n + (j + dj) % n) % n]
                interiores = "EO" if d % 2 == 0 else "NS"
                cobertura[sum(x in celda for x in interiores) + ("SONE"[d] in vecino)] += 1
    print(n, n * sum(map(len, fila)), sorted(cobertura.items()))
```

| n | Marcas | Con un vecino marcado | Con dos | Sin cubrir |
|---|---:|---:|---:|---:|
| 11 | 165 | 473 | 11 | 0 |
| 12 | 192 | 576 | 0 | 0 |

Con el [entorno del proyecto](../README.md#entorno), se pueden contrastar los perfiles con CP-SAT y repetir la exclusión sin aprovechar simetrías.

```bash
.venv/bin/python -B experiments/contraste_once.py
.venv/bin/python -B experiments/sin_simetria.py
```

El primer programa debe excluir los mismos 247 perfiles y el segundo los 1815 sin normalizar. Ambos aceptan el perfil de 165 como control. Comparten la reducción matemática. La [auditoría del modelo directo](2026-12-17-tercera-revision.md) contrasta el mínimo sin esa reducción. No se ha formalizado la prueba en Lean.

## Antes de editar la ficha

- [x] 2026-12-18 · Comprobar la [revisión 5](https://oeis.org/history?seq=A394109) y la [página de borradores](https://oeis.org/draft/A394109). Sin cambios pendientes en la consulta pública.
- [x] 2026-12-18 · Reproducir la construcción y la exclusión de 164. Comprobar el segundo término por cobertura y recuento.
- [ ] Revisión del autor humano. Comprobar personalmente los términos que se vayan a proponer y poder explicar el método, el uso de IA y sus límites.
- [ ] Con la sesión del autor iniciada, volver a consultar la ficha y los borradores. Si siguen faltando ambos términos, valorar añadir 165 y 192 al final de Data y atribuir la ampliación en Extensions. Conservar el resto de la ficha. Las [normas de OEIS](../literature.md#comprobación-editorial-del-18-de-diciembre-de-2026) se aplican también a las ediciones.
- [ ] Obtener autorización expresa antes de enviar. Registrar el enlace y la fecha de la propuesta. Solo marcar el bronce al comprobar la revisión pública aprobada que contenga a(11) = 165.

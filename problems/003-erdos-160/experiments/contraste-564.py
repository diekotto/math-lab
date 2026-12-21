"""Contraste independiente de la nota de subconjuntos (564 filas, 36 obligatorias, 79 omisiones).

No comparte código con ternas.mjs ni revisar-ternas.py. Además busca con un
voraz un conjunto de filas que corte todos los fallos del certificado: su
tamaño limita lo que este catálogo de listas puede llegar a garantizar.
"""

import json
import re
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).parent
N = 79
FILAS = [(a, d) for d in range(1, 27) for a in range(1, N - 3*d + 1)]
assert len(FILAS) == 1001


def fallos(w, n=N):
    assert len(w) == n and set(w) <= set('0123456'), w
    return frozenset((a, d) for d in range(1, (n - 1)//3 + 1) for a in range(1, n - 3*d + 1)
                     if len({w[a - 1 + j*d] for j in range(4)}) < 3)


# 564: demanda total frente a carga máxima, con las dos lecturas de cada grupo.
carga = Counter()
demanda = 0
todos = set()
tamanos = Counter()
for linea in (AQUI/'ternas.txt').read_text().splitlines():
    peso, *palabras = linea.split()
    peso = int(peso)
    assert peso > 0 and palabras
    tamanos[len(palabras)] += 1
    for lectura in (palabras, [w[::-1] for w in palabras]):
        conjuntos = [fallos(w) for w in lectura]
        assert all(conjuntos), 'una lista sin fallos resolvería el problema'
        veces = Counter(f for c in conjuntos for f in c)
        assert max(veces.values()) <= 2
        demanda += peso * -(-len(lectura)//2)
        for f in veces:
            carga[f] += peso
        todos.update(conjuntos)
maxima = max(carga.values())
assert demanda > 564*maxima
print('grupos', dict(sorted(tamanos.items())), 'demanda', demanda, 'carga máxima', maxima,
      'garantía', (demanda - 1)//maxima)

# Límite del catálogo: un conjunto de filas que corta todos sus fallos.
pendientes = set(todos)
corte = []
while pendientes:
    fila = Counter(f for c in pendientes for f in c).most_common(1)[0][0]
    corte.append(fila)
    pendientes = {c for c in pendientes if fila not in c}
assert len(corte) > 564
print('conjuntos de fallos distintos', len(todos), 'corte voraz', len(corte))

# 36 filas obligatorias: cada una es el único fallo de una lista.
casos = json.loads((AQUI/'casos.json').read_text())
unicas = [casos[k] for k in ('casi', 'otra', 'consecutiva', 'desplazada', 'invertida',
                             'salto18', 'salto17', 'salto7')]
unicas += (AQUI/'saltos.txt').read_text().split()
solas = set()
for w in unicas:
    for lectura in (w, w[::-1]):
        f = fallos(lectura)
        assert len(f) == 1
        solas |= f
lean = (AQUI/'../lean/Erdos160/Obstruccion.lean').read_text()
bloque = lean.split('(∀ r ∈ [', 1)[1].split('], r ∈ rs)', 1)[0]
enunciado = {(int(a), int(d)) for a, d in re.findall(r'\((\d+),(\d+)\)', bloque)}
assert len(enunciado) == 36 and enunciado == solas
print('filas obligatorias', len(solas), 'pasos', sorted({d for _, d in solas}))

# 79 omisiones: todos los fallos de la lista t pasan por t.
datos = re.search(r'def filasSinPunto : List Nat :=\s*\[([\d,\s]+)\]',
                  (AQUI/'../lean/Erdos160/SinUnPunto.lean').read_text())
listas = [s.strip().zfill(N) for s in datos[1].split(',')]
assert len(listas) == 40
for t in range(1, N + 1):
    w = listas[t - 1] if t <= 40 else listas[N - t][::-1]
    assert all(t in (a, a + d, a + 2*d, a + 3*d) for a, d in fallos(w)), t
assert not fallos(casos['publicada'], 78)
print('omisiones comprobadas', N)

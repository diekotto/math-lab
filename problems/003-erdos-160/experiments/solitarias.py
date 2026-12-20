"""Reconstruir las comparaciones de las cuatro clases de 65 desde el certificado."""

import re
import sys
from collections import Counter
from itertools import combinations
from pathlib import Path

from seis import canon, valida

if not __debug__:
    raise SystemExit('Ejecutar con aserciones habilitadas.')

fuente = Path(__file__).resolve().parents[1]/'lean/Erdos160/Solitarias.lean'
listas = []
for datos, s, p in re.findall(r'\(\[([0-6,\s]+)\], (\d+), (\d+)\)', fuente.read_text()):
    w = ''.join(datos.replace(',', '').split())
    i, j = int(s), int(p)-1
    assert len(w) == 65 and valida(w) and canon(w) == w
    assert 0 <= i <= 12 and 0 <= j < 53 and w[i:i+53].count(w[i+j]) == 1
    assert all(len(set(w[t:t+53])) == 7 for t in range(13))
    assert all(not valida(v+c) for v in (w, w[::-1]) for c in '0123456')
    listas.append(w)
assert len(listas) == 4
if len(sys.argv) > 1:
    assert len(sys.argv) == 2
    assert Path(sys.argv[1]).read_text().splitlines()[-4:] == sorted(listas)

lecturas = [v for w in listas for v in (w, w[::-1])]


def codigo(w, pares):
    return ''.join('1' if w[i-1] == w[j-1] else '0' for i, j in pares)


def adaptar(w):
    a = codigo(w, [(1, 38)])
    return a + codigo(w, [(5, 65), (11, 62)] if a == '1' else [(1, 3), (4, 8)])


fijas = [(1, 38), (4, 30), (11, 62), (1, 65)]
assert [codigo(w, fijas) for w in lecturas] == '0000 1000 0010 1100 0110 1110 1111 0111'.split()
assert list(map(adaptar, lecturas)) == '000 100 010 110 011 111 101 001'.split()
patrones = Counter(''.join(codigo(w, [par]) for w in lecturas)
                   for par in combinations(range(1, 66), 2))
equilibrados = {p: n for p, n in patrones.items() if p.count('1') == 4}
assert len(patrones) == 37 and sum(patrones.values()) == 2080
assert sum(equilibrados.values()) == 132 and len(equilibrados) == 4
assert all(p[2] == p[4] for p in equilibrados)
print('Ocho lecturas distintas. Patrones equilibrados', equilibrados)

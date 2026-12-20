"""Control por extremos de los cuatro patrones de 32 y sus subprescripciones."""

from ast import literal_eval
from collections import Counter
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import re
from tempfile import TemporaryDirectory

from parejas import compilar, excluir, perfiles

fuente = Path(__file__).parents[1]/'lean/Erdos160/Marcas.lean'


def comprobar(p, w, k):
    assert len(p) == len(w) and len(w) in (78, 79) and set(w) <= set('0123456789'[:k])
    assert all(c == '0' or c == x for c, x in zip(p, w))
    for a in range(len(p)):
        for b in range(a+3, len(p), 3):
            assert len({w[a], w[(2*a+b)//3], w[(a+2*b)//3], w[b]}) >= 3


def verificar():
    src = fuente.read_text()
    base = re.search(r'def base : Nat := (\d+)', src)[1]
    nueve = re.search(r'def nueve : Nat := (\d+)', src)[1]
    comprobar(base, nueve, 9)
    otras = re.findall(r'\((\d{79}),\s+(\d{79})\)', src)
    for p, w in otras:
        comprobar(p, w, 8)
    cuatro = sorted(p.replace('0', '.') for p in [base, *(p for p, _ in otras)])
    assert sha256(''.join(p+'\n' for p in cuatro).encode()).hexdigest() == perfiles[79,16,16][1]

    def quitar(d):
        return ''.join('0' if i in d else c for i, c in enumerate(base, 1))

    puntos = {i for i, c in enumerate(base, 1) if c != '0'}
    malos = [set(d) for d in literal_eval(re.search(r'def maximas .*:=\s*(\[.*\])', src)[1])]
    buenos = []
    for ds, w in re.findall(r'\((\[[\d, ]+\]), (\d{79})\)', src):
        d = set(literal_eval(ds))
        comprobar(quitar(d), w, 8)
        buenos.append(d)
    assert len(puntos) == 32 and len(malos) == 8 and len(buenos) == 36
    assert all(d <= puntos for d in buenos + malos)
    assert all(not a <= b for a in buenos for b in malos)
    assert all(a is b or not a <= b for a in malos for b in malos)
    resto = puntos - {min(d) for d in buenos if len(d) == 1}
    assert len(resto) == 7
    recuento = Counter()
    for k in range(8):
        for ds in combinations(resto, k):
            d = set(ds)
            admite = any(t <= d for t in buenos)
            impide = any(d <= t for t in malos)
            assert admite != impide
            if impide:
                recuento[k] += 1
    assert recuento == {0: 1, 1: 7, 2: 10, 3: 1}
    assert {14, 21, 59} in malos
    print('Subprescripciones con mínimo nueve según el número de borrados', dict(recuento))
    return [quitar(d).replace('0', '.') for d in malos]


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Son necesarias las comprobaciones de Python')
    negativas = verificar()
    with TemporaryDirectory() as tmp:
        dir = Path(tmp)
        compilar(dir, 'desigualdades', '-DGRADO')
        compilar(dir, 'independiente')
        for prefijo in ['', 'contrastar-']:
            excluir(dir, prefijo, negativas, 8)

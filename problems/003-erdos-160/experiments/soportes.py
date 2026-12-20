"""Contrastar dos clasificaciones de conjuntos de un color y sus testigos de ocho."""

from itertools import combinations
from pathlib import Path
from subprocess import check_output
import sys


def filas(n):
    return [set(range(i, i+4*d, d)) for d in range(1, (n-1)//3+1) for i in range(n-3*d)]


def obtener(programa, n, k):
    salida = check_output([programa, str(n), str(k)], text=True, timeout=180).splitlines()
    assert len(set(salida)) == len(salida)
    assert all(len(s) == n and s.count('6') == k and set(s) <= {'.', '6'} for s in salida)
    return set(salida)


def verificar(programas, n, k):
    a, b = [obtener(p, n, k) for p in programas]
    assert a == b
    fs = filas(n)
    if n < 20:
        assert a == {''.join('6' if i in s else '.' for i in range(n))
                     for s in combinations(range(n), k) if all(len(f.intersection(s)) <= 2 for f in fs)}
        return
    assert {s[::-1] for s in a} == a
    assert len(a) == {78: 44, 79: 118}[n]
    for s in a:
        puntos = {i for i, c in enumerate(s) if c == '6'}
        cerrados = set(puntos)
        for f in fs:
            m = len(f & puntos)
            assert m <= 2
            if m == 2:
                cerrados.update(f)
        assert len(cerrados) == n
    assert sum(s[0] == s[-1] == '6' for s in a) == {78: 14, 79: 60}[n]
    reps = sorted(s for s in a if s < s[::-1])
    assert len(reps)*2 == len(a)
    return reps


def ocho(reps, archivo):
    palabras = Path(archivo).read_text().splitlines()
    assert len(palabras) == len(reps)
    for s, w in zip(reps, palabras):
        assert len(w) == 79 and set(w) == set('01234567')
        assert all((a == '6') == (b == '6') for a, b in zip(s, w))
        assert all(len({w[i] for i in f}) >= 3 for f in filas(79))
    print('59 realizaciones con ocho colores verificadas', file=sys.stderr)


if __name__ == '__main__':
    assert len(sys.argv) == 4
    for n, k in [(7, 3), (10, 4), (13, 5), (15, 6), (17, 7)]:
        verificar(sys.argv[1:3], n, k)
    verificar(sys.argv[1:3], 78, 17)
    clases = verificar(sys.argv[1:3], 79, 17)
    ocho(clases, sys.argv[3])
    print(*clases, sep='\n')

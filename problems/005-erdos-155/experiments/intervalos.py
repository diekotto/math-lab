"""Verificación exacta de las cotas e intervalos. Solo biblioteca estándar."""

from itertools import combinations, combinations_with_replacement
from math import comb
from pathlib import Path

if not __debug__:
    raise RuntimeError("La verificación necesita las aserciones de Python. Ejecútala sin -O.")

BASE = Path(__file__).parent


def superiores():
    for linea in (BASE / "reglas.txt").read_text().splitlines():
        datos, marcas = linea.split(":")
        n, largo = map(int, datos.split())
        a = list(map(int, marcas.split()))
        assert len(a) == n and min(a) == 0 and max(a) == largo
        assert len({x + y for x, y in combinations_with_replacement(a, 2)}) == comb(n + 1, 2)
        yield n, largo


def inferiores(informe=False):
    pesos = [linea.split() for linea in (BASE / "pesos.txt").read_text().splitlines()]
    for m in sorted({len(fila) for _, fila in pesos}):
        total = 0
        coef = [0] * m
        for w, fila in pesos:
            if len(fila) != m:
                continue
            assert int(w) > 0
            cuenta = 0
            for i, c in enumerate(fila):
                for j in range(i + 1, i + 1 + int(c, 16)):
                    assert j < m
                    coef[i] -= int(w)
                    coef[j] += int(w)
                    cuenta += 1
            total += int(w) * comb(cuenta + 1, 2)
        d = coef[-1]
        assert d > 0 and coef == [-d] + [0] * (m - 2) + [d]
        if informe:
            print(m, total, d, (total + d - 1) // d)
        yield m, (total + d - 1) // d


def refuerzo56():
    filas = [linea.split() for linea in (BASE / "pesos.txt").read_text().splitlines()]
    pesos = [(int(w), [int(x, 16) for x in fila]) for w, fila in filas if len(fila) == 56]
    assert [w for w, _ in pesos[:3]] == [488251, 100960, 92338]
    for (_, fila), izquierda in zip(pesos, [(1,), (2, 1), (3, 2, 1, 1)]):
        pares = {(i, i + j) for i, t in enumerate(izquierda) for j in range(1, t + 1)}
        assert {(i, i + j) for i, t in enumerate(fila) for j in range(1, t + 1)} == (
            pares | {(55 - j, 55 - i) for i, j in pares})
    d = sum(w * fila[0] for w, fila in pesos)
    t = sum(w * comb(sum(fila) + 1, 2) for w, fila in pesos)
    assert 2420 * d - t == 171230 < 100960 + 92338
    for a in combinations(range(2, 15), 2):
        for b in combinations(range(3, 15), 2):
            if a[0] + b[0] == 11:
                dif = {y - x for lado in [(0, 1, *a), (0, 2, *b)] for x, y in combinations(lado, 2)}
                assert len(dif) < 12


if __name__ == "__main__":
    u, l = dict(superiores()), dict(inferiores(informe=True))
    assert l[30] > u[29] + 2
    refuerzo56()
    l[56] = 2421
    libres = [(u[28] + 1, l[31] - 3)]
    libres.extend((u[m - 2] + 1, l[m] - 3) for m in l if m >= 32)
    assert all(a <= b for a, b in libres)
    assert all(b < c for (_, b), (c, _) in zip(libres, libres[1:]))
    assert sum(b - a + 1 for a, b in libres) == 569
    print(libres, sum(b - a + 1 for a, b in libres))

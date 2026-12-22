"""Verificación exacta de las cotas e intervalos. Solo biblioteca estándar."""

from itertools import combinations_with_replacement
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


if __name__ == "__main__":
    u, l = dict(superiores()), dict(inferiores(informe=True))
    assert l[30] > u[29] + 2
    libres = [(u[28] + 1, l[31] - 3)]
    libres.extend((u[m - 2] + 1, l[m] - 3) for m in l if m >= 32)
    assert all(a <= b for a, b in libres)
    assert all(b < c for (_, b), (c, _) in zip(libres, libres[1:]))
    assert sum(b - a + 1 for a, b in libres) == 568
    print(libres, sum(b - a + 1 for a, b in libres))

"""Certificado y perfiles exteriores de 29 marcas en diámetro 587."""

from itertools import combinations
from math import comb
from pathlib import Path

if not __debug__:
    raise RuntimeError("Ejecutar sin -O.")


def grupos():
    for fila in Path(__file__).with_name("pesos29.txt").read_text().splitlines():
        peso, codigo = fila.split()
        assert len(codigo) == 29
        pares = [(i, j) for i, c in enumerate(codigo) for j in range(i + 1, i + 1 + int(c, 16))]
        assert all(j < 29 for _, j in pares)
        yield int(peso), pares


def comprueba():
    pesos, filas = zip(*grupos())
    tamanos = list(map(len, filas))
    assert tamanos == [2, 6, 8, 57, 83, 108, 128, 132, 157, 175]
    mod5 = [2, 1, 1, 0, 4, 4, 3, 4, 0, 1]
    for k in range(28):
        c = [sum(i <= k < j for i, j in f) for f in filas]
        assert sum(w * v for w, v in zip(pesos, c)) == 1242
        assert c[1] % 2 == (c[0] + c[6] + c[7]) % 2 == 0
        assert sum(w * v for w, v in zip(mod5, c)) % 5 == 0

    base = [comb(n + 1, 2) for n in tamanos]
    assert 1242 * 587 - sum(w * v for w, v in zip(pesos, base)) == 2887
    minimo = [v + max(0, n + 1 - 99) for v, n in zip(base, tamanos)]
    assert 1242 * 587 - sum(w * v for w, v in zip(pesos, minimo)) == 93
    minimo[1] += 1
    minimo[7] += 1
    assert 1242 * 587 - sum(w * v for w, v in zip(pesos, minimo)) == 2
    assert sum(w * v for w, v in zip(mod5, minimo)) == 113179


def perfiles(longitud):
    margen = 1242 * longitud - 726167
    tope = 36 + margen // 74
    for u, x in combinations(range(2, tope), 2):
        a = (0, 1, u, x)
        for v in range(3, (21 + margen // 82) // 2 - u + 1):
            libre = margen - 82 * (2 * (u + v) - 21)
            for y in range(v + 1, 36 + libre // 74 - u - v - x + 1):
                b = (0, 2, v, y)
                if len({j - i for t in (a, b) for i, j in combinations(t, 2)}) == 12:
                    yield a, b, libre - 74 * (u + v + x + y - 36)


if __name__ == "__main__":
    comprueba()
    posibles = list(perfiles(587))
    assert len(posibles) == 5271
    print(len(posibles), max(posibles, key=lambda par: par[2]))

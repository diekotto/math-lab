"""Enumera por órbitas de 3 todas las reglas circulares de 28 marcas módulo 757."""

from itertools import combinations
from math import gcd
from pathlib import Path


def comprobar():
    p = 757
    assert all(gcd(u, p) == 1 for u in range(1, p))
    potencias = {pow(3, j, p) for j in range(9)}
    assert len(potencias) == 9 and pow(3, 9, p) == 1
    orbitas = sorted({tuple(sorted(x*t % p for t in potencias)) for x in range(1, p)})
    assert len(orbitas) == 84 and orbitas[0][0] == 1
    validas = {}
    for a, b in combinations(orbitas[1:], 2):
        puntos = (0,) + orbitas[0] + a + b
        if len({(x-y) % p for x in puntos for y in puntos}) == p:
            validas[a[0], b[0]] = frozenset(puntos)

    linea = Path(__file__).with_name("reglas.txt").read_text().splitlines()[0]
    base = list(map(int, linea.split(":")[1].split()))
    centro = sum(base)*pow(28, -1, p) % p
    copias = {frozenset(u*(x-centro) % p for x in base) for u in range(1, p)}
    assert len(copias) == 84 and set(validas.values()) <= copias
    assert set(validas) == {(43, 220), (68, 193), (148, 167)}
    print(sorted(validas), len(copias), len(copias)*p)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O.")
    comprobar()

"""Contrasta por sumas el cierre de las configuraciones de veinte marcas."""

from collections import Counter
from hashlib import sha256
from itertools import combinations_with_replacement
from sys import stdin

if not __debug__:
    raise RuntimeError("Ejecutar sin -O.")


def maximo(puntos):
    sumas = sum(1 << (x + y) for x, y in combinations_with_replacement(puntos, 2))
    assert sumas.bit_count() == 210
    marcas = sum(1 << x for x in puntos)

    previas = []
    compatibles = []
    for x in range(puntos[9] + 1, puntos[10]):
        nuevas = (marcas << x) | (1 << (2 * x))
        if nuevas & sumas:
            continue
        mascara = 0
        for j, (y, otras) in enumerate(previas):
            if not (otras & nuevas or (1 << (x + y)) & (sumas | nuevas | otras)):
                mascara |= 1 << j
        compatibles.append(mascara)
        previas.append((x, nuevas))

    def clique(libres):
        mejor = 0
        while libres.bit_count() > mejor:
            i = libres.bit_length() - 1
            libres ^= 1 << i
            mejor = max(mejor, 1 + clique(libres & compatibles[i]))
        return mejor

    return clique((1 << len(previas)) - 1)


def comprueba(filas):
    cuentas = Counter()
    vistas = set()
    for fila in filas:
        puntos = tuple(sorted(map(int, fila.split())))
        assert len(puntos) == len(set(puntos)) == 20
        assert puntos[0] == 0 and puntos[-1] == 587 and puntos not in vistas
        vistas.add(puntos)
        cuentas[maximo(puntos)] += 1
    assert cuentas == {0: 103, 1: 11022, 2: 46454, 3: 8100, 4: 66}
    huella = sha256()
    for puntos in sorted(vistas):
        huella.update((" ".join(map(str, puntos)) + "\n").encode("ascii"))
    print(len(vistas), sorted(cuentas.items()), huella.hexdigest())


if __name__ == "__main__":
    comprueba(stdin)

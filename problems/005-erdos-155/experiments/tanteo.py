"""Dos extremos de una regla de Golomb con saltos exteriores 1 y 2."""

from itertools import combinations


def extremos(salto, marcas, limite):
    for cola in combinations(range(salto + 1, limite + 1), marcas - 2):
        regla = (0, salto, *cola)
        distancias = 0
        for x, y in combinations(regla, 2):
            distancias |= 1 << (y - x)
        if distancias.bit_count() == marcas * (marcas - 1) // 2:
            if not distancias & (1 << (3 - salto)):
                yield regla, distancias


def tanteo(marcas, limite):
    izquierda = list(extremos(1, marcas, limite))
    derecha = list(extremos(2, marcas, limite))
    pares = [(max(a[-1], b[-1]), a, b)
             for a, x in izquierda for b, y in derecha if not x & y]
    print(marcas, len(izquierda), len(derecha), len(pares), min(pares))


if __name__ == "__main__":
    tanteo(4, 14)
    tanteo(6, 37)

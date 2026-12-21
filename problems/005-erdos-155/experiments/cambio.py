"""¿Se puede pasar de m a m−1 marcas en diámetro L−3 con un solo traslado?"""

from itertools import combinations, combinations_with_replacement
from math import comb


def sidon(a):
    return len({y - x for x, y in combinations(a, 2)}) == comb(len(a), 2)


def recortes(a):
    return a[1:-1], a[2:], a[:-2]


def inserciones(b, diametro):
    for x in range(b[-1] - diametro, b[0] + diametro + 1):
        if x not in b and sidon(sorted((*b, x))):
            yield x


def referencia(a):
    # Recorre todas las bajas, incluidas las que dejan demasiado diámetro.
    for b in combinations(a, len(a) - 2):
        for x in range(-a[-1], 2 * a[-1] + 1):
            c = (*b, x)
            if max(c) - min(c) > a[-1] - 3:
                continue
            if len({s + t for s, t in combinations_with_replacement(c, 2)}) == comb(len(a), 2):
                return True
    return False


def pequenas():
    for largo in range(6, 37):
        for m in range(4, 10):
            if comb(m, 2) > largo:
                break
            for interior in combinations(range(2, largo - 2), m - 4):
                a = (0, 1, *interior, largo - 2, largo)
                if sidon(a):
                    yield a


if __name__ == "__main__":
    total = fallos = 0
    for a in pequenas():
        total += 1
        posible = any(next(inserciones(b, a[-1] - 3), None) is not None
                      for b in recortes(a))
        if not posible:
            assert not referencia(a)
            fallos += 1
            print(a)
    print(total, fallos)

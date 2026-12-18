"""Reproduce las dos tablas de proofs/grados.md sin enumerar grafos."""

from fractions import Fraction
from itertools import product


def esquinas(i, j):
    for r in range(max(i, j)+1, 10):
        yield r, Fraction((r-3)*(r-2)*(i+j), 3*r*i*j)


def tablas():
    general = set()
    especial = set()
    total = 0
    for t in range(1, 9):
        for a, b, c in product(range(1, t+1), repeat=3):
            if a > c:
                continue
            valores = (esquinas(a, t), esquinas(t, c), esquinas(c, b), esquinas(b, a))
            for (x, p), (y, q), (z, r), (u, s) in product(*valores):
                total += 1
                h = max(0, 12 - (x+y+z+u) + t+a+b+c - min(a, b, c))
                suma = p + q + r + s
                fila = (t, a, b, c, x, y, z, u)
                if suma + Fraction(4*h, 9*t) <= 1:
                    general.add(fila)
                if t == 3 and x == y == 4:
                    extra = Fraction(4*max(0, h-3), 9*max(a, b, c))
                    if suma + extra < Fraction(11, 18):
                        especial.add(fila)
                    if a == c == 1 and suma + extra < Fraction(2, 3) and (b, z, u) != (1, 3, 3):
                        raise ValueError(fila)

    esperadas = {(1, 1, 1, 1, *grados) for grados in product((3, 4), repeat=4)
                 if sum(grados) == 15}
    esperadas.update((2, 1, 1, 1, x, y, 3, 3) for x, y in product((3, 4), repeat=2))
    esperadas.update(((2, 1, 1, 1, 3, 3, 4, 3), (2, 1, 1, 1, 3, 3, 3, 4),
                      (3, 1, 1, 1, 4, 4, 3, 3), (3, 1, 1, 2, 4, 4, 3, 3),
                      (3, 1, 1, 2, 4, 5, 3, 3)))
    if general != esperadas:
        raise ValueError(general ^ esperadas)
    if especial != {(3, 1, 1, c, 4, 4, 3, 3) for c in (1, 2)}:
        raise ValueError(especial)
    print(total, "tuplas,", len(general), "filas generales y", len(especial), "especiales")


def minimos(t):
    def g(s, j):
        return min(Fraction(3*(r-3)*(r-2)*(t+j), 4*r*j) - (r-3) for r in range(s+1, 10))
    return min(j+g(t, j)+g(j, j)-Fraction(5*t, 8) for j in range(1, t+1))


if __name__ == "__main__":
    tablas()
    cotas = [minimos(t) for t in range(4, 9)]
    if cotas != [Fraction(1, 5), Fraction(7, 8), Fraction(101, 56), Fraction(907, 320), 4]:
        raise ValueError(cotas)
    print("Mínimos para T de cuatro a ocho", *cotas)

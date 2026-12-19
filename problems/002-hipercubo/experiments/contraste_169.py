"""Tablas locales de la exclusión de 169 puentes. Solo aritmética entera."""

from collections import Counter
from itertools import combinations
from math import comb


def signo(x, y, camino):
    bit = x ^ y
    if bit.bit_count() != 1:
        return 0
    return (-1)**((x % bit).bit_count() + sum(j*(j+1)//2 for j, v in enumerate(camino) if v in (x, y)))


def tabla(k):
    camino = [(1 << j)-1 for j in range(k)]

    def m(x, y):
        return signo(x, y, camino)

    if any(m(x, y) != -1 for x, y in zip(camino, camino[1:])):
        raise ValueError(camino)
    a = {x: sum(m(x, y) for y in camino) for x in range(256) if x not in camino}
    if max(map(abs, a.values())) != 1:
        raise ValueError(a)
    c = {x: -b for x, b in a.items() if b}
    pares = Counter(m(x, y)*c[x]*c[y] for x, y in combinations(c, 2) if m(x, y))
    minimo = min(2 + 2*s*b + sum(min(0, s*v*m(x, y)) for y, v in c.items())
                 for x, b in a.items() for s in (-1, 1) if s != c.get(x))
    return len(c), pares[1], pares[-1], minimo


def maximo(n):
    def posible(b, c, e):
        q, r = divmod(e, c)
        return (c-r)*comb(q, 2) + r*comb(q+1, 2) <= comb(b, 2)

    return max(e for b in range(n//2+1) for e in range(b*(n-b)+1)
               if posible(b, n-b, e))


if __name__ == "__main__":
    filas = [tabla(k) for k in range(1, 5)]
    print("Candidatos, pares positivos, negativos, mínimo", filas)
    limites = [maximo(n) for n in range(1, 12)]
    print("Cotas bipartitas sin cuadrados", limites)
    if any(neg or minimo < 1 for _, _, neg, minimo in filas):
        raise ValueError(filas)
    if limites != [0, 1, 2, 3, 4, 6, 7, 9, 10, 12, 14]:
        raise ValueError(limites)

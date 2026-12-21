"""Comprobaciones enteras para 25 exponentes. Python 3, sin dependencias."""
from collections import Counter
from itertools import permutations, product
from math import comb, isqrt

A = (3, 5, 6, 15, 17, 19, 20, 21, 22, 24, 25, 28, 29, 30, 31, 32, 33,
     34, 36, 44, 47, 56, 58, 60, 67)


def criba(exponentes):
    assert len(set(exponentes)) == len(exponentes) == 25
    assert min(exponentes) > 0 and max(exponentes) - min(exponentes) <= 64
    potencias = [2**a for a in exponentes]
    h = Counter(sum((n-x) % 9 == 0 or (n-x) % 25 == 0 or (n-x) % 49 == 0
                    for x in potencias) for n in range(11025))
    return tuple(h[i] for i in range(max(h)+1))


def cuadrados():
    for d in range(1, 65):
        v = 2**d - 1
        for p in (3, 5, 7):
            while v % p == 0:
                v //= p
        p = 11
        while p**3 <= v:
            assert v % (p*p), (d, p)
            if v % p == 0:
                v //= p
            p += 2
        # Quedan a lo sumo dos factores primos, con multiplicidad.
        assert v == 1 or isqrt(v)**2 != v, d


def cocientes():
    primes = [p for p in range(11, 4001)
              if all(p % j for j in range(2, isqrt(p)+1))]
    unit = 10**9
    q = unit
    for m in range(1, 26):
        denominators = (p*p*q + (m-1)*(unit-q) for p in primes)
        q = unit//4000 + sum((unit*q + d-1)//d for d in denominators)
        if m >= 17:
            assert 140*q < unit
        yield q


def bloques(pares, total):
    usados = set().union(*pares)
    assert len(usados) == 2*len(pares)
    return pares + [{i} for i in range(25) if i not in usados] + [set()]*(total-25+len(pares))


def perfiles():
    # X, Y, Z en la primera fila, W, V, U en la segunda.
    celdas = [set(range(i, i+4)) for i in range(1, 25, 4)] + [set()]*3
    celdas[0].add(0)
    for a in range(3):
        for y in range(4-a):
            p = [{17, 21}, {18, 22}] + [{2*i, 2*i+1} for i in range(a)]
            p += [{2*a+i, 5+i if i < y else 9+i-y} for i in range(3-a)]
            for b in range(3):
                for t in permutations(range(5), 2+b):
                    q = [{17, 18}, {21, 22}] + [{t[2*i], t[2*i+1]} for i in range(b)]
                    q += [{t[2*b+i], 13+i} for i in range(2-b)]
                    h = Counter(len(r | s | u) for r, s, u in
                                product(celdas, bloques(p, 25), bloques(q, 49)))
                    assert max(h) <= 8 and sum(h.values()) == 11025
                    yield tuple(h[i] for i in range(9))


def momentos(h):
    return tuple(sum(v*comb(i, t) for i, v in enumerate(h)) for t in range(9))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O")
    cuadrados()
    print("Cotas en milmillonésimas", list(cocientes()))
    assert criba(range(1, 26)) == (420, 1560, 1206, 453, 1176, 3066, 2258, 778, 106, 2)
    assert criba([*range(1, 25), 27]) == (420, 1557, 1215, 444, 1209, 2989, 2309, 787, 93, 2)
    assert criba([1, 2, *range(4, 25), 46, 63]) == (420, 1560, 1206, 453, 1221, 2989, 2266, 812, 97, 1)
    h = criba(A)
    assert h == (420, 1554, 1224, 435, 1226, 2986, 2282, 792, 106)
    print("Histograma", h)
    assert 106*140**2 + 792*140 + (11025-106-792) < 113*140**2
    assert 100*113 < 48*(140+97)
    casos = Counter(perfiles())
    print(sum(casos.values()), "casos,", len(casos), "histogramas")
    assert h in casos
    minimos = tuple(map(min, zip(*(momentos(x) for x in casos))))
    assert momentos(h) == minimos
    print("Mínimos en la familia final", minimos)

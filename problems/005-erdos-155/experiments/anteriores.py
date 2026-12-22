"""Extensiones de las dos puntas que permitirían amplitud 122 en cinco fallos."""

from itertools import combinations

from repartos import validar

if not __debug__:
    raise RuntimeError("Ejecutar sin -O.")


def diferencias(t):
    return {y-x for x, y in combinations(t, 2)}


def colas(t, k, fijas):
    for cola in combinations(range(t[-1]+1, 259), k):
        nuevas = diferencias(t+cola) - fijas
        if len(nuevas) == 10*k + k*(k-1)//2:
            yield cola, nuevas


def comprobar():
    cortas = [(0, 1, 6, 10, 23, 26, 34, 41, 53, 55),
              (0, 1, 4, 13, 28, 33, 47, 54, 64, 70, 72),
              (0, 2, 6, 24, 29, 40, 43, 55, 68, 75, 76, 85),
              (0, 2, 5, 25, 37, 43, 59, 70, 85, 89, 98, 99, 106)]
    for m, t in enumerate(cortas, 11):
        assert len(t) == m-1 and len(diferencias(t)) == (m-1)*(m-2)//2
        assert (2*m-3)*(m-1)+3 > 3*(t[-1]+2)

    a = (0, 1, 5, 32, 52, 70, 100, 111, 114, 124)
    b = (0, 2, 8, 17, 42, 63, 75, 91, 98, 120)
    fijas = diferencias(a) | diferencias(b)
    assert len(fijas) == 90 and set(range(1, 19)) <= fijas
    for i, d in [(1, 227), (2, 258)]:
        izq, der = [list(colas(t, i, fijas)) for t in (a, b)]
        pares = [(validar(a+x, b+y)[-1], x, y) for x, u in izq for y, v in der if u.isdisjoint(v)]
        assert min(max(x[-1], y[-1]) for _, x, y in pares) == min(pares)[0] == d
        assert sum(c == d for c, _, _ in pares) == 1
        print(i, len(izq), len(der), len(pares), min(pares))


if __name__ == "__main__":
    comprobar()

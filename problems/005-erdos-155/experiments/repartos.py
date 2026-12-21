"""Contrasta los trece pares de cuatro.cpp y los recortes de los casos de igualdad."""

from itertools import combinations
import sys

from alternos import recortes


def validar(a, b):
    assert a[:2] == (0, 1) and b[:2] == (0, 2) and len(a) == len(b)
    dif = [y-x for regla in (a, b) for x, y in combinations(regla, 2)]
    assert min(dif) > 0 and len(set(dif)) == len(dif)
    return recortes(a, b)


def admite(c, pasos):
    topes = [2]
    suma = 0
    for paso in reversed(pasos):
        suma += paso
        topes.extend((suma, suma+2))
    assert len(c) == len(topes)
    return all(x <= y for x, y in zip(c, topes))


def comprobar():
    pares = [tuple(map(int, linea.split())) for linea in sys.stdin]
    assert len(set(pares)) == len(pares) == 13
    finales = []
    for fila in pares:
        assert len(fila) == 16 and max(fila) == 73
        c = validar(fila[:8], fila[8:])
        if c[-1] == 73:
            finales.append(c)
    assert finales == [(2, 13, 26, 34, 54, 63, 73), (2, 11, 23, 45, 53, 67, 73),
                       (2, 11, 24, 39, 51, 67, 73)]
    dos = validar((0, 1, 6, 14), (0, 2, 9, 12))
    tres = validar((0, 1, 5, 11, 23, 37), (0, 2, 9, 17, 30, 33))
    especial = validar((0, 1, 10, 16, 34, 38), (0, 2, 5, 13, 25, 32))
    total = 0
    for p in range(1, 71):
        for q in range(1, 71-p):
            r = 71-p-q
            necesarias = (p >= 12 and p+q >= 35 and (p+q != 35 or q >= 15)
                          and any(admite(c, [p, q, r]) for c in finales))
            formula = (12 <= p <= 22 and 35+(p >= 21) <= p+q <= 50-(p >= 21))
            assert necesarias == formula
            if formula:
                assert admite(dos, [p])
                assert admite(especial if q == 14 else tres, [p, q])
                assert admite(finales[1 if p <= 20 else 2], [p, q, r])
                total += 1
    assert total == 172
    print(len(pares), len(finales), total)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O.")
    comprobar()

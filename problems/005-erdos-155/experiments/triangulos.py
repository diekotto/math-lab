"""Cortes sobre cuatro puntas y certificados de dos reglas con diferencias disjuntas."""

from itertools import combinations, permutations
from pathlib import Path

if not __debug__:
    raise RuntimeError("Ejecutar sin -O.")


def segundas(g, limite, h=()):
    if len(h) == 4:
        z = tuple(x+y for x, y in zip(g, h))
        if len(set(g+h+z)) == 12:
            yield z
        return
    for x in range(1, limite-sum(h)+1):
        if x not in g and x not in h:
            yield from segundas(g, limite, h+(x,))


def cruces(d, g, z):
    return {u+x+y for i, u in ((0, 0), (2, d))
            for x in (0, g[i], z[i]) for y in (0, g[i+1], z[i+1])}


def sidon(*listas):
    distancias = [y-x for t in listas for x, y in combinations(t, 2)]
    assert min(distancias) > 0 and len(set(distancias)) == len(distancias)


def puntas():
    cuentas = [0, 0]
    igualdades = []
    for g in permutations(range(1, 15), 4):
        a, b, c, e = g
        if a > b or c > e:
            continue
        separadas = a+c == 3
        tope = 84 if separadas else 77
        for d in range(1, (tope-39-2*sum(g))//4+1):
            if len({0, a, b, a+b, d, d+c, d+e, d+c+e}) != 8:
                continue
            cuentas[separadas] += 1
            r = 4*d + 2*sum(g)
            assert r >= 32
            if separadas:
                assert d >= 2 and r >= 36
            for z in segundas(g, tope-r-sum(g)):
                if len(cruces(d, g, z)) < 18:
                    continue
                assert r+sum(z) == tope
                igualdades.append((tope, d, g, z))
                sidon((0, a, z[0], 64-z[1], 64-b, 64),
                      (0, c, z[2], 64-d-z[3], 64-d-e, 64-d))
    assert cuentas == [30, 38] and len(igualdades) == 3
    print(cuentas, sorted(igualdades))


def certificado(linea):
    p, q, t, *filas = linea.split()
    p, q, t = map(int, (p, q, t))
    assert p >= 0 and q >= 2*t >= 0
    n = len(filas[0].split(":")[1])
    coef = [0]*n
    base = p + 28*q + 78*t
    coef[0] += p
    coef[-1] -= p
    for i in (0, 1):
        for j in (n-2, n-1):
            coef[i] += q
            coef[j] -= q
    for lado in (range(3), range(n-3, n)):
        for i, j in combinations(lado, 2):
            coef[i] -= t
            coef[j] += t
    for fila in filas:
        peso, ancho = fila.split(":")
        w = int(peso)
        assert w > 0 and len(ancho) == n
        k = 0
        for i, cifra in enumerate(ancho):
            assert i+int(cifra) < n
            for j in range(i+1, i+int(cifra)+1):
                coef[i] -= w
                coef[j] += w
                k += 2
        base += w*k*(k+1)//2
    assert coef == [0]*n
    f = 2*p + 8*q
    cotas = [base, base+4*q+12*t, base+p+8*q+18*t]
    print(n, f, base, *((b+f-1)//f for b in cotas))


if __name__ == "__main__":
    puntas()
    for linea in Path(__file__).with_suffix(".txt").read_text().splitlines():
        certificado(linea)

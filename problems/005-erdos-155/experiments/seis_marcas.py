"""Comprueba las ecuaciones de las dos ternas en copias afines normalizadas."""

from itertools import permutations
from math import gcd


def diferencias(marcas, v):
    pares = {(b - a) % v: b for a, b in permutations(marcas, 2)}
    assert len(pares) == len(marcas) * (len(marcas) - 1)
    return pares


def ternas(marcas, v):
    extremos = diferencias(marcas, v)
    assert 0 in marcas and 1 in marcas
    if 2 not in extremos:
        return
    largo = extremos[2]
    tramo = sorted(x for x in marcas if x <= largo)
    if len(tramo) >= 6:
        assert tramo[-2] == largo - 2
        a, d = tramo[2], largo - tramo[-3]
        assert a >= 4 and d >= 5
        yield a, d


def campo(p, f, k, c):
    # Cifras de menor a mayor grado. Z^(fk) es el elemento de código c.
    q = p**f
    m = q**k

    def sumar(x, y, coef=1):
        res, peso = 0, 1
        while x or y:
            res += ((x + coef*y) % p) * peso
            x, y, peso = x//p, y//p, peso*p
        return res

    pot = []
    x = 1
    for _ in range(m-1):
        pot.append(x)
        alto, bajo = divmod(p*x, m)
        x = sumar(bajo, c, alto) if alto else bajo
    log = {x: j for j, x in enumerate(pot)}
    assert x == 1 and len(log) == m-1 and 0 not in log

    def cociente(r, a, b):
        num, den = (sumar(pot[r*j % (m-1)], 1, -1) for j in (a, b))
        return (log[num] - log[den]) % (m-1)

    base = [0] + pot[::(m-1)//(q-1)]
    if k == 3:
        v = q*q + q + 1
        marcas = [0, 1] + [log[sumar(1, pot[log[t]+1])] % v for t in base[1:]]
    else:
        v = m-1
        marcas = [log[sumar(p, t)] for t in base]

    diferencias(marcas, v)
    casos = []
    for u, w in permutations(marcas, 2):
        r = (w-u) % v
        if gcd(r, v) != 1:
            continue
        inv = pow(r, -1, v)
        copia = [(x-u)*inv % v for x in marcas]
        for a, d in ternas(copia, v):
            s = (q-1)*r if k == 3 else r
            t = (q+1)*s if k == 3 else q*s
            assert cociente(s, a, 1) == cociente(t, a, 1)
            assert cociente(s, 2-d, 2) == cociente(t, 2-d, 2)
            grado = (a-2)*(2*d-5)
            limite = (6 if k == 3 else 2)*f
            assert grado >= limite + 2*(a % 2)
            assert d % 2 or (a-2)*(2*d-7) >= limite
            if grado == 6*f and k == 3:
                print("Igualdad", q, u, w, a, d, diferencias(copia, v)[2])
            casos.append(grado)
    return len(casos), min(casos, default=None)


def ruzsa(p):
    v = p*(p-1)
    casos = []
    for g in range(2, p):
        if len({pow(g, j, p) for j in range(p-1)}) != p-1:
            continue
        marcas = [j for j in range(v) if (pow(g, j, p)-1-j*(g-1)) % p == 0]
        assert len(marcas) == p-1
        for a, d in ternas(marcas, v):
            assert (pow(g, a, p)-a*g+a-1) % p == 0
            assert ((d-2)*pow(g, d, p)-d*pow(g, d-2, p)+2) % p == 0
            assert p*(a*(a-1)//2)**2 <= (2*d)**(a-2)*(a-1)**d
            casos.append((a, d))
    return len(casos)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O.")
    for p, f, singer, bose in [
        (2, 3, 17, 3), (2, 4, 83, 29), (2, 5, 3, 9), (3, 2, 4, 4),
        (3, 3, 41, 4), (5, 1, 7, 8), (5, 2, 8, 32), (7, 1, 12, 11),
        (11, 1, 18, 14), (13, 1, 32, 24),
    ]:
        print(p**f, campo(p, f, 3, singer), campo(p, f, 2, bose))
    print("Ruzsa", sum(ruzsa(p) for p in (7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43)))

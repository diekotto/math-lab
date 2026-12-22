"""Dos ternas en la extensión cúbica de Bose–Chowla en característica dos."""

from itertools import permutations
from math import gcd

from extremos import bloquea


def control(k, c):
    Q = 2**k
    q = Q**3
    v = q*q-1
    w = Q*Q-1
    h = v//w
    pot = []
    x = 1
    for _ in range(v):
        pot.append(x)
        x <<= 1
        if x > v:
            x ^= v+1+c
    assert x == 1 and len(set(pot)) == v and 0 not in pot
    s = {i for i in range(v) if pot[i*q % v] == pot[i] ^ 1}
    base = {i for i in s if i % h == 0}
    assert len(s) == q and len(base) == Q
    casos = pasos = 0
    testigo = False
    for y in base:
        for z in s-base:
            u = y*(Q+1)
            lineal = pot[2*Q*z % v] ^ pot[Q*z % v] ^ pot[(u+Q*z) % v] ^ pot[(u+z) % v]
            assert (lineal == 0) == ((u+(1-Q)*z) % v in s)
            if lineal:
                continue
            casos += 1
            r = pot[z] ^ pot[y]
            eps = r ^ pot[z*Q % v] ^ pot[y*Q % v] ^ pot[z*Q*Q % v] ^ pot[y]
            assert eps in (0, 1)
            b = 4*Q-1 if eps == 0 else 2*Q+1
            assert (h*(z-y)-b*y) % v == 0
            if gcd(z-y, v) != 1:
                continue
            pasos += 1
            inv = pow(z-y, -1, v)
            largo = y*inv % v + 2
            assert k % 2 == 1
            r, t = (4*Q+1, 15) if eps == 0 else (2*Q-1, 3)
            assert t*(v-largo+2) == h*(pow(b, -1, t)*w-r)
            d = sorted((i-y)*inv % v for i in s)
            assert {0, 1, Q**2, largo-Q-1, largo-2, largo} <= set(d)
            if (y, z) == (95703, 23840):
                testigo = True
                assert largo == 253823
                assert len({(i-j) % v for i, j in permutations(d, 2)}) == q*(q-1)
                a = [i for i in d if i <= largo]
                assert len(a) == 492 and a[2] == 64 and a[-3] == largo-9
                bloquea(a)
                b = [-224, -130] + a[:-3]
                assert b[-1]-b[0] == 253785 < largo-3 and set(i % v for i in b) <= set(d)
    assert testigo == (Q == 8)
    assert casos == pasos == (36 if Q == 8 else 0)
    print(Q, casos, pasos)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O.")
    for k, c in [(1, 3), (2, 83), (3, 39)]:
        control(k, c)

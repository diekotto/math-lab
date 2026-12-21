"""Comprobación de las constantes y de los cambios de corte de las reglas pequeñas."""

from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement
from math import comb


def constantes():
    c = Q(1, 10000)
    eps = Q(11, 100000)
    error = Q(1, 10**8)
    rho = Q(2, 10**12)
    k = 10**6
    media = Q(k, k+1) * (1 - (k+1)*rho/2)**2
    assert media >= 1 - 3*c/100
    assert 22*7*rho < error
    assert 4*sum(r*(8-r) for r in range(1, 8))*rho < error
    u = Q(5, 2)+c+Q(1, 2*10**12)
    assert -3*eps <= c - Q(2, 5000) < c < u - Q(5, 2) <= eps
    assert 2*u-2-3*media+2*error < 2*eps
    assert u-Q(1, 2)-2*media+error < eps
    malas = [0]
    for j in range(1, 6):
        beta = (2*j+4)*eps
        assert beta <= 14*eps
        media_extra = Q(j*(j+2), 3)*eps + (Q(j*(j+5), 3)+j)*error + 14*j*eps
        assert media_extra + 3*beta + 2*j*eps <= (25*j+12)*eps
        malas.append(25*j+12)

    pi = Q(22, 7)
    assert 2/(3*pi)*(1 - (3*pi*17*eps)**2/2) > Q(21, 100)
    costes = [0, 3, 1] + [malas[j-1] + malas[j] for j in range(1, 6)]
    total = sum((8-r)*costes[r] for r in range(1, 8))
    assert total == 1702
    cota = 8 - 56*Q(21, 100) + 6*pi*eps*total
    assert cota < -error
    print(total, cota)


def reglas(n):
    for k in range(1, n):
        if comb(k+2, 2) > n:
            break
        for centro in combinations(range(1, n), k):
            a = (0,) + centro + (n,)
            dif = {y-x for x, y in combinations(a, 2)}
            if len(dif) == comb(k+2, 2):
                yield a, dif


def sidon(a):
    return len({x+y for x, y in combinations_with_replacement(a, 2)}) == comb(len(a)+1, 2)


def recortes():
    nreglas = circulos = cortes = 0
    for l in range(3, 19):
        for a, dif in reglas(l):
            nreglas += 1
            for p in range(l+1, 2*l+1):
                mod = {(y-x) % p for x in a for y in a if x != y}
                assert (len(mod) == len(a)*(len(a)-1)) == all(p-z not in dif for z in dif)
                if len(mod) == len(a)*(len(a)-1):
                    circulos += 1
                    doble = a + tuple(x+p for x in a)
                    assert 10000*max(doble[i+2]-x for i, x in enumerate(a)) > 25001*len(a)-25000
                for i in range(1, len(a)-1):
                    b = a[i+1:] + tuple(x+p for x in a[:i])
                    assert b[-1] - b[0] == p - (a[i+1]-a[i-1])
                    par = list(combinations_with_replacement(a[:i]+a[i+1:], 2))
                    colision = any(z+w-x-y == p and (x < a[i] < y or z < a[i] < w)
                                   for x, y in par for z, w in par)
                    assert colision != sidon(b)
                    cortes += 1
    print(nreglas, circulos, cortes)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O.")
    constantes()
    recortes()

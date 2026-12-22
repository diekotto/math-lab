"""Busca saltos de dos por desplazamiento libre dentro de una regla cíclica."""

from itertools import permutations
from math import gcd, isqrt


def ruzsa(p, g, normalizar):
    v = p*(p-1)
    marcas = []
    inv = pow(g-1, -1, p) if normalizar else 1
    for j in range(p-1):
        a = pow(g, j, p)
        b = (a-1)*inv % p if normalizar else a
        marcas.append(b+p*((j-b) % (p-1)))
    assert len({(x-y) % v for x, y in permutations(marcas, 2)}) == (p-1)*(p-2)
    return sorted(marcas)


def minimo(d, v, m):
    doble = d + [x+v for x in d]
    return min((doble[i+m-1]-doble[i], i) for i in range(len(d)))


def buscar(p):
    v = p*(p-1)
    for g in range(2, p):
        log = {pow(g, j, p): j for j in range(p-1)}
        if len(log) == p-1:
            break

    def posicion(t, a):
        return t % p + p*((inv*a-(t % p)) % (p-1))

    for i in range(1, p-1):
        if gcd(i, p-1) != 1:
            continue
        inv = pow(i, -1, p-1)
        h = pow(g, i, p)
        u = pow(h+1, -1, p)
        largo = posicion(-u, log[2*u % p])+2
        if not 171*v <= 200*largo < 200*v:
            continue
        f = pow(h-1, -1, p)
        d = sorted(posicion((z-1)*f, log[z]) for z in range(1, p))
        m = d.index(largo)+1
        if m >= 6 and minimo(d, v, m-1)[0] == largo-2:
            assert d == ruzsa(p, h, True)
            assert d[:2] == [0, 1] and d[m-2:m] == [largo-2, largo]
            assert minimo(d, v, m) == (largo, 0)
            yield p, h, m, largo


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O.")
    for p in range(11, 1420):
        if all(p % j for j in range(2, isqrt(p)+1)):
            for fila in buscar(p):
                print(*fila)
    for p, g, m in [(191, 19, 185), (487, 3, 481), (1129, 11, 1127)]:
        d = ruzsa(p, g, False)
        print("Control", m, *(minimo(d, p*(p-1), k) for k in (m, m-1)))

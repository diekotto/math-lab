"""Contrasta en característica dos las fases reducidas con la factorización directa."""

from collections import Counter
from itertools import product


def control(polinomio):
    q = 1 << (polinomio.bit_length()-1)
    campo = range(q)

    def producto(a, b):
        p = 0
        while b:
            if b & 1:
                p ^= a
            b >>= 1
            a <<= 1
            if a >= q:
                a ^= polinomio
        return p

    tabla = [[producto(x, y) for y in campo] for x in campo]
    inverso = [0] + [tabla[x].index(1) for x in range(1, q)]
    raiz = {tabla[x][x]: x for x in campo}
    assert len(raiz) == q
    def m(x, y):
        return tabla[x][y]

    def cuadrado(x):
        return m(x, x)

    imagen = {cuadrado(x) ^ x for x in campo}
    assert len(imagen) == q//2
    t = q-1
    n = next(a for a in campo if all(cuadrado(x) ^ m(t, x) ^ a for x in campo))
    a, b, c = next((h, j, k) for h, j, k in product(range(1, q), repeat=3)
                   if all(m(cuadrado(x), x ^ k) ^ m(j, x) ^ h for x in campo))
    for singer in (True, False):
        clases = Counter()
        for d, e in product(campo, repeat=2):
            if not singer and (e == 1 or d == e == 0):
                continue
            v0 = d ^ (b if singer else m(e ^ 1, t))
            if e == v0 == 0:
                continue
            if e:
                u, r = inverso[e], m(v0, inverso[e])
                if singer:
                    p = r ^ m(m(r, c) ^ b, u) ^ m(m(b, c) ^ a, cuadrado(u))
                    h = m(cuadrado(r) ^ m(m(b, r) ^ a, u), 1 ^ m(r ^ c, u))
                else:
                    p = m(d, cuadrado(u))
                    h = m(m(d, r) ^ m(1 ^ e, n), cuadrado(u))
            else:
                u, r = inverso[v0], None
                if singer:
                    p, h = m(c, u) ^ m(m(b, c) ^ a, cuadrado(u)), u ^ m(b, cuadrado(u))
                else:
                    p, h = m(d, cuadrado(u)), 0
            coef = p ^ raiz[h]
            assert coef != 0
            clases[r, coef] += 1
            signos = set()
            for z in campo:
                if z == r:
                    continue
                U = m(d, z) ^ (a if singer else m(1 ^ e, n))
                V = m(e, z) ^ v0
                W = (z ^ e ^ c) if singer else 1
                parte = W == 0 or any(U ^ m(V, x) ^ m(W, cuadrado(x)) == 0 for x in campo)
                fase = m(coef, inverso[z ^ r] if e else z)
                signos.add(parte != (fase in imagen))
            assert len(signos) == 1
        assert max(clases.values()) <= 4
        print(q, "Singer" if singer else "Bose", sum(clases.values()), max(clases.values()))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O.")
    for polinomio in (0b111, 0b1011, 0b10011, 0b100101):
        control(polinomio)

import unittest
from collections import Counter
from math import gcd, prod

from intercambios import divisibilidad


GUARDAS = (7, 11, 13, 17, 19)


def _exponente(z, libre=False):
    # Periodo 6, hueco 0 y exponente fijado 1. Módulo 5 se deja libre el 0.
    r = ((0, 3)[z % 2], (0, 4, 5)[z % 3], 0) if libre else (
        (2, 1)[z % 2], (3, 1, 2)[z % 3], 1)
    x, m = 0, 1
    residuos = r + (6 if libre else z,)*len(GUARDAS)
    for q, a in zip((4, 9, 5, *GUARDAS), residuos):
        x += ((a-x)*pow(m, -1, q) % q)*m
        m *= q
    return x


def _cuenta(a):
    dist = {0: 1}
    for p in (3, 5, *GUARDAS):
        bloques = Counter()
        for i, x in enumerate(a):
            bloques[pow(2, x, p*p)] |= 1 << i
        w = Counter(bloques.values())
        w[0] = p*p-len(bloques)
        d = Counter()
        for u, n in dist.items():
            for v, m in w.items():
                d[u | v] += n*m
        dist = d
    return dist


class Extensiones(unittest.TestCase):
    def test_hueco(self):
        tabla = tuple(_exponente(z) for z in range(6))
        self.assertEqual(tabla[1], 1)
        self.assertEqual(tuple(x % 6 for x in tabla), tuple(range(6)))
        total = (3*5*prod(GUARDAS))**2
        sin_hueco = []
        completa = []
        for a in range(6):
            x = _exponente(a, True)
            self.assertEqual(x % 6, a)
            d = _cuenta((*tabla, x))
            self.assertEqual(sum(d.values()), total)
            completa.append(d[63])
            sin_hueco.append(d[63]+d[62])
            self.assertEqual(sin_hueco[-1], _cuenta((*tabla[1:], x))[31])
        self.assertEqual(len(set(completa)), 1)
        for t in sin_hueco[1:]:
            self.assertGreaterEqual(2*(sin_hueco[0]-t), 25)

    def test_dos_fijas(self):
        # Hasta 109 se usa Cola109. Para los demás hace falta el control de FLINT.
        factores, _ = divisibilidad()
        producto = 105**4*prod(factores)
        s = {d for d in range(1, 396) if all(d % q for q in (6, 20, 21))
             and (d <= 109 or producto % (2**d-1) == 0)}
        self.assertEqual(len(s), 132)
        for h in range(1, 592):
            self.assertTrue(any(abs(u-h) in s for u in s), h)
        self.assertFalse(any(abs(u-592) in s for u in s))

    def test_formas(self):
        # n, 2n+1 y 3n+2 pueden elegirse simultáneamente coprimas con 2 y 3.
        m, a, n0, q = 2, 6, 5, 2**6*3**4
        paso = m*a*q
        for u, v in ((1, 0), (2, 1), (3, 2)):
            g = m*a//u
            c = paso-g*(u*n0+v)
            self.assertTrue(0 < c < paso)
            self.assertEqual(gcd(u*n0+v, paso), 1)
            for j in range(20):
                f = u*(n0+q*j)+v
                x = paso*(j+1)
                self.assertEqual(x-c, g*f)
                self.assertEqual(gcd(paso, x-c), g)
                for d in (6, 20, 21, 110, 156, 136, 342):
                    if (x-c) % d or paso % d == 0:
                        self.assertTrue(m*f % d or m % d == 0)

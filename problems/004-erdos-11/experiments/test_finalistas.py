import unittest
from collections import Counter
from itertools import permutations, product
from math import comb

from certifica25 import A, R
from certifica26 import B
from comparador import _individual, cocientes
from construye7 import buscar, encajar
from contraste37 import LISTAS
from criba7 import por_bloques, por_residuos
from cruces import BASE
from finalistas import _histograma, _limites, _puntos, certificar, modelo
from global_check import layouts, profiles

TABLAS = {
    27: (420, 1356, 1230, 579, 843, 1932, 2810, 1464, 369, 22),
    28: (420, 1254, 1251, 624, 702, 1440, 2998, 1710, 576, 50),
    29: (420, 1152, 1278, 657, 456, 1278, 2898, 2012, 770, 104),
    30: (420, 1050, 1311, 678, 216, 1200, 2672, 2342, 950, 186),
    31: (420, 936, 1386, 651, 282, 1038, 2140, 2567, 1174, 411, 20),
    32: (420, 846, 1395, 684, 330, 840, 1704, 2670, 1518, 558, 60),
    33: (420, 744, 1446, 669, 396, 676, 1315, 2716, 1726, 790, 127),
    34: (420, 636, 1521, 624, 474, 480, 1030, 2632, 2036, 952, 220),
    35: (420, 540, 1566, 603, 546, 248, 962, 2329, 2330, 1115, 366),
    36: (420, 438, 1635, 552, 630, 0, 986, 1870, 2762, 1182, 550),
    37: (420, 330, 1728, 471, 726, 0, 816, 1536, 2746, 1390, 778, 84),
}


def contar(c, indices, cap, union):
    # Coeficiente del producto de (1-z X^b)^(-1) para todos los bloques admisibles.
    r = tuple(c[i] for i in indices)
    n = min(cap, sum(r))
    tabla = Counter({(0, (0,)*len(r)): 1})
    for b in product(*(range(v+1) for v in r)):
        if not any(b):
            continue
        tocar = dict(zip(indices, b))
        if max(x+sum(b)-tocar.get(i, 0) for i, x in enumerate(c)) > union:
            continue
        for (t, a), peso in sorted(tabla.items()):
            for j in range(1, n-t+1):
                y = tuple(i+j*h for i, h in zip(a, b))
                if any(i > h for i, h in zip(y, r)):
                    break
                tabla[t+j, y] += peso
    return tabla[n, r]


class Finalistas(unittest.TestCase):
    def test_disposiciones(self):
        for k in range(1, 38):
            u, _, _ = _limites(por_bloques(range(1, k+1)), 4000)
            m = u-1 if u < k else k
            vistos = set()
            for c in layouts(k, m):
                self.assertEqual(sum(c), k)
                self.assertTrue(all(0 <= v <= m for v in c))
                orbita = {tuple(c[3*i+j] for i in orden for j in perm)
                          for orden in [(0, 1), (1, 0)] for perm in permutations(range(3))}
                self.assertTrue(vistos.isdisjoint(orbita))
                vistos.update(orbita)
            esperado = sum((-1)**j*comb(6, j)*comb(k-j*(m+1)+5, 5)
                           for j in range(min(6, k//(m+1))+1))
            self.assertEqual(len(vistos), esperado)

    def test_perfiles(self):
        for c, u in [((0, 0, 1, 1, 3, 5), 6), ((4, 4, 5, 4, 5, 5), 8),
                     ((5, 6, 6, 5, 6, 6), 9), ((6, 6, 6, 6, 6, 7), 9)]:
            for i, linea in enumerate([(0, 1, 2), (3, 4, 5), (0, 3), (1, 4), (2, 5)]):
                cap, huecos = (10 if i < 2 else 7), (15, 10, 35, 7, 7)[i]
                v = profiles(c, linea, cap, huecos, u)
                self.assertEqual(len(v), contar(c, linea, cap, u))
                self.assertEqual(len(v), len({tuple(sorted(x)) for x in v}))

    def test_codigo(self):
        for h in TABLAS.values():
            codigo = sum(x*BASE**i for i, x in enumerate(h))
            for t in (32, 140, 232):
                self.assertEqual(_puntos(codigo, len(h)-1, t),
                                 [sum(v*t**j for j, v in enumerate(h[i:])) for i in range(len(h))])
        with self.assertRaises(ValueError):
            _puntos(BASE**3, 2, 140)
        with self.assertRaises(ValueError):
            _histograma(BASE**3, 2)
        with self.assertRaises(ValueError):
            modelo(121)

    def test_busqueda(self):
        for k in range(1, 38):
            with self.subTest(k=k):
                a = buscar(k)
                self.assertIsNotNone(a)
                self.assertEqual(len(a), k)
                self.assertEqual(por_bloques(a), por_residuos(a))
                if k <= 24 or k in (30, 36):
                    self.assertEqual(a, tuple(range(1, k+1)))
                if k in (25, 26):
                    self.assertEqual(por_bloques(a), por_residuos(A if k == 25 else B))
                if k > 26:
                    h = TABLAS[k]
                    self.assertEqual(por_bloques(a), h+(0,)*(k+1-len(h)))
                    self.assertEqual(por_bloques(a), por_residuos(LISTAS[k]))

    def test_ausencia_de_certificado(self):
        self.assertIsNone(buscar(25, tope=61))
        self.assertIsNone(buscar(26, limite=0))
        self.assertIsNone(encajar(((0, 0, 0, 0),)*2, 89, iter([1])))
        self.assertFalse(certificar(R))
        self.assertTrue(certificar(B))
        with self.assertRaisesRegex(ValueError, "cola"):
            certificar(tuple(464 if x == 44 else x for x in B))

    def test_aritmetica(self):
        self.assertTrue(all(_individual(d, 7) for d in range(1, 89)))
        self.assertFalse(_individual(21, 5))
        self.assertFalse(_individual(63, 5))
        self.assertFalse(_individual(110, 7))
        self.assertTrue(_individual(110, 11))
        u = cocientes(37)
        self.assertTrue(all(0 < x <= 1 for x in u))
        self.assertEqual(u, tuple(sorted(u, reverse=True)))
        self.assertLess(140*u[17], 1)


if __name__ == "__main__":
    unittest.main()

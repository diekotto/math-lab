import unittest
from math import lcm, prod

from criba7 import por_bloques, por_residuos
from verifica import A, criba


class Criba7(unittest.TestCase):
    def comprobar(self, exponentes):
        h = por_residuos(exponentes)
        self.assertEqual(por_bloques(exponentes), h)
        self.assertEqual(len(h), len(exponentes) + 1)
        self.assertEqual(sum(h), 11025)
        self.assertEqual(sum(j*n for j, n in enumerate(h)), 1809 * len(exponentes))
        return h

    def test_periodos(self):
        periodos = [next(d for d in range(1, m) if pow(2, d, m) == 1)
                    for m in (9, 25, 49)]
        self.assertEqual(periodos, [6, 20, 21])
        self.assertEqual(lcm(*periodos), 420)

    def test_una_etiqueta(self):
        self.assertEqual(self.comprobar([1]), (9216, 1809))

    def test_pares(self):
        for d in range(1, 421):
            with self.subTest(d=d):
                h = self.comprobar([1, 1+d])
                libres = prod(m - 2 + (d % t == 0) for m, t in ((9, 6), (25, 20), (49, 21)))
                self.assertEqual(h, (libres, 18432 - 2*libres, libres - 7407))

    def test_tres_y_cuatro(self):
        self.assertEqual(self.comprobar([1, 2, 3]), (6072, 4485, 462, 6))
        self.assertEqual(self.comprobar([1, 2, 3, 4]), (4725, 5388, 888, 24, 0))

    def test_listas_de_25(self):
        for a in (range(1, 26), [*range(1, 25), 27], [1, 2, *range(4, 25), 46, 63], A):
            with self.subTest(exponentes=a):
                anterior = criba(a)
                h = self.comprobar(a)
                self.assertEqual(h, anterior + (0,) * (26-len(anterior)))
                if a == A:
                    self.assertEqual(h[8:], (106,) + (0,)*17)

    def test_mismo_residuo_diez_veces(self):
        a = [10**100 + 420*i for i in range(10)]
        self.assertEqual(self.comprobar(a), (9216,) + (0,)*9 + (1809,))

    def test_periodo_completo(self):
        h = self.comprobar(range(1, 421))
        self.assertEqual(h[110], 840)
        self.assertEqual(sum(h[111:]), 0)

    def test_entradas_invalidas(self):
        for metodo in (por_residuos, por_bloques):
            for a in ([], [0], [-1], [1, 1], [1.5], [True]):
                with self.subTest(metodo=metodo.__name__, exponentes=a):
                    with self.assertRaises(ValueError):
                        metodo(a)


if __name__ == '__main__':
    unittest.main()

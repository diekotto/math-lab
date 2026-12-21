import unittest
from itertools import product

from construye7 import buscar
from contraste43 import LISTAS
from convexidad7 import _linea, _repartir, exacto
from criba7 import por_bloques, por_residuos
from finalistas import modelo
from global_check import profiles
from separacion import comparar7


class Convexidad(unittest.TestCase):
    def test_equilibrar(self):
        for t in (1, 2, 4):
            for z in range(7):
                for f in (lambda x: x*x, lambda x: 3**x):
                    self.assertEqual(_repartir(f, 2, z, t),
                                     min(sum(f(2+y) for y in v) for v in product(range(z+1), repeat=t)
                                         if sum(v) == z))

    def test_perfiles(self):
        for c in [(0, 0, 0, 0, 0, 2), (3, 5, 6, 6, 5, 5), (6, 6, 7, 6, 7, 7)]:
            for g, cap, s in [((0, 1, 2), 10, 15), ((2, 5), 7, 7)]:
                opciones = profiles(c, g, cap, s, 9)
                self.assertTrue(opciones)
                for f in (lambda b: sum(b)**2, lambda b: sum((i+1)*x*x for i, x in enumerate(b))):
                    precios = {tuple(sorted(v)): sum(map(f, v)) for v in opciones}
                    a, b = min(precios.values()), max(precios.values())
                    opt, enumerar = _linea(c, g, cap, s, 9, f, b)
                    self.assertEqual(opt, a)
                    for limite in (a, (a+b)//2, b):
                        posibles = [tuple(sorted(v)) for v in enumerar(limite)]
                        self.assertEqual(len(posibles), len(set(posibles)))
                        self.assertEqual(set(posibles), {p for p, w in precios.items() if w <= limite})

    def test_contraste(self):
        for k in (1, 3, 7, 9, 20, 25, 26, 30, 34, 37):
            self.assertEqual(exacto(k)[0], modelo(k)[0], k)
        for k in (0, 121, True, 2.5):
            with self.assertRaises(ValueError):
                exacto(k)

    def test_38_a_43(self):
        for k, lista in LISTAS.items():
            a = buscar(k)
            self.assertIsNotNone(a)
            self.assertEqual(len(a), k)
            h = por_residuos(lista)
            self.assertEqual(por_bloques(a), h)
            ref = por_bloques(range(1, k+1))
            self.assertEqual(comparar7(h, ref), "empate" if k >= 42 else "primera")


if __name__ == "__main__":
    unittest.main()

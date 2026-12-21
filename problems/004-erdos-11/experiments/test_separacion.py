import unittest
from fractions import Fraction
from math import ceil, floor

from comparador import _cola, comparar_modelos
from contraste import primos
from contraste25 import ESCALA, productos
from criba7 import por_bloques
from separacion import CERTIFICADO, K, Q, W, _productos, _serie, comparar7, pesos7, verificar


class Separacion(unittest.TestCase):
    def test_rango_y_margen(self):
        f = pesos7()
        qs = list(map(int, CERTIFICADO.read_text().split()))
        self.assertEqual(len(qs), 122)
        self.assertEqual(verificar(f, qs), 437698)
        for malos in (qs[:-1], qs[:-1]+qs[:1], qs[:-1]+[Q//2], [0], [-1]):
            with self.assertRaises(ValueError):
                verificar(f, malos)
        with self.assertRaises(ValueError):
            verificar(f[:-1]+(f[-2],), qs)

    def test_series(self):
        for x in (0, 1, 25, 50):
            for exp in (False, True):
                a, b = _serie(x, 100, exp)
                z = Fraction(x, 100)
                v = Fraction(int(exp))
                t = Fraction(1)
                for i in range(1, 41):
                    t *= z/i if exp else z
                    v += t if exp else t/i
                self.assertTrue(a <= 100*v and 100*(v+2*t*z) <= b)
        with self.assertRaises(ValueError):
            _serie(51, 100)

    def test_euler(self):
        nuevos = list(_productos())
        self.assertEqual(nuevos[-1], (0, 0))
        for (x, y), (a, b) in zip(nuevos, productos(26)):
            self.assertTrue(a*W <= x*ESCALA <= y*ESCALA <= b*W)

    def test_otra_recurrencia(self):
        # Incorporar cada primo en orden inverso desde una cola acotada por A3.
        n = 4000
        pares = [(floor(x*Q), ceil(y*Q)) for x, y in _cola(K, n)]
        for p in reversed(list(primos(n))[4:]):
            d = p*p
            for i in range(K, 0, -1):
                a, b = pares[i]
                x, y = pares[i-1]
                pares[i] = ((a*(d-i)+i*x)//d, (b*(d-i)+i*y+d-1)//d)
        for m, ((a, b), x) in enumerate(zip(pares, pesos7(), strict=True)):
            self.assertTrue(a-2 <= x <= b+2, m)

    def test_signos(self):
        a = por_bloques((14, 21, 23, 26, 28, 30, 33, 39, 44))
        b = por_bloques((2, 6, 7, 10, 15, 16, 28, 41, 42))
        self.assertEqual(comparar_modelos(a, b, hasta=17), "indeterminado")
        self.assertEqual(comparar7(a, b), "segunda")
        self.assertEqual(comparar7(b, a), "primera")
        self.assertEqual(comparar7(a, a), "empate")
        h = (11025,)+(0,)*K
        self.assertEqual(comparar7(h, h[:-1]), "primera")
        self.assertEqual(comparar7(h[:-1], (0,)+h[:-1]), "empate")
        for falso in (h[:-1]+(1,), (0,)+h, (11026, -1), (11025.0, 0)):
            with self.assertRaises(ValueError):
                comparar7(h, falso)


if __name__ == "__main__":
    unittest.main()

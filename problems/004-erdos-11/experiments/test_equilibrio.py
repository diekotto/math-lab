import unittest
from fractions import Fraction
from itertools import product

from comparador import cocientes, verificar_testigo
from criba7 import por_bloques, por_residuos
from escala import cobertura, cortos, garantia


def repartir(d, n, u, f):
    return sum(f(d+(n+i)//u) for i in range(u))


def equilibrar(k, r, s, a, b, e, f, w):
    # Tres cotas de equilibrio, agrupando solo por tamaño de Q.
    z = k//6

    def mismo(v):
        d = z+v
        return (e*w(d)+repartir(d, (s-1)*z, a, w)
                +repartir(d, (r-1)*s*z-v, (r-1)*a, w))

    def bloque(x):
        vacio = e*w(x)+repartir(x, k-x, r*a, w)
        d = z+x
        otro = (r*e*w(d)+repartir(d, r*(s-1)*z-x, r*a, w)
                +(r-1)*repartir(d, k-x, r*a, w))
        return 3*vacio+(s-1)*otro+repartir(0, (r-1)*x, r, mismo)

    return s*repartir(0, r*z, b, bloque)+f*bloque(0)


class Equilibrio(unittest.TestCase):
    def test_tres_periodos(self):
        for k, t, limite, m, j, parametros in (
            (42, 200, 78, 30, 12, (3, 2, 7, 10, 28, 5)),
            (60, 300, 616, 43, 16, (2, 3, 10, 7, 5, 28)),
            (84, 400, 130, 61, 23, (3, 2, 7, 10, 28, 5)),
        ):
            a = tuple(range(1, k+1))
            h = por_residuos(a)
            self.assertEqual(por_bloques(a), h)
            verificar_testigo(a, h)
            self.assertFalse(any(h[j+1:]))
            self.assertLess(h[j]*t*t+h[j-1]*t+11025, limite*t*t)
            self.assertTrue(all(0 < t*q < 1 for q in cocientes(k)[m:]))
            # Los costes lineales a trozos determinan todo el histograma.
            for u in range(-1, j+2):
                def w(x):
                    return max(0, x-u)
                self.assertEqual(equilibrar(k, *parametros, w), sum(w(i)*v for i, v in enumerate(h)))

    def test_cobertura(self):
        for ds, k in product([(), (6,), (6, 20), (6, 20, 21)], [1, 25, 42, 84]):
            h = [sum(all(i % d != v for d, v in zip(ds, x)) for i in range(1, k+1))
                 for x in product(*(range(d) for d in ds))]
            self.assertEqual(cobertura(ds, k), min(h))
        self.assertEqual(garantia(60, 7), (Fraction(31, 42), 44, 44, 11025))
        self.assertEqual(garantia(84, 7)[:3], (Fraction(31, 42), 61, 62))
        self.assertEqual(garantia(1, 1), (1, 1, 1, 1))
        self.assertEqual(list(cortos(110, 7)), [])
        self.assertEqual(list(cortos(111, 1)), [6, 20, 21, 110])
        for k, y in ((-1, 7), (25, 0), (False, 3)):
            with self.assertRaises(ValueError):
                garantia(k, y)

    def test_corte_fijo_enganoso(self):
        # q=11, p=23. El multiplicador no altera los bloques al 7.
        a = tuple(range(1, 11))
        b = tuple(23*11*i for i in a)
        self.assertEqual(por_bloques(a), por_bloques(b))
        self.assertEqual({pow(2, x, 23**2) for x in b}, {1})


if __name__ == "__main__":
    unittest.main()

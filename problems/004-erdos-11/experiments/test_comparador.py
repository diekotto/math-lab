import unittest
from fractions import Fraction
from itertools import product
from math import comb, lcm, prod

from certifica25 import R
from comparador import (Patron, _cola, cocientes, comparar, comparar_modelos, fallos_modelo,
                        histograma, intervalo, momentos, verificar_testigo)
from contraste import primos
from contraste25 import ESCALA, por_productos, productos
from criba7 import por_bloques, por_residuos
from verifica import A, cocientes as originales


class Comparador(unittest.TestCase):
    def test_histogramas(self):
        for a in ((1,), (1, 421), (1, 3, 2, 82), A, R):
            self.assertEqual(histograma(a), por_residuos(a))
        self.assertEqual(histograma((1,), 1), (1, 0))

    def test_capacidad(self):
        for k, y in ((9, 3), (10, 3), (25, 5), (50, 7), (122, 11)):
            a = [1+i*lcm(6, 20, 21, 110) for i in range(k)]
            modulos = [p*p for p in (3, 5, 7, 11) if p <= y]
            ninguno = prod(m-1 for m in modulos)
            self.assertEqual(histograma(a, 1), (ninguno,) + (0,)*(k-1) + (prod(modulos)-ninguno,))
            self.assertEqual(cocientes(k, 1, 50), cocientes(k, y, 50))
        self.assertEqual(histograma(range(1, 51), 1), por_bloques(range(1, 51)))

    def test_patrones(self):
        p = Patron(4, {2: (0, 2, 1, 3), 3: (0, 3, 1, 2)})
        self.assertEqual(comparar(p, (1, 7, 2, 3)), "empate")
        self.assertEqual(comparar((1, 2, 3, 4), p), "primera")
        for filas in ({2: (0, 1, 2, 3)}, {**p.codigos, 2: (1, 1, 2, 3)}, {**p.codigos, 3: (1, 2, 3, 9)}):
            with self.assertRaises(ValueError):
                histograma(Patron(4, filas))

    def test_colision_fuera_del_corte(self):
        a, b = (1, 2), (1, 111)
        self.assertEqual(comparar_modelos(histograma(a), histograma(b)), "empate")
        self.assertEqual(comparar(a, b), "indeterminado")
        with self.assertRaisesRegex(ValueError, "cola"):
            verificar_testigo(b, histograma(b))
        verificar_testigo(b, histograma(b, 11), 11)
        self.assertEqual(comparar(a, b, 11), "primera")

    def test_relajacion_en_un_solo_sentido(self):
        distancia = 420*10**100
        self.assertEqual(comparar((1, 2), (1, distancia+21)), "primera")
        self.assertEqual(comparar((1, 21), (1, distancia+2)), "indeterminado")
        self.assertEqual(comparar((1, distancia+2), (1, 21)), "indeterminado")
        self.assertEqual(comparar((1, distancia+2), (4, distancia+5)), "empate")

    def test_histograma_adulterado(self):
        h = histograma(A)
        verificar_testigo(A, h)
        falso = list(h)
        falso[7] += 1
        falso[8] -= 2
        falso[9] += 1
        self.assertEqual(momentos(h)[:2], momentos(falso)[:2])
        with self.assertRaisesRegex(ValueError, "no corresponde"):
            verificar_testigo(A, falso)

    def test_modelo_invalido(self):
        for h in ((1, 2), (9215, 1810), (9216.0, 1809), (9216, 1809, -1), ()):
            with self.assertRaises(ValueError):
                comparar_modelos(h, h)
        with self.assertRaises(ValueError):
            comparar((1,), (1, 2))
        with self.assertRaises(ValueError):
            comparar_modelos(histograma(A), histograma(R, 11))
        for corte, hasta in ((-1, 10), (7, 0), (7, 2.5)):
            with self.assertRaises(ValueError):
                comparar(A, A, corte, hasta)

    def test_cocientes_de_25(self):
        u = cocientes(25)
        self.assertEqual(u[1:], tuple(Fraction(x, 10**9) for x in originales()))
        self.assertEqual(intervalo(histograma(A), u)[:2], (17, 106))
        self.assertLess(intervalo(histograma(A), u)[2], 112)
        self.assertEqual(comparar(A, R, 7, 7), "indeterminado")
        self.assertEqual(comparar(A, R, 11, 11), "primera")
        self.assertEqual(comparar(A, R), "primera")
        self.assertEqual(comparar(R, A), "segunda")

    def test_intervalo_contiene_extremos(self):
        u = cocientes(5)
        for delta in ((3, -1, 0, 2, 0, 0), (-1, 0, 2, -3, 4, -2), (0,)*6):
            m, lo, hi = intervalo(delta, u)
            puntos = []
            for q in product(*[(0, r) for r in u[m+1:]]):
                puntos.append(sum(x*prod(q[:5-j-m]) for j, x in enumerate(delta) if x))
            self.assertEqual((lo, hi), (min(puntos), max(puntos)))

    def test_decide_solo_al_acotar_los_fallos(self):
        a = (14, 21, 23, 26, 28, 30, 33, 39, 44)
        b = (2, 6, 7, 10, 15, 16, 28, 41, 42)
        delta = tuple(x-y for x, y in zip(histograma(a), histograma(b)))
        self.assertTrue(min(momentos(delta)) < 0 < max(momentos(delta)))
        _, lo, hi = intervalo(delta, cocientes(9))
        self.assertTrue(lo < 0 < hi)
        self.assertEqual(comparar(a, b, hasta=17), "indeterminado")
        self.assertEqual(comparar(a, b, hasta=19), "segunda")
        self.assertEqual(comparar(b, a), "primera")

    def test_inversion_de_momentos(self):
        cuadrados = [p*p for p in primos(4000) if p > 7]
        for a in (A, R):
            h = por_residuos(a)
            # Los momentos de las supervivientes se multiplican por primo.
            m = [sum(x*comb(25-j, r) for j, x in enumerate(h))*prod(c-r for c in cuadrados)
                 for r in range(26)]
            s = [sum((-1)**(r-t)*comb(r, t)*m[r] for r in range(t, 26)) for t in range(26)]
            self.assertEqual(tuple(reversed(s)), histograma(a, 4000))

    def test_productos_de_euler(self):
        tabla = productos()
        for a in (A, R, range(1, 26), [*range(1, 25), 27]):
            h = histograma(a)
            verificar_testigo(a, h)
            lo, hi = fallos_modelo(h)
            x, y = por_productos(por_bloques(a), tabla)
            self.assertTrue(0 < lo <= x <= y <= hi < 1)

    def test_cola_por_inclusion_exclusion(self):
        tabla = productos()
        for n, k in ((2, 4), (3, 9), (5, 25), (7, 25), (11, 25), (19, 25), (101, 15), (4000, 8)):
            # Cambiar el comienzo del producto de p > 7 a p > n.
            cuadrados = [p*p for p in primos(max(n, 7)) if p > min(n, 7)]
            factores = []
            for r, (a, b) in enumerate(tabla[:k+1]):
                factor = prod((Fraction(c-r, c) for c in cuadrados), start=Fraction(1))
                peso = (factor if n < 7 else 1/factor)/ESCALA
                factores.append((a*peso, b*peso))
            for m, (lo, hi) in enumerate(_cola(k, n)):
                x = y = 0
                for r, (a, b) in enumerate(factores[:m+1]):
                    x += comb(m, r)*(-b if r % 2 else a)
                    y += comb(m, r)*(-a if r % 2 else b)
                self.assertTrue(0 <= lo <= x <= y <= hi <= 1, (n, m))


if __name__ == '__main__':
    unittest.main()

import unittest
from collections import Counter
from itertools import permutations, product

from certifica25 import A
from certifica26 import B
from comparador import comparar_modelos
from contraste import primos
from criba7 import por_bloques, por_residuos
from cruces import BASE, _transporte, optimizar_cruces


def cotas():
    ps = [p for p in primos(4000) if p >= 11]
    u = [10**9]
    for i in range(6):
        w = u[-1]
        den = (p*p*w+i*(10**9-w) for p in ps)
        u.append(125000+sum((10**9*w+d-1)//d for d in den))
    return u


def perfiles(a):
    return [Counter((x % 6, x % m) for x in a) for m in (20, 21)]


class Cruces(unittest.TestCase):
    def test_saltos(self):
        for r, u in enumerate(cotas()[1:], 2):
            self.assertGreater(u, 0)
            self.assertLess((8*r+1)*u, 10**9)

    def test_ciclo_de_siete(self):
        # Cualquier cambio que use una arista fuera del ciclo empeora el coste inicial.
        n = 7
        pesos = [[BASE*(20 if i == j else 21 if (i+1) % n == j else 1)
                  for j in range(n)] for i in range(n)]
        t = _transporte([1]*n, [1]*n, pesos)
        mejor = max((sum(pesos[i][j] for i, j in enumerate(p)), p)
                    for p in permutations(range(n)))
        self.assertEqual(tuple(fila.index(1) for fila in t), mejor[1])
        self.assertEqual(mejor[0], BASE*21*n)

    def test_contra_emparejamientos(self):
        for a in ((1, 7, 421), (1, 7, 13, 19, 25, 21, 22, 27, 34),
                  (1, 7, 13, 421, 427, 21, 22)):
            # Intercambiar un residuo módulo 21 conservando el de 20 y el de 6.
            celdas = [[x for x in a if x % 6 == r] for r in range(6)]
            inicial = sum(celdas, [])
            rivales = set()
            for ordenes in product(*(permutations(c) for c in celdas)):
                orden = sum(ordenes, ())
                b = [(x+20*((x-y) % 21)) % 420+420*(i+1)
                     for i, (x, y) in enumerate(zip(inicial, orden))]
                self.assertEqual(perfiles(a), perfiles(b))
                rivales.add(por_bloques(b))
            g = por_residuos(optimizar_cruces(a))
            self.assertEqual(g, min(rivales, key=lambda h: h[::-1]))
            for h in rivales-{g}:
                self.assertEqual(comparar_modelos(g, h), "primera")

    def test_testigos_y_limites(self):
        for a in (A, B, (1,), (1, 421, 841), tuple(range(1, 122))):
            b = optimizar_cruces(a)
            self.assertEqual(perfiles(a), perfiles(b))
            self.assertEqual(len(set(b)), len(a))
            if a in (A, B):
                self.assertEqual(por_bloques(b), por_bloques(a))
            else:
                self.assertLessEqual(por_bloques(b)[::-1], por_bloques(a)[::-1])
        with self.assertRaises(ValueError):
            optimizar_cruces(range(1, 123))


if __name__ == '__main__':
    unittest.main()

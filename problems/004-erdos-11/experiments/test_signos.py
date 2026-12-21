import unittest
from itertools import combinations, product
from math import gcd

from contraste37 import LISTAS
from contraste43 import LISTAS as MAYORES
from signos import arcos, orientar
from test_decision import CORTA25, CORTA26


def _directo(a, modulo, m):
    """Probar los dos órdenes cíclicos de los hijos en cada nodo ternario."""
    datos = []
    nodos = set()
    for i, j in combinations(range(len(a)), 2):
        g = gcd(modulo, a[j]-a[i])
        if g % m:
            continue
        r = 1
        while (a[j]-a[i]) % (3*r) == 0:
            r *= 3
        nodo = (r, a[i] % r)
        nodos.add(nodo)
        datos.append((i, j, nodo, g//r))
    for opciones in product((1, -1), repeat=len(nodos)):
        signo = dict(zip(nodos, opciones))
        aristas = []
        for i, j, nodo, u in datos:
            r, _ = nodo
            dif = signo[nodo]*(a[j]//r-a[i]//r)
            aristas.append((i, j) if (dif-u) % 3 == 0 else (j, i))
        while aristas:
            finales = {y for _, y in aristas}
            quedan = [(x, y) for x, y in aristas if x in finales]
            if len(quedan) == len(aristas):
                break
            aristas = quedan
        if not aristas:
            return True
    return False


class Signos(unittest.TestCase):
    def test_todos_los_giros(self):
        pruebas = 0
        for k, modulo, topes in ((4, 12, (8, 9)), (5, 24, (16, 9)), (6, 720, (32, 27, 25))):
            for resto in combinations(range(1, 13), k-1):
                a = (0,)+resto
                if any(len({x % h for x in a}) < k for h in topes):
                    continue
                for m in (1, 2, 3, 4, 6):
                    sol = orientar(a, m)
                    self.assertEqual(sol is not None, _directo(a, modulo, m), (a, m))
                    pruebas += 1
                    if sol:
                        giros, orden = sol
                        for (i, j), (n, b) in arcos(a, m).items():
                            self.assertEqual(orden.index(i) > orden.index(j), bool(giros[n] ^ b))
        self.assertEqual(pruebas, 5470)

    def test_diez(self):
        a = (1, 8, 9, 10, 11, 12, 13, 14, 16, 23)
        self.assertIsNone(orientar(a, 2))
        self.assertIsNotNone(orientar(tuple(range(1, 11)), 2))
        with self.assertRaises(ValueError):
            orientar((0, 1, 2, 9), 1)

    def test_listas(self):
        for k, a in ({25: CORTA25, 26: CORTA26} | LISTAS | MAYORES).items():
            self.assertEqual(orientar(a, 1) is None, k not in (30, 36, 42, 43))
            self.assertEqual(orientar(a, 2) is None, k in (27, 28, 29, 31, 35, 37, 41))
            self.assertEqual(orientar(a, 3) is None, k == 27)

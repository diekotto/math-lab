import unittest
from itertools import combinations, permutations, product
from math import gcd, prod

from compatibilidad import completar


PERIODOS = (6, 20, 21, 110, 156, 136, 342, 253)


def _prefijo(x, h):
    def parte(n):
        while (g := gcd(n, 2*3*5*7 if h == 7 else 6)) > 1:
            n //= g
        return n

    return tuple((v-u)//parte(v-u) for u, v in combinations(x, 2))


def _directo(x, b, h, grupo, primos):
    # Para tres etiquetas, dos valuaciones coinciden en el mínimo.
    # Al reducir cada tramo módulo el orden del grupo no se añade ninguna colisión.
    d = (h-1)//len(grupo)
    niveles = {v for a in range(d) for t in range(d) for v in permutations((a, a, a+t))}
    opciones = set()
    for filas in product(niveles, repeat=len(primos)):
        factores = [prod(q**v[i] for q, v in zip(primos, filas)) for i in range(3)]
        if all(any(((v-u)//b[i]-factores[i]*c) % h == 0 for c in grupo)
               for i, (u, v) in enumerate(combinations(x, 2))):
            a = tuple(m*n for m, n in zip(b, factores))
            if all((t % p == 0) == (m % p == 0) for t, m in zip(a, b) for p in PERIODOS):
                opciones.add(a)
    return opciones


class Compatibilidad(unittest.TestCase):
    def test_compartidos(self):
        def buscar(t, primos):
            x = (0, 5, t)
            return completar(x, _prefijo(x, 3), 3, {1}, primos, PERIODOS)

        self.assertIsNone(buscar(17, [5]))
        self.assertEqual(buscar(35, [5]), (5, 5, 30))
        self.assertIn(buscar(17, [5, 11]), {(5, 11, 12), (11, 5, 12)})
        self.assertIsNotNone(buscar(17, [5, 11, 17]))

    def test_contraste(self):
        for h, grupo, primos in ((3, {1}, [5, 11, 17]), (7, {1, 6}, [11, 13])):
            for t in range(6, 25):
                x = (0, 5, t)
                b = _prefijo(x, h)
                for n in range(len(primos)+1):
                    pool = primos[:n]
                    res = completar(x, b, h, grupo, pool, PERIODOS)
                    esperados = _directo(x, b, h, grupo, pool)
                    self.assertEqual(res is not None, bool(esperados), (x, h, pool))
                    if res:
                        for m, u, (i, j) in zip(b, res, combinations(x, 2)):
                            self.assertTrue(all((u % p == 0) == (m % p == 0) for p in PERIODOS))
                            self.assertTrue(any((j-i-u*c) % (h*m) == 0 for c in grupo))

import unittest
from itertools import combinations
from math import gcd

from aproximacion import (_levantar, _modulos, _parametros, _patrones, _sin_pequenos,
                          aproximar)
from comparador import Patron, _pares, _primos, histograma
from decision import periodos


class Aproximacion(unittest.TestCase):
    def test_completo(self):
        for k, b in ((1, 200), (2, 2), (3, 0)):
            self.assertEqual(aproximar(k, b), tuple(range(1, k+1)))
        self.assertEqual(_parametros(3, 0), (2**32, 22050))
        for k, b in ((0, 0), (2, -1), (2.5, 0), (True, 1)):
            with self.assertRaises(ValueError):
                aproximar(k, b)

    def test_patrones(self):
        patrones = list(_patrones(3, [(2, 4)]))
        self.assertEqual(len({p.codigos[2] for p in patrones}), 24)
        self.assertEqual({histograma(p, 7) for p in patrones}, {histograma((1, 2, 3), 7)})
        self.assertEqual(_modulos(6), {2: 32, 3: 27, 5: 25})

    def test_representantes(self):
        # Base reducida para forzar varios pasos sin tener que cribar hasta 2**32.
        for k in range(3, 8):
            p = Patron(k, {q: tuple(range(k)) for q in _modulos(k) if q < k})
            p.codigos[2] = (1, 0, *range(2, k))
            _, pares = _pares(p)
            a = _levantar(p, 13)
            self.assertEqual(histograma(p, 13), histograma(a, 13))
            self.assertGreater(max(a), k)
            cocientes = []
            for (i, j), g in pares.items():
                n, r = divmod(abs(a[i]-a[j]), g)
                self.assertEqual(r, 0)
                self.assertTrue(all(n % q for q in (2, *_primos(13))))
                cocientes.append(n)
            self.assertTrue(all(gcd(u, v) == 1 for u, v in combinations(cocientes, 2)))
            for d in periodos(113):
                antes = {e for e, g in pares.items() if g % d == 0}
                despues = {(i, j) for i, j in pares if (a[i]-a[j]) % d == 0}
                if antes != despues:
                    self.assertFalse(antes)
                    self.assertEqual(len(despues), 1)

    def test_colision_aislada(self):
        p = Patron(6, {q: tuple(x % m for x in (0, 155, 1, 2, 3, 4))
                       for q, m in _modulos(6).items()})
        a = _levantar(p, 13)
        self.assertEqual(a[:2], (1, 156))
        cambios = [(q, d, i, j) for q, d in zip(_primos(113), periodos(113))
                   for (i, j), g in _pares(p)[1].items() if g % d and (a[i]-a[j]) % d == 0]
        self.assertEqual(cambios, [(31, 155, 0, 1)])

    def test_factores(self):
        for n in range(1, 500):
            for b in (3, 13, 49):
                self.assertEqual(_sin_pequenos(n, b), all(n % d for d in range(2, b+1)))

    def test_fusion(self):
        for k in range(2, 7):
            # La etiqueta j tiene máscara 1 << j. En la fusión se juntan 0 y 1.
            bloques = [1 << j for j in range(k)]
            for s in range(1 << k):
                separados = [0]*(9-k)+bloques
                juntos = [0]*(10-k)+[3]+bloques[2:]
                self.assertEqual(sum((s & x) == s for x in juntos)
                                 - sum((s & x) == s for x in separados), int(s == 3))

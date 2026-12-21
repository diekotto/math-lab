import unittest
from collections import Counter
from fractions import Fraction
from itertools import combinations, islice, product
from math import comb, gcd, isqrt, lcm, prod

from certifica25 import A, R
from certifica26 import B
from comparador import comparar_modelos, histograma
from criba7 import por_residuos
from decision import (_ronda, cola_individual, etapa, firma, modelos, perfil,
                      periodos, provisionales)


CORTA25 = (1, 2, 4, 6, 8, 12, 14, 20, 21, 28, 29, 30, 31, 34, 35, 36, 37,
           38, 39, 40, 43, 45, 47, 53, 63)
CORTA26 = (1, 3, 4, 6, 8, 14, 15, 16, 17, 18, 19, 20, 23, 25, 28, 29, 30,
           31, 32, 33, 34, 40, 42, 44, 45, 47)


class Decision(unittest.TestCase):
    def test_cobertura(self):
        for k, y, m in ((3, 1, 1), (4, 3, 6), (2, 5, 60)):
            directos = {histograma(tuple(1+r+i*m for i, r in enumerate(fila)), y)
                        for fila in product(range(m), repeat=k)}
            self.assertEqual(set(modelos(k, y)), directos)

    def test_busqueda(self):
        for k in range(1, 21):
            self.assertEqual(etapa(k, 3, k, 10), tuple(range(1, k+1)))
        self.assertIsNone(etapa(21, 3, 21, 10))  # Colisión en 5.
        self.assertIsNone(etapa(7, 1, 7, 10))  # Colisión en 3.
        self.assertEqual(etapa(2, 5, 2, 10), (1, 2))
        with self.assertRaises(ValueError):
            etapa(4, 3, 3, 10)

    def test_provisionales(self):
        for k in range(1, 7):
            self.assertEqual(list(islice(provisionales(k), 3)), [tuple(range(1, k+1))]*3)
        primeras, descartadas = {}, set()
        self.assertIsNone(_ronda(2, 3, [(1, 7)], primeras, descartadas))  # 6 no divide M₂.
        self.assertFalse(primeras)
        self.assertEqual(_ronda(25, 7, [R, A], primeras, descartadas), R)
        self.assertEqual(_ronda(25, 71, [R, A], primeras, descartadas), A)
        self.assertEqual(len(descartadas), 1)
        copia = tuple(x+1 for x in A)
        self.assertEqual(_ronda(25, 73, [copia, R], primeras, descartadas), A)
        self.assertEqual(len(primeras), 2)

    def test_cocientes(self):
        self.assertEqual(periodos(11), (6, 20, 21, 110))
        for g in range(1, 50):
            for x in range(1, 60):
                ds = periodos(11)
                m = lcm(*(d for d in ds if g % d == 0))
                prohibidos = {d//gcd(d, m) for d in ds if m % d}
                cumple = x % m == 0 and all((x//m) % b for b in prohibidos)
                directo = all((pow(2, x, p*p) == 1) == (pow(2, g, p*p) == 1)
                              for p in (3, 5, 7, 11))
                self.assertEqual(cumple, directo)
        self.assertEqual(perfil((1, 7, 2, 3), 7), (6, 1, 1, 1, 1, 1))

    def test_repunits(self):
        for m, n in product(range(1, 13), range(1, 28)):
            z = (2**(m*n)-1)//(2**m-1)
            for p, d in zip((3, 5, 7, 11), periodos(11)):
                b = p*p if pow(2, m, p) == 1 else d//gcd(d, m)
                self.assertEqual(z % (p*p) == 0, n % b == 0)

    def test_optimos_y_falso_empate(self):
        for a, pesos in ((A, (253, 38, 5, 2, 2)), (B, (271, 43, 6, 4, 1))):
            self.assertTrue(cola_individual(a, 7))
            self.assertEqual(Counter(perfil(a, 7)), dict(zip((1, 6, 20, 21, 42), pesos)))
            self.assertEqual(firma(por_residuos(a), 7), firma(histograma(a, 13), 13))
        falsa = tuple(x if x != 44 else 464 for x in B)
        self.assertEqual(perfil(falsa, 7), perfil(B, 7))
        self.assertEqual(firma(por_residuos(falsa), 7), firma(por_residuos(B), 7))
        self.assertFalse(cola_individual(falsa, 7))
        distintas = [ij for ij, x, y in zip(combinations(falsa, 2), perfil(falsa, 11),
                                            perfil(B, 11)) if x != y]
        self.assertEqual(distintas, [(24, 464)])
        self.assertNotEqual(firma(histograma(falsa, 11), 11), firma(histograma(B, 11), 11))

    def test_amplitudes(self):
        for a, b, ancho in ((CORTA25, A, 62), (CORTA26, B, 46)):
            self.assertEqual(len(a), len(b))
            self.assertEqual(max(a)-min(a), ancho)
            self.assertEqual(por_residuos(a), por_residuos(b))
            self.assertEqual(histograma(a), por_residuos(a))
            self.assertTrue(cola_individual(a, 7))
        for a, pares in ((CORTA25, [(1, 43), (21, 63)]), (CORTA26, [(3, 45)])):
            self.assertEqual([(x, y) for x, y in combinations(a, 2) if (x-y) % 42 == 0], pares)

    def test_cambio_de_orden(self):
        p = 715827883
        self.assertTrue(all(p % d for d in range(2, isqrt(p)+1)))
        self.assertEqual([d for d in range(1, 63) if pow(2, d, p) == 1], [62])
        local = pow(2, p, p*p)
        self.assertEqual(local % p, 2)
        self.assertNotEqual(pow(2, 62, p*p), 1)
        self.assertEqual(pow(local, 62, p*p), 1)
        self.assertTrue(all((y-x) % 62 for x, y in combinations(CORTA26, 2)))
        self.assertEqual([(x, y) for x, y in combinations(CORTA25, 2) if (y-x) % 62 == 0],
                         [(1, 63)])

    def test_firma_por_subconjuntos(self):
        for k in (3, 9, 10):
            a = tuple(1+6*i for i in range(k))
            cuadrados = (9, 25, 49)
            esperada = []
            for r in range(2, k+1):
                esperada.append(sum(prod(Fraction(m-len({pow(2, x, m) for x in grupo}),
                                                   m if m <= k else m-r)
                                         for m in cuadrados) for grupo in combinations(a, r)))
            self.assertEqual(firma(histograma(a), 7), tuple(esperada))
        self.assertEqual(firma((1, 0), 1), ())
        with self.assertRaises(ValueError):
            firma((0, 0, 9), 3)

    def test_relacion_lineal_en_histogramas(self):
        h = histograma((1, 2, 3), 7)
        b = [0, 0, 329, 264]
        z = [sum((-1)**(r-j)*comb(r, j)*b[r] for r in range(j, 4))
             for j in range(3, -1, -1)]
        g = tuple(x+y for x, y in zip(h, z))
        self.assertEqual([x-y for x, y in zip(firma(g, 7), firma(h, 7))],
                         [Fraction(1, 23)]*2)
        self.assertEqual(comparar_modelos(h, g, 7, 11), "primera")

    def test_cambios_de_signo(self):
        v = (29, -64, 36)
        for z, esperado in ((1, 1), (9, -1), (25, 1)):
            if z > 1:
                v = tuple(x*(z-r) for r, x in enumerate(v, 2))
            self.assertEqual(sum(v), esperado)


if __name__ == '__main__':
    unittest.main()

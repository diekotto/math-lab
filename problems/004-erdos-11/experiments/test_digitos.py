import unittest
from fractions import Fraction
from itertools import combinations, product
from math import gcd, lcm, prod

from criba7 import por_bloques, por_residuos


def firmas(k, m):
    """Un representante por árbol etiquetado, hasta el módulo m (potencia prima)."""
    tabla = {}
    for a in product(range(m), repeat=k):
        firma = tuple(gcd(x-y, m) for x, y in combinations(a, 2))
        tabla.setdefault(firma, a)
    return tabla


def refina(nueva, original):
    return all(x % y == 0 for x, y in zip(original, nueva))


class Digitos(unittest.TestCase):
    def test_refinamiento(self):
        casos = ((3, 2, 10, 3, 3), (4, 2, 103, 27, 15), (4, 3, 58, 13, 6))
        for k, q, total, inyectivos, finales in casos:
            m = q ** (1 + (k-2)//(q-1))
            originales = firmas(k, m)
            nuevos = [f for f in originales if m not in f]
            maximos = [f for f in nuevos if not any(g != f and refina(g, f) for g in nuevos)]
            self.assertEqual((len(originales), len(nuevos), len(maximos)), (total, inyectivos, finales))
            self.assertEqual(max(map(max, maximos)), m//q)
            for f in originales:
                self.assertTrue(any(refina(g, f) for g in maximos))

    def test_realizacion_simultanea(self):
        # Todos los tipos de cuatro etiquetas, incluidas las ramas sin llenar.
        dos = [a for f, a in firmas(4, 8).items() if 8 not in f]
        tres = [a for f, a in firmas(4, 9).items() if 9 not in f]
        modulos = (16, 9, 5, 7, 11, 13, 17, 19)
        L = prod(modulos)
        self.assertEqual(L, lcm(*range(1, 22)))
        pesos = [L//m * pow(L//m, -1, m) for m in modulos]
        for u, v in product(dos, tres):
            codigos = [u, v] + [range(4)] * (len(modulos)-2)
            a = [sum(w*c[i] for w, c in zip(pesos, codigos)) % L + (i+1)*L for i in range(4)]
            for i, j in combinations(range(4), 2):
                comun = gcd(a[i]-a[j], L)
                self.assertEqual(comun, gcd(u[i]-u[j], 8) * gcd(v[i]-v[j], 9))
                self.assertEqual(12 % comun, 0)

    def test_ramas_desiguales(self):
        a = (1, 3, 2, 82)
        b = (385, 351, 212, 178)
        for m, c in ((4, (1, 3, 0, 2)), (3, (1, 0, 2, 4)), (5, range(4)), (7, range(4))):
            self.assertEqual([x % m for x in b], [x % m for x in c])
        for x, h in ((a, (4950, 5040, 911, 122, 2)), (b, (4725, 5388, 888, 24, 0))):
            self.assertEqual(por_residuos(x), h)
            self.assertEqual(por_bloques(x), h)

    def test_inclusion_exclusion(self):
        cuadrados = (9, 25, 49)
        for a in ((1,), (1, 421), (1, 3, 2, 82), range(1, 10), range(1, 4201, 420)):
            k = len(a)
            d = 0
            for r in range(1, k+1):
                comun = prod(Fraction(m-r, m) for m in cuadrados if m > k)
                coeficiente = 0
                for grupo in combinations(a, r):
                    factor = 1
                    for m in cuadrados:
                        bloques = len({pow(2, x, m) for x in grupo})
                        factor *= Fraction(m-bloques, m if m <= k else m-r)
                    coeficiente += factor
                d += (-1)**(r+1) * comun * coeficiente
            self.assertEqual(d, 1 - Fraction(por_residuos(a)[k], prod(cuadrados)))

    def test_corte_insuficiente(self):
        self.assertEqual(por_residuos((1, 111)), por_residuos((1, 2)))
        self.assertEqual(next(d for d in range(1, 121) if pow(2, d, 121) == 1), 110)
        self.assertEqual(pow(2, 111, 121), 2)
        # Incluso copiando los dos códigos exactos módulo 420.
        a, b = 420, 85681
        self.assertEqual((a % 420, b % 420), (0, 1))
        self.assertEqual(pow(2, a, 529), pow(2, b, 529))

    def test_todos_los_modulos_es_mas_fuerte(self):
        dos, tres = (0, 2, 1, 3), (0, 3, 1, 2)
        pares = list(combinations(range(4), 2))
        g = [gcd(dos[i]-dos[j], 8) * gcd(tres[i]-tres[j], 9) for i, j in pares]
        self.assertEqual(g, [6, 1, 1, 1, 1, 2])
        self.assertGreater(g[0], g[1] + g[3])
        a = (1, 7, 2, 3)
        for m in (9, 25, 49):  # El siguiente cuadrado primo ya supera 2**6 - 1.
            self.assertEqual([pow(2, d, m) == 1 for d in g],
                             [pow(2, a[i], m) == pow(2, a[j], m) for i, j in pares])


if __name__ == '__main__':
    unittest.main()

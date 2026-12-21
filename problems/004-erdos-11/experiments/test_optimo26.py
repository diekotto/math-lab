import unittest
from itertools import combinations, permutations, product

from certifica26 import B, I, columnas
from comparador import comparar, momentos, verificar_testigo
from construye26 import construir
from contraste25 import por_productos, productos
from criba7 import por_bloques, por_residuos


class Optimo26(unittest.TestCase):
    def test_construccion(self):
        lista, _ = construir()
        self.assertEqual(lista, B)

    def test_empate_real(self):
        otra = (2, 3, 5, 8, 12, 16, 18, 19, 20, 21, 27, 30, 31,
                32, 34, 35, 38, 42, 46, 48, 49, 53, 57, 59, 61, 64)
        self.assertEqual(por_residuos(otra), por_bloques(B))
        self.assertEqual(comparar(B, otra), "empate")

    def test_empate_aparente(self):
        falsa = tuple(sorted((set(B)-{44}) | {464}))
        h = por_bloques(B)
        self.assertEqual(por_residuos(falsa), h)
        self.assertEqual(pow(2, 464-24, 121), 1)
        with self.assertRaisesRegex(ValueError, "cola"):
            verificar_testigo(falsa, h)
        self.assertEqual(comparar(B, falsa), "indeterminado")
        self.assertEqual(comparar(B, falsa, 11), "primera")

    def test_los_momentos_se_cruzan_antes_del_descarte(self):
        b, i = momentos(por_bloques(B)), momentos(por_bloques(I))
        self.assertGreater(b[2], i[2])
        self.assertLess(b[9], i[9])
        self.assertEqual(comparar(B, I), "primera")

    def test_tamano_de_la_tabla(self):
        with self.assertRaises(ValueError):
            productos(27)
        with self.assertRaises(ValueError):
            por_productos(por_bloques(B), productos(25))

    def test_cobertura_de_las_columnas(self):
        # Deshacer las simetrías y comparar con las tres particiones de cada cuaterna.
        for t, primera in ((1, True), (2, True), (1, False), (0, False)):
            reales = set()
            for a, b, c, d in combinations(range(9), 4):
                if not set(range(5, 5+t)) <= {a, b, c, d}:
                    continue
                for pares in (((a, b), (c, d)), ((a, c), (b, d)), ((a, d), (b, c))):
                    if all(i < 5 or j < 5+t for i, j in pares):
                        reales.add(pares)
            expandidas = set()
            arriba = permutations(range(4)) if primera else [tuple(range(4))]
            for p, q, pares in product(arriba, permutations(range(5+t, 9)), columnas(t, primera)):
                f = p + tuple(range(4, 5+t)) + q
                expandidas.add(tuple(sorted(tuple(sorted((f[a], f[b]))) for a, b in pares)))
            self.assertEqual(expandidas, reales)
            self.assertEqual(len(reales), {0: 255, 1: 90, 2: 40}[t])


if __name__ == '__main__':
    unittest.main()

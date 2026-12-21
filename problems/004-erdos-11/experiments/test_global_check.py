import unittest
from itertools import product

from certifica25 import A
from certifica26 import B
from global_check import A as check_a, B as check_b, optimize, profiles


class GlobalCheck(unittest.TestCase):
    def test_testigos(self):
        self.assertEqual((check_a, check_b), (A, B))

    def test_contra_particiones_etiquetadas(self):
        # Dos bloques por línea y una salida vacía adicional, sin podas por tamaño.
        for sizes in ((2, 1, 1, 1, 2, 0), (3, 0, 0, 1, 1, 1)):
            cells = [{(i, j) for j in range(n)} for i, n in enumerate(sizes)]
            lines = [(0, 1, 2), (3, 4, 5), (0, 3), (1, 4), (2, 5)]
            options = [profiles(sizes, line, 2, 3) for line in lines]

            def splits(line):
                labels = set().union(*(cells[i] for i in line))
                for bits in product((0, 1), repeat=len(labels)-1):
                    a = {x for x, bit in zip(sorted(labels), (1,)+bits) if bit}
                    if len(labels) == 1 or a != labels:
                        yield [a, labels-a, set()]

            for top in (5, 7):
                best = [float("inf")]*(top+1)
                for p, r, x, y, z in product(*(splits(line) for line in lines)):
                    h = [0]*(top+1)
                    for a, b, c in product(cells+[set()]*3, p+r, x+y+z):
                        h[min(top, len(a | b | c))] += 1
                    for i in range(top+1):
                        best[i] = min(best[i], sum(h[j]*140**(j-i) for j in range(i, top+1)))
                self.assertEqual(optimize(sizes, options[:2], options[2:], top), tuple(best))


if __name__ == '__main__':
    unittest.main()

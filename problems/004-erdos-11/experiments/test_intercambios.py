import unittest
from collections import Counter
from itertools import combinations, combinations_with_replacement

from certifica25 import A, R
from criba7 import por_bloques, por_residuos
from intercambios import MASA, PARES, TODOS, cambiar, certificado, divisibilidad, meseta
from separacion import pesos7


def _directo():
    """Un bit por n real. Se quitan dos etiquetas de R y se cuentan intersecciones."""
    def progresion(x, d):
        return (TODOS//((1 << d)-1)) << pow(2, x, d)

    bits = tuple(progresion(x, 9) | progresion(x, 25) | progresion(x, 49) for x in range(420))
    v = [0]*10
    potencias = [pow(2, x, MASA) for x in R]
    for n in range(MASA):
        j = sum(any((n-u) % d == 0 for d in (9, 25, 49)) for u in potencias)
        v[j] |= 1 << n
    assert tuple(t.bit_count() for t in v) == por_residuos(R)[:10]
    w = pesos7()[:26][::-1]
    referencia = sum(t.bit_count()*u for t, u in zip(v, w))
    mejoras = set()
    conteo = Counter()
    for i, j in combinations(R, 2):
        u, z = bits[i], bits[j]
        ambos, uno, ninguno = u & z, u ^ z, ~(u | z)
        e = v+[0, 0]
        m = [(a & ninguno) | (b & uno) | (c & ambos) for a, b, c in zip(e, e[1:], e[2:])]
        base = sum(t.bit_count()*u for t, u in zip(m, w))
        candidatos = []
        for x, b in enumerate(bits):
            altos = (m[9] | (m[8] & b)).bit_count()
            if altos <= 1 and (not altos or (m[9] | m[8] | (m[7] & b)).bit_count() <= 104):
                candidatos.append(x)
        for x, y in combinations_with_replacement(candidatos, 2):
            ambos = bits[x] & bits[y]
            alguno = bits[x] | bits[y]
            if m[9] & alguno or m[8] & ambos:
                continue
            altos = (m[9] | (m[8] & alguno) | (m[7] & ambos)).bit_count()
            if altos > 1 or (altos and
                             (m[9] | m[8] | (m[7] & alguno) | (m[6] & ambos)).bit_count() > 104):
                continue
            coste = base+sum((m[t] & alguno).bit_count()*(w[t+1]-w[t])
                             + (m[t] & ambos).bit_count()*(w[t+2]-w[t+1]) for t in range(10))
            conteo[(coste > referencia)-(coste < referencia)] += 1
            if coste < referencia:
                mejoras.add((i, j, x, y))
    return conteo, mejoras


class Intercambios(unittest.TestCase):
    def test_vecindad(self):
        self.assertEqual(certificado(), (39, {"mejor": 9, "igual": 540, "peor": 7033}))

    def test_meseta(self):
        self.assertEqual(meseta(), 24)

    def test_residuos(self):
        conteo, mejoras = _directo()
        self.assertEqual(conteo, {-1: 9, 0: 540, 1: 7033})
        self.assertEqual(mejoras, {(21, 23, x, y) for x, y in PARES})

    def test_factores(self):
        # La primalidad se comprueba por separado al ejecutar intercambios.py con FLINT.
        ps, ds = divisibilidad()
        self.assertEqual((len(ps), len(ds)), (260, 33))
        for d in ds:
            v = 2**d-1
            for q in (3, 5, 7):
                while v % q == 0:
                    v //= q
            for p in ps:
                if v % p == 0:
                    v //= p
                    self.assertNotEqual(v % p, 0)
            self.assertEqual(v, 1)

    def test_mejora_y_colisiones(self):
        w = pesos7()[:26][::-1]
        r, h = (sum(t*u for t, u in zip(por_residuos(a), w)) for a in (R, cambiar(57, 395)))
        for error in (-2*MASA, 2*MASA):
            self.assertEqual((r+error-(h-error))*10**11//(r+error), 58584289104)
        for q, a, b in ((11, 345, 15), (1093, 383, 19)):
            self.assertEqual(pow(2, a-b, q*q), 1)

    def test_optimos(self):
        for x, y in PARES:
            self.assertEqual(por_residuos(cambiar(x, y)), por_bloques(cambiar(57, 395)))
            self.assertEqual(por_residuos(cambiar(x, y, True)), por_bloques(A))

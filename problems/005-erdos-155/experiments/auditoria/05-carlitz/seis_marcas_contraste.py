"""Auditoría de proofs/seis-marcas.md con una construcción independiente.

Singer por traza cero en F_{q^3}, Bose–Chowla por la recta g + F_q en F_{q^2} y Ruzsa por
el teorema chino. Recorre todas las copias afines normalizadas con 0 y 1 y, para cada una,
todas las elecciones de a y de L-d (no solo la mínima). Comprueba (1) y (2) del teorema.
Ejecutar: python3 -B seis_marcas_contraste.py
"""

from math import gcd


def factores(n):
    res, p = set(), 2
    while p * p <= n:
        while n % p == 0:
            res.add(p)
            n //= p
        p += 1
    if n > 1:
        res.add(n)
    return res


class Cuerpo:
    """F_{p^n} con elementos codificados en base p; busca un polinomio con x primitivo."""

    def __init__(self, p, n):
        self.p, self.n, self.tam = p, n, p**n
        orden = self.tam - 1
        for cola in range(1, self.tam):
            self.cola = [(cola // p**i) % p for i in range(n)]  # x^n = -sum cola_i x^i
            pot, x = [], 1
            for _ in range(orden):
                pot.append(x)
                x = self._por_x(x)
                if x == 1:
                    break
            if x == 1 and len(pot) == orden and len(set(pot)) == orden:
                self.pot = pot
                return
        raise RuntimeError("sin polinomio primitivo")

    def digitos(self, x):
        return [(x // self.p**i) % self.p for i in range(self.n)]

    def codigo(self, ds):
        return sum((d % self.p) * self.p**i for i, d in enumerate(ds))

    def _por_x(self, x):
        ds = self.digitos(x)
        alto = ds[-1]
        nuevo = [0] + ds[:-1]
        return self.codigo([nuevo[i] - alto * self.cola[i] for i in range(self.n)])

    def suma(self, x, y):
        return self.codigo([a + b for a, b in zip(self.digitos(x), self.digitos(y))])

    def resta(self, x, y):
        return self.codigo([a - b for a, b in zip(self.digitos(x), self.digitos(y))])


def es_sidon(marcas, v):
    difs = [(a - b) % v for a in marcas for b in marcas if a != b]
    return len(difs) == len(set(difs))


def singer(p, f):
    q = p**f
    K = Cuerpo(p, 3 * f)
    orden = K.tam - 1
    v = q * q + q + 1

    def traza(i):
        t = 0
        for j in range(3):
            t = K.suma(t, K.pot[(i * q**j) % orden])
        return t

    marcas = sorted({i % v for i in range(orden) if traza(i) == 0})
    assert len(marcas) == q + 1 and es_sidon(marcas, v)
    return marcas, v


def bose(p, f):
    q = p**f
    K = Cuerpo(p, 2 * f)
    orden = K.tam - 1
    subcuerpo = {0} | {K.pot[(q + 1) * k % orden] for k in range(q - 1)}
    g = K.pot[1]
    marcas = sorted(i for i in range(orden) if K.resta(K.pot[i], g) in subcuerpo)
    assert len(marcas) == q and es_sidon(marcas, orden)
    return marcas, orden


def ruzsa(p):
    v = p * (p - 1)
    g = next(g for g in range(2, p) if all(pow(g, (p - 1) // r, p) != 1 for r in factores(p - 1)))
    marcas = []
    for i in range(1, p):
        x = next(x for x in range(i % (p - 1), v, p - 1) if x % p == pow(g, i, p))
        marcas.append(x)
    assert es_sidon(marcas, v)
    return sorted(marcas), v


def casos(marcas, v):
    """Para cada copia afín normalizada con 0, 1, L-2, L da todas las parejas (a, d)."""
    conj = set(marcas)
    for u in marcas:
        for w in marcas:
            r = (w - u) % v
            if u == w or gcd(r, v) != 1:
                continue
            inv = pow(r, -1, v)
            copia = sorted((x - u) * inv % v for x in conj)
            cset = set(copia)
            assert copia[:2] == [0, 1]
            fin = [x for x in copia if (x - 2) % v in cset and x >= 2]
            if not fin:
                continue
            (L,) = fin
            interiores = [x for x in copia if 1 < x < L - 2]
            pares = [(a, L - c) for a in interiores for c in interiores if a < c]
            if not pares:
                continue
            for a, d in pares:
                assert a >= 4 and d >= 5
            yield pares


def resumen(nombre, marcas, v, cota):
    n, peor, igualdad = 0, None, 0
    for pares in casos(marcas, v):
        n += 1
        valor = min((a - 2) * (2 * d - 5) for a, d in pares)
        if cota is not None:
            assert valor >= cota, (nombre, valor, cota)
            igualdad += valor == cota
        peor = valor if peor is None else min(peor, valor)
    return n, peor, igualdad


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O.")
    total_s = total_b = 0
    for p, f in [(5, 1), (2, 3), (7, 1), (3, 2), (11, 1), (13, 1), (2, 4), (5, 2), (3, 3), (2, 5)]:
        q = p**f
        ms, vs = singer(p, f)
        mb, vb = bose(p, f)
        s = resumen("Singer", ms, vs, 6 * f)
        b = resumen("Bose", mb, vb, 2 * f)
        total_s += s[0]
        total_b += b[0]
        print(f"q={q:3d} Singer copias={s[0]:4d} min={s[1]} 6f={6*f} igualdades={s[2]} | "
              f"Bose copias={b[0]:4d} min={b[1]} 2f={2*f} igualdades={b[2]}")
    print("Totales con seis marcas:", total_s, total_b)
    n_r = 0
    for p in (7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43):
        mr, vr = ruzsa(p)
        for pares in casos(mr, vr):
            n_r += 1
            for a, d in pares:
                assert p * (a * (a - 1) // 2)**2 <= (2 * d)**(a - 2) * (a - 1)**d, (p, a, d)
    print("Ruzsa (un generador por primo), copias con seis marcas:", n_r)

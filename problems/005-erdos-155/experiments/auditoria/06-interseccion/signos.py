"""Contraste combinatorio de interseccion-campos.md sobre los conjuntos reales de Singer, Bose-Chowla y Ruzsa.

No usa las fórmulas (3) y (4) de la prueba: construye cada conjunto de Sidon modular desde su cuerpo
y comprueba directamente, para cada exterior x, las consecuencias que la prueba de intersección usa:
  * D es de Sidon módulo v y tiene el tamaño esperado;
  * tau_x es una involución con a lo sumo dos puntos fijos y exteriores distintos dan tau_x distintas;
  * el número de resultados representables c (x+c en D+D) es n/2 + O(1);
  * las correlaciones sum_c (2R_x(c)-1)(2R_x'(c)-1) son pequeñas (del orden de sqrt(q)) salvo para
    un número acotado de parejas por exterior (la prueba acota ese número por 1, 2 o 4).

Uso: python3 -B signos.py
"""

from math import isqrt, sqrt


def factores_primos(n):
    f, d = set(), 2
    while d * d <= n:
        while n % d == 0:
            f.add(d)
            n //= d
        d += 1
    if n > 1:
        f.add(n)
    return f


class Cuerpo:
    """F_{p^k} con un generador g = x; elementos como tuplas de coeficientes."""

    def __init__(self, p, k):
        self.p, self.k, self.N = p, k, p**k - 1
        primos = factores_primos(self.N)
        for cod in range(p**k):
            f = [(cod // p**i) % p for i in range(k)]  # x^k = -(f0 + f1 x + ...)
            self.f = f
            if self._potencia_x(self.N) != self._uno() or self.N == 0:
                continue
            if all(self._potencia_x(self.N // l) != self._uno() for l in primos):
                break
        else:
            raise RuntimeError("sin polinomio primitivo")
        # Tabla de potencias g^i como tuplas y logaritmos.
        self.pot = []
        e = self._uno()
        for _ in range(self.N):
            self.pot.append(e)
            e = self._por_x(e)
        assert e == self._uno() and len(set(self.pot)) == self.N
        self.log = {e: i for i, e in enumerate(self.pot)}
        self.cero = tuple([0] * k)

    def _uno(self):
        return tuple([1] + [0] * (self.k - 1))

    def _por_x(self, e):
        p, k = self.p, self.k
        alto = e[-1]
        nuevo = [0] + list(e[:-1])
        return tuple((nuevo[i] - alto * self.f[i]) % p for i in range(k))

    def _potencia_x(self, n):
        # Exponenciación por cuadrados con multiplicación de polinomios módulo f.
        resultado, base = self._uno(), self._por_x(self._uno()) if self.k > 1 else None
        if self.k == 1:
            base = ((-self.f[0]) % self.p,)
        while n:
            if n & 1:
                resultado = self._mul(resultado, base)
            base = self._mul(base, base)
            n >>= 1
        return resultado

    def _mul(self, a, b):
        p, k = self.p, self.k
        prod = [0] * (2 * k - 1)
        for i, ai in enumerate(a):
            if ai:
                for j, bj in enumerate(b):
                    prod[i + j] = (prod[i + j] + ai * bj) % p
        for d in range(2 * k - 2, k - 1, -1):
            c = prod[d]
            if c:
                prod[d] = 0
                for i in range(k):
                    prod[d - k + i] = (prod[d - k + i] - c * self.f[i]) % p
        return tuple(prod[:k])

    def suma(self, a, b):
        return tuple((x + y) % self.p for x, y in zip(a, b))

    def resta(self, a, b):
        return tuple((x - y) % self.p for x, y in zip(a, b))


def singer(p, e):
    q = p**e
    F = Cuerpo(p, 3 * e)
    v = q * q + q + 1
    D = []
    for i in range(v):
        y = F.pot[i]
        t = F.suma(F.suma(y, F.pot[(i * q) % F.N]), F.pot[(i * q * q) % F.N])
        if t == F.cero:
            D.append(i)
    return q, v, D


def bose(p, e):
    q = p**e
    F = Cuerpo(p, 2 * e)
    v = q * q - 1
    base = {F.cero} | {F.pot[(j * (q + 1)) % F.N] for j in range(q - 1)}
    g = F.pot[1]
    D = sorted(i for i in range(v) if F.resta(F.pot[i], g) in base)
    return q, v, D


def ruzsa(p):
    r = next(r for r in range(2, p) if all(pow(r, (p - 1) // l, p) != 1 for l in factores_primos(p - 1)))
    v = p * (p - 1)
    D = sorted(next(i for i in range(v) if i % (p - 1) == j and i % p == pow(r, j, p)) for j in range(p - 1))
    return p, v, D


def analiza(nombre, q, v, D, n_esperado):
    n = len(D)
    assert n == n_esperado, (nombre, q, n)
    pares = {}
    for i, a in enumerate(D):
        for b in D[i:]:
            s = (a + b) % v
            assert s not in pares, "D no es de Sidon módulo v"
            pares[s] = (a, b)
    Dset, idx = set(D), {c: i for i, c in enumerate(D)}
    mascaras, taus, peor_rep, peor_indef, peor_fijos, diagonales, repetidas = {}, set(), 0, 0, 0, 0, 0
    for x in range(v):
        if x in Dset:
            continue
        m, tau = 0, {}
        for c in D:
            par = pares.get((x + c) % v)
            if par:
                m |= 1 << idx[c]
                a, b = par
                tau[a], tau[b] = b, a
        assert all(tau[tau[a]] == a for a in tau)
        fijos = sum(tau[a] == a for a in tau)
        if fijos > 2:
            # Caso diagonal (tau_x = identidad); la prueba lo admite para O(1) exteriores.
            diagonales += 1
            assert fijos == len(tau)
        else:
            peor_fijos = max(peor_fijos, fijos)
            peor_indef = max(peor_indef, n - len(tau))
            peor_rep = max(peor_rep, abs(2 * bin(m).count("1") - n))
        clave = tuple(sorted(tau.items()))
        repetidas += clave in taus
        taus.add(clave)
        mascaras[x] = m
    xs = list(mascaras)
    # Excepcional: signos iguales u opuestos salvo a lo sumo 3 marcas (|corr| >= n-6),
    # que es lo que da una pareja de discriminantes o fases proporcionales.
    max_normal, socios = 0, {x: 0 for x in xs}
    for i, x in enumerate(xs):
        mx = mascaras[x]
        for y in xs[i + 1:]:
            corr = n - 2 * bin(mx ^ mascaras[y]).count("1")
            if abs(corr) >= n - 6:
                socios[x] += 1
                socios[y] += 1
            else:
                max_normal = max(max_normal, abs(corr))
    exc = max(socios.values())
    print(f"{nombre:6s} q={q:3d} v={v:5d} n={n:3d} ext={len(xs):5d} diag={diagonales} "
          f"tau_repetidas={repetidas} |2#rep-n|<={peor_rep} indef<={peor_indef} fijos<={peor_fijos} "
          f"max|corr| resto={max_normal} ({max_normal / sqrt(q):.2f}*sqrt q) socios(|corr|>=n-6)<={exc}")
    assert diagonales <= 1 and peor_fijos <= 2
    return repetidas, exc


def main():
    # q pequeños: las cotas O(1) y O(sqrt q) solo son indicativas; se miran tendencias.
    for p, e in ((2, 1), (3, 1), (2, 2), (5, 1), (7, 1), (2, 3), (3, 2), (11, 1), (13, 1), (2, 4), (17, 1),
                 (19, 1), (23, 1), (5, 2), (3, 3), (2, 5)):
        q, v, D = singer(p, e)
        analiza("Singer", q, v, D, q + 1)
    for p, e in ((3, 1), (2, 2), (5, 1), (7, 1), (2, 3), (3, 2), (11, 1), (13, 1), (2, 4), (17, 1), (19, 1),
                 (23, 1), (5, 2), (3, 3), (29, 1), (31, 1), (2, 5), (37, 1), (41, 1), (43, 1), (47, 1), (7, 2)):
        q, v, D = bose(p, e)
        analiza("Bose", q, v, D, q)
    for p in (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53):
        q, v, D = ruzsa(p)
        analiza("Ruzsa", q, v, D, p - 1)


if __name__ == "__main__":
    main()

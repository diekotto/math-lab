"""Auditoría del bloque de energía: contrastes numéricos y exactos de las constantes.

Uso: python3 -B comprobaciones.py  (solo biblioteca estándar, menos de un minuto).
Cada comprobación lanza AssertionError si falla.
"""

from fractions import Fraction as Fr
from math import e, exp, sqrt, floor, isqrt, pi, sin

C = 2 * sqrt(2) / 3  # coeficiente de N^{1/4}


# ---------------------------------------------------------------- perfil L
def perfil(pasos=4000, unidades=40):
    """L en [-1, unidades] por el método de pasos: L' = L(u) - L(u-1) en u > 0.

    Cada tramo [k, k+1] se guarda con sus valores laterales en los extremos.
    Trapecio implícito; el tramo [0,1] se compara con la fórmula cerrada.
    """
    h = 1 / pasos
    tramos = [[exp(i * h) - 1 for i in range(pasos + 1)]]  # [-1,0): e^{1+u}-1
    inicio = e - 2  # L(0+)
    for _ in range(unidades):
        prev = tramos[-1]
        cur = [inicio]
        for i in range(pasos):
            a = cur[-1]
            b = (a * (1 + h / 2) - h / 2 * (prev[i] + prev[i + 1])) / (1 - h / 2)
            cur.append(b)
        tramos.append(cur)
        inicio = cur[-1]  # L continua en u >= 0 salvo en 0
    return tramos, h


def simpson(v, h):
    n = len(v) - 1
    return h / 3 * (v[0] + v[-1] + 4 * sum(v[1:n:2]) + 2 * sum(v[2:n:2]))


def comprobar_perfil():
    tramos, h = perfil()
    pasos = len(tramos[0]) - 1
    # Fórmula cerrada en [0,1]: L(s) = e^s (e-1-s) - 1.
    err = max(abs(tramos[1][i] - (exp(i * h) * (e - 1 - i * h) - 1)) for i in range(pasos + 1))
    assert err < 1e-6, err
    def integrales(tr, hh):
        uno = simpson(tr[0], hh) + sum(simpson([x - 1 for x in t], hh) for t in tr[1:])
        dos = simpson([x * x for x in tr[0]], hh) + sum(simpson([x * x - 1 for x in t], hh) for t in tr[1:])
        return uno, dos
    # El trapecio implícito tiene error O(h^2): extrapolación de Richardson con 2h y h.
    grueso = integrales(*perfil(pasos // 2))
    fino = integrales(tramos, h)
    int_L_J, int_L2_J = ((4 * f - g) / 3 for f, g in zip(fino, grueso))
    assert abs(int_L_J - 2 / 3) < 1e-7 and abs(int_L2_J - 2 / 3) < 1e-7, (int_L_J, int_L2_J)
    # |L - 1| <= 2^{-k} en [k, k+1) (efectiva (3)); Cintioli da 0,632^k.
    for k, t in enumerate(tramos[1:21]):
        assert max(abs(x - 1) for x in t) <= 2.0 ** (-k), k
    # ||Delta_h L||^2 = h para pasos h de la malla.
    plano = [0.0] * (4 * pasos) + [x for t in tramos for x in t[:-1]]  # [-5, unidades)
    for hh in (0.25, 1.0, 2.5):
        s = round(hh / h)
        dif = [(plano[i + s] - plano[i]) ** 2 for i in range(len(plano) - s)]
        val = sum(dif) * h  # rectángulos: el integrando tiene saltos
        assert abs(val - hh) < 2e-3, (hh, val)
    # B(z) = -2 int_z^inf (L-1); fórmulas cerradas de perfil.md en [0,2] y lema.
    colas = [simpson([x - 1 for x in t], h) for t in tramos[1:]]
    for k in range(1, 6):
        t = tramos[k + 1]  # tramo [k, k+1]
        resto = sum(colas[k + 1:])
        Bmax = 0.0
        for i in range(0, pasos + 1, 50):
            parcial = simpson([x - 1 for x in t[i:]], h) if pasos - i >= 2 and (pasos - i) % 2 == 0 else None
            if parcial is None:
                continue
            Bz = -2 * (parcial + resto)
            Bmax = max(Bmax, abs(Bz))
            if k == 1:
                s = i * h
                cerrada = 2 * (exp(s) * (e * e - e - e * s + s * s / 2) - 2 * s - 14 / 3)
                assert abs(Bz - cerrada) < 1e-4, (s, Bz, cerrada)  # error O(h^2) de la malla
        assert Bmax <= 2 ** (1 - k) / 100, (k, Bmax)
        if k == 1:
            print(f"perfil: max|B| en [1,2] = {Bmax:.5f} (< 0,01)")
    print(f"perfil: int(L-J) = {int_L_J:.8f}, int(L^2-J) = {int_L2_J:.8f}; contracción 1/2 y lema de B correctos")


# ---------------------------------------------------------------- efectiva.md
def comprobar_efectiva():
    a, c, d = Fr(7, 4), Fr(1, 4), Fr(1, 8)
    I1 = (2 + d / 2) ** 4 / (12 * a * a)
    I2 = (2 + d / 2) ** 7 / (63 * a ** 4)
    assert I1 / 8 == Fr(395307, 6422528)
    resto = (Fr(1177, 2000) - I1 / 8) ** 2 - I2 * (1 + (2 + d) / 64)
    assert resto == Fr(253954587732967, 4511594708992000000) and resto > 0
    final = Fr(4, 9) - c - a / 3 + Fr(1, 20000) + Fr(1177, 2000)
    assert final == Fr(1, 5) - Fr(7, 18000) + Fr(1, 20000) == Fr(1, 5) - Fr(61, 180000)
    # n_* G <= 2W/3 + 8/9 - a/3 para todo W >= 64: W^4 * (exceso) es un polinomio en W.
    # n_* = W^2/2 + 2W/3 + 1/5,  G = 4/(3W) - 2a/(3W^2) + a^3/(15W^4).
    n = [Fr(1, 5), Fr(2, 3), Fr(1, 2)]              # coeficientes de W^0, W^1, W^2
    g = [Fr(a ** 3, 15), Fr(0), -2 * a / 3, Fr(4, 3)]  # G*W^4: W^0..W^3
    prod = [Fr(0)] * 6
    for i, x in enumerate(n):
        for j, y in enumerate(g):
            prod[i + j] += x * y
    obj = [Fr(0)] * 6
    obj[5] += Fr(2, 3)
    obj[4] += Fr(8, 9) - a / 3
    p = [x - y for x, y in zip(prod, obj)]
    assert p[5] == 0 and p[4] == 0 and p[3] < 0, p
    # p[3] W^3 + p[2] W^2 + p[1] W + p[0] < 0 para W >= 64.
    assert p[3] * 64 + abs(p[2]) + abs(p[1]) / 64 + abs(p[0]) / 64 ** 2 < 0
    # Error exponencial de (5).
    assert (16 * 64 + 8 * 1.75) * 2 ** -32 < 1e-4
    # Cota de A decreciente: valor en W = 64.
    Wf = 64.0
    A = float(I1) / (Wf * 0.125) + sqrt(float(I2) * (1 + 2.125 / (Wf * Wf / 64)))
    assert A < 1177 / 2000, A
    # Bloques: t >= 1046.
    assert 2048 + Fr(128, 3) + Fr(1, 5) < 2092
    # Redondeo en N = 2^{8j+6}: c N^{1/4} = 2^{2j+3}/3 exacto.
    for j in range(2, 12):
        N = 2 ** (8 * j + 6)
        r = isqrt(N)
        assert r * r == N
        cN = Fr(2 ** (2 * j + 3), 3)
        umaru = floor(r + cN + Fr(4, 9))
        nuevo = r + cN + Fr(1, 5)
        nuevo_ent = floor(nuevo) if nuevo.denominator != 1 else nuevo - 1
        assert nuevo_ent == umaru - 1
        if j == 3:
            assert (umaru, nuevo_ent) == (32939, 32938), (umaru, nuevo_ent)
    print("efectiva: fracciones, umbral W=64, t>=1046 y 32939 -> 32938 en N=2^30 correctos;"
          f" cota numérica A(64) = {A:.6f}; coeficiente asintótico del exceso {float(p[3]):.4f}/W")


# ---------------------------------------------------------------- traslaciones.md
def comprobar_traslaciones():
    a = Fr(4, 3)
    assert a ** 3 / 3 == Fr(64, 81)  # sqrt(a^3/3) = 8/9
    for H in (8, 12, 30, 200):
        d = (1 - 4 / H) / 10
        th = (-1 + sqrt(1 + 4 * d)) / 2
        # P(x) por integración directa (medida con signo en bloques).
        def P(x, m=400):
            bloques = [(0.0, 1 + th), (2 * H, -th)]
            tot = 0.0
            for s1, w1 in bloques:
                for s2, w2 in bloques:
                    acc = 0.0
                    for i in range(m):
                        u = s1 + (i + 0.5) * H / m
                        for k in range(m):
                            v = s2 + (k + 0.5) * H / m
                            acc += max(abs(u - v) - x, 0)
                    tot += w1 * w2 * acc / (m * m)
            return tot
        assert abs(P(0) - 4 / 3) < 0.02 * H / 30 + 0.01, (H, P(0))
        for x in (0.5, 1.0, 4 / 3, 2.0, 3.0, H / 2, H, 2 * H):
            t = x / H
            if t <= 1:
                cerrada = H * ((1 + 2 * d) * (1 - t) ** 3 / 3 - 2 * d * (2 - t))
                assert abs(P(x, 200) - cerrada) < 0.02 * max(1, H / 30), (H, x)
            # (4): P(x) <= (a-x)_+ + O(1/H) en [0,2], <= 0 después.
            cota = max(4 / 3 - x, 0) + (1.2 * x * x / H if x <= 2 else 0)
            if t <= 1:
                assert cerrada <= cota + 1e-12, (H, x, cerrada, cota)
    # Álgebra final: -(l-1)^2 n + 2(l^2-1)W/3 = 8/9 + 32/(27W) con l = 1+4/(3W), n = W^2/2.
    for W in (Fr(10), Fr(77, 3), Fr(1000)):
        l = 1 + Fr(4, 3) / W
        assert -(l - 1) ** 2 * W * W / 2 + 2 * (l * l - 1) * W / 3 == Fr(8, 9) + Fr(32, 27) / W
    print("traslaciones: P(Ht)/H, desigualdad (4) en la malla, 8/9 = sqrt(a^3/3) y álgebra de la sección 6 correctos")


# ---------------------------------------------------------------- incrementos.md
def comprobar_inversion():
    def raiz(y):  # mayor m con Q(m) = y, Q(x) = x^2 - 2c x^{3/2} + 2c^2 x
        lo, hi = 1.0, 2 * sqrt(y) + 10
        for _ in range(200):
            mid = (lo + hi) / 2
            if mid * mid - 2 * C * mid ** 1.5 + 2 * C * C * mid < y:
                lo = mid
            else:
                hi = mid
        return lo
    filas = []
    for k in (4, 8, 12, 16):
        y = 10.0 ** k
        filas.append(raiz(y) - (sqrt(y) + C * y ** 0.25))
    assert all(abs(x) < 1.0 for x in filas) and abs(filas[-1]) < abs(filas[0])
    # Con 8/9 (Cintioli) el sumando límite es 4/9; con 16/9 es 0.
    print("inversión: m - (sqrt y + c y^{1/4}) =", ", ".join(f"{x:.2e}" for x in filas))


# ---------------------------------------------------------------- huecos.md y puntas.md
def comprobar_huecos():
    def Hd(d):
        Y = d * (d - 1) / 2
        return sqrt(Y) + C * Y ** 0.25 + 4 / 9 - d
    vals = [Hd(1.5 + i * 5.5 / 2000) for i in range(2001)]
    assert min(vals) > 0, min(vals)
    # Cotas racionales citadas para H(3/2) y H(7).
    assert 3 / 5 + 0.94 * 3 / 4 + 4 / 9 - 1.5 > 0 and 4.58 + 0.94 * 2.14 + 4 / 9 - 7 > 0
    # Identidad de la sección 4 y cota 41/40.
    c2 = C * C
    for v in (8 / 3, 3.0, 5.0, 40.0):
        d = (v * C) ** 2
        lhs = (d - C * sqrt(d - c2 / 4)) ** 2 / d - (sqrt(d) - C) ** 2
        mid = c2 * (1 / (2 * (v + sqrt(v * v - 0.25))) - 1 / (4 * v * v))
        rhs = c2 * (v - 1) / (4 * v * v) * (1 + v / (4 * (v - 1) * (v + sqrt(v * v - 0.25)) ** 2))
        assert abs(lhs - mid) < 1e-9 and abs(mid - rhs) < 1e-9, (v, lhs, mid, rhs)
        assert rhs <= 41 / 40 * c2 * (v - 1) / (4 * v * v) + 1e-15
    assert Fr(15, 64) > Fr(41, 160) * Fr(8, 9)
    # Cobertura de la tabla lineal y cota (5) por fuerza bruta.
    for r in (0.1, 0.37, 0.8):
        cob = 2 * r - r * r + (1 - r) ** 3 + 1.5 * r * (1 - r) ** 2
        assert abs(cob - (1 + r * (1 - r) ** 2 / 2)) < 1e-12
    for n, W in ((5, 2.0), (40, 7.3), (300, 30.0)):
        K = lambda u: (4 / (3 * W) - 2 * u / W ** 2 + 2 * u ** 3 / (3 * W ** 4)) if u <= W else 0.0
        izq = n * K(0) + 2 * sum(K(i / n) for i in range(1, int(n * W) + 2))
        der = n * (1 + 4 / (3 * W)) - (4 / 3 - 1 / (2 * n * W)) / W
        assert izq <= der + 1e-12, (n, W, izq, der)
    # Coeficientes: 2 sqrt(17)/3 frente a 2 sqrt 2 (Bado/Cintioli).
    assert 2 * sqrt(17) / 3 < 2 * sqrt(2)
    # puntas (2) y (3): expansiones.
    t = 1e8
    L = 2 * (2 * t - C * sqrt(2 * t - 2 / 9)) ** 2 - 2
    assert abs((L - 8 * t * t + 32 / 3 * t ** 1.5) / t - 32 / 9) < 1e-3
    t = 1e12  # el término lineal pesa (104/9)/sqrt(t) en el cociente
    Lm = 8 * t * t - 32 / 3 * t ** 1.5
    G1 = 2 * (Lm + 2) - 4 * t * (sqrt(4 * t) - sqrt(1 + 17 / 9)) ** 2
    assert abs(G1 / t ** 1.5 - (16 * sqrt(26) - 64) / 3) < 1e-3
    print(f"huecos/puntas: min H(d) en [3/2,7] = {min(vals):.4f} > 0; identidad (11), 41/40, (5) y expansiones correctas;"
          f" 2sqrt17/3 = {2 * sqrt(17) / 3:.4f} < 2sqrt2 = {2 * sqrt(2):.4f}")


# ---------------------------------------------------------------- suavizado.md
def comprobar_suavizado():
    from math import cos
    for w in range(3, 60):
        u = [1 - cos(2 * pi * j / w) for j in range(w)]
        a = sum(x * x for x in u)
        c = sum(u)
        b = sum((u[j] - (u[j - 1] if j else 0)) ** 2 for j in range(w)) + u[-1] ** 2
        assert abs(c - w) < 1e-9 and abs(a - 1.5 * w) < 1e-9 and abs(b - 2 * w * sin(pi / w) ** 2) < 1e-9
    for v in (1 / 4, 1 / 12):
        q = (4 * pi * pi * v) ** (1 / 3)
        val = q / 3 + 2 * pi * pi * v / (3 * q * q)
        assert abs(val - (pi * pi * v / 2) ** (1 / 3)) < 1e-12
        malla = min(x / 3 + 2 * pi * pi * v / (3 * x * x) for x in [q * (0.5 + i / 1000) for i in range(1001)])
        assert malla >= val - 1e-12
    assert Fr(8 * 21, 80) - 1 == Fr(11, 10) and Fr(11, 10) / 12 == Fr(11, 120)
    print("suavizado: pesos de coseno (a, b, c), óptimo en q y exponente 11/120 correctos")


if __name__ == "__main__":
    comprobar_perfil()
    comprobar_efectiva()
    comprobar_traslaciones()
    comprobar_inversion()
    comprobar_huecos()
    comprobar_suavizado()

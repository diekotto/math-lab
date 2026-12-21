"""Auditoría independiente de A4: no importa ningún módulo del laboratorio.

Comprueba histogramas, colisiones desde 11, cocientes F_m/F_{m-1}, densidades
aproximadas y busca rivales con recocido en el modelo relajado Z/20 x Z/21.
Uso: python3 -B auditoria_a4.py [segundos_de_busqueda] [semilla]
"""
import math
import random
import sys
import time
from decimal import Decimal, getcontext
from fractions import Fraction

A = (3, 5, 6, 15, 17, 19, 20, 21, 22, 24, 25, 28, 29, 30, 31, 32, 33, 34, 36, 44, 47, 56, 58, 60, 67)
R = (1, 2, 4, *range(5, 25), 46, 63)
B = (1, 3, 5, 8, 10, 12, 16, 19, 20, 24, 27, 32, 34, 35, 38, 41, 42, 43, 44, 46, 48, 49, 51, 53, 57, 60)
I = tuple(range(1, 27))
TABLAS = {
    A: (420, 1554, 1224, 435, 1226, 2986, 2282, 792, 106, 0),
    R: (420, 1560, 1206, 453, 1221, 2989, 2266, 812, 97, 1),
    B: (420, 1452, 1233, 504, 1051, 2346, 2691, 1106, 216, 6),
    I: (420, 1458, 1215, 522, 914, 2672, 2468, 1106, 236, 14),
}


def histograma_directo(lista):
    """Recorre los 11025 residuos de n y cuenta etiquetas con 9, 25 o 49 | n - 2^a."""
    h = [0] * (len(lista) + 1)
    for n in range(11025):
        h[sum(any((n - pow(2, a, m)) % m == 0 for m in (9, 25, 49)) for a in lista)] += 1
    return h


def primos(n):
    criba = bytearray([1]) * (n + 1)
    criba[:2] = b"\0\0"
    for i in range(2, math.isqrt(n) + 1):
        if criba[i]:
            criba[i*i::i] = bytearray(len(criba[i*i::i]))
    return [i for i, x in enumerate(criba) if x]


def es_primo(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d, s = d // 2, s + 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41):  # determinista < 3.3e24
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    if n % 2 == 0:
        return 2
    for c in range(1, 100):
        x = y = 2
        d = 1
        while d == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            d = math.gcd(abs(x - y), n)
        if d != n:
            return d
    raise RuntimeError(n)


def factoriza(n, out):
    if n == 1:
        return
    if es_primo(n):
        out[n] = out.get(n, 0) + 1
        return
    d = rho(n)
    factoriza(d, out)
    factoriza(n // d, out)


def sin_colisiones(lista):
    """Ningún p >= 11 con p^2 | 2^d - 1 para las diferencias de la lista."""
    difs = {abs(x - y) for x in lista for y in lista if x != y}
    for d in difs:
        f = {}
        factoriza(2**d - 1, f)
        assert math.prod(p**e for p, e in f.items()) == 2**d - 1
        malos = [p for p, e in f.items() if p >= 11 and e >= 2]
        assert not malos, (d, malos)
    return max(difs)


def cocientes(k, tope=10**5):
    """u_m >= sup F_m/F_{m-1}, por la recurrencia de optimo.md §2, con otra cola."""
    ps = [p for p in primos(tope) if p >= 11]
    escala = 10**15
    u = [Fraction(1)]
    for m in range(1, k + 1):
        # c entero por defecto: los sumandos solo crecen. Cociente entero al alza.
        c = math.floor((m - 1) * (1 / u[-1] - 1))
        s = sum(-(-escala // (p * p + c)) for p in ps) + escala // tope + 1
        u.append(Fraction(s, escala))
    return u


def fallos(tope=10**6, k=26, prec=90):
    """F_m aproximados por inclusión y exclusión con primos 11..tope."""
    getcontext().prec = prec
    ps = [p for p in primos(tope) if p >= 11]
    prod = []
    for r in range(k + 1):
        t = Decimal(1)
        for p in ps:
            t *= 1 - Decimal(r) / (p * p)
        prod.append(t)
    return [sum((-1)**r * math.comb(m, r) * prod[r] for r in range(m + 1)) for m in range(k + 1)]


def fallo(h, F):
    k = len(F) - 1
    return sum(Decimal(x) * F[k - j] for j, x in enumerate(h) if j <= k) / 11025


# Modelo relajado: cada etiqueta es (r mod 20, s mod 21); celda = (r mod 2, s mod 3).
def histograma_modelo(puntos, k):
    celdas, P, Q = {}, {}, {}
    for i, (r, s) in enumerate(puntos):
        bit = 1 << i
        celdas[(r % 2, s % 3)] = celdas.get((r % 2, s % 3), 0) | bit
        P[r] = P.get(r, 0) | bit
        Q[s] = Q.get(s, 0) | bit
    a = [(m, 1) for m in celdas.values()] + [(0, 9 - len(celdas))]
    b = [(m, 1) for m in P.values()] + [(0, 25 - len(P))]
    c = [(m, 1) for m in Q.values()] + [(0, 49 - len(Q))]
    h = [0] * (k + 1)
    for x, wx in a:
        for y, wy in b:
            xy = x | y
            w = wx * wy
            for z, wz in c:
                h[(xy | z).bit_count()] += w * wz
    return h


REJILLA = [(r, s) for r in range(20) for s in range(21)]


def puntuador(k, F):
    Ff = [float(f / F[k - 9]) for f in F]  # escala para evitar subdesbordamiento
    return lambda pts: math.log(sum(x * Ff[k - j] for j, x in enumerate(histograma_modelo(pts, k))))


def pulir(pts, puntua):
    """Descenso con el vecindario completo de mover una etiqueta."""
    actual = puntua(pts)
    while True:
        mejor, mov = actual, None
        for i in range(len(pts)):
            viejo = pts[i]
            for c in REJILLA:
                pts[i] = c
                v = puntua(pts)
                if v < mejor - 1e-12:
                    mejor, mov = v, (i, c)
            pts[i] = viejo
        if mov is None:
            return actual
        pts[mov[0]] = mov[1]
        actual = mejor


def recocido(k, lista, F, segundos, semilla):
    rng = random.Random(semilla)
    puntua = puntuador(k, F)
    cota = puntua([(a % 20, a % 21) for a in lista])
    local = pulir([(a % 20, a % 21) for a in lista], puntua)
    assert abs(local - cota) < 1e-12, "el óptimo no es un mínimo local"
    mejor_total = math.inf
    fin = time.time() + segundos
    reinicios = 0
    while time.time() < fin:
        reinicios += 1
        pts = [(rng.randrange(20), rng.randrange(21)) for _ in range(k)]
        actual = puntua(pts)
        T = 2.0
        for _ in range(40000):
            i = rng.randrange(k)
            viejo = pts[i]
            pts[i] = rng.choice(REJILLA)
            nuevo = puntua(pts)
            if nuevo <= actual or rng.random() < math.exp((actual - nuevo) / T):
                actual = nuevo
            else:
                pts[i] = viejo
            T *= 0.99985
        actual = pulir(pts, puntua)
        mejor_total = min(mejor_total, actual)
        if actual < cota - 1e-9:
            return reinicios, math.exp(mejor_total - cota), pts
    return reinicios, math.exp(mejor_total - cota), None


def main():
    segundos = float(sys.argv[1]) if len(sys.argv) > 1 else 60
    semilla = int(sys.argv[2]) if len(sys.argv) > 2 else 2026

    for lista, tabla in TABLAS.items():
        h = histograma_directo(lista)
        assert tuple(h[:10]) == tabla and not any(h[10:]), (lista, h)
        assert h == histograma_modelo([(a % 20, a % 21) for a in lista], len(lista))
    print("Histogramas de A, R, B e I por recorrido de 11025 residuos: coinciden")

    for lista in (A, B):
        print("Sin colisiones desde 11, diferencia máxima", sin_colisiones(lista))

    u = cocientes(26)
    assert all(140 * u[m] < 1 for m in range(17, 27))
    assert all(149 * u[m] < 1 for m in range(18, 27))
    print("u_m * 10^9 de 17 a 26:", [int(x * 10**9) for x in u[17:]])

    F = fallos()
    assert all(F[m] > 0 and F[m] < F[m - 1] / 140 for m in range(17, 27))
    mA, mR = fallo(TABLAS[A], F[:26]), fallo(TABLAS[R], F[:26])
    mB, mI = fallo(TABLAS[B], F), fallo(TABLAS[I], F)
    print(f"1-mu(A)/mu(R) = {1 - mA/mR:.9f}   1-mu(B)/mu(I) = {1 - mB/mI:.9f}")
    print(f"10^44 mu(A) = {mA*Decimal(10)**44:.6f}   10^46 mu(B) = {mB*Decimal(10)**46:.6f}")

    for k, lista, F_k in ((25, A, F[:26]), (26, B, F)):
        reinicios, razon, pts = recocido(k, lista, F_k, segundos, semilla)
        estado = "RIVAL MEJOR" if pts else "ningún rival mejor"
        print(f"k={k}: {reinicios} reinicios en {segundos:.0f} s, mejor/óptimo = {razon:.6f}, {estado}")
        if pts:
            print(pts, histograma_modelo(pts, k))


if __name__ == "__main__":
    main()

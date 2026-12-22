"""Auditoría de las constantes de proofs/cadenas.md, secciones 2 a 4.

Comprueba con aritmética exacta los pasos algebraicos de la sección 3 y, de forma
numérica (no es prueba), que la serie alterna P1-P2+P3-... no baja de 1/e en
[0,1] y que la serie exterior dividida por (1-theta)^2 tampoco.
Ejecutar: python3 -B constantes_cadenas.py
"""

from fractions import Fraction as Fr
from math import e, exp, factorial


def pasos_exactos():
    # Trinomio final t(1/8 - 5t/14 + 13t^2/42).
    a, b, c = Fr(13, 42), Fr(-5, 14), Fr(1, 8)
    assert b * b - 4 * a * c == Fr(-4, 147)
    assert a * Fr(1, 4) + b * Fr(1, 2) + c == Fr(1, 42)
    # e > 8/3 con la suma parcial de la serie de e.
    assert sum(Fr(1, factorial(k)) for k in range(6)) > Fr(8, 3)
    # Cota de Taylor y desigualdad final, numéricamente en (0, 1/2].
    for i in range(1, 5001):
        t = i / 10000
        assert 1 - exp(-t) >= t - t * t / 2 + t ** 3 / 7
        cota = (t - 1 + exp(-t)) / t
        resta = 1 - exp(-t) - t / e + t ** 3 / 6
        assert resta - cota >= t * (1 / 8 - 5 * t / 14 + 13 * t * t / 42) > 0


def serie_interior(t, n=4000, pasos=400):
    """Suma P1-P2+... con K discretizado en n celdas (error O(1/n))."""
    h = 1 / n
    f = [1.0] * n
    total = 0.0
    for j in range(1, pasos + 1):
        pref = [0.0]
        for x in f:
            pref.append(pref[-1] + x * h)

        def integral(lo, hi):
            lo, hi = max(lo, 0.0), min(hi, 1.0)
            if hi <= lo:
                return 0.0
            i, k = lo / h, hi / h
            i0, k0 = int(i), min(int(k), n - 1)
            if i0 == k0:
                return f[i0] * (hi - lo)
            return (pref[k0] - pref[i0 + 1] + f[i0] * (i0 + 1 - i) * h
                    + f[k0] * (k - k0) * h)

        f = [integral((i + 0.5) * h - t, (i + 0.5) * h + 1 - t) for i in range(n)]
        pj = sum(f) * h
        total += pj if j % 2 else -pj
        if pj < 1e-12:
            break
    return total


def serie_exterior(theta, terminos=60):
    """(P1-P2+...)/(1-theta)^2 con P_j(-theta)=(1-j theta)_+^{j+1}/(j+1)!, exacta."""
    s = Fr(0)
    for j in range(1, terminos + 1):
        base = max(1 - j * theta, Fr(0))
        s += (-1) ** (j + 1) * base ** (j + 1) / factorial(j + 1)
    return s / (1 - theta) ** 2


if __name__ == "__main__":
    pasos_exactos()
    print("pasos exactos de la sección 3: correctos")
    print("1/e =", 1 / e)
    minimo = min((serie_interior(k / 20), k / 20) for k in range(21))
    print("interior: mínimo numérico de la serie en t=k/20:", minimo)
    assert abs(serie_interior(0) - 1 / e) < 1e-3 and minimo[0] > 1 / e - 1e-3
    ext = [(float(serie_exterior(Fr(k, 100))), k / 100) for k in range(100)]
    print("exterior: mínimo en theta=k/100:", min(ext), "máximo:", max(ext))
    assert min(ext)[0] > 1 / e - 1e-12 and min(ext)[1] == 0

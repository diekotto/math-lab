"""Auditoría 09 · constantes y cuentas cerradas del bloque de escalas.

Comprueba con la biblioteca estándar las cifras de proofs/raiz.md,
proofs/cuadratica.md, proofs/frecuencia.md, proofs/dos-escalas.md,
proofs/bloques.md y proofs/rangos.md. Uso: python3 constantes.py
"""

from fractions import Fraction
from math import asinh, exp, log, sqrt, isqrt, e

GAMMA = 0.57721566490153286061


def integral_fraccion(n, pasos=20000):
    """Simpson de {y}(1-{y})/y^3 en [n, n+1]."""
    h = 1 / pasos
    f = lambda y: (y - n) * (1 - (y - n)) / y**3
    s = f(n) + f(n + 1)
    for k in range(1, pasos):
        s += (4 if k % 2 else 2) * f(n + k * h)
    return s * h / 3


def main():
    v = asinh(1 / sqrt(2))
    cerrada = GAMMA - 5 / 4 + log(2)
    c = 7 / 2 + 2 * log(2) - 4 * v - exp(-4 * v) + 4 * cerrada
    print(f"raiz.md  c_* = {c:.9f}  (afirmado 2,262033...)")
    assert abs(c - 2.262033) < 5e-7

    # Forma cerrada de cada trozo y de la serie desde n = 2.
    for n in (2, 3, 7, 50):
        a = integral_fraccion(n)
        b = 1 / (2 * n) + 1 / (2 * (n + 1)) - log(1 + 1 / n)
        assert abs(a - b) < 1e-12, (n, a, b)
    serie = sum(1 / (2 * n) + 1 / (2 * (n + 1)) - log(1 + 1 / n)
                for n in range(2, 2_000_000))
    print(f"raiz.md  serie desde 2 = {serie:.9f}, gamma-5/4+log2 = {cerrada:.9f}")
    assert abs(serie - cerrada) < 1e-6

    # Integrales de D^2 en [0,4), [4,8), [8,12).
    trozos = [Fraction(4 * 4 + 2 * 8 * 4, 8), Fraction(8**2 - 4**2, 2),
              Fraction(12**2 - 8**2, 8)]
    assert trozos == [10, 24, 10]

    k = 4 * log(2) + 4 * GAMMA - 2
    print(f"cuadratica.md  4log2+4gamma-2 = {k:.6f}  (afirmado 3,081451)")
    assert abs(k - 3.081451) < 5e-7
    print(f"cuadratica.md  diferencia de constantes = {k - c:.6f}  (afirmado < 0,82)")

    print(f"escalas.md (2)  2-4log2 = {2 - 4 * log(2):.6f}")
    print(f"frecuencia.md  2/sqrt(e)-1 = {2 / sqrt(e) - 1:.6f}  (afirmado 21,3 %)")
    print(f"dos-escalas.md  2(1-sqrt(1/8))^2 = {2 * (1 - sqrt(1 / 8))**2:.6f},"
          f" 9/4-sqrt2 = {9 / 4 - sqrt(2):.6f}")
    assert abs(2 * (1 - sqrt(1 / 8))**2 - (9 / 4 - sqrt(2))) < 1e-15
    print(f"dos-escalas.md  max(C/(16-C),(C+4)/8) con C=9: {max(9 / 7, 13 / 8)}")

    # bloques.md, ejemplo con T=64, S=128, D=10.
    js = [min(64, 128 // d) for d in range(1, 11)]
    Y = sum(2 * j - d for d, j in enumerate(js, 1))
    Z = sum(d * j * j for d, j in enumerate(js, 1))
    print(f"bloques.md  tamaños {sorted(set(js))}, Y^2={Y * Y}, Z={Z}, Y^2-9Z={Y * Y - 9 * Z}")
    assert (Y * Y, Z, Y * Y - 9 * Z) == (314721, 34967, 18)

    # bloques.md (1): 2Y = 4uT - 4^u + 2^u y 2K <= 3 sum 4^i h.
    for u in range(1, 9):
        T = 4**u
        filas = [(d, T // 2**i) for i in range(u) for d in range(2**i, 2**(i + 1))]
        assert sorted(d for d, _ in filas) == list(range(1, 2**u))
        assert all(0 < d < 2 * j for d, j in filas)
        assert 2 * sum(2 * j - d for d, j in filas) == 4 * u * T - 4**u + 2**u
    print("bloques.md  identidad 2Y = 4uT-4^u+2^u comprobada para u<=8")

    # rangos.md, ejemplo 25 y 100.
    filas = [(d, 100) for d in (1, 2, 3)] + [(d, 25) for d in range(4, 14)]
    P = 2 * sum(2 * j - d for d, j in filas)
    ld = -(-P * (P + 1) // 4)
    print(f"rangos.md  P={P}, ceil(P(P+1)/4)={ld}, 85*5625+6*90000={85 * 5625 + 6 * 90000}")
    assert (P, ld) == (2018, 1018586) and 85 * 5625 + 6 * 90000 < ld

    # bloques.md, interpretación asintótica: Y^2/Z - 2 log t -> 4 gamma - 3.
    for t in (10**6, 10**8, 10**10):
        T = (t + 1) // 2
        S = 2 * T
        D = isqrt(S) - 1
        js = [min(T, S // d) for d in range(1, D + 1)] if t <= 10**8 else None
        if js is None:
            continue
        Y = sum(2 * j - d for d, j in enumerate(js, 1))
        Z = sum(d * j * j for d, j in enumerate(js, 1))
        assert min(js) >= isqrt(t - 1) + 1
        print(f"bloques.md  t={t}: Y^2/Z-2log t = {Y * Y / Z - 2 * log(t):.5f}"
              f" (límite 4gamma-3 = {4 * GAMMA - 3:.5f})")


if __name__ == "__main__":
    main()

"""Auditoría 09 · cálculo de la sección 3 de proofs/raiz.md para t finito.

Integra numéricamente D^2 y el término de partes fraccionarias con el
perfil g de la sección 2, y compara (I1 + I2 - 16t/r^2)/8 - 2 log t con
c_* = 2,262033... No incluye el término -O(1/r) del peso, que la prueba
acota aparte. Comprueba también las desigualdades (3) en una malla.
Uso: python3 raiz_finita.py
"""

from math import ceil, sqrt, log, floor, asinh, exp

GAMMA = 0.57721566490153286061
V0 = asinh(1 / sqrt(2))
C_ESTRELLA = 7 / 2 + 2 * log(2) - 4 * V0 - exp(-4 * V0) + 4 * (GAMMA - 5 / 4 + log(2))


def perfil(t):
    r = ceil(sqrt(t))
    U = 4 * t * t / r**2

    def g(x):
        if x < 0:
            return 0.0
        if x < 4:
            return sqrt(x + 8) / 2
        if x < U:
            return sqrt(x)
        return sqrt(U)

    return r, U, (lambda x: g(x) - g(x - 8))


def integra(f, a, b, n):
    """Punto medio en la variable w con x = w^2 (más puntos cerca de 0)."""
    wa, wb = sqrt(a), sqrt(b)
    h = (wb - wa) / n
    s = 0.0
    for k in range(n):
        w = wa + (k + 0.5) * h
        s += f(w * w) * 2 * w
    return s * h


def main():
    for t in (10**4, 10**6):
        r, U, D = perfil(t)
        cortes = [0, 4, 8, 12, U, U + 8]
        frac = lambda x: (r * D(x) - floor(r * D(x))) * (1 - (r * D(x) - floor(r * D(x))))
        I1 = I2 = 0.0
        for a, b in zip(cortes, cortes[1:]):
            n = 400 * r if b <= 12 else 4000 * r
            I1 += integra(lambda x: D(x)**2, a, b, n)
            I2 += integra(frac, a, b, n) / r**2
        valor = (I1 + I2 - 16 * t / r**2) / 8 - 2 * log(t)
        print(f"t={t}: r={r}, (I1+I2-16t/r^2)/8 - 2log t = {valor:.5f}, c_* = {C_ESTRELLA:.5f}")

        # (3): D(x) >= D(x+8) y D(x) >= 0, igualdad en [0,4).
        for k in range(0, 200000):
            x = k * (U + 16) / 200000
            assert D(x) >= -1e-12
            assert D(x) >= D(x + 8) - 1e-12, x
            if x < 4:
                assert abs(D(x) - D(x + 8)) < 1e-12


if __name__ == "__main__":
    main()

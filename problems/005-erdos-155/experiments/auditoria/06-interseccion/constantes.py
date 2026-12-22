"""Comprueba con aritmética exacta las cuentas finales de interseccion.md, cinco-octavos.md e iteracion.md.

Uso: python3 -B constantes.py
"""

from fractions import Fraction as Q
from math import sqrt


def area_franja(h):
    # Área de {(u,w) en [0,1]^2 : |u+w-1| < h/2}: complemento de dos triángulos de cateto 1-h/2.
    return 1 - (1 - h / 2) ** 2


def main():
    # Franja: el área es h - h^2/4.
    for h in (Q(1, 3), Q(1, 7), Q(2, 9)):
        assert area_franja(h) == h - h * h / 4

    # interseccion.md §3: la anchura h = 1/b - 2/b^2 hace que (a+b'-x)/v caiga en I_i.
    for b in range(3, 40):
        h = Q(1, b) - Q(2, b * b)
        assert h / 2 + Q(1, b * b) == Q(1, 2 * b)
        # b(h - h^2/4) <= (2bh+1) alpha  =>  alpha >= b(h-h^2/4)/(2bh+1) -> 1/3.
    cotas = [Q(b) * ((Q(1, b) - Q(2, b * b)) - (Q(1, b) - Q(2, b * b)) ** 2 / 4)
             / (2 * b * (Q(1, b) - Q(2, b * b)) + 1) for b in (10, 100, 1000, 10**6)]
    assert all(x < Q(1, 3) for x in cotas) and Q(1, 3) - cotas[-1] < Q(1, 10**5)
    print("dos tercios: cota de alpha para b=10^6:", float(cotas[-1]))

    # cinco-octavos.md §4: 1 + 2*beta*alpha - beta^2 <= 3 alpha con beta = 1-2 alpha equivale a 3 alpha <= 8 alpha^2.
    for k in range(1, 400):
        a = Q(k, 1000)
        b = 1 - 2 * a
        izquierda = 1 + 2 * b * a - b * b <= 3 * a
        assert izquierda == (3 * a <= 8 * a * a)
    # Y la minoración de la franja: rho(S_h) = 2 beta int w_h dmu - beta^2 (h - h^2/4)
    # con int w_h dmu >= h alpha - h^2/4 da h(2 beta alpha - beta^2) - (2 beta - beta^2) h^2/4.
    for a in (Q(1, 3), Q(7, 20)):
        b = 1 - 2 * a
        for h in (Q(1, 10), Q(1, 50)):
            rho = 2 * b * (h * a - h * h / 4) - b * b * (h - h * h / 4)
            assert rho == h * (2 * b * a - b * b) - (2 * b - b * b) * h * h / 4
    print("cinco octavos: 3a <= 8a^2 <=> a >= 3/8 comprobado en 399 valores racionales")

    # iteracion.md §2: desarrollo de (y-l)(y'-l) con z = 1-y.
    for l in (Q(0), Q(1, 5), Q(1, 3)):
        for mu1, mu2, i1, i2 in ((Q(1, 10), Q(1, 7), Q(1, 4), Q(1, 3)), (Q(0), Q(1, 2), Q(1, 2), Q(1, 2))):
            # M(z z 1_R) >= (1-l)^2... : z(a)z(b) = (y-l)(y'-l) - (1-l)^2 + (1-l)(z(a)+z(b)) reordenado.
            cota = -(1 - l) ** 2 * i1 * i2 + (1 - l) * ((i1 - mu1) * i2 + i1 * (i2 - mu2))
            nu = (1 - l * l) * i1 * i2 - (1 - l) * (mu1 * i2 + i1 * mu2)
            assert cota == nu
    # nu(S_h) >= h(1-2a+2la-l^2) - (1-l^2) h^2/4 usando int w_h dmu <= h a.
    for a in (Q(1, 3), Q(37, 100)):
        for l in (Q(0), a / 2, a):
            for h in (Q(1, 10), Q(1, 100)):
                nu = (1 - l * l) * (h - h * h / 4) - 2 * (1 - l) * h * a
                assert nu == h * (1 - 2 * a + 2 * l * a - l * l) - (1 - l * l) * h * h / 4

    # Recurrencia l -> 1 - 2a + 2la - l^2: incremento decreciente en [0,a] y positivo en l=a
    # exactamente cuando a < (3-sqrt5)/2.
    umbral = (3 - sqrt(5)) / 2
    for k in range(1, 382):
        a = Q(k, 1000)
        inc = lambda l: 1 - 2 * a + (2 * a - 1) * l - l * l
        assert (inc(a) > 0) == (float(a) < umbral)
        assert inc(a) == 1 - 3 * a + a * a
        if inc(a) > 0:
            l, pasos = Q(0), 0
            while l <= a:
                l, pasos = 1 - 2 * a + 2 * l * a - l * l, pasos + 1
                assert pasos < 10**4
    a = Q(381, 1000)
    l, pasos = Q(0), 0
    while l <= a:
        l, pasos = 1 - 2 * a + 2 * l * a - l * l, pasos + 1
    print("iteracion: (3-sqrt5)/2 =", umbral, "; con alpha=0.381 la contradicción llega en", pasos, "pasos")
    print("intersección máxima (sqrt5-1)/2 =", (sqrt(5) - 1) / 2)

    # palabras.md §4: exponentes de los tres costes con M >= q^(3/4) y q^(19/20).
    assert Q(3, 2) - 3 * Q(3, 4) < -Q(1, 5)
    assert Q(1, 100) - Q(1, 30) < 0 and Q(1, 200) <= Q(1, 100)
    print("todas las comprobaciones exactas pasan")


if __name__ == "__main__":
    main()

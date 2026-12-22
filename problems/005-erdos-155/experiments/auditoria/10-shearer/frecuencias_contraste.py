"""Contraste de las cifras de proofs/frecuencias.md y proofs/comparacion.md.

Uso:  python3 -B experiments/auditoria/10-shearer/frecuencias_contraste.py
Aritmética decimal con 60 cifras y series de Taylor; las cotas de truncamiento son despreciables
(|x| <= 5, grado > 80). Las comparaciones racionales de comparacion.md se hacen con Fraction.
"""

from decimal import Decimal as Dec, getcontext
from fractions import Fraction
from math import comb

getcontext().prec = 60
PI = Dec("3.14159265358979323846264338327950288419716939937510582097494")


def sen(x):
    x = Dec(x)
    t, s, k = x, Dec(0), 1
    while abs(t) > Dec(10) ** -70:
        s += t
        t = -t * x * x / ((k + 1) * (k + 2))
        k += 2
    return s


def cos(x):
    return sen(Dec(x) + PI / 2)


def F(n, v, d):
    return sen(v) + (1 - d) * v / (n - 1) + 2 * sen(d * v / 2)


def Fv(n, v, d):
    return cos(v) + (1 - d) / (n - 1) + d * cos(d * v / 2)


def Fvv(n, v, d):
    return -sen(v) - d * d / 2 * sen(d * v / 2)


def minimo_en_v(n, d):
    """Mínimo de F_n(., d) en [4.49, 4.50] (convexa allí): Newton sobre F_v."""
    lo, hi = Dec("4.49"), Dec("4.50")
    assert Fv(n, lo, d) < 0 < Fv(n, hi, d) and Fvv(n, lo, d) > 0 and Fvv(n, hi, d) > 0
    v = (lo + hi) / 2
    for _ in range(60):
        v -= Fv(n, v, d) / Fvv(n, v, d)
    assert lo < v < hi
    return v, F(n, v, d)


def raiz(n, lo, hi):
    """Bisección en un entorno [lo, hi] de la raíz donde F_n(., d) es convexa en [4.49, 4.50]."""
    for _ in range(170):
        m = (lo + hi) / 2
        if minimo_en_v(n, m)[1] < 0:
            lo = m
        else:
            hi = m
    return lo


def main():
    # Raíz x0 de tan x = x en (pi, 3pi/2) y constante de Ma y Yi.
    x0 = Dec("4.49")
    for _ in range(60):
        x0 -= (sen(x0) - x0 * cos(x0)) / (x0 * sen(x0))
    g0 = -2 * sen(x0) / x0
    print(f"x0={x0:.20f} gamma0={g0:.20f}  87/200={Dec(87)/200}  14/33={Dec(14)/33:.6f}")
    assert Dec(14) / 33 < g0 < Dec(87) / 200
    tabla = {6: ("0.0215525621", "0.0215525622", "4.49342671"),
             7: ("0.0609082735", "0.0609082736", "4.49379829")}
    for n, (dm, dp, a) in tabla.items():
        dm, dp, a = Dec(dm), Dec(dp), Dec(a)
        dn = raiz(n, dm - Dec("0.0005"), dp + Dec("0.0005"))
        cF = ((n - 1) * g0 - 2) / (2 * (n - 2))
        print(f"n={n}: d_n={dn:.15f}  en ({dm},{dp})? {dm < dn < dp}   c_n^F={cF:.15f}  d_n>c_n^F? {dn > cF}")
        print(f"   1e12 F(a,d-)={Dec(10)**12*F(n,a,dm):.3f}  1e12 F(a,d+)={Dec(10)**12*F(n,a,dp):.3f}"
              f"  |F_v(a,d+)|={abs(Fv(n,a,dp)):.2e}  min_v F(.,d-)<0? {minimo_en_v(n,dm)[1]<0}"
              f"  min_v F(.,d+)>0? {minimo_en_v(n,dp)[1]>0}")
        # Sección 3: G(x) = b x + sin x - sin(a+ x) + sin(a- x) >= 0 para x>0 (malla densa hasta 70).
        v, _ = minimo_en_v(n, dn)
        c = PI / v
        ap, am, b = c + dn / 2, c - dn / 2, (1 - dn) / (n - 1)
        peor = min((b * x + sen(x) - sen(ap * x) + sen(am * x)) / x
                   for x in (Dec(i) / 200 for i in range(1, 14001)))
        print(f"   v_n={v:.12f}  min G(x)/x en (0,70] con paso 1/200: {peor:.3e}  (b-d={b-dn:.4f})")
    # comparacion.md, sección 2: diferencias racionales para n=7..10.
    L = {6: Fraction(91, 6), 7: Fraction(179, 8), 8: Fraction(307, 10), 9: Fraction(649, 16),
         10: Fraction(415, 8)}
    for n in range(7, 11):
        prog = 1 - Fraction(comb(n, 2)) / L[n]
        cota = ((n - 1) * Fraction(87, 200) - 2) / (2 * (n - 2))
        print(f"n={n}: programa - c_n^F(87/200) = {prog - cota}")
    prog6 = 1 - Fraction(15) / L[6]
    c6 = (5 * g0 - 2) / 8
    print(f"n=6: programa={float(prog6):.6f} < c_6^F={c6:.6f}? {Dec(prog6.numerator)/prog6.denominator < c6}")
    t = Fraction(0)  # polinomio de n>=11
    for tt in range(0, 50):
        n = 11 + tt
        lhs = (2 - Fraction(87, 200)) * (3 * (n - 2) ** 2 + 12) - 4 * n * (n - 2)
        assert lhs == Fraction(139 * tt * tt + 902 * tt + 615, 200)
    print("identidad (139t^2+902t+615)/200 comprobada para t=0..49")


if __name__ == "__main__":
    main()

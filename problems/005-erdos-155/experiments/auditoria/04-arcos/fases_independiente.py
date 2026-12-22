"""Verificación independiente del certificado de proofs/fases.md.

Reescrito desde el texto de la prueba, sin importar experiments/fases.py.
Diferencias deliberadas con el verificador original:
- cotas de pi de 14 decimales en lugar de 3,14159;
- reducción de cos(pi t) a [0, 1/2] con cotas de Taylor de ambos signos;
- malla de 1/1250 en lugar de 1/1000 y resto de interpolación exacto
  (max w_r * omega^2 * paso^2 / 8 con omega acotado por arriba).
Todo en Fraction. Uso: python3 -B fases_independiente.py
"""

from fractions import Fraction as Q
from functools import cache
from math import ceil, factorial

PI_LO = Q(314159265358979, 10**14)
PI_HI = Q(314159265358980, 10**14)
assert PI_LO < PI_HI

V = [(j+1)*(9-j) for j in range(9)]
W = [10*sum(V[j]*V[j+r] for j in range(9-r)) for r in range(9)]

# Tablas copiadas a mano de proofs/fases.md (vía experiments/fases.py): (a_r, b_r, c'_r), r=1..8.
UNO = [(15962156, -31778010, 0), (-4078852, 1075535, 7145387), (-3099629, 684626, 2730005),
       (-2074646, 392357, 1255021), (-1189709, 196088, 547258), (-551433, 80271, 202051),
       (-186755, 24292, 59063), (-34529, 4049, 9188)]
DOS = [(1018220, -2056124, 0), (8603548, -7086686, 0), (-3037623, 673638, 2125138),
       (-2016057, 382331, 732351), (-1141987, 188473, 420713), (-525038, 76520, 120336),
       (-174836, 22757, 41526), (-31673, 3715, 5418)]


def taylor_cos(y, grado):
    return sum(Q((-1)**j) * y**(2*j) / factorial(2*j) for j in range(grado+1))


@cache
def cos_sup(t):
    """Cota superior racional de cos(pi t) para t en [-1, 1]."""
    s = abs(t)
    assert s <= 1
    if s <= Q(1, 2):
        # cos decreciente en [0, pi]: cos(pi s) <= cos(PI_LO s) <= suma par (grado 20).
        v = taylor_cos(PI_LO*s, 10)
    else:
        # cos(pi s) = -cos(pi u), u = 1-s; cos(pi u) >= cos(PI_HI u) >= suma impar (grado 18).
        u = 1-s
        v = -taylor_cos(PI_HI*u, 9)
    return Q(ceil(v*10**12), 10**12)


def reducir(x, r):
    """t en [-1, 1) con 11(x-r)/4 = t mod 2."""
    y = Q(11, 4)*(x-r)
    t = y - 2*((y+1)//2)
    assert -1 <= t < 1
    return t


def verificar(k, U, tabla, E):
    filas = [None] + tabla
    h = Q(2*k-1, 2)
    d = [r//k for r in range(9)]
    c = [0] + [f[2] for f in tabla]
    a = [0] + [f[0] for f in tabla]
    b = [0] + [f[1] for f in tabla]
    assert all(c[r] >= 0 for r in range(1, 9)) and all(c[r] == 0 for r in range(1, k+1))
    T = sum(d[r]*c[r] for r in range(1, 9))
    S = sum(r*b[r] for r in range(1, 9))
    base = Q(W[0], 2) + sum(a[1:]) + S
    assert S < 0

    def P(r, x):
        v = W[r]*cos_sup(reducir(x, r)) - a[r] - b[r]*x - c[r]*max(0, d[r]*h - x)
        if r == k:
            v += T*max(0, h-x)
        if r == 1:
            v += 3*E*max(0, Q(1, 2)-x)
        if r == 3:
            v -= E*max(0, Q(3, 2)-x)
        return v

    # |P_r| < 10^9 en [-1, 13] (masa de eta).
    for r in range(1, 9):
        sup = W[r] + abs(a[r]) + 13*abs(b[r]) + c[r]*max(abs(d[r]*h+1), abs(d[r]*h-13))
        sup += (T*(h+1) if r == k else 0) + (3*E*Q(3, 2) if r == 1 else 0) + (E*Q(5, 2) if r == 3 else 0)
        assert sup < 10**9, (k, r, sup)

    # Comparación de pendientes para tomar b = 0.
    x0 = U - Q(4, 1000)
    assert x0 > h and b[k] < 0 and all(b[r] > 0 for r in range(k+1, 9))
    menor = -W[k] - a[k] - b[k]*x0
    mayor = max([0] + [W[r] - a[r] - b[r]*x0 for r in range(k+1, 9)])
    assert menor - mayor > -Q(S, k), (menor - mayor, -Q(S, k))

    # Puntos de ruptura de las partes lineales en la malla.
    paso = Q(1, 1250)
    for q in [h, Q(1, 2), Q(3, 2)] + [d[r]*h for r in range(1, 9)]:
        assert (q/paso).denominator == 1

    omega_sup = Q(11, 4)*PI_HI
    resto = max(W[1:])*omega_sup**2*paso**2/8

    def J(x, primero):
        return max([0] + [P(r, x) for r in range(primero, 9)])

    nodos = [j*paso for j in range(0, 13*1250+1)]
    integral = Q(0)
    for x, y in zip(nodos, nodos[1:]):
        tramos = [(x, y)] if not (x < U < y) else [(x, U), (U, y)]
        for p, q in tramos:
            primero = 1 if q <= U else k+1
            integral += (q-p)*(J(p, primero)+J(q, primero))/2
    total = base + integral + 13*resto + Q(1, 10)
    print(f"k={k}: S={S}, w0/2+sum a+S={base}, integral de trapecios={float(integral):.6f}, "
          f"resto de interpolación={float(13*resto):.6f}, cota (4)={float(total):.6f}")
    assert total < -40
    return total


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O.")
    verificar(1, Q(1500260, 10**6), UNO, 0)
    verificar(2, Q(2501002, 10**6), DOS, 604623)
    print("Certificado de fases.md confirmado con cotas racionales independientes.")

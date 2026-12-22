"""Certifica por enteros dos cotas de fases. No requiere el optimizador."""

from fractions import Fraction
from functools import cache
from math import factorial


M = 10**6
V = [j*(10-j) for j in range(1, 10)]
W = [10*sum(x*y for x, y in zip(V, V[r:])) for r in range(9)]
UNO = [
    (15962156, -31778010, 0),
    (-4078852, 1075535, 7145387),
    (-3099629, 684626, 2730005),
    (-2074646, 392357, 1255021),
    (-1189709, 196088, 547258),
    (-551433, 80271, 202051),
    (-186755, 24292, 59063),
    (-34529, 4049, 9188),
]
DOS = [
    (1018220, -2056124, 0),
    (8603548, -7086686, 0),
    (-3037623, 673638, 2125138),
    (-2016057, 382331, 732351),
    (-1141987, 188473, 420713),
    (-525038, 76520, 120336),
    (-174836, 22757, 41526),
    (-31673, 3715, 5418),
]


@cache
def coseno(i):
    # Taylor de grado 16 en 3,14159 |i|/(4M), con techo en millonésimas.
    x = 314159*abs(i)
    y = 4*M*10**5
    den = factorial(16)*y**16
    num = sum((-1)**j*x**(2*j)*y**(16-2*j)*(factorial(16)//factorial(2*j))
              for j in range(9))
    return (num*M+den-1)//den


def verificar(k, u, datos):
    filas = [(0, 0, 0)]+datos
    assert len(filas) == 9 and all(c >= 0 for _, _, c in filas)
    assert all(c == 0 for _, _, c in filas[:k+1])
    s = sum(r*b for r, (_, b, _) in enumerate(filas))
    extra = 604623 if k == 2 else 0
    carga = sum(c*(r//k) for r, (_, _, c) in enumerate(filas))
    a, b, _ = filas[k]
    assert b < 0 and s < 0 and all(d > 0 for _, d, _ in filas[k+1:])
    x0 = u-4000
    menor = -(a+W[k])*M-b*x0
    mayor = max([0]+[(W[r]-a)*M-b*x0 for r, (a, b, _) in enumerate(filas) if r > k])
    assert k*(menor-mayor) > -s*M

    def cota(x, primero):
        top = 0
        h = (2*k-1)*M//2
        for r in range(primero, 9):
            a, b, c = filas[r]
            fase = (11*(x-r*M)+4*M) % (8*M)-4*M
            y = W[r]*coseno(fase)-a*M-b*x-c*max(0, (r//k)*h-x)
            if r == k:
                y += carga*max(0, h-x)
            if r == 1:
                y += 3*extra*max(0, M//2-x)
            if r == 3:
                y -= extra*max(0, 3*M//2-x)
            top = max(top, y)
        return top

    area = 0
    for inicio, fin, primero in ((0, u, 1), (u, 13*M, k+1)):
        x = inicio
        y = cota(x, primero)
        while x < fin:
            z = min((x//1000+1)*1000, fin)
            t = cota(z, primero)
            area += (z-x)*(y+t)
            x, y = z, t
    assert max(W[1:])*9**2*3 < 8*10**6
    integral = Fraction(area, 2*M*M)
    base = W[0]//2+sum(a for a, _, _ in filas)+s
    resultado = base+integral+Fraction(13, 3)+Fraction(1, 10)
    print(k, s, base, integral, resultado)
    assert resultado < -40


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O.")
    verificar(1, 1500260, UNO)
    verificar(2, 2501002, DOS)

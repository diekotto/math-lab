"""Certificado racional del resto de la tabla y los márgenes de los dos cortes."""

from fractions import Fraction as Q
from math import comb, factorial


def bernstein(n, x, sign):
    # sign = +1 para la cota superior y -1 para la inferior.
    p = [Q(0)] * (n + 1)
    p[:3] = [-sign * (x * x - x), sign * x, -sign * Q(1, 2)]
    for i in range(n):
        term = sign * Q((-1)**i, factorial(i))
        p[i] += (Q(14, 3) + Q(sign, 200)) * term
        p[i + 1] += 2 * term
    for k in range(n + 1):
        yield sum(p[i] * Q(comb(k, i), comb(n, i)) for i in range(k + 1))


def check():
    a, b = Q(27182, 10000), Q(27183, 10000)
    partial = sum(Q(1, factorial(i)) for i in range(8))
    if not a < partial < partial + Q(9, 8 * factorial(8)) < b:
        raise ArithmeticError(partial)
    for n, x, sign in ((8, b, 1), (9, a, -1)):
        floor = [y * 10**5 // 1 for y in bernstein(n, x, sign)]
        print(n, *floor)
        if min(floor) <= 0:
            raise ArithmeticError(n, floor)
    reserve = Q(13, 10) - Q(32, 900) * Q(13, 3)**2
    inverse = Q(15, 64) - Q(41, 160) * Q(8, 9)
    if reserve <= Q(5, 8) or inverse <= 0:
        raise ArithmeticError(reserve, inverse)
    print("Márgenes", reserve - Q(5, 8), inverse)


if __name__ == "__main__":
    check()

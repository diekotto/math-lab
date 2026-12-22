"""Contrasta Q y el presupuesto de pares de los ejemplos cuadráticos."""

from collections import Counter
from decimal import Decimal
from itertools import combinations
from math import isqrt


def cuenta(n):
    pares = Counter(j*j-i*i for i, j in combinations(range(1, n+1), 2))
    subtotal = 0
    for y in range(1, n*n+1):
        subtotal += pares[y]
        por_filas = sum(min(n-d, (y//d-d)//2) for d in range(1, isqrt(y)+1))
        assert por_filas == subtotal


def ejemplo(n):
    u = Decimal(2*n).ln()/2+Decimal("0.0772156649015328606065")+Decimal(n)**Decimal("-0.2")
    valores = [u*i*i for i in range(2, n)]
    assert all(Decimal("1e-12") < x-int(x) < 1-Decimal("1e-12") for x in valores)
    cola = [int(x) for x in valores]
    pares = Counter(y-x for d in (1, 2) for x, y in combinations([0, d, *cola], 2))
    total = 0
    for x, cantidad in sorted(pares.items()):
        total += cantidad
        assert total <= x
    assert total == n*(n-1)
    print(n, total, cola[-1])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O.")
    for m in (16, 64, 128):
        cuenta(m)
    for m in (16, 64, 256, 512):
        ejemplo(m)

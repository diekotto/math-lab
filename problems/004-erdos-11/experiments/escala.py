"""Cota uniforme de la pérdida de usar k consecutivas. Véase proofs/asintotica.md."""
from fractions import Fraction
from itertools import count, product
from math import isqrt, lcm, prod

from comparador import _primos
from decision import periodos


def cobertura(ds, n):
    """Mínimo de supervivientes en 1..n al elegir una clase por periodo."""
    tablas = []
    for d in ds:
        bloques = [0]*d
        for j in range(n):
            bloques[j % d] |= 1 << j
        tablas.append(bloques)
    return n-max(_union(eleccion).bit_count() for eleccion in product(*tablas))


def _union(mascaras):
    v = 0
    for m in mascaras:
        v |= m
    return v


def cortos(k, y):
    """Periodos < k omitidos, con multiplicidad. La parte grande es solo de referencia."""
    for p, d in zip((3, 5, 7), (6, 20, 21)):
        if p > y and d < k:
            yield d
    # Cola109.lean excluye todos los p >= 11 de periodo hasta 109.
    vistos = set()
    for d in range(110, k):
        v = 2**d-1
        p = 3
        while p*p <= v:
            if v % p == 0:
                v //= p
                if p > max(7, y) and p not in vistos and v % p == 0:
                    vistos.add(p)
                    yield d
                while v % p == 0:
                    v //= p
            p += 2


def garantia(k, y):
    """Devuelve gamma_P, r-, r+ y una cota racional para f(C_k)/inf f(A)."""
    if type(k) is not int or type(y) is not int or k < 1 or y < 1:
        raise ValueError("Se necesita un tamaño y un corte enteros positivos")
    ds = periodos(y)
    m = lcm(*ds)
    gamma = Fraction(cobertura(ds, m), m)
    superior = int(k*gamma)
    inferior = cobertura(ds, k)
    for d in cortos(k, y):
        inferior -= (k+d-1)//d
        if inferior <= 0:
            inferior = 0
            break
    candidatos = (p for p in count(max(y, isqrt(k), 2)+1)
                  if all(p % q for q in range(2, isqrt(p)+1)))
    for _ in range(2*k):
        ultimo = next(candidatos)
    ratio = prod(p*p for p in _primos(y))*Fraction(2*ultimo**2, k)**(superior-inferior)
    return gamma, inferior, superior, ratio

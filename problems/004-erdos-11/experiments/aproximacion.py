"""Algoritmo determinista de proofs/aproximacion.md. Coste exponencial."""
from fractions import Fraction
from itertools import permutations
from math import ceil, factorial, gcd, isqrt, prod

from comparador import Patron, _pares, _primos, histograma


def _parametros(k, b):
    n = 4*k
    while len(reserva := [p for p in _primos(n) if p > k]) < 2*k:
        n *= 2
    ultimo = reserva[2*k-1]
    alpha = Fraction(k, 2*ultimo**2)
    elegibles = [p for p in _primos(n) if p*p > k]
    minimo = max(alpha**k, Fraction(factorial(k), prod(elegibles[:k])**2))
    umbral = max(2**16*k**4, ultimo+1, 4*2**b/alpha**2)
    base = 2
    while base < umbral:
        base *= base
    return base, ceil(4*k*2**b/minimo)


def _modulos(k):
    return {q: q**(1+(k-2)//(q-1)) for q in (2, *_primos(k))}


def _patrones(k, bases):
    if not bases:
        yield Patron(k, {})
        return
    (q, m), *resto = bases
    for p in _patrones(k, resto):
        for fila in permutations(range(m), k):
            yield Patron(k, p.codigos | {q: fila})


def _sin_pequenos(n, base):
    if n <= base:
        return n == 1
    return all(n % d for d in range(2, min(base, isqrt(n))+1))


def _levantar(p, base):
    k, pares = _pares(p)
    modulos = _modulos(k)
    t = prod(modulos.values())
    pesos = {q: t//m * pow(t//m, -1, m) for q, m in modulos.items()}
    a = []
    anteriores = 1
    for i in range(k):
        r = sum(p.codigos.get(q, range(k))[i]*u for q, u in pesos.items()) % t
        for y in range(base**(430*k)):
            x = 1+r+t*y
            acumulado = anteriores
            for j, z in enumerate(a):
                n = abs(x-z)//pares[j, i]
                if gcd(n, acumulado) != 1 or not _sin_pequenos(n, base):
                    break
                acumulado *= n
            else:
                a.append(x)
                anteriores = acumulado
                break
        else:
            raise ArithmeticError("No se encontró representante en la caja")
    return tuple(a)


def aproximar(k, b):
    """Devuelve exponentes con fallo a lo sumo (1 + 2**(-b)) veces el ínfimo."""
    if type(k) is not int or k < 1 or type(b) is not int or b < 0:
        raise ValueError("Se necesita tamaño positivo y precisión entera no negativa")
    if k == 1:
        return (1,)
    base, corte = _parametros(k, b)
    bases = [(q, m) for q, m in _modulos(k).items() if q < k]
    mejor = min(_patrones(k, bases), key=lambda p: histograma(p, corte)[k])
    return _levantar(mejor, base)

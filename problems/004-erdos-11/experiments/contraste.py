"""Contraste de la aritmética de las secciones 1 y 2 por otros métodos."""
from decimal import Decimal, ROUND_CEILING, getcontext
from itertools import product

from verifica import A


def primos(hasta):
    criba = bytearray([1]) * (hasta+1)
    for p in range(2, hasta+1):
        if criba[p]:
            yield p
            for i in range(p*p, hasta+1, p):
                criba[i] = 0


def factores():
    # Para d par separamos dos factores impares coprimos.
    restos = [2**d-1 for d in range(1, 65, 2)]
    for k in range(1, 33):
        restos.extend([2**k-1, 2**k+1])
    for p in primos(200000):
        for i, n in enumerate(restos):
            if p >= 11:
                assert n % (p*p) != 0
            while n % p == 0:
                n //= p
            restos[i] = n
    assert [n for n in restos if n >= 200000**3] == [2**61-1]
    # Todo divisor primo de 2^61-1 es 1 módulo 61 por el orden de 2.
    for j in range(1, 1400000//61+1):
        assert (2**61-1) % (61*j+1)
    assert 1400000**3 > 2**61-1
    # Cada resto distinto de 1 tiene a lo sumo dos factores primos.
    for n in restos:
        if n > 1:
            assert any(all(i*i % m != n % m for i in range(m)) for m in range(3, 150))


def razon(k=25):
    getcontext().prec = 24
    getcontext().rounding = ROUND_CEILING
    ps = [p for p in primos(5000) if p > 7]
    q = Decimal(1)
    for i in range(k):
        # q / (i + (p²-i)q) crece con q. Evaluamos la fracción
        # como cociente de enteros para que solo se redondee la división.
        a, b = q.as_integer_ratio()
        q = sum(Decimal(a)/(i*b+(p*p-i)*a) for p in ps) + Decimal(1)/5000
        if i >= 16:
            assert 140*q < 1
        if i >= 17:
            assert 149*q < 1
        if i == 16:
            print("Cota alternativa en 17", q)


def histograma(exponentes):
    tablas = []
    for modulo, periodo in [(9, 6), (25, 20), (49, 21)]:
        assert next(i for i in range(1, modulo) if pow(2, i, modulo) == 1) == periodo
        tablas.append([sum(1 << j for j, a in enumerate(exponentes) if a % periodo == r)
                       for r in range(periodo)] + [0]*(modulo-periodo))
    h = [0]*10
    for x, y, z in product(*tablas):
        h[(x | y | z).bit_count()] += 1
    return h


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O")
    factores()
    razon()
    assert histograma(A) == [420, 1554, 1224, 435, 1226, 2986, 2282, 792, 106, 0]
    assert histograma([1, 2, *range(4, 25), 46, 63]) == [420, 1560, 1206, 453, 1221, 2989, 2266, 812, 97, 1]
    print("Órdenes, histogramas y cuadrados comprobados")

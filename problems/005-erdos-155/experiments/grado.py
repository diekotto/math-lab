"""Comprueba un paso primitivo y las dos zonas extremas sin recorrer todo el periodo."""

from math import isqrt, prod

Q = 2**10
q = Q**7
v = q*q-1
pol = 2**140+275
y = 49728185546980417808853315837197433304370
r = 108386337694979345473896088211399752466994


def mul(x, z):
    p = 0
    while z:
        if z & 1:
            p ^= x
        z >>= 1
        x <<= 1
        if x > v:
            x ^= pol
    return p


def potencia(x, n):
    t = 1
    while n:
        if n & 1:
            t = mul(t, x)
        x = mul(x, x)
        n >>= 1
    return t


def traza(x):
    return potencia(x, q) ^ x


def marcas(beta, limite):
    # La salida lineal empaqueta el paso y las dos trazas en tres bloques de 140 bits.
    def mapa(x):
        z = mul(y, x)
        return mul(x, beta) | traza(z) << 140 | traza(mul(y, z)) << 280

    tablas = []
    for inicio in range(0, 140, 14):
        tabla = [0]
        for j in range(inicio, inicio+14):
            z = mapa(1 << j)
            tabla += [t ^ z for t in tabla]
        tablas.append(tabla)

    izquierda, derecha = [], []
    x = 1
    for i in range(limite+1):
        salida = 0
        for tabla in tablas:
            salida ^= tabla[x & 16383]
            x >>= 14
        if (salida >> 140) & v == 1:
            izquierda.append(i)
        if salida >> 280 == 1:
            derecha.append(i)
        x = salida & v
    assert x == potencia(beta, limite+1)
    return izquierda, derecha


def comprobar():
    factores = [3, 5, 5, 11, 29, 31, 41, 43, 71, 113, 127, 281, 86171, 122921, 7416361, 47392381]
    assert prod(factores) == v
    assert all(p % a for p in factores for a in range(2, isqrt(p)+1))
    beta = mul(y ^ r, potencia(y, v-1))
    assert beta == 506429853138554644683879171814107960444440
    assert potencia(beta, v) == 1
    assert all(potencia(beta, v//p) != 1 for p in set(factores))
    assert potencia(y, Q) == y ^ 1 and traza(r) == 0
    u = mul(y, y) ^ y
    inv = potencia(u, v-1)

    def f(x):
        return x ^ mul(inv, mul(x, x) ^ x)

    assert f(potencia(r, Q)) == r and f(f(f(r))) ^ f(f(r)) == r
    w = Q*Q-1
    s = (v//w)*((w-8*Q-1)//63)
    assert potencia(beta, v-s) == y and mul(y, beta) == y ^ r
    assert v-s+2 == 1371845682851769869231844106059875344170879
    print(beta, v-s+2)
    positivo = marcas(beta, 2*Q**2)
    negativo = marcas(potencia(beta, v-1), Q**2)
    assert positivo == ([0, 1, Q**2], [0, 2, 2*Q**2])
    assert negativo == ([0], [0, Q-1])
    print(positivo, negativo)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O.")
    comprobar()

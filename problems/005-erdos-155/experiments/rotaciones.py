"""Contrasta las órdenes en el infinito y la reducción de exponentes en el ejemplo finito."""

from itertools import product

from grado import Q, mul, potencia, q, traza, v, y, r


def ordenes(bits):
    longitud = 1
    filas = []
    for i, bit in enumerate(bits):
        if not i:
            continue
        longitud = longitud + 1 if bit == bits[i-1] else 1
        if i >= 2:
            filas.append((0, longitud) if bit else (longitud, 0))
    return filas


def identidades(n, tope):
    tablas = [ordenes(bits) for bits in product(range(2), repeat=n+2)
              if bits[0] != bits[1] or bits[1] != bits[2]]
    for A in (1, 2, 4):
        permitidas = []
        for c in product(range(-tope, tope+1), repeat=n):
            for tabla in tablas:
                a = sum((x-i%2)*z for i, ((x, _), z) in enumerate(zip(tabla, c)))
                b = A + sum((x-1+i%2)*z for i, ((_, x), z) in enumerate(zip(tabla, c)))
                if [a, b, 0].count(min(a, b, 0)) == 1:
                    break
            else:
                permitidas.append(c)
        posibles = {(0,)*n}
        for i in range(0, n, 2):
            if A <= tope:
                posibles.add((0,)*i + (A,) + (0,)*(n-i-1))
            if i+1 < n and A%2 == 0 and A//2 <= tope:
                posibles.add((0,)*i + (A//2, -A//2) + (0,)*(n-i-2))
        assert set(permitidas) == posibles
        print(n, A, len(permitidas))


def rotar():
    beta = mul(y ^ r, potencia(y, v-1))
    conjugadas = [potencia(beta, Q**i) for i in range(3)]
    casos = 0
    for alfa in (1, 2):
        for j in (-Q**2, 1-Q, -7, 0, 1, 2, 3, Q//3, Q**2//3, Q**2):
            x = mul(potencia(y, alfa), potencia(beta, j%v))
            assert (traza(x) == 1) == (j in ((0, 1, Q**2) if alfa == 1 else (1-Q, 0, 2)))
            for t, d in product((0, 1, 4, 9), (1, 2, 3, 5)):
                n = (d*j) << t
                z = potencia(y, (alfa*d) << t)
                for b in conjugadas:
                    n, c = divmod(n+Q//2, Q)
                    z = mul(z, potencia(b, (c-Q//2)%v))
                if n:
                    continue
                assert z == potencia(x, d << t)
                if traza(x) == 1:
                    assert potencia(z, q) == potencia(x ^ 1, d << t)
                casos += 1
    print(casos)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O.")
    identidades(3, 4)
    identidades(5, 2)
    rotar()

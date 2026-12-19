"""Contrasta las dos cuentas locales de proofs/direcciones.md."""

from functools import reduce
from itertools import combinations
from operator import xor


def bloques():
    aristas = [(x, x | (1 << i)) for x in range(16) for i in range(4) if not x >> i & 1]
    indice = {e: 1 << k for k, e in enumerate(aristas)}
    cuadrados = []
    for a, b in combinations((1, 2, 4, 8), 2):
        for x in range(16):
            if not x & (a | b):
                mascara = (indice[x, x+a] | indice[x, x+b] |
                           indice[x+a, x+a+b] | indice[x+b, x+a+b])
                cuadrados.append((mascara, x == 0 and a < 4 <= b))

    # Cambiar dos aristas en el origen produce los cuatro cuadrados pares.
    grafo = sum(bit for (x, y), bit in indice.items() if not (x & ((x ^ y)-1)).bit_count() % 2)
    grafo ^= indice[0, 1] | indice[0, 2]
    vacios_posibles = [q for q, par in cuadrados if par]
    if any(((grafo & q).bit_count() % 2 == 0) != par for q, par in cuadrados):
        raise ValueError("Patrón inicial incorrecto")

    # Dos grafos del mismo patrón se diferencian en un corte. Usamos código Gray.
    estrellas = [sum(bit for e, bit in indice.items() if x in e) for x in range(16)]
    total = maximo = ponderado = 0
    for i in range(1 << 15):
        if i:
            grafo ^= estrellas[(i & -i).bit_length()]
        if any(grafo & q == q for q in vacios_posibles):
            continue
        total += 1
        z = sum(not grafo & q for q in vacios_posibles)
        d = (grafo & estrellas[0]).bit_count()
        maximo = max(maximo, grafo.bit_count() + 2*z)
        ponderado = max(ponderado, grafo.bit_count() + 2*z + 2*d)
    return total, maximo, ponderado


def bolas():
    bolas_cerradas = [(1 << x) | sum(1 << (x ^ (1 << i)) for i in range(5))
                      for x in range(32)]
    # Basta trasladar un punto al origen. Con ocho centros la cota es inmediata.
    return [32 - max(reduce(xor, grupo, bolas_cerradas[0]).bit_count()
                     for grupo in combinations(bolas_cerradas[1:], n-1))
            for n in range(1, 8)]


if __name__ == "__main__":
    resultado = bloques(), bolas()
    if resultado != ((20608, 22, 26), [26, 20, 14, 8, 10, 8, 6]):
        raise ValueError(resultado)
    print("Bloques admisibles y máximos", *resultado[0])
    print("Mínimos del complemento por número de centros", *resultado[1])

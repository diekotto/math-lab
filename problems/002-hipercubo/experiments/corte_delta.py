"""Reconstruye el corte entre las dos caras del bit 0 de Bil812 en Q8."""

from collections import Counter
from itertools import combinations

from mitades import emparejar
from otras_mitades import cara
from verificar_desplazamientos import leer_original


def delta(cubo, vertices):
    return {(x, y) for x, y in cubo if (x in vertices) != (y in vertices)}


def comprobar_q3():
    aristas = [(x, y) for x, y in combinations(range(8), 2) if (x ^ y).bit_count() == 1]
    caras = [{(x, y) for x, y in aristas if x & bit == y & bit == v}
             for bit in (1, 2, 4) for v in (0, bit)]
    impares = 0
    for mascara in range(1 << len(aristas)):
        b = {e for i, e in enumerate(aristas) if mascara >> i & 1}
        if not all(len(cara & b) % 2 for cara in caras):
            continue
        impares += 1
        for n in (6, 7):
            for t in combinations(range(8), n):
                dentro = {(x, y) for x, y in aristas if x in t and y in t}
                if len(dentro & b) - len(dentro - b) >= n:
                    raise ValueError((b, t))
    if impares != 128:
        raise ValueError(impares)
    print("Q3 · 4096 subgrafos, 128 con todas las caras impares")


if __name__ == "__main__":
    comprobar_q3()
    original = leer_original()
    baja, alta = (cara(original, 0, v) for v in (0, 1))
    bits = [1 << i for i in range(8)]
    cubo = {(x, x+i) for x in range(256) for i in bits if not x & i}
    for mitad in (baja, alta):
        lados = Counter()
        for i, j in combinations(bits, 2):
            for x in range(256):
                if not x & (i | j):
                    cuadrado = {(x, x+i), (x, x+j), (x+i, x+i+j), (x+j, x+i+j)}
                    lados[len(cuadrado & mitad)] += 1
        if len(mitad) != 682 or not mitad <= cubo or lados != {1: 301, 3: 1491}:
            raise ValueError((len(mitad), lados))

    diferencia = baja ^ alta
    s = {0}
    for y in range(1, 256):
        x = y & (y-1)
        if (x in s) != ((x, y) in diferencia):
            s.add(y)
    if delta(cubo, s) != diferencia:
        raise ValueError("El corte no reconstruye la mitad alta")
    comunes = baja & alta
    datos = len(s), len(diferencia), len(comunes), len(emparejar(comunes))
    if datos != (120, 504, 430, 88):
        raise ValueError(datos)
    print("Vértices de S, aristas del corte, comunes y pares", datos)

    grados = Counter(v for par in alta for v in par)
    cambios = Counter()
    for v in range(256):
        cantidad = len(baja ^ delta(cubo, s ^ {v}))
        if grados[v] < 5 or cantidad != 682 + 8 - 2*grados[v]:
            raise ValueError((v, grados[v], cantidad))
        cambios[cantidad] += 1
    if cambios != {680: 174, 678: 80, 676: 2}:
        raise ValueError(cambios)
    print("Aristas tras cambiar un vértice", dict(cambios))

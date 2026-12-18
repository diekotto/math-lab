"""Prueba las permutaciones, el rechazo de filas manipuladas y el mejor caso del ensayo."""

import sys
from itertools import combinations

from contraste_intercambios import contrastar
from intercambios import intercambiar
from mitades import comprobar
from verificar_intercambios import comprobar_bloques, mitad_permutada
from verificar_desplazamientos import leer_original


def controles(filas, original):
    a = filas[0].split()
    for k, valor in [(0, "1"), (2, "1"), (3, "-1"), (4, a[5]), (4, "0-255")]:
        b = a.copy()
        b[k] = valor
        bloque = [" ".join(b), *filas[1:256]]
        for prueba in (comprobar_bloques(iter(bloque), original), contrastar(original, iter(bloque))):
            try:
                next(prueba)
            except ValueError:
                continue
            raise AssertionError(f"Se aceptó el campo {k} alterado con {valor}")


if __name__ == "__main__":
    for i, j in combinations(range(8), 2):
        for x in range(256):
            y = intercambiar(x, i, j)
            for k in range(8):
                origen = j if k == i else i if k == j else k
                if (y >> k) & 1 != (x >> origen) & 1:
                    raise AssertionError((i, j, x))

    original = leer_original()
    filas = sys.stdin.readlines()
    controles(filas, original)
    (bits,) = [int(f.split()[3], 16) for f in filas if f.startswith("2 6 207 ")]
    interiores = mitad_permutada(original, 2, 6)
    mascara = 207 << 1
    grafo = [tuple(sorted((u ^ mascara, v ^ mascara))) if u % 2 else (u, v) for u, v in interiores]
    grafo.extend((2*x, 2*x+1) for x in range(256) if bits >> x & 1)
    comprobar(grafo, 1508)
    vecinos = [set() for _ in range(512)]
    for u, v in grafo:
        vecinos[u].add(v)
        vecinos[v].add(u)
    if any(len(a & b) > 1 for a, b in combinations(vecinos, 2)):
        raise AssertionError("Dos vecinos comunes")
    print("28 intercambios, 5 alteraciones y 130816 parejas del caso (2, 6, 207) comprobados")

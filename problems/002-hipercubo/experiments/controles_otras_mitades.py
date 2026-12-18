"""Comprueba la proyección, la paridad, los controles negativos y el mejor caso."""

import sys
from itertools import combinations

from contraste_otras_mitades import contrastar, grupos, insertar
from mitades import comprobar
from otras_mitades import cara
from verificar_desplazamientos import leer_original
from verificar_otras_mitades import comprobar_bloques


def controles(filas, original):
    a = filas[0].split()
    for k, valor in [(0, "2"), (1, "0"), (2, "1"), (3, "-1"), (4, a[5]), (4, "0-255")]:
        b = a.copy()
        b[k] = valor
        bloque = [" ".join(b), *filas[1:256]]
        for prueba in (comprobar_bloques(iter(bloque), original), contrastar(iter(bloque), original)):
            try:
                next(prueba)
            except ValueError:
                continue
            raise AssertionError(f"Se aceptó el campo {k} alterado con {valor}")


if __name__ == "__main__":
    original = leer_original()
    for i in range(9):
        for v in (0, 1):
            e = cara(original, i, v)
            reconstruida = {(insertar(x, i, v), insertar(y, i, v)) for x, y in e}
            if reconstruida != {(x, y) for x, y in original if (x >> i) & 1 == (y >> i) & 1 == v}:
                raise AssertionError((i, v))
            if len(e) == 682:
                cuentas = [sum(x ^ y == 1 << k for x, y in e) for k in range(8)]
                if any(n % 2 != int(i != 0) for n in cuentas):
                    raise AssertionError((i, v, cuentas))

    filas = sys.stdin.readlines()
    controles(filas, original)
    baja = cara(original, 0, 0)
    alta = {tuple(sorted((x ^ 2, y ^ 2))) for x, y in cara(original, 2, 0)}
    grupo = grupos(baja, alta)
    puentes = grupo if len(grupo) >= 128 else set(range(256)) - grupo
    grafo = [(2*x, 2*y) for x, y in baja] + [(2*x+1, 2*y+1) for x, y in alta]
    grafo.extend((2*x, 2*x+1) for x in puentes)
    comprobar(grafo, 1505)
    vecinos = [set() for _ in range(512)]
    for u, v in grafo:
        vecinos[u].add(v)
        vecinos[v].add(u)
    if any(len(a & b) > 1 for a, b in combinations(vecinos, 2)):
        raise AssertionError("Dos vecinos comunes")
    print("18 caras, 6 alteraciones y 130816 parejas del caso (2, 0, 2) comprobadas")

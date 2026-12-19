"""Escribe las 1532 aristas del ejemplo con 320 cuadrados de dos lados contiguos."""

from collections import Counter

from contraste_caras import CUBO, impar
from contraste_cuadrados_impares import cuadrados
from intercambios_681 import verificar_vecinos
from mitades import comprobar, corte


SIGNOS = 0xccdb250f70c20cd88f3df7238f3d8f3d8f3dcc8b8f3d8f3d8f3d70c2195470c2


def construir():
    # Las dos capas cambian el mismo corte de cuatro bits a radios uno y cero.
    cambio = {(x, y) for x, y in CUBO if x ^ y < 16
              and ((0x5C3A >> (x % 16)) ^ (0x5C3A >> (y % 16))) & 1}
    baja = impar(SIGNOS) ^ {(x, y) for x, y in cambio if ((x >> 4) ^ 1).bit_count() <= 1}
    grados = Counter(v for e in baja for v in e)
    p = {v for v in range(256) if grados[v] <= 5}
    alta = {(x, y) for x, y in CUBO if ((x, y) in baja) ^ ((x in p) == (y in p))}
    alta ^= {(x, y) for x, y in cambio if ((x >> 4) ^ 1).bit_count() == 1}
    return baja | {(x + 256, y + 256) for x, y in alta} | {(x, x + 256) for x in p}


def verificar(grafo):
    if comprobar(grafo) != {1: 624, 2: 320, 3: 3664}:
        raise ValueError("Recuento de cuadrados incorrecto")
    verificar_vecinos(grafo)
    for q in cuadrados(9):
        lados = grafo.intersection(q)
        if len(lados) == 2 and len(set().union(*lados)) != 3:
            raise ValueError(f"Lados opuestos en {q}")
    for i in range(9):
        a, b, _, pares, puentes = corte(grafo, i)
        if i == 2 and (a, b, pares, puentes) != (682, 682, 88, 168):
            raise ValueError("Corte 2 inesperado")


if __name__ == "__main__":
    grafo = construir()
    verificar(grafo)
    for x, y in sorted(grafo):
        print(x, y)

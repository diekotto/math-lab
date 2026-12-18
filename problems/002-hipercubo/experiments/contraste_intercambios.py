"""Recalcula los máximos por flujo en las coordenadas originales de la mitad alta."""

import sys
from collections import Counter
from itertools import combinations
from pathlib import Path

from contraste_desplazamientos import emparejamiento_maximo


def contrastar(aristas, lineas):
    baja = [(u // 2, v // 2) for u, v in aristas if u % 2 == v % 2 == 0]
    alta = {frozenset((u // 2, v // 2)) for u, v in aristas if u % 2 == v % 2 == 1}
    for i, j in combinations(range(8), 2):
        destinos = list(range(8))
        destinos[i], destinos[j] = j, i
        perm = [sum(1 << d for k, d in enumerate(destinos) if x & (1 << k)) for x in range(256)]
        for t in range(256):
            linea = next(lineas, "")
            if not linea:
                raise ValueError(f"Falta certificado en {i} {j} {t}")
            a, b, mascara, bits, *campos = linea.split()
            if (int(a), int(b), int(mascara)) != (i, j, t):
                raise ValueError(f"Se esperaba {i} {j} {t}")
            # La inversa deshace primero la traslación y luego el intercambio.
            comunes = {(x, y) for x, y in baja if frozenset((perm[x ^ t], perm[y ^ t])) in alta}
            pares = [tuple(map(int, campo.split("-"))) for campo in campos]
            if not comunes.issuperset(pares) or len({x for par in pares for x in par}) != 2 * len(pares):
                raise ValueError(f"Emparejamiento inválido en {i} {j} {t}")
            m = emparejamiento_maximo(comunes)
            p = int(bits, 16)
            if not 0 <= p < 2**256 or len(pares) != m or p.bit_count() != 256 - m:
                raise ValueError(f"Recuento incorrecto en {i} {j} {t}")
            if any(p >> x & 1 and p >> y & 1 for x, y in comunes):
                raise ValueError(f"Cuadrado transversal en {i} {j} {t}")
            yield 256 - m
    if next(lineas, None) is not None:
        raise ValueError("Sobran certificados")


if __name__ == "__main__":
    ruta = Path(__file__).parent / "bil812/edges_q9_1532.txt"
    aristas = [tuple(map(int, linea.split())) for linea in ruta.read_text().splitlines()]
    print(dict(sorted(Counter(contrastar(aristas, sys.stdin)).items())))

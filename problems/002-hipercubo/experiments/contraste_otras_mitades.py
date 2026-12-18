"""Contrasta cada máximo por flujo y por una construcción de puentes en dos grupos."""

import sys
from collections import Counter

from contraste_desplazamientos import emparejamiento_maximo
from verificar_desplazamientos import leer_original


def insertar(x, i, v):
    altos, bajos = divmod(x, 2**i)
    return (2*altos + v) * 2**i + bajos


def grupos(baja, alta):
    # Los dos extremos cambian de grupo si las mitades coinciden sobre la arista.
    color = [0]
    for y in range(1, 256):
        x = y & (y-1)
        coinciden = ((x, y) in baja) == ((x, y) in alta)
        color.append(color[x] ^ coinciden)
    for y in range(256):
        for i in range(8):
            x = y ^ (1 << i)
            if x >= y:
                continue
            coinciden = ((x, y) in baja) == ((x, y) in alta)
            if (color[x] != color[y]) != coinciden:
                raise ValueError(f"Colores incompatibles en {x}-{y}")
    return {x for x in range(256) if color[x]}


def contrastar(lineas, original):
    baja = {(u//2, v//2) for u, v in original if u % 2 == v % 2 == 0}
    for i, v in enumerate((1, 0, 0, 0, 1, 1, 0, 0), start=1):
        for t in range(256):
            a, b, mascara, bits, *campos = next(lineas, "").split()
            if (int(a), int(b), int(mascara)) != (i, v, t):
                raise ValueError(f"Se esperaba {i} {v} {t}")
            # De cada posición del puente a su extremo en la cara original de Bil812.
            imagen = {insertar(x ^ t, i, v): x for x in range(256)}
            alta = {tuple(sorted((imagen[u], imagen[w]))) for u, w in original
                    if u in imagen and w in imagen}
            if len(alta) != 682 or len(baja) != 682:
                raise ValueError("Tamaño de cara incorrecto")
            comunes = baja & alta
            pares = [tuple(map(int, campo.split("-"))) for campo in campos]
            if not comunes.issuperset(pares) or len({x for par in pares for x in par}) != 2 * len(pares):
                raise ValueError(f"Emparejamiento inválido en {i} {v} {t}")
            m = emparejamiento_maximo(comunes)
            p = int(bits, 16)
            if not 0 <= p < 2**256 or len(pares) != m or p.bit_count() != 256 - m:
                raise ValueError(f"Recuento incorrecto en {i} {v} {t}")
            if any(p >> x & 1 and p >> y & 1 for x, y in comunes):
                raise ValueError(f"Cuadrado transversal en {i} {v} {t}")
            n = len(grupos(baja, alta))
            yield 256 - m, max(n, 256 - n)
    if next(lineas, None) is not None:
        raise ValueError("Sobran certificados")


if __name__ == "__main__":
    resultados = list(contrastar(sys.stdin, leer_original()))
    print("Óptimos por flujo", dict(sorted(Counter(m for m, _ in resultados).items())))
    print("Coincidencias con el grupo mayor", sum(m == n for m, n in resultados), "de", len(resultados))

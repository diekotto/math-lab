"""Recuenta las extensiones por grados y contrasta los conjuntos de nueve en todas las caras Q4."""

from collections import Counter
from itertools import combinations
from pathlib import Path

from corte_nueve import nucleos
from verificar_desplazamientos import leer_original


def barrido(alta):
    cambios = [0] * 256
    vecinos = [0] * 256
    bits = [1 << x for x in range(256)]
    inicial = 0
    for x in range(256):
        for i in range(8):
            y = x ^ (1 << i)
            if x > y:
                continue
            arista = 1 << (8*x+i)
            cambios[x] |= arista
            cambios[y] |= arista
            if (x, y) in alta:
                inicial |= arista
                vecinos[x] |= bits[y]
                vecinos[y] |= bits[x]

    tamanos = Counter()
    encontrados = set()
    for libres in combinations(range(8), 4):
        mascara = sum(1 << i for i in libres)
        caras = {}
        for x in range(256):
            caras.setdefault(x & ~mascara, []).append(x)
        for cara in caras.values():
            for t in combinations(cara, 9):
                a, b, c, d, e, f, g, h, i = t
                corte = (cambios[a] ^ cambios[b] ^ cambios[c] ^ cambios[d] ^ cambios[e] ^
                         cambios[f] ^ cambios[g] ^ cambios[h] ^ cambios[i])
                tamanos[(inicial ^ corte).bit_count()] += 1
                u = bits[a] | bits[b] | bits[c] | bits[d] | bits[e] | bits[f] | bits[g] | bits[h] | bits[i]
                if all((vecinos[v] & u).bit_count() >= 2 for v in t):
                    encontrados.add(t)
    return tamanos, encontrados


if __name__ == "__main__":
    alta = {(x//2, y//2) for x, y in leer_original() if x % 2 == y % 2 == 1}
    ocho = set(map(int, Path(__file__).with_name("corte_ocho.txt").read_text().split()[0].split(",")))
    grados = Counter(v for par in alta for v in par)
    for x in ocho:
        for i in range(8):
            y = x ^ (1 << i)
            if y not in ocho:
                grados[y] += -1 if tuple(sorted((x, y))) in alta else 1
    fuera = Counter(grados[v] for v in range(256) if v not in ocho)
    if fuera != {5: 166, 6: 80, 7: 2}:
        raise ValueError(fuera)
    print("Grados exteriores tras el cambio de ocho", dict(fuera))

    tamanos, encontrados = barrido(alta)
    if tamanos.total() != 12_812_800 or max(tamanos) != 680:
        raise ValueError(tamanos)
    enumerados = [tuple(sorted(t)) for t in nucleos(alta)]
    if len(enumerados) != 17045 or sorted(enumerados) != sorted(encontrados):
        raise ValueError("Discrepancia en los conjuntos de grado mínimo dos")
    print("Pruebas en Q4, máximo y conjuntos de grado mínimo dos", tamanos.total(), max(tamanos), len(encontrados))

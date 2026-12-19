"""Genera cuatro grafos de 1531 con 169 puentes y comprueba las reposiciones."""

from collections import Counter
from itertools import product

from contraste_caras import CUBO
from intercambios_681 import bloqueos, ensamblar, verificar_vecinos
from mitades import comprobar, corte
from otras_mitades import cara
from testigo_320 import construir


def inicio():
    g = construir()
    for v in (109, 301, 333, 381, 364, 365, 367, 493):
        g ^= {tuple(sorted((v, v ^ (1 << i)))) for i in range(9)}
    comprobar(g)
    verificar_vecinos(g)
    if corte(g, 3) != (682, 682, 414, 88, 168):
        raise ValueError("Corte de partida incorrecto")
    return g


def desequilibrio(g):
    d = Counter(x for e in g for x in e)
    masa = [0, 0]
    for x in range(512):
        c = 3 * (6 - d[x])
        for i in range(9):
            y = x ^ (1 << i)
            c += (1 if (min(x, y), max(x, y)) in g else -1) * (6 - d[y])
        masa[x.bit_count() % 2] += abs(c)
    return tuple(masa)


def propuestas():
    g = inicio()
    a, b = cara(g, 3, 0), cara(g, 3, 1)
    p = {x % 8 + (x >> 4) * 8 for x, y in g if x ^ y == 8}
    vecinos = {x: set() for x in set(range(256)) - p}
    for x, y in a & b:
        if y in p:
            vecinos[x].add(y)
        if x in p:
            vecinos[y].add(x)
    minimo = min(map(len, vecinos.values()))
    nuevos = {x for x, v in vecinos.items() if len(v) == minimo}
    if minimo != 2 or nuevos != {53, 189} or vecinos[53] & vecinos[189] != {181}:
        raise ValueError("Vecindades inesperadas")
    objetivo = (p - {181}) | nuevos
    conflictos = sorted(e for e in a & b if set(e) <= objetivo)
    if conflictos != [(49, 53), (188, 189)]:
        raise ValueError(conflictos)
    for lados in product((0, 1), repeat=2):
        baja, alta = a.copy(), b.copy()
        for e, lado in zip(conflictos, lados):
            (baja, alta)[lado].remove(e)
        h, puentes, pares = ensamblar(baja, alta)
        if puentes != objetivo or len(pares) != 87:
            raise ValueError("Falló el certificado de 169 puentes")
        yield baja, alta, h


if __name__ == "__main__":
    for a, b, grafo in propuestas():
        comprobar(grafo, 1531)
        verificar_vecinos(grafo)
        masa = desequilibrio(grafo)
        print(len(a), "+", len(b), "+ 169 = 1531, desequilibrio", masa)
        if len(a) == len(b):
            if masa != (24, 24):
                raise ValueError("Desequilibrio inesperado")
            u, v = (CUBO - g - bloqueos(g).keys() for g in (a, b))
            if len(u) != 1 or len(v) != 1:
                raise ValueError("Se esperaba una única adición por cara")
            for x, y in [(a | u, b), (a, b | v), (a | u, b | v)]:
                h, _, _ = ensamblar(x, y)
                comprobar(h, len(x) + len(y) + 168)

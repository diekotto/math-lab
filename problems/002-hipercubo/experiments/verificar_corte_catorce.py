"""Contrasta las extensiones y completa conjuntos conexos por sus grados pendientes."""

from collections import Counter
from itertools import combinations

from verificar_corte_doce import comprobar_cobertura


def conjuntos(vecinos, tamano):
    ausentes = [{x ^ (1 << i) for i in range(8)} - vecinos[x] for x in range(256)]

    def ampliar(t):
        huecos = tamano-len(t)
        faltan = [0, 0]
        inicio = None
        cantidad = 0
        for x in t:
            falta = len(vecinos[x])-3 + len(ausentes[x] & t) - len(vecinos[x] & t)
            if falta <= 0:
                continue
            # Los vecinos nuevos de vértices de paridad opuesta son disjuntos.
            lado = x.bit_count() % 2
            faltan[lado] = max(faltan[lado], falta)
            if sum(faltan) > huecos:
                return
            if falta > cantidad:
                inicio, cantidad = x, falta
        if inicio is not None:
            for grupo in combinations(posibles[inicio] - t, cantidad):
                yield from ampliar(t.union(grupo))
        elif huecos == 0:
            yield t
        else:
            for y in set.union(*(posibles[x] for x in t)) - t:
                yield from ampliar(t | {y})

    for minimo in range(256):
        posibles = [{v for v in ns if v > minimo} for ns in vecinos]
        yield from ampliar(frozenset({minimo}))


def por_grados(cubo, alta, tamano):
    vecinos = [set() for _ in range(256)]
    for x, y in alta:
        vecinos[x].add(y)
        vecinos[y].add(x)
    conteo = Counter()
    soluciones = []
    for t in set(conjuntos(vecinos, tamano)):
        n = sum(((x, y) in alta) ^ (x in t) ^ (y in t) for x, y in cubo)
        impares = sum(x.bit_count() % 2 for x in t)
        conteo[min(impares, tamano-impares), n] += 1
        if n >= 682:
            soluciones.append(tuple(sorted(t)))
    print("Lado menor y aristas por grados", dict(sorted(conteo.items())))
    return soluciones


if __name__ == "__main__":
    comprobar_cobertura(14, "corte_catorce.txt", "corte_trece.txt", 1457, 6, por_grados)

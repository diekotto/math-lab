"""Contrasta las extensiones y completa conjuntos conexos por sus grados pendientes."""

from collections import Counter
from itertools import combinations

from verificar_corte_doce import comprobar_cobertura


def conjuntos(vecinos, tamano):
    vertices = range(len(vecinos))
    bits = [1 << x for x in vertices]
    presentes = [sum(bits[y] for y in ns) for ns in vecinos]
    ausentes = [sum(bits[x ^ (1 << i)] for i in range(8)) ^ presentes[x] for x in vertices]
    umbral = [len(ns)-3 for ns in vecinos]
    impar = [x.bit_count() % 2 for x in vertices]

    def ampliar(t, mascara):
        huecos = tamano-len(t)
        pares = impares = cantidad = 0
        for x in t:
            p = (presentes[x] & mascara).bit_count()
            q = (ausentes[x] & mascara).bit_count()
            falta = umbral[x]+q-p
            if falta <= 0:
                continue
            # Los vecinos nuevos de vértices de paridad opuesta son disjuntos.
            if impar[x]:
                impares = max(impares, falta)
            else:
                pares = max(pares, falta)
            if pares+impares > huecos:
                return
            if falta > cantidad:
                inicio, cantidad = x, falta
        if cantidad:
            libres = [v for v in posibles[inicio] if not bits[v] & mascara]
            for grupo in combinations(libres, cantidad):
                nueva = mascara
                for v in grupo:
                    nueva |= bits[v]
                yield from ampliar(t+grupo, nueva)
        elif huecos == 0:
            yield frozenset(t)
        else:
            for y in set.union(*(posibles[x] for x in t)).difference(t):
                yield from ampliar(t+(y,), mascara | bits[y])

    for minimo in vertices:
        posibles = [{v for v in ns if v > minimo} for ns in vecinos]
        yield from ampliar((minimo,), bits[minimo])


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

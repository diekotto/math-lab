"""Enumera los dos tipos de cambios de ocho vértices que conservan 682 aristas."""

import sys
from itertools import combinations

from corte_delta import delta
from desplazamientos import certificado, puentes_optimos
from mitades import emparejar
from otras_mitades import cara
from verificar_desplazamientos import leer_original


def ciclos(vecinos, camino):
    inicio, fin = camino[0], camino[-1]
    if len(camino) == 8:
        if inicio in vecinos[fin] and camino[1] < fin:
            yield frozenset(camino)
        return
    for v in vecinos[fin]:
        if v > inicio and v not in camino:
            yield from ciclos(vecinos, camino + [v])


def candidatos(cubo, alta):
    vecinos = [set() for _ in range(256)]
    for x, y in alta:
        vecinos[x].add(y)
        vecinos[y].add(x)
    cinco = {x for x in range(256) if len(vecinos[x]) == 5}
    if min(map(len, vecinos)) < 5:
        raise ValueError("No se cumple la hipótesis del grado mínimo")
    vecinos = [adyacentes & cinco for adyacentes in vecinos]

    total = inducidos = triples = 0
    for x in cinco:
        for t in ciclos(vecinos, [x]):
            total += 1
            if sum((u ^ v).bit_count() == 1 for u, v in combinations(t, 2)) == 8:
                inducidos += 1
                yield t

    for x, y in cubo - alta:
        if x not in cinco or y not in cinco:
            continue
        lados = []
        for z in vecinos[x]:
            w = z ^ x ^ y
            if w in vecinos[y] and w in vecinos[z]:
                lados.append((z, w))
        for tres in combinations(lados, 3):
            triples += 1
            yield frozenset((x, y)).union(*tres)
    print(f"Ciclos de ocho: {total}, inducidos en el cubo: {inducidos}, triples: {triples}", file=sys.stderr)


if __name__ == "__main__":
    original = leer_original()
    baja, alta = (cara(original, 0, v) for v in (0, 1))
    cubo = {(x, x ^ (1 << i)) for x in range(256) for i in range(8) if not (x >> i) & 1}
    for t in sorted(candidatos(cubo, alta), key=sorted):
        nueva = alta ^ delta(cubo, t)
        if len(t) != 8 or len(nueva) != 682:
            raise ValueError(t)
        comunes = baja & nueva
        pares = emparejar(comunes)
        puentes = puentes_optimos(comunes, pares)
        print(certificado(",".join(map(str, sorted(t))), puentes, pares))
        print(sorted(t), "· comunes, pares y puentes", len(comunes), len(pares), len(puentes), file=sys.stderr)

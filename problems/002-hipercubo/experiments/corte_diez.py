"""Enumera ciclos y caminos entre extremos de una arista ausente en la mitad alta."""

import sys
from collections import Counter
from itertools import combinations

from corte_delta import delta
from desplazamientos import certificado, puentes_optimos
from mitades import emparejar
from otras_mitades import cara
from verificar_desplazamientos import leer_original


def interiores(vecinos, x, y, longitud, usados):
    if longitud == 1:
        if y in vecinos[x]:
            yield ()
        return
    for z in vecinos[x] - usados:
        if len(vecinos[z]) == 5:
            for resto in interiores(vecinos, z, y, longitud-1, usados | {z}):
                yield (z, *resto)


def formas(cubo, vecinos):
    for x, adyacentes in enumerate(vecinos):
        if len(adyacentes) == 5:
            for p in interiores(vecinos, x, x, 10, {x}):
                if x < min(p) and p[0] < p[-1]:
                    yield "ciclo", {x, *p}

    for x, y in cubo:
        if y in vecinos[x]:
            continue
        suma = len(vecinos[x]) + len(vecinos[y])
        cortos = list(interiores(vecinos, x, y, 3, {x, y}))
        if suma == 10:
            for a, b in combinations(cortos, 2):
                for largo in interiores(vecinos, x, y, 5, {x, y, *a, *b}):
                    yield "3+3+5", {x, y, *a, *b, *largo}
        if suma <= 11:
            for cuatro in combinations(cortos, 4):
                yield "3+3+3+3", {x, y}.union(*cuatro)


if __name__ == "__main__":
    original = leer_original()
    baja, alta = (cara(original, 0, v) for v in (0, 1))
    cubo = {(x, y) for x, y in combinations(range(256), 2) if (x ^ y).bit_count() == 1}
    vecinos = [set() for _ in range(256)]
    for x, y in alta:
        vecinos[x].add(y)
        vecinos[y].add(x)
    if min(map(len, vecinos)) < 5:
        raise ValueError("Grado mínimo insuficiente")

    conteo = Counter()
    filas = []
    for tipo, t in formas(cubo, vecinos):
        if len(t) != 10:
            raise ValueError(t)
        nueva = alta ^ delta(cubo, t)
        conteo[tipo, len(nueva)] += 1
        if len(nueva) > 682:
            raise ValueError(t)
        if len(nueva) == 682:
            comunes = baja & nueva
            pares = emparejar(comunes)
            puentes = puentes_optimos(comunes, pares)
            filas.append((sorted(t), puentes, pares))
    print("Formas y aristas", dict(sorted(conteo.items())), file=sys.stderr)
    for t, puentes, pares in sorted(filas):
        print(certificado(",".join(map(str, t)), puentes, pares))

"""Prueba las extensiones de los dos ciclos y los tres caminos de longitud cuatro."""

import sys
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

from corte_delta import delta
from desplazamientos import certificado, puentes_optimos
from mitades import emparejar
from otras_mitades import cara
from verificar_desplazamientos import leer_original


def tres_caminos(alta):
    vecinos = [set() for _ in range(256)]
    for x, y in alta:
        vecinos[x].add(y)
        vecinos[y].add(x)
    cinco = {x for x in range(256) if len(vecinos[x]) == 5}
    for x in range(256):
        if len(vecinos[x]) != 6:
            continue
        caminos = defaultdict(list)
        for a in vecinos[x] & cinco:
            for b in vecinos[a] & cinco:
                for c in (vecinos[b] & cinco) - {a}:
                    for y in (vecinos[c] & cinco) - {b}:
                        caminos[y].append((a, b, c))
        for y, lista in caminos.items():
            for p, q, r in combinations(lista, 3):
                t = frozenset((x, y, *p, *q, *r))
                if len(t) == 11:
                    yield t


def extensiones():
    filas = Path(__file__).with_name("corte_diez.txt").read_text().splitlines()
    for i, fila in enumerate(filas, 1):
        ciclo = frozenset(map(int, fila.split()[0].split(",")))
        for v in set(range(256)) - ciclo:
            yield ciclo | {v}, f"Ciclo {i}"


if __name__ == "__main__":
    original = leer_original()
    baja, alta = (cara(original, 0, v) for v in (0, 1))
    cubo = {(x, y) for x, y in combinations(range(256), 2) if (x ^ y).bit_count() == 1}
    casos = dict(extensiones())
    if len(casos) != 492 or any(len(t) != 11 for t in casos):
        raise ValueError("Se esperaban 492 extensiones distintas de once vértices")
    for t in tres_caminos(alta):
        casos.setdefault(t, "Tres caminos")

    conteo = Counter()
    for t in sorted(casos, key=sorted):
        nueva = alta ^ delta(cubo, t)
        conteo[casos[t], len(nueva)] += 1
        if len(nueva) > 682:
            raise ValueError(t)
        if len(nueva) == 682:
            comunes = baja & nueva
            pares = emparejar(comunes)
            puentes = puentes_optimos(comunes, pares)
            print(certificado(",".join(map(str, sorted(t))), puentes, pares))
    print("Origen y aristas", dict(sorted(conteo.items())), file=sys.stderr)

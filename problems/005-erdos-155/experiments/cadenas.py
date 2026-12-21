"""Contrasta la selección por cadenas con las bajas mínimas en reglas pequeñas."""

from itertools import combinations, combinations_with_replacement

from arcos import reglas, sidon


def comprobar(a, x):
    pares = {}
    for u, v in combinations_with_replacement(a, 2):
        c = u+v-x
        if c in a:
            assert c not in (u, v) and u not in pares and v not in pares
            pares[u] = pares[v] = (u, v, c)
    elegidas = []
    caminos = [0]*8
    for arista in set(pares.values()):
        actual = arista
        for paso in range(len(caminos)):
            caminos[paso] += 1
            actual = pares.get(actual[2])
            if actual is None:
                if paso % 2 == 0:
                    elegidas.append(set(arista))
                break
    assert len(elegidas) == sum(caminos[::2]) - sum(caminos[1::2])
    assert all(not e & f for e, f in combinations(elegidas, 2))
    bajas = next(k for k in range(len(a)+1) if any(
        sidon(b+(x,)) for b in combinations(a, len(a)-k)
    ))
    assert len(elegidas) <= bajas
    return caminos[-1] > 0, len(elegidas) > len(pares)/4


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O.")
    total = ciclos = mejoras = 0
    for largo in range(3, 16):
        for a, _ in reglas(largo):
            for x in range(-largo, 2*largo+1):
                if x not in a:
                    ciclo, mejora = comprobar(a, x)
                    total += 1
                    ciclos += ciclo
                    mejoras += mejora
    print(total, ciclos, mejoras)

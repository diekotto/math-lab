"""Prueba las 1457 extensiones y los repartos 5 + 9, 6 + 8 y 7 + 7."""

from collections import Counter
from itertools import combinations

from corte_doce import generar


def admite_cuerdas(grupos):
    n = 14-len(grupos)
    grados = Counter(x for g in grupos for x in g)
    comun = {tuple(sorted(par)): i for i, g in enumerate(grupos) for par in combinations(g, 2)}
    # Cada triángulo con tres vecinos distintos da un ciclo con una única cuerda ausente.
    ciclos = []
    for a, b, c in combinations(range(n), 3):
        i, j, k = comun.get((b, c)), comun.get((a, c)), comun.get((a, b))
        if None in (i, j, k) or i == j:
            continue
        ciclos.append({(a, i), (b, j), (c, k)})

    def elegir(cuerdas):
        if any(len(c & cuerdas) > 1 for c in ciclos):
            return False
        for c in ciclos:
            if c & cuerdas:
                continue
            for x, y in c:
                if (sum(u == x for u, _ in cuerdas) < grados[x]-2
                        and sum(v == y for _, v in cuerdas) < len(grupos[y])-2
                        and elegir(cuerdas | {(x, y)})):
                    return True
            return False
        return True

    return elegir(set())


if __name__ == "__main__":
    generar(14, "corte_trece.txt", 1457, 6, admite_cuerdas)
